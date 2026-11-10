#!/usr/bin/env python3
"""Verify and materialize exact UTF-8/base64 blobs returned by the GitHub connector.

Input: a JSON object or list of objects with path, sha, content, and optional
encoding (utf-8 or base64). The path must already exist in the exact HEAD tree.
This script never replaces a modified working file or changes the index blob.
"""
from pathlib import Path
import argparse
import base64
import hashlib
import json
import os
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='Connector response JSON, or - for stdin')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[3])
    args = parser.parse_args()
    root = args.root.resolve()

    def git(*parts, **kwargs):
        return subprocess.run(['git', '-C', str(root), *parts], check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              **kwargs).stdout

    if args.input == '-':
        import sys
        records = json.load(sys.stdin)
    else:
        records = json.loads(Path(args.input).read_text())
    if isinstance(records, dict):
        records = [records]
    receipts = []
    for record in records:
        path = Path(record['path'])
        if path.is_absolute() or '..' in path.parts:
            raise ValueError(f'Unsafe repository-relative path: {path}')
        target = root / path
        if root not in target.resolve().parents:
            raise ValueError(f'Path escapes repository: {path}')
        row = git('ls-tree', '-z', 'HEAD', '--', path.as_posix())
        if not row or row.count(b'\0') != 1:
            raise ValueError(f'Path is not a unique HEAD entry: {path}')
        metadata, observed_path = row[:-1].split(b'\t', 1)
        mode, kind, expected = metadata.decode().split()
        if kind != 'blob' or mode not in ('100644', '100755'):
            raise ValueError(f'Only ordinary regular-file blobs are supported: {path}')
        if observed_path.decode() != path.as_posix() or record['sha'] != expected:
            raise ValueError(f'Connector SHA does not match the exact HEAD tree: {path}')
        encoding = record.get('encoding', 'utf-8')
        if encoding == 'utf-8':
            data = record['content'].encode('utf-8')
        elif encoding == 'base64':
            data = base64.b64decode(record['content'])
        else:
            raise ValueError(f'Unsupported encoding: {encoding}')
        actual = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        if actual != expected:
            raise ValueError(f'Exact blob verification failed: {path}: {actual} != {expected}')
        if target.exists() and target.read_bytes() != data:
            raise ValueError(f'Refusing to replace an edited working file: {path}')
        stored = git('hash-object', '-w', '--stdin', input=data).decode().strip()
        assert stored == expected
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            fd, temp = tempfile.mkstemp(prefix='.connector-', dir=target.parent)
            try:
                with os.fdopen(fd, 'wb') as handle:
                    handle.write(data)
                os.chmod(temp, 0o755 if mode == '100755' else 0o644)
                os.replace(temp, target)
            finally:
                if os.path.exists(temp):
                    os.unlink(temp)
        git('update-index', '--no-skip-worktree', '--', path.as_posix())
        receipts.append({'path': path.as_posix(), 'sha': expected, 'bytes': len(data)})
    print(json.dumps(receipts, indent=2))


if __name__ == '__main__':
    main()
