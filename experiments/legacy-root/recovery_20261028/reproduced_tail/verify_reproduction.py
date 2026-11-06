"""Compare isolated synthetic reruns against preserved originals; never modify either.

Usage: python verify_reproduction.py [--original-dir PATH]
Run the simulations separately with `python run_all.py` first.
"""
from pathlib import Path
import argparse
import hashlib
import io
import json
import struct
import zipfile

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--original-dir', type=Path, default=ROOT.parent.parent / 'nonlocal_kinetic_KrylovSafonov')
args = parser.parse_args()


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def compressed_member(blob, info):
    offset = info.header_offset
    assert blob[offset:offset + 4] == b'PK\x03\x04'
    name_len, extra_len = struct.unpack_from('<HH', blob, offset + 26)
    start = offset + 30 + name_len + extra_len
    return blob[start:start + info.compress_size]


reports = []
for case in json.loads((ROOT / 'cases.json').read_text()).values():
    name = case['stem'] + '.npz'
    original = (args.original_dir / name).read_bytes()
    regenerated = (ROOT / name).read_bytes()
    report = {
        'path': name,
        'bytes': len(original),
        'whole_file_bytes_equal': original == regenerated,
        'original_sha256': sha256(original),
        'regenerated_sha256': sha256(regenerated),
        'arrays': [],
        'zip_members': [],
    }
    with np.load(io.BytesIO(original), allow_pickle=False) as old, np.load(io.BytesIO(regenerated), allow_pickle=False) as new:
        report['array_names_equal'] = old.files == new.files
        for key in old.files:
            a, b = old[key], new[key]
            report['arrays'].append({
                'name': key,
                'shape': list(a.shape),
                'dtype': str(a.dtype),
                'shape_equal': a.shape == b.shape,
                'dtype_equal': a.dtype == b.dtype,
                'array_bytes_equal': a.tobytes() == b.tobytes(),
                'original_array_sha256': sha256(a.tobytes()),
                'regenerated_array_sha256': sha256(b.tobytes()),
            })
    with zipfile.ZipFile(io.BytesIO(original)) as old, zipfile.ZipFile(io.BytesIO(regenerated)) as new:
        report['zip_member_names_equal'] = old.namelist() == new.namelist()
        for info in old.infolist():
            other = new.getinfo(info.filename)
            report['zip_members'].append({
                'name': info.filename,
                'npy_bytes_equal': old.read(info.filename) == new.read(info.filename),
                'compressed_bytes_equal': compressed_member(original, info) == compressed_member(regenerated, other),
                'crc32_equal': info.CRC == other.CRC,
                'compression_equal': info.compress_type == other.compress_type,
            })
    old_json = json.loads((args.original_dir / (case['stem'] + '.json')).read_text())
    new_json = json.loads((ROOT / (case['stem'] + '.json')).read_text())
    old_json.pop('wall_seconds', None)
    new_json.pop('wall_seconds', None)
    report['json_except_wall_seconds_equal'] = old_json == new_json
    reports.append(report)

name = 'shared_kernel_overlap_diagnostic_20261027a.png'
old = (args.original_dir / name).read_bytes()
new = (ROOT / name).read_bytes()
with Image.open(io.BytesIO(old)) as a, Image.open(io.BytesIO(new)) as b:
    png = {
        'path': name,
        'bytes': len(old),
        'whole_file_bytes_equal': old == new,
        'original_sha256': sha256(old),
        'regenerated_sha256': sha256(new),
        'pixels_equal': np.array_equal(np.asarray(a), np.asarray(b)),
        'size_equal': a.size == b.size,
        'metadata_equal': a.info == b.info,
    }

result = {'simulations': reports, 'plot': png}
(ROOT / 'comparison_recheck.json').write_text(json.dumps(result, indent=2) + '\n')
assert all(x['whole_file_bytes_equal'] and x['json_except_wall_seconds_equal'] for x in reports)
assert png['whole_file_bytes_equal'] and png['pixels_equal']
print(json.dumps({'npz_files_exact': len(reports), 'png_file_exact': True, 'report': str(ROOT / 'comparison_recheck.json')}))
