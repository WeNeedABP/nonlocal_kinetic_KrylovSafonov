#!/usr/bin/env python3
"""Locate preserved files, verify the no-loss migration, or export the old layout.

Standard library only. Verification checks a committed Git tree (or supplied
complete tree JSON). Export checks actual file bytes and never executes code.
Later navigation versions use explicit, hash-specific preservation overlays;
the original migration manifest and catalogs remain frozen.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import stat
import subprocess
import sys
from urllib.parse import quote, unquote

REPO = Path(__file__).resolve().parents[1]
MIGRATION = Path("docs/research/migration-2026-11-05")
# Add a future, reviewed archival snapshot here explicitly. Do not discover
# arbitrary JSON files or change the frozen migration manifest to track edits.
PRESERVATION_MANIFESTS = (
    Path("docs/research/recovery-2026-11-06/preservation.json"),
    Path("docs/research/integration-2026-11-19/preservation.json"),
    Path("research/2026-11-19-duality-regularisation/provenance/preservation.json"),
    Path("research/2026-11-20-duality-regularisation/provenance/preservation.json"),
    Path("research/2026-11-20-duality-contact/provenance/preservation.json"),
    Path("research/2026-11-21-communication/provenance/preservation.json"),
    Path("research/2026-11-22-rigorous-transfer/provenance/preservation.json"),
    Path("docs/research/integration-2026-11-23/preservation.json"),
    Path("research/2026-11-23-selected-repair/provenance/preservation.json"),
    Path("research/2026-11-24-two-slot-reserve/provenance/preservation.json"),
    Path("research/2026-12-11-kinetic-continuation/provenance/preservation.json"),
    Path("research/2026-12-13-order-transition/provenance/preservation.json"),
    Path("research/2026-12-13-thresholds/provenance/preservation.json"),
    Path("research/2026-12-13-characterization/provenance/preservation.json"),
    Path("research/2026-12-13-explicit/provenance/preservation.json"),
    Path("research/2026-12-13-endpoint/provenance/preservation.json"),
    Path("research/2026-12-13-entropy/provenance/preservation.json"),
    Path("research/2026-12-13-order2/provenance/preservation.json"),
    Path("research/2026-12-13-shape/provenance/preservation.json"),
    Path("docs/research/integration-2026-12-14/preservation.json"),
)
SHA = re.compile(r"[0-9a-f]{40}\Z")


def safe_path(value: str) -> str:
    """Require a canonical, relative repository path; do not normalize bad input."""
    if not isinstance(value, str) or not value or "\0" in value or "\\" in value:
        raise ValueError(f"Invalid repository path: {value!r}")
    p = PurePosixPath(value)
    if p.is_absolute() or p.as_posix() != value or any(x in (".", "..") for x in p.parts):
        raise ValueError(f"Unsafe or noncanonical repository path: {value!r}")
    if value == ".":
        raise ValueError("A file path cannot be the repository root")
    return value


def unique_paths(paths: list[str], label: str) -> None:
    if len(set(paths)) != len(paths):
        raise ValueError(f"Duplicate {label} paths")
    names = set(paths)
    for name in paths:
        for parent in PurePosixPath(name).parents:
            if parent.as_posix() in names:
                raise ValueError(f"File/directory collision in {label}: {parent} and {name}")


def identity(item: dict | None) -> tuple | None:
    return (item["sha"], item["mode"], item["type"]) if item else None


def record_identity(record: dict) -> tuple:
    return record["git_blob_sha"], record["mode"], record["object_type"]


def tree_hash(entries: dict[str, dict]) -> str:
    """Reconstruct a Git SHA-1 root tree from its complete leaf inventory."""
    root = {}
    for path, item in entries.items():
        safe_path(path)
        node = root
        bits = path.split("/")
        for bit in bits[:-1]:
            child = node.setdefault(bit, {})
            if not isinstance(child, dict):
                raise ValueError("File/directory collision: " + path)
            node = child
        if bits[-1] in node:
            raise ValueError("Duplicate path or file/directory collision: " + path)
        node[bits[-1]] = (item["mode"], item["sha"])

    def digest(node):
        parts = []
        # Git compares a directory name as if it ended with a slash.
        for name in sorted(node, key=lambda n: n.encode() + (b"/" if isinstance(node[n], dict) else b"\0")):
            child = node[name]
            mode, sha = ("40000", digest(child)) if isinstance(child, dict) else child
            if not SHA.fullmatch(sha):
                raise ValueError("Invalid Git object SHA: " + str(sha))
            parts.append(mode.lstrip("0").encode() + b" " + name.encode() + b"\0" + bytes.fromhex(sha))
        data = b"".join(parts)
        return hashlib.sha1(b"tree " + str(len(data)).encode() + b"\0" + data).hexdigest()

    return digest(root)


def read_tree(ref: str = "HEAD", tree_json: str | None = None, root: Path = REPO) -> dict[str, dict]:
    if tree_json:
        obj = json.loads(Path(tree_json).read_text())
        if isinstance(obj, dict) and obj.get("truncated"):
            raise ValueError("Refusing truncated Git tree: " + tree_json)
        rows = obj["tree"] if isinstance(obj, dict) else obj
    else:
        raw_tree = subprocess.check_output(["git", "ls-tree", "-rzl", "--full-tree", ref], cwd=root)
        rows = []
        for raw in raw_tree.split(b"\0"):
            if not raw:
                continue
            meta, path = raw.split(b"\t", 1)
            mode, kind, sha, size = meta.decode().split()
            rows.append(dict(path=path.decode(), mode=mode, type=kind, sha=sha,
                             size=int(size) if size != "-" else None))
    if not isinstance(rows, list):
        raise ValueError("A Git tree must contain a list of entries")
    seen = set()
    leaves = {}
    for item in rows:
        path = safe_path(item["path"])
        if path in seen:
            raise ValueError("Duplicate paths in Git tree: " + path)
        seen.add(path)
        kind = item["type"]
        if kind == "tree":
            continue
        if kind not in ("blob", "commit") or not SHA.fullmatch(item["sha"]):
            raise ValueError("Unsupported or invalid Git tree entry: " + path)
        if (kind, item["mode"]) not in (("blob", "100644"), ("blob", "100755"),
                                        ("blob", "120000"), ("commit", "160000")):
            raise ValueError("Invalid Git object type/mode: " + path)
        leaves[path] = item
    unique_paths(list(leaves), "Git tree leaf")
    return leaves


class Layout:
    def __init__(self, root: Path, metadata: dict, records: list[dict],
                 archives: list[dict] | None = None):
        self.root = root.resolve()
        self.metadata = metadata
        self.records = records
        if metadata.get("schema_version") != 1:
            raise ValueError("Unsupported migration manifest schema")
        for field in ("baseline_commit", "baseline_tree"):
            if not isinstance(metadata.get(field), str) or not SHA.fullmatch(metadata[field]):
                raise ValueError("Missing or invalid migration " + field)
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", metadata.get("repository", "")):
            raise ValueError("Invalid migration repository name")
        if not isinstance(metadata.get("baseline_files"), int) or len(records) != metadata["baseline_files"]:
            raise ValueError("Migration manifest count differs from baseline_files")
        for r in records:
            for key in ("original_path", "preserved_path", "current_path"):
                safe_path(r[key])
            if not isinstance(r.get("git_blob_sha"), str) or not SHA.fullmatch(r["git_blob_sha"]):
                raise ValueError("Invalid manifest SHA: " + r["original_path"])
            if (r.get("object_type"), r.get("mode")) not in (
                    ("blob", "100644"), ("blob", "100755"), ("blob", "120000"), ("commit", "160000")):
                raise ValueError("Invalid manifest object type/mode: " + r["original_path"])
            if r["object_type"] == "blob" and (not isinstance(r.get("size_bytes"), int) or r["size_bytes"] < 0):
                raise ValueError("Invalid manifest size: " + r["original_path"])
            old, saved, current = r["original_path"], r["preserved_path"], r["current_path"]
            action = r.get("action")
            valid = ((action == "unchanged" and old == saved == current) or
                     (action == "moved" and old != saved and saved == current) or
                     (action == "archived-before-edit" and saved != old and current == old))
            if not valid:
                raise ValueError("Inconsistent migration action: " + old)
        for field in ("original_path", "preserved_path", "current_path"):
            unique_paths([r[field] for r in records], field)
        if "actions" in metadata and dict(collections.Counter(r["action"] for r in records)) != metadata["actions"]:
            raise ValueError("Migration action counts differ from manifest records")
        self.by_original = {r["original_path"]: r for r in records}
        self.by_preserved = {r["preserved_path"]: r for r in records}
        self.by_current = {r["current_path"]: r for r in records}
        self.baseline = {r["original_path"]: dict(path=r["original_path"], sha=r["git_blob_sha"],
                                                mode=r["mode"], type=r["object_type"], size=r.get("size_bytes"))
                         for r in records}
        self.reconstructed_baseline_tree = tree_hash(self.baseline)
        if self.reconstructed_baseline_tree != metadata["baseline_tree"]:
            raise ValueError("Manifest does not reconstruct the recorded immutable baseline tree")
        self.archives = [] if archives is None else archives
        if not isinstance(self.archives, list):
            raise ValueError("Preservation archives must be a list")
        self.archive_by_version = {}
        self.archive_by_preserved = {}
        archive_edges = collections.defaultdict(set)
        for r in self.archives:
            if not isinstance(r, dict):
                raise ValueError("Invalid preservation archive record")
            old, saved = safe_path(r["original_path"]), safe_path(r["preserved_path"])
            for field in ("source_commit", "git_blob_sha"):
                if not isinstance(r.get(field), str) or not SHA.fullmatch(r[field]):
                    raise ValueError("Invalid preservation " + field + ": " + old)
            # Explicit window manifests also retain earlier note/audit versions
            # under versions/. Historical labels can abbreviate the source
            # name, but their final 7--40 hex digits must identify its SHA.
            # Retain the same window, directory depth, and nonempty extension;
            # the complete object identity is verified against the tree below.
            old_file, saved_file = Path(old), Path(saved)
            old_parts, saved_parts = old_file.parts, saved_file.parts
            version_name = re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*_([0-9a-f]{7,40})", saved_file.stem)
            version_archive = (
                len(old_parts) == 4 and old_parts[0] == "research"
                and old_parts[2] in ("notes", "audits") and len(saved_parts) == 4
                and saved_parts[:2] == old_parts[:2]
                and saved_parts[2] == "versions"
                and bool(old_file.suffix) and saved_file.suffix == old_file.suffix
                and version_name is not None
                and r["git_blob_sha"].startswith(version_name.group(1))
            )
            if old == saved or not (saved.startswith("docs/research/archive/") or version_archive):
                raise ValueError("Preservation destination must be a distinct exact-version archive path: " + saved)
            if (r.get("object_type"), r.get("mode")) not in (
                    ("blob", "100644"), ("blob", "100755"), ("blob", "120000"), ("commit", "160000")):
                raise ValueError("Invalid preservation object type/mode: " + old)
            if r["object_type"] == "blob" and (type(r.get("size_bytes")) is not int or r["size_bytes"] < 0):
                raise ValueError("Invalid preservation size: " + old)
            key = (old, r["git_blob_sha"])
            existing = self.archive_by_version.get(key)
            # Independent branches may preserve the same path/version at
            # different destinations. Their complete object identities must
            # agree. Keep every destination and every provenance record, but
            # choose one canonical resolver independently of manifest order.
            fields = ("mode", "object_type", "size_bytes")
            if existing and any(existing.get(k) != r.get(k) for k in fields):
                raise ValueError("Conflicting preservation version: " + old)
            destination = self.archive_by_preserved.get(saved)
            if destination and (destination["original_path"], destination["git_blob_sha"]) != key:
                raise ValueError("Different source versions share an archive destination: " + saved)
            rank = (saved, r["source_commit"])
            if existing is None or rank < (existing["preserved_path"], existing["source_commit"]):
                self.archive_by_version[key] = r
            if destination is None or r["source_commit"] < destination["source_commit"]:
                self.archive_by_preserved[saved] = r
            archive_edges[key].add((saved, r["git_blob_sha"]))
        unique_paths(list(self.archive_by_preserved), "preservation archive")
        # Check the whole directed graph, including noncanonical branches.
        # An iterative traversal also handles long valid archive chains.
        finished = set()
        for start in sorted(archive_edges):
            if start in finished:
                continue
            active = {start}
            stack = [(start, iter(sorted(archive_edges[start])))]
            while stack:
                current, destinations = stack[-1]
                following = next(destinations, None)
                if following is None:
                    active.remove(current)
                    finished.add(current)
                    stack.pop()
                elif following in active:
                    raise ValueError("Cycle in preservation archives: " + following[0])
                elif following not in finished:
                    active.add(following)
                    stack.append((following, iter(sorted(archive_edges.get(following, ())))))

    def preserved_path(self, path: str, sha: str | None = None) -> str:
        """Locate a frozen version; an unrelated hash is never redirected."""
        row = self.by_original.get(path)
        if row and (sha is None or sha == row["git_blob_sha"]):
            path, sha = row["preserved_path"], row["git_blob_sha"]
        while (path, sha) in self.archive_by_version:
            path = self.archive_by_version[path, sha]["preserved_path"]
        return path

    def original_context(self, path: str, sha: str | None = None) -> str:
        row = self.archive_by_preserved.get(path)
        while row and (sha is None or sha == row["git_blob_sha"]):
            path, sha = row["original_path"], row["git_blob_sha"]
            row = self.archive_by_preserved.get(path)
        row = self.by_preserved.get(path)
        return row["original_path"] if row and (sha is None or sha == row["git_blob_sha"]) else path

    def original_url(self, path: str) -> str:
        return ("https://github.com/" + self.metadata["repository"] + "/blob/" +
                self.metadata["baseline_commit"] + "/" + quote(path, safe="/"))


def load_layout(root: Path = REPO, required: bool = True) -> Layout | None:
    snapshot = root / MIGRATION / "snapshot.json"
    if not snapshot.exists():
        if required:
            raise ValueError("Migration metadata is missing: " + str(snapshot))
        return None
    metadata = json.loads(snapshot.read_text())
    manifest = snapshot.parent / safe_path(metadata["manifest"])
    data = manifest.read_bytes()
    expected = metadata.get("manifest_git_blob_sha")
    actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if expected is not None and expected != actual:
        raise ValueError("Migration manifest bytes differ from snapshot.manifest_git_blob_sha")
    records = [json.loads(line) for line in data.decode().splitlines() if line.strip()]
    archives = []
    for relative in PRESERVATION_MANIFESTS:
        overlay_path = root / relative
        if not overlay_path.exists():
            continue
        overlay = json.loads(overlay_path.read_text())
        if not isinstance(overlay, dict) or overlay.get("schema_version") != 1:
            raise ValueError("Unsupported preservation overlay schema: " + str(relative))
        if overlay.get("repository", metadata["repository"]) != metadata["repository"]:
            raise ValueError("Preservation overlay repository differs from migration")
        if not isinstance(overlay.get("archives"), list):
            raise ValueError("Preservation overlay archives must be a list")
        archives.extend(overlay["archives"])
    return Layout(root, metadata, records, archives)


def verify_layout(layout: Layout, tree: dict, baseline: dict | None = None) -> dict:
    failures = []
    if baseline is not None:
        if set(baseline) != set(layout.baseline):
            failures.append(dict(kind="baseline_paths", missing=sorted(set(layout.baseline) - set(baseline)),
                                 additional=sorted(set(baseline) - set(layout.baseline))))
        for path, expected in layout.baseline.items():
            if identity(baseline.get(path)) != identity(expected):
                failures.append(dict(kind="baseline_identity", path=path))
            elif baseline[path].get("size") is not None and baseline[path]["size"] != expected.get("size"):
                failures.append(dict(kind="baseline_size", path=path))
        if tree_hash(baseline) != layout.metadata["baseline_tree"]:
            failures.append(dict(kind="baseline_tree_hash"))
    counts = collections.Counter()
    for r in layout.records:
        preserved = layout.preserved_path(r["original_path"], r["git_blob_sha"])
        actual = tree.get(preserved)
        if (identity(actual) != record_identity(r) or
                (actual.get("size") is not None and actual["size"] != r.get("size_bytes"))):
            failures.append(dict(kind="preservation", original_path=r["original_path"],
                                 preserved_path=preserved, manifest_preserved_path=r["preserved_path"],
                                 expected=record_identity(r), actual=identity(actual)))
        else:
            counts[r["action"]] += 1
        if r["current_path"] not in tree:
            failures.append(dict(kind="missing_current_path", path=r["current_path"]))
    preserved_destinations = 0
    preserved_versions = set(layout.archive_by_version)
    for r in layout.archive_by_preserved.values():
        actual = tree.get(r["preserved_path"])
        if (identity(actual) != record_identity(r) or
                actual.get("size") != r.get("size_bytes")):
            preserved_versions.discard((r["original_path"], r["git_blob_sha"]))
            failures.append(dict(kind="preservation_overlay", original_path=r["original_path"],
                                 preserved_path=r["preserved_path"], expected=record_identity(r), actual=identity(actual)))
        else:
            preserved_destinations += 1
    return dict(baseline_commit=layout.metadata["baseline_commit"],
                baseline_tree=layout.reconstructed_baseline_tree,
                baseline_files=len(layout.records), baseline_tree_reconstructed=True,
                independent_baseline_inventory_checked=baseline is not None,
                candidate_files=len(tree), candidate_tree=tree_hash(tree),
                preserved_files=sum(counts.values()), preserved_by_action=dict(counts),
                preservation_overlay_records=len(layout.archives),
                preservation_overlay_versions=len(layout.archive_by_version),
                preservation_overlay_destinations=len(layout.archive_by_preserved),
                preserved_overlay_versions=len(preserved_versions),
                preserved_overlay_destinations=preserved_destinations,
                scope="Committed Git tree or supplied complete tree JSON; not uncommitted working-tree edits",
                failures=failures)


def command_verify(args, layout):
    tree = read_tree(args.ref, args.tree_json, layout.root)
    baseline = read_tree(tree_json=args.baseline_tree_json) if args.baseline_tree_json else None
    result = verify_layout(layout, tree, baseline)
    print(json.dumps(result, indent=2))
    return int(bool(result["failures"]))


def lookup(layout: Layout, query: str, context: str | None = None) -> list[dict]:
    query = unquote(query.strip().strip("`<>").split("#", 1)[0].split("?", 1)[0])
    if context:
        original_context = layout.original_context(context)
        context_rows = [r for r in layout.records if original_context in
                        (r["original_path"], r["preserved_path"], r["current_path"])]
        if len(context_rows) != 1:
            raise ValueError("--from must name one exact original or current file path")
        original_context = context_rows[0]["original_path"]
        relative = posixpath.normpath(posixpath.join(posixpath.dirname(original_context), query))
        row = layout.by_original.get(relative)
        if row:
            return [row]
        # FILE records often spell repository-root paths rather than relative links.
        row = layout.by_original.get(query)
        if row:
            return [row]
    if "/" not in query:
        return [r for r in layout.records if PurePosixPath(r["original_path"]).name == query]
    normalized = posixpath.normpath(query)
    return [r for r in layout.records if normalized in
            (r["original_path"], r["preserved_path"], r["current_path"],
             layout.preserved_path(r["original_path"], r["git_blob_sha"]))]


def command_locate(args, layout):
    matches = sorted(lookup(layout, args.path, args.context), key=lambda r: r["original_path"])
    rows = [dict(r, preserved_path=layout.preserved_path(r["original_path"], r["git_blob_sha"]),
                 manifest_preserved_path=r["preserved_path"],
                 original_url=layout.original_url(r["original_path"])) for r in matches]
    status = "found" if len(rows) == 1 else "ambiguous" if rows else "not_found"
    if args.json:
        print(json.dumps(dict(status=status, matches=rows), indent=2))
    else:
        if status == "ambiguous":
            print(f"Ambiguous name: {len(rows)} matches. Use an exact original/current path or --from.")
        elif not rows:
            print("No baseline file matches: " + args.path)
        for row in rows:
            print(row["original_path"] + " -> " + row["preserved_path"])
            if row["current_path"] != row["preserved_path"]:
                print("  Current navigation: " + row["current_path"])
            print("  Exact original blob: " + row["git_blob_sha"])
            print("  Original link context: " + row["original_url"])
    return 0 if len(rows) == 1 else 2 if rows else 1


def source_file(layout: Layout, record: dict) -> Path:
    if record["object_type"] != "blob" or record["mode"] not in ("100644", "100755"):
        raise ValueError("Export supports ordinary files only: " + record["original_path"])
    path = layout.root
    preserved = layout.preserved_path(record["original_path"], record["git_blob_sha"])
    for part in PurePosixPath(preserved).parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("Export refuses symlink sources or ancestors: " + str(path))
    info = path.stat()
    if not stat.S_ISREG(info.st_mode) or info.st_size != record["size_bytes"]:
        raise ValueError("Missing, nonregular, or wrong-sized export source: " + str(path))
    mode = "100755" if info.st_mode & 0o111 else "100644"
    if mode != record["mode"]:
        raise ValueError("Export source mode differs from baseline: " + str(path))
    return path


def checked_bytes(path: Path, record: dict, destination: Path | None = None) -> None:
    size = record["size_bytes"]
    digest = hashlib.sha1(b"blob " + str(size).encode() + b"\0")
    count = 0
    output = destination.open("xb") if destination else None
    try:
        with path.open("rb") as source:
            while block := source.read(1024 * 1024):
                digest.update(block)
                count += len(block)
                if output:
                    output.write(block)
    finally:
        if output:
            output.close()
    if count != size or digest.hexdigest() != record["git_blob_sha"]:
        raise ValueError("Export source bytes differ from baseline: " + str(path))
    if destination:
        destination.chmod(0o755 if record["mode"] == "100755" else 0o644)


def export_layout(layout: Layout, destination: Path) -> dict:
    # Resolve symlink ancestors before testing overlap; never overwrite a destination.
    if destination.exists() or destination.is_symlink():
        raise ValueError("Export destination already exists: " + str(destination))
    destination = destination.resolve()
    if destination == layout.root or destination.is_relative_to(layout.root) or layout.root.is_relative_to(destination):
        raise ValueError("Export destination must be outside and must not contain the repository")
    if not destination.parent.is_dir():
        raise ValueError("Export destination parent must already be a directory: " + str(destination.parent))
    sources = []
    # Complete preflight before creating the destination. Recheck while copying.
    for record in layout.records:
        source = source_file(layout, record)
        checked_bytes(source, record)
        sources.append((record, source))
    destination.mkdir()  # Exclusive: fail if the destination appeared during preflight.
    try:
        for record, source in sources:
            target = destination / record["original_path"]
            target.parent.mkdir(parents=True, exist_ok=True)
            source_file(layout, record)
            checked_bytes(source, record, target)
    except (OSError, ValueError):
        print("Export failed; partial output is retained at " + str(destination), file=sys.stderr)
        raise
    return dict(destination=str(destination), exported_files=len(sources),
                baseline_commit=layout.metadata["baseline_commit"], baseline_tree=layout.metadata["baseline_tree"],
                verified="All original paths, Git blob hashes, sizes, and executable modes; ordinary copies, no code executed")


def command_export(args, layout):
    print(json.dumps(export_layout(layout, Path(args.destination)), indent=2))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO, help="Repository root (default: parent of tools)")
    commands = parser.add_subparsers(dest="command", required=True)
    locate = commands.add_parser("locate", help="Resolve an old/current path or an unambiguous basename")
    locate.add_argument("path")
    locate.add_argument("--from", dest="context", help="Original/current referring file; interpret its original relative links")
    locate.add_argument("--json", action="store_true")
    locate.set_defaults(func=command_locate)
    verify = commands.add_parser("verify", help="Prove all baseline objects survive with exact hashes/modes/types")
    verify.add_argument("--ref", default="HEAD")
    verify.add_argument("--tree-json", help="Complete candidate Git tree JSON; overrides --ref")
    verify.add_argument("--baseline-tree-json", help="Optional independent complete baseline tree JSON")
    verify.set_defaults(func=command_verify)
    export = commands.add_parser("export-original-layout", help="Copy exact baseline bytes into a NEW external directory")
    export.add_argument("destination")
    export.set_defaults(func=command_export)
    args = parser.parse_args()
    try:
        return args.func(args, load_layout(args.root))
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, "Error: " + str(error) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())
