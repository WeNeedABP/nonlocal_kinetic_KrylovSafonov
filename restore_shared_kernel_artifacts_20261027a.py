"""Restore exact numerical NPZ/PNG bytes from the small GitHub upload parts.

Run from any directory. Existing identical files are retained; a different
existing file is never overwritten. Every part, archive and output is hashed.
Only the flat filenames listed in the manifest are accepted from the tar file.
"""
from pathlib import Path
import hashlib
import io
import json
import tarfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def restore(root=None, output=None):
    root = Path(root) if root is not None else Path(__file__).resolve().parent
    output = Path(output) if output is not None else root
    manifest = json.loads((root / 'numeric_archive_20261027a/manifest.json').read_text())
    parts = []
    for entry in manifest['parts']:
        path = root / entry['path']
        data = path.read_bytes()
        if len(data) != entry['bytes'] or digest(data) != entry['sha256']:
            raise ValueError(f'Invalid archive part: {path}')
        parts.append(data)
    archive = b''.join(parts)
    if len(archive) != manifest['archive_bytes'] or digest(archive) != manifest['archive_sha256']:
        raise ValueError('Archive checksum mismatch')
    expected = {entry['path']: entry for entry in manifest['files']}
    restored = set()
    output.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(archive), mode='r:xz') as tf:
        for member in tf.getmembers():
            if member.name not in expected or not member.isfile() or Path(member.name).name != member.name:
                raise ValueError(f'Unexpected archive member: {member.name}')
            if member.name in restored:
                raise ValueError(f'Duplicate archive member: {member.name}')
            data = tf.extractfile(member).read()
            entry = expected[member.name]
            if len(data) != entry['bytes'] or digest(data) != entry['sha256']:
                raise ValueError(f'Invalid output data: {member.name}')
            destination = output / member.name
            if destination.exists():
                if destination.read_bytes() != data:
                    raise FileExistsError(f'Refusing to overwrite different data: {destination}')
            else:
                destination.write_bytes(data)
            restored.add(member.name)
    if restored != set(expected):
        raise ValueError('Archive is missing a required output')
    return sorted(restored)


if __name__ == '__main__':
    for filename in restore():
        print(filename)
