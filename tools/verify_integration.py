#!/usr/bin/env python3
"""Verify the 19 November branch integration without executing research code.

Normal mode reads complete committed Git trees and checks source ancestry.
Connector mode requires --tree-json, every --source-tree COMMIT=FILE, and
--skip-ancestry together. It reports the omitted ancestry check explicitly;
an optional receipt of exact GitHub compare responses can check it separately.
All local navigation/index bytes used below must match the candidate tree.
This verifies preservation and provenance, not mathematical proofs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import string
import subprocess
from urllib.parse import unquote, urlsplit

import repository_layout as layout_tools


ROOT = Path(__file__).resolve().parents[1]
RECORDS = "docs/research/integration-2026-11-19"
REPOSITORY = "lukasniebel/nonlocal_kinetic_KrylovSafonov"
SHA = re.compile(r"[0-9a-f]{40}\Z")
LINK_START = re.compile(r"\[[^\]\n]*\]\(")


def blob_hash(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def require_sha(value, description: str) -> str:
    if not isinstance(value, str) or not SHA.fullmatch(value):
        raise ValueError("Invalid " + description)
    return value


def load_json(path: Path):
    return json.loads(path.read_text())


def same_object(first, second) -> bool:
    if layout_tools.identity(first) != layout_tools.identity(second):
        return False
    if first is None:
        return False
    return first.get("size") == second.get("size")


def validate_sizes(tree: dict, label: str) -> None:
    for path, entry in tree.items():
        if entry["type"] == "blob" and (type(entry.get("size")) is not int or entry["size"] < 0):
            raise ValueError("Missing or invalid blob size in " + label + ": " + path)


def markdown_links(text: str):
    """Yield inline link spans, retaining balanced destinations and title text."""
    offset = 0
    while match := LINK_START.search(text, offset):
        depth, angle, quote = 1, False, None
        cursor = match.end()
        while cursor < len(text):
            char = text[cursor]
            if char == "\\":
                cursor += 2
                continue
            if angle:
                if char == ">":
                    angle = False
            elif quote is not None:
                if char == quote:
                    quote = None
            elif char == "<" and not text[match.end():cursor].strip():
                angle = True
            elif char in "\"'" and cursor > match.end() and text[cursor - 1].isspace():
                quote = char
            elif char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
                if depth == 0:
                    yield match.start(), cursor + 1, text[match.end():cursor]
                    break
            cursor += 1
        offset = cursor + 1 if depth == 0 else match.end()


def markdown_destination(raw: str) -> str | None:
    """Reject bracketed mathematics with bare spaces, while accepting link titles.

    CommonMark bare destinations contain no unescaped whitespace or controls;
    angle destinations may contain spaces. Any following text must be a title.
    """
    raw = raw.strip()
    if not raw:
        return ""
    if raw.startswith("<"):
        match = re.match(r"<((?:\\.|[^<>\n\r])*)>(.*)\Z", raw, re.DOTALL)
    else:
        match = re.match(r"([^\s\x00-\x20<>]+)(.*)\Z", raw, re.DOTALL)
    if match is None:
        return None
    destination, tail = match.groups()
    if tail:
        if not tail[0].isspace():
            return None
        title = tail.strip()
        if title and not re.fullmatch(r'''"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\((?:\\.|[^()\\])*\)''', title, re.DOTALL):
            return None
    return re.sub(r"\\([" + re.escape(string.punctuation) + r"])", r"\1", destination)


def resolve_local_link(target: str, source: str) -> str | None:
    """Resolve valid local Markdown links; syntax, remote URLs and anchors differ."""
    target = markdown_destination(target)
    if target is None:
        return None
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    path = unquote(parsed.path)
    if path.startswith("/"):
        raise ValueError("Use repository-relative links: " + source + " -> " + target)
    path = posixpath.normpath(posixpath.join(str(PurePosixPath(source).parent), path))
    if path == ".":
        return path
    return layout_tools.safe_path(path)


def without_fences(text: str) -> str:
    lines = []
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if marker:
            run = marker.group(1)
            if fence is None:
                fence = (run[0], len(run))
            elif run[0] == fence[0] and len(run) >= fence[1]:
                fence = None
            continue
        if fence is None:
            lines.append(line)
    return "\n".join(lines)


def target_block(text: str) -> str:
    begin, end = "<TARGET_PROBLEM_BEGIN>", "<TARGET_PROBLEM_END>"
    if text.count(begin) != 1 or text.count(end) != 1:
        raise ValueError("Expected exactly one complete marked target block")
    start = text.index(begin)
    stop = text.index(end, start) + len(end)
    return text[start:stop]


def parse_source_tree_args(values: list[str]) -> dict[str, str]:
    result = {}
    for value in values:
        commit, separator, filename = value.partition("=")
        require_sha(commit, "--source-tree commit")
        if not separator or not filename or commit in result:
            raise ValueError("Use one --source-tree COMMIT=FILE per source commit")
        result[commit] = filename
    return result


def verify(args) -> dict:
    root = args.root.resolve()
    manifest_path = Path(args.manifest) if args.manifest else root / RECORDS / "snapshot.json"
    if not manifest_path.is_absolute():
        manifest_path = root / manifest_path
    manifest = load_json(manifest_path)
    if manifest.get("schema_version") != 1 or manifest.get("repository") != REPOSITORY:
        raise ValueError("Unsupported integration snapshot schema or repository")
    sources = manifest["sources"]
    historical = manifest.get("provenance_sources", [])
    if not isinstance(sources, list) or len(sources) < 2 or not isinstance(historical, list):
        raise ValueError("The snapshot must name every input branch and any historical version sources")
    branches = [row.get("branch") for row in sources]
    if any(not isinstance(branch, str) or not branch for branch in branches) or len(set(branches)) != len(branches):
        raise ValueError("Input branch names must be nonempty and unique")
    main_commit = require_sha(manifest["main_before"], "original main commit")
    main_rows = [row for row in sources if row["branch"] == "main"]
    if len(main_rows) != 1 or main_rows[0]["commit"] != main_commit:
        raise ValueError("main_before must identify the declared main source")
    specifications = {}
    for row in [*sources, *historical]:
        commit = require_sha(row["commit"], "source commit")
        require_sha(row["tree"], "source tree")
        if type(row.get("files")) is not int or row["files"] < 0:
            raise ValueError("Source file counts must be nonnegative integers")
        if commit in specifications and any(row[key] != specifications[commit][key] for key in ("tree", "files")):
            raise ValueError("Inconsistent descriptions of source commit " + commit)
        specifications[commit] = row
    source_files = parse_source_tree_args(args.source_tree)
    json_mode = args.tree_json is not None
    if json_mode:
        if not args.skip_ancestry or set(source_files) != set(specifications):
            raise ValueError("Tree-JSON mode requires --skip-ancestry and exactly all declared source trees")
    elif args.skip_ancestry or source_files or args.ancestry_receipt:
        raise ValueError("Do not combine Git mode with JSON sources, --skip-ancestry, or an ancestry receipt")
    if args.ancestry_receipt:
        require_sha(args.ref, "candidate commit for ancestry receipt")
        if not args.expected_tree:
            raise ValueError("An ancestry receipt requires --expected-tree to bind the candidate inventory to its commit")

    candidate = layout_tools.read_tree(args.ref, args.tree_json, root)
    validate_sizes(candidate, "candidate")
    candidate_tree = layout_tools.tree_hash(candidate)
    failures = []
    if args.expected_tree and candidate_tree != require_sha(args.expected_tree, "expected candidate tree"):
        failures.append({"kind": "candidate_tree_identity", "expected": args.expected_tree, "actual": candidate_tree})
    inputs = {}
    for commit, specification in specifications.items():
        tree = layout_tools.read_tree(commit, source_files.get(commit), root)
        validate_sizes(tree, commit)
        inputs[commit] = tree
        actual_tree = layout_tools.tree_hash(tree)
        if actual_tree != specification["tree"] or len(tree) != specification["files"]:
            failures.append({"kind": "source_tree_identity", "commit": commit,
                             "expected_tree": specification["tree"], "actual_tree": actual_tree,
                             "expected_files": specification["files"], "actual_files": len(tree)})
    layout = layout_tools.load_layout(root)
    local_cache = {}

    def candidate_text(path: str) -> str:
        path = layout_tools.safe_path(path)
        if path not in local_cache:
            data = (root / path).read_bytes()
            item = candidate.get(path)
            if item is None or item["type"] != "blob" or item["sha"] != blob_hash(data) or item["size"] != len(data):
                raise ValueError("Materialized bytes do not match candidate tree: " + path)
            local_cache[path] = data.decode("utf-8")
        return local_cache[path]

    # The published manifest and overlays must be the exact bytes being checked.
    candidate_text(manifest_path.relative_to(root).as_posix())
    for dependency in ("tools/repository_layout.py", "tools/verify_integration.py",
                       str(layout_tools.MIGRATION / "snapshot.json"),
                       str(layout_tools.MIGRATION / layout.metadata["manifest"])):
        candidate_text(dependency)
    for dependency in layout_tools.PRESERVATION_MANIFESTS:
        if (root / dependency).exists():
            candidate_text(str(dependency))
    preservation_path = manifest.get("preservation_manifest", RECORDS + "/preservation.json")
    overlay = json.loads(candidate_text(preservation_path))
    if overlay.get("schema_version") != 1 or overlay.get("repository") != REPOSITORY or not isinstance(overlay.get("archives"), list):
        raise ValueError("Unsupported integration preservation overlay")
    registered = {str(path) for path in layout_tools.PRESERVATION_MANIFESTS}
    if preservation_path not in registered:
        failures.append({"kind": "preservation_overlay_not_registered", "path": preservation_path})
    archive_checks = 0
    for row in overlay["archives"]:
        commit = require_sha(row["source_commit"], "archive source commit")
        if commit not in inputs:
            failures.append({"kind": "archive_source_tree_missing", "commit": commit, "path": row["original_path"]})
            continue
        original = inputs[commit].get(row["original_path"])
        expected = {"sha": row["git_blob_sha"], "mode": row["mode"],
                    "type": row["object_type"], "size": row["size_bytes"]}
        destination = candidate.get(row["preserved_path"])
        if not same_object(original, expected) or not same_object(destination, expected):
            failures.append({"kind": "archive_provenance_or_identity", "commit": commit,
                             "path": row["original_path"], "preserved_path": row["preserved_path"]})
        else:
            archive_checks += 1

    preservation = []
    for source in sources:
        tree = inputs[source["commit"]]
        destinations = {}
        preserved = 0
        for path, entry in tree.items():
            destination = layout.preserved_path(path, entry["sha"])
            if destination in destinations:
                failures.append({"kind": "source_path_provenance_collision", "branch": source["branch"],
                                 "paths": [destinations[destination], path], "destination": destination})
            destinations[destination] = path
            if not same_object(entry, candidate.get(destination)):
                failures.append({"kind": "source_version_missing", "branch": source["branch"],
                                 "path": path, "expected_at": destination, "expected_sha": entry["sha"]})
            else:
                preserved += 1
        preservation.append({"branch": source["branch"], "commit": source["commit"],
                             "source_files": len(tree), "preserved_files": preserved})

    main = inputs[main_commit]
    additions = manifest["additions"]
    if not isinstance(additions, list) or not additions:
        raise ValueError("The snapshot must explicitly list the imported research subtrees")
    addition_paths = set()
    added_indexes = []
    addition_reports = []
    for addition in additions:
        prefix = addition["prefix"]
        if not isinstance(prefix, str) or not prefix.endswith("/"):
            raise ValueError("Addition prefix must be an exact directory followed by slash")
        layout_tools.safe_path(prefix[:-1])
        commit = require_sha(addition["source_commit"], "addition source commit")
        source = inputs[commit]
        paths = {path for path in source if path.startswith(prefix)}
        current_paths = {path for path in candidate if path.startswith(prefix)}
        if type(addition.get("files")) is not int or len(paths) != addition["files"] or paths != current_paths:
            failures.append({"kind": "addition_subtree_inventory", "prefix": prefix,
                             "declared_files": addition.get("files"), "source_files": len(paths),
                             "missing": sorted(paths - current_paths), "unexpected": sorted(current_paths - paths)})
        if addition_paths & paths or any(path in main for path in paths):
            failures.append({"kind": "addition_not_disjoint_from_main_or_other_additions", "prefix": prefix})
        addition_paths.update(paths)
        for path in paths:
            if not same_object(source[path], candidate.get(path)):
                failures.append({"kind": "addition_changed", "path": path})
        index = prefix + "SOURCE_INDEX.md"
        if index not in paths:
            failures.append({"kind": "addition_index_missing", "prefix": prefix})
        else:
            added_indexes.append(index)
        addition_reports.append({"prefix": prefix, "files": len(paths)})

    # Existing dated research windows remain frozen at their original paths.
    main_research = {path for path in main if path.startswith("research/") and path != "research/README.md"}
    other_paths = set().union(*(set(inputs[row["commit"]]) for row in sources if row["branch"] != "main"))
    main_only = main_research - other_paths
    for path in sorted(main_research):
        if not same_object(main[path], candidate.get(path)):
            failures.append({"kind": "existing_research_changed", "path": path})

    target = manifest["target"]
    target_source = inputs[require_sha(target["source_commit"], "target source commit")]
    target_path = layout_tools.safe_path(target["path"])
    target_sha = require_sha(target["git_blob_sha"], "authoritative target blob")
    if target_source.get(target_path, {}).get("sha") != target_sha or candidate.get(target_path, {}).get("sha") != target_sha:
        failures.append({"kind": "authoritative_target_source_changed", "path": target_path})
    authoritative_target = target_block(candidate_text(target_path))
    checked_target_paths = [target_path]
    for path in target["matching_paths"]:
        if target_block(candidate_text(path)) != authoritative_target:
            failures.append({"kind": "target_block_changed", "path": path})
        checked_target_paths.append(path)

    # Check explicit exact-version citations in the imported source indexes.
    citation_reports = []
    for index in added_indexes:
        text = candidate_text(index)
        citations = []
        for line_number, line in enumerate(text.splitlines(), 1):
            matches = list(markdown_links(line))
            for number, link in enumerate(matches):
                following = line[link[1]:matches[number + 1][0] if number + 1 < len(matches) else len(line)]
                digest = re.search(r"(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])", following)
                if not digest:
                    continue
                path = resolve_local_link(link[2], index)
                if path is not None:
                    citations.append((path, digest.group(), line_number))
        blocks = list(re.finditer(r"(?m)^FILE:\s*(.+)$", text))
        for number, block in enumerate(blocks):
            body = text[block.end():blocks[number + 1].start() if number + 1 < len(blocks) else len(text)]
            digest = re.search(r"(?m)^(?:SOURCE_HASH|GIT_BLOB_SHA):\s*`?([0-9a-f]{40})`?\s*$", body)
            if not digest:
                continue
            raw_path = block.group(1).strip().strip("`<>")
            path = raw_path if raw_path in candidate else resolve_local_link(raw_path, index)
            if path is not None:
                citations.append((path, digest.group(1), text.count("\n", 0, block.start()) + 1))
        if not citations:
            failures.append({"kind": "index_has_no_exact_citations", "path": index})
        for path, digest, line_number in citations:
            destination = layout.preserved_path(path, digest)
            if candidate.get(destination, {}).get("sha") != digest:
                failures.append({"kind": "index_citation_version", "index": index, "line": line_number,
                                 "path": path, "expected_sha": digest, "expected_at": destination})
        citation_reports.append({"index": index, "exact_blob_citations": len(citations)})

    checked_links = 0
    link_paths = manifest.get("maintained_link_paths", [])
    if not isinstance(link_paths, list):
        raise ValueError("maintained_link_paths must be a list")
    for path in link_paths:
        text = without_fences(candidate_text(path))
        for _, _, raw_target in markdown_links(text):
            destination = resolve_local_link(raw_target, path)
            if destination is None:
                continue
            checked_links += 1
            if destination != "." and destination not in candidate and not any(p.startswith(destination + "/") for p in candidate):
                failures.append({"kind": "maintained_link_missing", "path": path, "target": raw_target,
                                 "resolved_path": destination})

    ancestry_checked = False
    if not json_mode:
        for source in sources:
            result = subprocess.run(["git", "merge-base", "--is-ancestor", source["commit"], args.ref],
                                    cwd=root, check=False, capture_output=True)
            if result.returncode != 0:
                failures.append({"kind": "source_not_ancestor", "branch": source["branch"], "commit": source["commit"]})
        ancestry_checked = True
        ancestry = "All recorded input branch tips checked against candidate in Git"
    elif args.ancestry_receipt:
        receipt = load_json(Path(args.ancestry_receipt))
        if receipt.get("candidate_commit") != args.ref or not isinstance(receipt.get("comparisons"), list):
            raise ValueError("Ancestry receipt must name this exact candidate commit and contain GitHub comparisons")
        comparisons = receipt["comparisons"]
        for source in sources:
            rows = [row for row in comparisons if row.get("base") == source["commit"] and row.get("head") == args.ref]
            if len(rows) != 1:
                failures.append({"kind": "ancestry_receipt_missing_or_duplicate", "commit": source["commit"]})
                continue
            row = rows[0]
            if (row.get("repository_full_name") != REPOSITORY or row.get("status") not in ("ahead", "identical")
                    or row.get("behind_by") != 0 or row.get("base_commit", {}).get("sha") != source["commit"]
                    or row.get("merge_base_commit", {}).get("sha") != source["commit"]):
                failures.append({"kind": "ancestry_receipt_not_ancestor", "commit": source["commit"]})
        ancestry_checked = True
        ancestry = "Exact GitHub comparison receipt checked for every recorded input branch tip"
    else:
        ancestry = "NOT CHECKED in tree-JSON mode; verify every source tip separately against the published commit"

    return {"schema_version": 1, "repository": REPOSITORY,
            "scope": "Complete source-tree identities, exact preservation, imported indexes, target and maintained links; not mathematical proof verification",
            "mode": "complete-tree-json" if json_mode else "git",
            "candidate_ref": args.ref, "candidate_tree": candidate_tree, "candidate_files": len(candidate),
            "expected_candidate_tree_checked": args.expected_tree is not None,
            "input_branches": preservation, "historical_provenance_source_trees": len(historical),
            "integration_archive_records": len(overlay["archives"]), "verified_integration_archive_records": archive_checks,
            "additions": addition_reports, "added_research_files": len(addition_paths),
            "existing_research_files_unchanged": len(main_research), "main_only_research_files_retained": len(main_only),
            "target_blocks_checked": checked_target_paths, "source_index_citations": citation_reports,
            "maintained_documents_checked": len(link_paths), "maintained_local_links_checked": checked_links,
            "ancestry": ancestry, "ancestry_checked": ancestry_checked,
            "complete_verification": ancestry_checked and not failures, "failures": failures}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", help="Integration snapshot JSON, default: docs/research/integration-2026-11-19/snapshot.json")
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--tree-json", help="Complete candidate Git tree JSON")
    parser.add_argument("--source-tree", action="append", default=[], metavar="COMMIT=FILE",
                        help="One complete source tree JSON for each declared source commit")
    parser.add_argument("--expected-tree", help="Actual candidate commit.tree.sha, independent of the supplied inventory")
    parser.add_argument("--skip-ancestry", action="store_true", help="Explicitly select connector mode; report any omitted ancestry gate")
    parser.add_argument("--ancestry-receipt", help="JSON with exact GitHub compare responses for this --ref")
    args = parser.parse_args()
    try:
        report = verify(args)
        print(json.dumps(report, indent=2))
        return int(bool(report["failures"]))
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        parser.exit(1, "Error: " + str(error) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())
