#!/usr/bin/env python3
"""Preserve and reconstruct large native artifacts as byte-exact Git parts.

The GitHub connector rejects request bodies above 16 MiB.  Parts are raw
bytes, not a new numerical format.  The manifest retains the native artifact's
path, byte count, SHA-256 and Git blob identity.  Existing native result
manifests are unchanged.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

WINDOW = Path(__file__).resolve().parents[1]
REPOSITORY = WINDOW.parents[1]
MANIFEST = WINDOW / "results/large_artifacts/manifest.json"
CHUNK_BYTES = 8 * 1024 * 1024


def identity(data: bytes) -> dict:
    return {
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(data)).encode() + b"\0" + data
        ).hexdigest(),
    }


def create(paths: list[str]) -> None:
    artifacts = []
    for relative in paths:
        path = (REPOSITORY / relative).resolve()
        path.relative_to(REPOSITORY)
        data = path.read_bytes()
        directory = MANIFEST.parent / path.name
        directory.mkdir(parents=True, exist_ok=True)
        parts = []
        for index, start in enumerate(range(0, len(data), CHUNK_BYTES)):
            piece = data[start:start + CHUNK_BYTES]
            part = directory / f"part-{index:04d}.bin"
            part.write_bytes(piece)
            parts.append({"path": str(part.relative_to(REPOSITORY)),
                          "offset": start, **identity(piece)})
        artifacts.append({"path": str(path.relative_to(REPOSITORY)),
                          **identity(data), "parts": parts})
    MANIFEST.write_text(json.dumps({
        "format": "concatenated-raw-byte-parts-v1",
        "reason": "GitHub connector request body limit is 16 MiB",
        "part_bytes": CHUNK_BYTES,
        "artifacts": artifacts,
    }, indent=2) + "\n")
    print(json.dumps({"manifest": str(MANIFEST.relative_to(REPOSITORY)),
                      "artifacts": len(artifacts),
                      "parts": sum(len(a["parts"]) for a in artifacts)}))


def verify_or_reconstruct(reconstruct: bool) -> None:
    manifest = json.loads(MANIFEST.read_text())
    for artifact in manifest["artifacts"]:
        pieces = []
        offset = 0
        for part in artifact["parts"]:
            data = (REPOSITORY / part["path"]).read_bytes()
            assert part["offset"] == offset, part["path"]
            assert all(identity(data)[key] == part[key]
                       for key in ("bytes", "sha256", "git_blob")), part["path"]
            pieces.append(data)
            offset += len(data)
        data = b"".join(pieces)
        assert all(identity(data)[key] == artifact[key]
                   for key in ("bytes", "sha256", "git_blob")), artifact["path"]
        destination = REPOSITORY / artifact["path"]
        if destination.exists():
            assert destination.read_bytes() == data, artifact["path"]
        elif reconstruct:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
        print(json.dumps({"path": artifact["path"],
                          "verified": True,
                          "native_file_present": destination.exists(),
                          "git_blob": artifact["git_blob"]}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--create", nargs="+")
    parser.add_argument("--reconstruct", action="store_true")
    args = parser.parse_args()
    if args.create:
        create(args.create)
    else:
        verify_or_reconstruct(args.reconstruct)
