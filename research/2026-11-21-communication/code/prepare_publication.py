#!/usr/bin/env python3
"""Freeze a reviewed research snapshot over a complete remote Git tree.

This does not claim the selective materialization is a Git checkout. It
preserves every unmodified remote leaf and stages exact bytes outside the
repository so later edits cannot silently enter a prepared publication.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
PREFIX = Path("research/2026-11-21-communication")
sys.path.insert(0, str(ROOT / "tools"))
import repository_layout as layout


def sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--base-tree", required=True)
    p.add_argument("--stage", required=True)
    args = p.parse_args()
    stage = Path(args.stage).resolve()
    if stage == ROOT or ROOT in stage.parents:
        p.error("stage must be outside the repository materialization")
    stage.mkdir(parents=True, exist_ok=True)
    base = layout.read_tree("unused", args.base_tree, ROOT)
    paths = {"README.md", "SUMMARY.md", "checkpoint.md", "tools/repository_layout.py"}
    paths.update(str(f.relative_to(ROOT)) for f in (ROOT / PREFIX).rglob("*")
                 if f.is_file() and "__pycache__" not in f.parts
                 and f.name != "base_tree.json")
    preservation = json.loads((ROOT / PREFIX / "provenance/preservation.json").read_text())
    paths.update(record["preserved_path"] for record in preservation["archives"])
    candidate = dict(base)
    for path in sorted(paths):
        data = (ROOT / path).read_bytes()
        candidate[path] = {"mode": "100644", "type": "blob", "sha": sha(data), "size": len(data)}
    # SUMMARY is a current-path index. Only hashes of actually changed
    # indexed files are refreshed; old navigation bytes are archived.
    summary = (ROOT / "SUMMARY.md").read_text()
    def refresh(match):
        path, body = match.group(1).strip(), match.group(2)
        if path not in candidate:
            raise ValueError("Summary references missing complete-tree path: " + path)
        body, count = re.subn(r"(?m)^SOURCE_HASH: [0-9a-f]{40}$",
                             "SOURCE_HASH: " + candidate[path]["sha"], body)
        if count != 1:
            raise ValueError("Bad source hash count for " + path)
        return "FILE: " + path + "\n" + body
    summary = re.sub(r"(?ms)^FILE: ([^\n]+)\n(.*?)(?=^FILE: |\Z)", refresh, summary)
    (ROOT / "SUMMARY.md").write_text(summary)
    data = summary.encode()
    candidate["SUMMARY.md"] = {"mode": "100644", "type": "blob", "sha": sha(data), "size": len(data)}
    changes = []
    blobs = stage / "blobs"
    blobs.mkdir(exist_ok=True)
    existing = {v["sha"] for v in base.values()}
    for path in sorted(paths):
        entry = candidate[path]
        if layout.identity(base.get(path)) == layout.identity(entry):
            continue
        data = (ROOT / path).read_bytes()
        if sha(data) != entry["sha"]:
            raise ValueError("Concurrent edit during freeze: " + path)
        (blobs / entry["sha"]).write_bytes(data)
        changes.append({"path": path, **entry, "upload_required": entry["sha"] not in existing})
    tree = {"truncated": False, "tree": [{"path": path, **entry} for path, entry in sorted(candidate.items())]}
    (stage / "candidate_tree.json").write_text(json.dumps(tree, indent=2) + "\n")
    manifest = {"schema_version": 1, "base_tree_sha": layout.tree_hash(base),
                "candidate_tree_sha": layout.tree_hash(candidate),
                "base_leaf_count": len(base), "candidate_leaf_count": len(candidate),
                "changes": changes}
    (stage / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({k: v for k, v in manifest.items() if k != "changes"} |
                     {"changed_paths": len(changes), "unique_uploads": len({x["sha"] for x in changes if x["upload_required"]})}, indent=2))


if __name__ == "__main__":
    main()
