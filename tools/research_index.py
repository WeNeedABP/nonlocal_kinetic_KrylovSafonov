#!/usr/bin/env python3
"""Offline research navigation and preservation checks. Standard library only.

The catalog is navigation, never a proof certificate. Building a new catalog
does not change a research source or overwrite an existing catalog directory.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import posixpath
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

import repository_layout as layout_tools

REPO = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = REPO / "docs/research/catalog"
HASH = r"[0-9a-f]{40}"
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=REPO)


def blob_hash(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def read_tree(ref: str, tree_json: str | None = None) -> dict[str, dict]:
    return layout_tools.read_tree(ref, tree_json, REPO)


def collection(path: str) -> str:
    bits = path.split("/")
    if bits[0] == "research" and len(bits) > 2:
        return bits[1]
    return bits[0] if len(bits) > 1 else "root"


def role(path: str) -> str:
    """Filename-derived retrieval hint, not a mathematical status."""
    p = path.lower()
    name = PurePosixPath(p).name
    if any(w in name for w in ("manifest", "receipt", "publication_log", "source_index")):
        return "index-or-preservation-record"
    if name.startswith(("readme", "summary", "checkpoint")) or "handoff" in name:
        return "overview-or-handoff"
    if "audit" in name or "reconstruction" in name or "peer" in name:
        return "audit-or-reconstruction"
    suffix = PurePosixPath(p).suffix
    if suffix == ".py":
        return "computation-source"
    if suffix in (".json", ".jsonl", ".npy", ".npz", ".sol", ".log", ".txt"):
        return "data-or-record"
    if suffix in (".bin", ".xz", ".stop", ".options", ".mps"):
        return "archive-or-computation-artifact"
    if suffix in (".pdf", ".tex"):
        return "manuscript"
    if suffix == ".png":
        return "figure"
    return "research-note" if suffix == ".md" else "other"


def resolve_target(target: str, index: str, tree: dict, relative: bool = False,
                   layout=None, expected_sha: str | None = None,
                   original_index: str | None = None) -> str | None:
    target = target.strip().strip("`<>").split("#", 1)[0]
    context = original_index or index
    joined = posixpath.normpath(str(PurePosixPath(context).parent / target))
    originals = (joined, target) if relative else (target, joined)
    choices = []
    for path in originals:
        moved = layout.preserved_path(path, expected_sha) if layout else path
        # Frozen index bytes retain their old path context. New indexes prefer
        # their explicit current paths. A recorded hash disambiguates versions.
        choices.extend((moved, path) if original_index is not None else (path, moved))
    current_joined = posixpath.normpath(str(PurePosixPath(index).parent / target))
    choices.append(current_joined)
    choices = list(dict.fromkeys(p for p in choices if p in tree))
    if expected_sha:
        exact = next((p for p in choices if tree[p]["sha"] == expected_sha), None)
        if exact:
            return exact
    return choices[0] if choices else None


def catalog_candidates(path: str, sha: str, metadata: dict, layout) -> list[str]:
    candidates = [path]
    archive = metadata.get("original_navigation_archives", {}).get(path)
    if archive:
        candidates.append(archive)
        if layout:
            candidates.append(layout.preserved_path(archive, sha))
    if layout:
        candidates.append(layout.preserved_path(path, sha))
    return list(dict.fromkeys(candidates))


def catalog_location(path: str, sha: str, metadata: dict, layout) -> str:
    """Resolve an exact catalog version without changing the frozen record."""
    archive = metadata.get("original_navigation_archives", {}).get(path)
    if archive:
        return layout.preserved_path(archive, sha) if layout else archive
    return layout.preserved_path(path, sha) if layout else path


def record_locations(record: dict, metadata: dict, layout) -> dict:
    located = dict(record)
    path = record["path"]
    located["original_path"] = path
    located["resolved_path"] = catalog_location(path, record["git_blob_sha"], metadata, layout)
    row = layout.by_original.get(path) if layout else None
    located["current_path"] = row["current_path"] if row else path
    located["current_collection"] = collection(located["resolved_path"])
    located["source_summaries"] = [dict(entry, resolved_index_path=catalog_location(
        entry["index_path"], entry["index_blob_sha"], metadata, layout))
        for entry in record["source_summaries"]]
    return located


def compact(text: str, limit: int = 1100) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + " … [excerpt]"


def parse_index(index: str, content: str, tree: dict, layout=None,
                original_index: str | None = None) -> list[dict]:
    """Retain multiple frozen versions; compare each recorded hash to the tree."""
    entries = []

    def add(target: str, sha: str | None, summary: str, location: str, dependency: str = "", relative: bool = False):
        path = resolve_target(target, index, tree, relative, layout, sha, original_index)
        if path is None:
            return
        entries.append(dict(path=path, index_path=index,
                            index_blob_sha=tree[index]["sha"], locator=location,
                            **({"original_index_path": original_index, "recorded_target_path": target}
                               if original_index is not None and original_index != index else {}),
                            recorded_target_blob_sha=sha,
                            hash_status=("matches_snapshot" if sha == tree[path]["sha"] else
                                         "different_version" if sha else "not_recorded"),
                            summary_excerpt=compact(summary),
                            dependencies_excerpt=compact(dependency, 600)))

    blocks = list(re.finditer(r"(?m)^FILE:\s*(.+)$", content))
    for n, m in enumerate(blocks):
        body = content[m.end():blocks[n + 1].start() if n + 1 < len(blocks) else len(content)]
        fields = {}
        for key in ("SOURCE_HASH", "GIT_BLOB_SHA", "SHA", "SUMMARY", "STATUS", "STATUS_AND_SCOPE", "DEPENDENCIES_AND_OPEN_OBLIGATIONS"):
            hit = re.search(r"(?m)^" + key + r":\s*(.*)$", body)
            if hit:
                fields[key] = hit.group(1)
        sha = next((re.search(HASH, fields[k]).group() for k in ("SOURCE_HASH", "GIT_BLOB_SHA", "SHA")
                    if k in fields and re.search(HASH, fields[k])), None)
        summary = " ".join(fields.get(k, "") for k in ("STATUS", "SUMMARY", "STATUS_AND_SCOPE"))
        add(m.group(1), sha, summary, "FILE entry " + str(n + 1), fields.get("DEPENDENCIES_AND_OPEN_OBLIGATIONS", ""))

    # Older indexes use one heading per file with File / Git blob bullets.
    sections = list(re.finditer(r"(?m)^##\s+(.+)$", content))
    for n, m in enumerate(sections):
        body = content[m.end():sections[n + 1].start() if n + 1 < len(sections) else len(content)]
        fm = re.search(r"(?m)^- File:\s*\[[^\]]*\]\(([^)]+)\)", body)
        if not fm:
            continue
        hm = re.search(r"Git blob:\s*`?(" + HASH + r")", body)
        prose = re.sub(r"(?m)^- (File:|Git blob:).*\n?", "", body)
        add(fm.group(1), hm.group(1) if hm else None, prose, "heading: " + m.group(1), relative=True)

    # Claim headings may instead use labeled Proof / Scope / review bullets.
    # Keep each cited version and its source-reported scope/review together;
    # the labels and review prose do not establish mathematical validity.
    headings = list(re.finditer(r"(?m)^#{1,6}\s+(.+)$", content))
    for n, m in enumerate(headings):
        body = content[m.end():headings[n + 1].start() if n + 1 < len(headings) else len(content)]
        first_line = content.count("\n", 0, m.end()) + 1
        labeled = []
        for offset, line in enumerate(body.splitlines()):
            label = re.match(r"^- ([^:]+):\s*", line)
            if label:
                labeled.append((first_line + offset, label.group(1), line))
        labels = {label.casefold() for _, label, _ in labeled}
        if not {"proof", "scope"}.issubset(labels):
            continue
        scope = " ".join(line for _, label, line in labeled if label.casefold() == "scope")
        cited = [(number, label, line) for number, label, line in labeled
                 if label.casefold() == "proof" or "review" in label.casefold()]
        summary = "Source-reported claim " + m.group(1) + ". " + scope + " " + " ".join(
            line for _, _, line in cited)
        for number, label, line in cited:
            links = list(LINK.finditer(line))
            for j, lm in enumerate(links):
                following = line[lm.end():links[j + 1].start() if j + 1 < len(links) else len(line)]
                hm = re.search(HASH, following)
                if hm:
                    add(lm.group(1), hm.group(), summary,
                        "heading: " + m.group(1) + "; " + label + " line " + str(number),
                        scope, relative=True)

    # Table formats may contain proof and audit links on the same row.
    for number, line in enumerate(content.splitlines(), 1):
        if not (line.startswith("|") or line.startswith("- [")):
            continue
        links = list(LINK.finditer(line))
        for n, lm in enumerate(links):
            following = line[lm.end():links[n + 1].start() if n + 1 < len(links) else len(line)]
            hm = re.search(HASH, following)
            if not hm:
                continue
            kind = "table" if line.startswith("|") else "bullet"
            add(lm.group(1), hm.group(), line, kind + " line " + str(number), relative=True)
    # Do not deduplicate different source/hash/summary evidence.
    seen = set()
    result = []
    for entry in entries:
        key = json.dumps(entry, sort_keys=True)
        if key not in seen:
            seen.add(key)
            result.append(entry)
    return result


def load_catalog(path: Path) -> tuple[dict, list[dict]]:
    meta = json.loads((path / "snapshot.json").read_text())
    records = []
    for shard in meta["shards"]:
        records.extend(json.loads(line) for line in (path / shard["path"]).read_text().splitlines() if line)
    return meta, records


def build(args):
    out = Path(args.out)
    if out.exists():
        raise SystemExit("Output exists. Choose a new directory; frozen catalogs are retained.")
    if not args.tree_json:
        args.ref = git("rev-parse", args.ref + "^{commit}").decode().strip()
    if args.main_ref and not args.main_tree_json:
        args.main_ref = git("rev-parse", args.main_ref + "^{commit}").decode().strip()
    tree = read_tree(args.ref, args.tree_json)
    main = read_tree(args.main_ref, args.main_tree_json) if args.main_ref or args.main_tree_json else tree
    source_root = Path(args.source_root) if args.source_root else None
    layout = layout_tools.load_layout(REPO, required=False)

    def index_context(path):
        if layout is None:
            return None
        row = layout.archive_by_preserved.get(path) or layout.by_preserved.get(path)
        if row and layout_tools.identity(tree[path]) == layout_tools.record_identity(row):
            context = layout.original_context(path, tree[path]["sha"])
            return context if context != path else None
        return None

    def root_summary(path):
        return path is not None and "/" not in path and path.startswith("SUMMARY") and path.endswith(".md")

    # A migrated root summary is still an input. Its old path context matters
    # for both bare FILE entries and links relative to the original index.
    index_paths = sorted(p for p in tree if p.endswith("/SOURCE_INDEX.md") or
                         root_summary(p) or root_summary(index_context(p)))
    imported = collections.defaultdict(list)
    inputs = []
    unavailable = []
    for path in index_paths:
        context = index_context(path)
        if source_root:
            local = source_root / path
            if not local.exists() and context:
                local = source_root / context
            if not local.exists():
                unavailable.append(path)
                continue
            data = local.read_bytes()
        else:
            data = git("show", f"{args.ref}:{path}")
        if blob_hash(data) != tree[path]["sha"]:
            raise SystemExit("Index bytes differ from selected tree: " + path)
        parsed = parse_index(path, data.decode(), tree, layout, context)
        inputs.append(dict(path=path, original_path=context or path,
                           blob_sha=tree[path]["sha"], imported_entries=len(parsed)))
        for entry in parsed:
            imported[entry.pop("path")].append(entry)
    shards = collections.defaultdict(list)
    headers_count = 0
    additions_count = 0
    relocated_count = 0
    for path, item in sorted(tree.items()):
        group = collection(path)
        records = imported[path]
        header = None
        if args.include_source_headers and not records and path.endswith(".md"):
            local = source_root / path if source_root else None
            data = local.read_bytes() if local and local.exists() else (git("show", f"{args.ref}:{path}") if not source_root else None)
            if data is not None:
                if blob_hash(data) != item["sha"]:
                    raise SystemExit("Source header bytes differ from tree: " + path)
                header = dict(source_blob_sha=item["sha"], excerpt=compact(data.decode()[:1400], 800),
                              meaning="Whitespace-compacted source-header excerpt, not a curated summary or audit verdict")
                headers_count += 1
        source_path = index_context(path) or path
        original = main.get(path) or main.get(source_path)
        additions_count += original is None
        relocated_count += source_path != path
        provenance = ("backup_addition" if not original else "main" if
                      all(item.get(k) == original.get(k) for k in ("sha", "mode", "type")) else "modified_from_main")
        shards[group].append(dict(path=path,
                                 **({"migration_original_path": source_path} if source_path != path else {}),
                                 git_blob_sha=item["sha"], mode=item["mode"],
                                 object_type=item["type"], size_bytes=item.get("size"),
                                 collection=group, artifact_role_hint=role(path),
                                 role_basis="filename heuristic, not claim status",
                                 provenance=provenance,
                                 mathematical_review="not independently re-proved by organization",
                                 source_header_excerpt=header, source_summaries=records))
    out.mkdir(parents=True)
    shard_list = []
    for name, rows in sorted(shards.items()):
        file = "files-" + name + ".jsonl"
        (out / file).write_text("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows))
        shard_list.append(dict(path=file, collection=name, file_count=len(rows)))
    counts = collections.Counter(e["hash_status"] for entries in imported.values() for e in entries)
    meta = dict(schema_version=1, repository="lukasniebel/nonlocal_kinetic_KrylovSafonov",
                snapshot_commit=args.ref, base_main_commit=args.main_ref,
                scope="All files in the selected immutable tree; no source paths excluded.",
                files=len(tree), main_files=len(main), backup_additions=additions_count,
                relocated_from_original_paths=relocated_count,
                files_with_imported_summaries=sum(bool(v) for v in imported.values()),
                files_with_source_header_excerpts=headers_count,
                imported_summary_entries=sum(counts.values()), summary_hash_counts=dict(counts),
                source_indexes=inputs, unavailable_indexes=unavailable,
                shards=shard_list,
                status_warning="Imported summaries are source-reported navigation, not adopted proof verdicts. Different-version entries remain historical; even matching hashes do not validate mathematics.",
                original_navigation_archives={p: args.navigation_archive_prefix.rstrip("/") + "/" + p
                                              for p in ("README.md", "SUMMARY.md", "checkpoint.md")}
                                             if args.navigation_archive_prefix else {})
    (out / "snapshot.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: meta[k] for k in ("files", "main_files", "backup_additions", "files_with_imported_summaries", "imported_summary_entries", "summary_hash_counts", "unavailable_indexes")}, indent=2))


def search(args):
    metadata, records = load_catalog(Path(args.catalog))
    layout = layout_tools.load_layout(REPO, required=False)
    words = args.query.casefold().split()
    matches = []
    for original in records:
        record = record_locations(original, metadata, layout)
        if args.collection and args.collection not in record["collection"] and args.collection not in str(PurePosixPath(record["resolved_path"]).parent):
            continue
        if args.role and args.role != record["artifact_role_hint"]:
            continue
        evidence = record["source_summaries"]
        # Match source bytes by default. This does not establish current review status.
        usable = evidence if args.include_historical else [e for e in evidence if e["hash_status"] == "matches_snapshot"]
        header = record.get("source_header_excerpt")
        haystack = (record["path"] + " " + record["resolved_path"] + " " + record["current_path"] + " " +
                    " ".join(e["summary_excerpt"] + " " + e.get("dependencies_excerpt", "") for e in usable)
                    + " " + (header["excerpt"] if header else "")).casefold()
        if all(w in haystack for w in words):
            matches.append((record, usable))
    for record, usable in matches[:args.limit]:
        if args.json:
            print(json.dumps(record, ensure_ascii=False))
        else:
            print(record["resolved_path"])
            if record["path"] != record["resolved_path"]:
                print("  Original catalog path: " + record["path"])
            if record["current_path"] != record["resolved_path"]:
                print("  Current navigation: " + record["current_path"] + " (the catalogued version is preserved above)")
            print("  " + record["artifact_role_hint"] + " | " + record["git_blob_sha"] + " | " + record["provenance"])
            if usable:
                # Multiple versions are available in --json; display a bounded excerpt.
                entry = usable[-1]
                print("  [source-reported; " + entry["hash_status"] + "] " + compact(entry["summary_excerpt"], 320))
                print("  Source index: " + entry["resolved_index_path"] + " (" + entry["locator"] + ")")
                if entry.get("dependencies_excerpt"):
                    print("  Obligations/scope: " + compact(entry["dependencies_excerpt"], 260))
            elif record.get("source_header_excerpt"):
                print("  [source-header excerpt; not a verdict] " + compact(record["source_header_excerpt"]["excerpt"], 320))
            else:
                print("  No matching-version imported summary. Read source and audit.")
    print(f"{len(matches)} match(es); showing {min(len(matches), args.limit)}.", file=sys.stderr)
    if matches:
        print("Source-reported excerpts are navigation, not current proof verdicts. Read source and matching audit; --json retains all versions and original paths.", file=sys.stderr)


def verify(args):
    meta, records = load_catalog(Path(args.catalog))
    tree = read_tree(args.ref, args.tree_json)
    layout = layout_tools.load_layout(REPO, required=False)
    if len(records) != meta["files"] or len({r["path"] for r in records}) != len(records):
        raise SystemExit("Catalog count/uniqueness failure")
    failures = []
    counts = collections.Counter()
    by_path = {r["path"]: r for r in records}
    for r in records:
        expected = (r["git_blob_sha"], r["mode"], r["object_type"])
        candidates = catalog_candidates(r["path"], r["git_blob_sha"], meta, layout)
        location = next((p for p in candidates if layout_tools.identity(tree.get(p)) == expected), None)
        if location is None:
            failures.append(r["path"])
        elif location == r["path"]:
            counts["preserved_at_original_path"] += 1
        elif r["path"] in meta.get("original_navigation_archives", {}):
            counts["replaced_navigation_preserved_in_archive"] += 1
        else:
            counts["relocated_sources"] += 1
    # Require the catalog's exact original navigation versions, not just a
    # later migration archive of another version at the same original path.
    for path, archive in meta.get("original_navigation_archives", {}).items():
        record = by_path.get(path)
        if record is None:
            failures.append("navigation archive has no catalog record: " + path)
            continue
        expected = (record["git_blob_sha"], record["mode"], record["object_type"])
        candidates = [archive]
        if layout:
            candidates.append(layout.preserved_path(archive, record["git_blob_sha"]))
        if not any(layout_tools.identity(tree.get(p)) == expected for p in candidates):
            failures.append("missing exact navigation archive: " + archive)
    print(json.dumps(dict(snapshot_files=len(records),
                          preserved_at_original_path=counts["preserved_at_original_path"],
                          relocated_sources=counts["relocated_sources"],
                          replaced_navigation_preserved_in_archive=counts["replaced_navigation_preserved_in_archive"],
                          migration_overlay=layout is not None,
                          preservation_overlay=bool(layout and layout.archives),
                          scope="Committed Git tree or supplied complete tree JSON; not uncommitted working-tree edits",
                          failures=failures), indent=2))
    return 1 if failures else 0


def main():
    global REPO, DEFAULT_CATALOG
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO, help="Repository root (default: parent of tools)")
    commands = parser.add_subparsers(dest="command", required=True)
    b = commands.add_parser("build", help="Build a new frozen catalog; output must not exist")
    b.add_argument("--ref", default="HEAD")
    b.add_argument("--main-ref")
    b.add_argument("--out", required=True)
    b.add_argument("--tree-json", help="Optional GitHub recursive tree for connector-only workflows")
    b.add_argument("--main-tree-json")
    b.add_argument("--source-root", help="Optional selectively materialized exact index bytes")
    b.add_argument("--include-source-headers", action="store_true", help="Include explicitly labeled source-header excerpts where no summary exists")
    b.add_argument("--navigation-archive-prefix", help="Exact original navigation copies, only for a snapshot whose entry files will be replaced")
    b.set_defaults(func=build)
    s = commands.add_parser("search", help="Search file paths and matching-version summary excerpts")
    s.add_argument("query")
    s.add_argument("--catalog")
    s.add_argument("--collection")
    s.add_argument("--role")
    s.add_argument("--limit", type=int, default=20)
    s.add_argument("--include-historical", action="store_true")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=search)
    v = commands.add_parser("verify", help="Check every source file against a current Git tree")
    v.add_argument("--catalog")
    v.add_argument("--ref", default="HEAD")
    v.add_argument("--tree-json")
    v.set_defaults(func=verify)
    args = parser.parse_args()
    REPO = args.root.resolve()
    DEFAULT_CATALOG = REPO / "docs/research/catalog"
    if hasattr(args, "catalog") and args.catalog is None:
        args.catalog = str(DEFAULT_CATALOG)
    if hasattr(args, "limit") and args.limit < 1:
        parser.error("--limit must be positive")
    try:
        return args.func(args) or 0
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, "Error: " + str(error) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())
