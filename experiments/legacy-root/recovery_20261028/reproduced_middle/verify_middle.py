"""Verify independent reproductions against exact middle archive members."""
from pathlib import Path
import datetime
import hashlib
import io
import json
import lzma
import struct
import tarfile
import zipfile
import numpy as np

ROOT = Path(__file__).resolve().parent
RECOVERY = ROOT.parent
REPO = RECOVERY.parent / "nonlocal_kinetic_KrylovSafonov"


def hashes(data):
    return {
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob_sha": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def zip_range(data, info):
    start = info.header_offset
    name_size, extra_size = struct.unpack_from("<HH", data, start + 26)
    payload = start + 30 + name_size + extra_size
    return start, payload, payload + info.compress_size


cases = {
    "shared_overlap_sigma1_dv025_survival_20261027a.npz": RECOVERY / "reproduced_tail/shared_overlap_sigma1_dv025_survival_20261027a.npz",
    "shared_overlap_sigma1_dv025_v4_cfl05_20261027a.npz": ROOT / "shared_overlap_sigma1_dv025_v4_cfl05_20261027a.npz",
}
comparisons = []
for name, regenerated_path in cases.items():
    original_path = REPO / name
    original = original_path.read_bytes()
    regenerated = regenerated_path.read_bytes()
    zip_original = zipfile.ZipFile(io.BytesIO(original))
    zip_regenerated = zipfile.ZipFile(io.BytesIO(regenerated))
    array_rows = []
    with np.load(original_path, allow_pickle=False) as ao, np.load(regenerated_path, allow_pickle=False) as ar:
        assert ao.files == ar.files
        for key in ao.files:
            a, b = ao[key], ar[key]
            assert not a.dtype.hasobject and a.dtype.kind in "bufic"
            npy_name = key + ".npy"
            info_o = zip_original.getinfo(npy_name)
            info_r = zip_regenerated.getinfo(npy_name)
            ho, po, eo = zip_range(original, info_o)
            hr, pr, er = zip_range(regenerated, info_r)
            npy_o, npy_r = zip_original.read(npy_name), zip_regenerated.read(npy_name)
            row = {
                "name": key,
                "shape": list(a.shape),
                "dtype": str(a.dtype),
                "same_shape_dtype": a.shape == b.shape and a.dtype == b.dtype,
                "array_equal": bool(np.array_equal(a, b)),
                "array_bytes_equal": a.tobytes() == b.tobytes(),
                "npy_bytes_equal": npy_o == npy_r,
                "npy_sha256": hashlib.sha256(npy_o).hexdigest(),
                "compressed_zip_payload_equal": original[po:eo] == regenerated[pr:er],
                "compressed_zip_payload_bytes": eo - po,
                "compressed_zip_payload_sha256": hashlib.sha256(original[po:eo]).hexdigest(),
                "local_header_equal": original[ho:po] == regenerated[hr:pr],
                "crc32": info_o.CRC,
            }
            assert all(row[k] for k in ["same_shape_dtype", "array_equal", "array_bytes_equal", "npy_bytes_equal", "compressed_zip_payload_equal", "local_header_equal"])
            array_rows.append(row)
    jo = json.loads(original_path.with_suffix(".json").read_text())
    jr = json.loads(regenerated_path.with_suffix(".json").read_text())
    jo.pop("wall_seconds", None)
    jr.pop("wall_seconds", None)
    entry = {
        "name": name,
        "original_path": str(original_path),
        "regenerated_path": str(regenerated_path),
        "original": hashes(original),
        "regenerated": hashes(regenerated),
        "full_npz_bytes_equal": original == regenerated,
        "json_equal_except_wall_seconds": jo == jr,
        "arrays": array_rows,
        "zip_directory_equal": original[zip_original.start_dir:] == regenerated[zip_regenerated.start_dir:],
        "zip_archive_comment": repr(zip_original.comment),
    }
    assert entry["full_npz_bytes_equal"] and entry["json_equal_except_wall_seconds"] and entry["zip_directory_equal"]
    comparisons.append(entry)

archive = (RECOVERY / "shared_kernel_numeric_bundle_20261027a.tar.xz").read_bytes()
manifest = json.loads((RECOVERY / "remote_current/numeric_archive_manifest.json").read_text())
assert hashlib.sha256(archive).hexdigest() == manifest["archive_sha256"]
decoder = lzma.LZMADecompressor()
boundaries = {0: 0}
raw_parts = []
for i in range(124):
    chunk = decoder.decompress(archive[i * 90000 : (i + 1) * 90000])
    raw_parts.append(chunk)
    boundaries[i + 1] = boundaries[i] + len(chunk)
raw = lzma.decompress(archive)
assert b"".join(raw_parts) == raw[:boundaries[124]]
tar = tarfile.open(fileobj=io.BytesIO(raw))
members = tar.getmembers()
coverage = []
for member in members:
    if member.name not in cases:
        continue
    original = (REPO / member.name).read_bytes()
    regenerated = cases[member.name].read_bytes()
    assert raw[member.offset_data:member.offset_data + member.size] == original == regenerated
    coverage.append((member.offset_data, member.offset_data + member.size, "independently_reproduced_npz", member.name))
    metadata = member.tobuf(format=tarfile.PAX_FORMAT, encoding="utf-8")
    assert metadata == raw[member.offset:member.offset_data]
    coverage.append((member.offset, member.offset_data, "canonical_tar_pax_metadata", member.name))
    padded_end = ((member.offset_data + member.size + 511) // 512) * 512
    assert not any(raw[member.offset_data + member.size:padded_end])
    coverage.append((member.offset_data + member.size, padded_end, "zero_tar_padding", member.name))

part_rows = []
for i in range(114, 124):
    lo, hi = boundaries[i], boundaries[i + 1]
    covered = []
    for start, end, kind, name in coverage:
        left, right = max(lo, start), min(hi, end)
        if left < right:
            covered.append({"interval": [left, right], "kind": kind, "member": name})
    covered.sort(key=lambda x: x["interval"])
    assert covered[0]["interval"][0] == lo and covered[-1]["interval"][1] == hi
    assert all(a["interval"][1] == b["interval"][0] for a, b in zip(covered, covered[1:]))
    block = archive[i * 90000:(i + 1) * 90000]
    expected = manifest["parts"][i]
    assert hashes(block)["git_blob_sha"] == expected["git_blob_sha"]
    assert hashes(block)["sha256"] == expected["sha256"]
    part_rows.append({
        "part": i,
        "compressed_interval": [i * 90000, (i + 1) * 90000],
        "decoded_interval": [lo, hi],
        "exact_part_hashes": hashes(block),
        "all_decoded_bytes_covered": True,
        "coverage": covered,
    })

before = json.loads((ROOT / "reproduction_inputs_and_commands.json").read_text())["original_npz_before"]
after = hashes((REPO / "shared_overlap_sigma1_dv025_v4_cfl05_20261027a.npz").read_bytes())
assert all(before[key] == after[key] for key in after)
result = {
    "observed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "scope": "Numerical provenance only; no new mathematical conclusion and no upload retry.",
    "mapping_caveat": "Decoded intervals are the exact incremental LZMA prefix outputs; decoding uses the preceding archive history. They are not independent decompression units.",
    "archive": hashes(archive),
    "compressed_interval": [114 * 90000, 124 * 90000],
    "decoded_interval": [boundaries[114], boundaries[124]],
    "full_npz_comparisons": comparisons,
    "parts": part_rows,
    "all_middle_parts_numerical_bytes_independently_reproduced": True,
    "all_middle_parts_decoded_bytes_covered_including_container_metadata": True,
    "original_v4_npz_unmodified": True,
    "survival_reproduction_audit": json.loads((RECOVERY / "reproduced_tail/plot_input_npz_access_audit.json").read_text()),
    "v4_reproduction_audit": json.loads((ROOT / "execution_and_npz_access_audit.json").read_text()),
    "previous_moment_and_fine_baseline_reproductions_cover_this_range": False,
}
(ROOT / "middle_reproduction_results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({
    "status": "all numerical and container bytes covered",
    "files": [{"name": r["name"], "exact": r["full_npz_bytes_equal"], "arrays": len(r["arrays"]), **r["regenerated"]} for r in comparisons],
    "part_range": [114, 123],
    "elapsed_seconds": result["v4_reproduction_audit"]["elapsed_seconds"],
}, indent=2))
