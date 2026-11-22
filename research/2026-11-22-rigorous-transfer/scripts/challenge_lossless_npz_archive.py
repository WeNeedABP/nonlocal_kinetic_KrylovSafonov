#!/usr/bin/env python3
"""Losslessly byte-shuffle ZIP members; verify every member and rebuilt NPZ.

This is a storage codec, not quantization.  All floating-point bits, NPY
headers, member order and ZIP metadata are preserved.  Recreating the
original DEFLATE stream additionally requires a compatible zlib encoder;
decode verifies the original whole-file SHA-256 and refuses a mismatch.
The validated encoder version is recorded in metadata.json.
"""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import tempfile
import time
import zipfile
import zlib

import numpy as np


ATTRS = (
    "create_system", "create_version", "extract_version", "reserved",
    "flag_bits", "volume", "internal_attr", "external_attr", "compress_type",
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def shuffle(raw, width=8):
    n = len(raw) // width * width
    head = np.frombuffer(raw[:n], dtype=np.uint8).reshape(-1, width)
    return head.T.copy().tobytes() + raw[n:]


def unshuffle(raw, width=8):
    n = len(raw) // width * width
    head = np.frombuffer(raw[:n], dtype=np.uint8).reshape(width, -1)
    return head.T.copy().tobytes() + raw[n:]


def decode(source, output):
    with zipfile.ZipFile(source) as archive:
        meta = json.loads(archive.read("metadata.json"))
        if meta["format"] != "npz-member-byte-shuffle-v1":
            raise ValueError("Unknown archive format")
        with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED,
                             allowZip64=True) as target:
            target.comment = bytes.fromhex(meta["zip_comment_hex"])
            for item in meta["members"]:
                raw = unshuffle(archive.read(item["encoded_name"]), meta["shuffle_width"])
                if len(raw) != item["bytes"] or digest(raw) != item["sha256"]:
                    raise ValueError("Uncompressed member checksum mismatch: " + item["filename"])
                info = zipfile.ZipInfo(item["filename"], tuple(item["date_time"]))
                for name in ATTRS:
                    setattr(info, name, item[name])
                info.extra = bytes.fromhex(item["extra_hex"])
                info.comment = bytes.fromhex(item["comment_hex"])
                with target.open(info, "w", force_zip64=True) as stream:
                    stream.write(raw)
    reconstructed = file_digest(output)
    if reconstructed != meta["original_sha256"]:
        raise ValueError(
            "All uncompressed members match, but reconstructed ZIP bytes differ. "
            "Use the recorded Python/zlib encoder: " + json.dumps(meta["encoder"]) +
            "; observed SHA-256=" + reconstructed)
    return {"original_sha256": reconstructed, "member_count": len(meta["members"]),
            "byte_exact": True, "decoded_bytes": Path(output).stat().st_size}


def encode(source, output):
    start = time.monotonic()
    meta = {"format": "npz-member-byte-shuffle-v1", "shuffle_width": 8,
            "original_name": Path(source).name, "original_bytes": Path(source).stat().st_size,
            "original_sha256": file_digest(source),
            "encoder": {"python": platform.python_version(), "zlib": zlib.ZLIB_VERSION,
                        "zlib_runtime": zlib.ZLIB_RUNTIME_VERSION,
                        "original_deflate_level": "zlib default (6)",
                        "original_members_force_zip64": True}, "members": []}
    with zipfile.ZipFile(source) as old, zipfile.ZipFile(
            output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9,
            allowZip64=True) as new:
        meta["zip_comment_hex"] = old.comment.hex()
        for k, info in enumerate(old.infolist()):
            raw = old.read(info)
            item = {"filename": info.filename, "date_time": list(info.date_time),
                    "bytes": len(raw), "sha256": digest(raw),
                    "encoded_name": f"members/{k:04d}.shuffle8",
                    "extra_hex": info.extra.hex(), "comment_hex": info.comment.hex()}
            item.update({name: getattr(info, name) for name in ATTRS})
            meta["members"].append(item)
            new.writestr(item["encoded_name"], shuffle(raw))
        new.writestr("metadata.json", json.dumps(meta, indent=2, sort_keys=True) + "\n")
    with tempfile.TemporaryDirectory(dir=Path(output).parent) as directory:
        verification = decode(output, Path(directory) / Path(source).name)
    return {"source": str(source), "archive": str(output),
            "source_bytes": meta["original_bytes"],
            "archive_bytes": Path(output).stat().st_size,
            "archive_sha256": file_digest(output), "verification": verification,
            "elapsed_seconds": time.monotonic() - start, "encoder": meta["encoder"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("encode", "decode"))
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit("Refusing to overwrite " + str(args.output))
    report = encode(args.source, args.output) if args.mode == "encode" else decode(args.source, args.output)
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.report:
        args.report.write_text(text)
    print(text, end="", flush=True)


if __name__ == "__main__":
    main()
