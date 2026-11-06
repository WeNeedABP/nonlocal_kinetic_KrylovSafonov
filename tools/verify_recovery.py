#!/usr/bin/env python3
"""Verify the exact 6 November recovery without executing research programs.

Default: inspect committed Git trees and ancestry in a normal checkout.
For connector workflows, supply all three complete tree JSON files and use
--skip-ancestry; that mode explicitly requires a separate ancestry check.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

import repository_layout as layout_tools

ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "docs/research/recovery-2026-11-06"


def blob_hash(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text())


def target_block(text: str) -> str:
    start = text.index("<TARGET_PROBLEM_BEGIN>")
    end = text.index("<TARGET_PROBLEM_END>", start) + len("<TARGET_PROBLEM_END>")
    return text[start:end]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--tree-json")
    parser.add_argument("--main-tree-json")
    parser.add_argument("--recovered-tree-json")
    parser.add_argument("--skip-ancestry", action="store_true")
    args = parser.parse_args()
    if args.skip_ancestry and not all((args.tree_json, args.main_tree_json, args.recovered_tree_json)):
        parser.error("--skip-ancestry requires all three complete tree JSON inputs")
    if any((args.tree_json, args.main_tree_json, args.recovered_tree_json)) and not args.skip_ancestry:
        parser.error("Tree-JSON inputs require --skip-ancestry; do not combine JSON content with unrelated Git ancestry")

    snapshot = load_json(RECORDS / "snapshot.json")
    history = load_json(RECORDS / "commits.json")
    current = layout_tools.read_tree(args.ref, args.tree_json, ROOT)
    organized = layout_tools.read_tree(snapshot["organized_main"], args.main_tree_json, ROOT)
    recovered = layout_tools.read_tree(snapshot["recovered_tip"], args.recovered_tree_json, ROOT)
    layout = layout_tools.load_layout(ROOT)
    failures = []
    report = {"scope": "Exact Git identities, documented versions, current navigation and ancestry; not mathematical proof verification"}

    for label, source, tree_key, count_key in (
        ("organized_main", organized, "organized_main_tree", "organized_main_files"),
        ("recovered_tip", recovered, "recovered_tree", "recovered_tip_files"),
    ):
        if layout_tools.tree_hash(source) != snapshot[tree_key]:
            failures.append({"kind": "source_tree_identity", "source": label})
        if len(source) != snapshot[count_key]:
            failures.append({"kind": "source_file_count", "source": label})
        destinations = set()
        preserved = 0
        for path, entry in source.items():
            destination = layout.preserved_path(path, entry["sha"])
            actual = current.get(destination)
            if destination in destinations:
                failures.append({"kind": "source_path_provenance_collision", "source": label, "path": path})
            destinations.add(destination)
            if layout_tools.identity(actual) != layout_tools.identity(entry) or (
                actual and entry.get("size") is not None and actual.get("size") != entry.get("size")
            ):
                failures.append({"kind": "source_version_missing", "source": label, "path": path, "expected_at": destination})
            else:
                preserved += 1
        report[label + "_files"] = len(source)
        report[label + "_preserved"] = preserved

    rows = [json.loads(line) for line in (RECORDS / "files.jsonl").read_text().splitlines() if line]
    if len(rows) != snapshot["added_files"] + snapshot["modified_branch_navigation"]:
        failures.append({"kind": "delta_count"})
    if len({row["original_path"] for row in rows}) != len(rows):
        failures.append({"kind": "duplicate_delta_path"})
    if layout.metadata["baseline_commit"] != snapshot["common_ancestor"] or layout.reconstructed_baseline_tree != snapshot["common_ancestor_tree"]:
        failures.append({"kind": "common_ancestor_baseline_mismatch"})
    expected_delta = {
        path: "added" if path not in layout.baseline else "modified"
        for path, entry in recovered.items()
        if path not in layout.baseline or layout_tools.identity(entry) != layout_tools.identity(layout.baseline[path])
    }
    recorded_delta = {row["original_path"]: row["status"] for row in rows}
    if recorded_delta != expected_delta:
        failures.append({"kind": "delta_manifest_differs_from_actual_branch_changes"})
    deleted = sorted(set(layout.baseline) - set(recovered))
    if len(deleted) != snapshot["deleted_files"] or deleted:
        failures.append({"kind": "unexpected_branch_deletions", "paths": deleted})
    added = 0
    for row in rows:
        source = recovered.get(row["original_path"])
        preserved = current.get(row["preserved_path"])
        expected = layout_tools.record_identity(row)
        if layout_tools.identity(source) != expected or layout_tools.identity(preserved) != expected:
            failures.append({"kind": "delta_identity", "path": row["original_path"]})
        if row["status"] == "added":
            added += 1
            if row["preserved_path"] != row["original_path"]:
                failures.append({"kind": "recovered_addition_relocated", "path": row["original_path"]})
    if added != snapshot["added_files"]:
        failures.append({"kind": "addition_count"})
    report["recovered_additions_preserved_at_original_paths"] = added
    report["preserved_navigation_versions"] = len(layout.archive_by_version)
    for row in layout.archive_by_version.values():
        actual = current.get(row["preserved_path"])
        if layout_tools.identity(actual) != layout_tools.record_identity(row) or (
            actual and actual.get("size") != row["size_bytes"]
        ):
            failures.append({"kind": "archive_identity", "path": row["preserved_path"]})

    if any(history.get(key) != snapshot[key] for key in ("common_ancestor", "recovered_tip")):
        failures.append({"kind": "history_metadata_boundary_mismatch"})
    previous = snapshot["common_ancestor"]
    for commit in history["commits"]:
        if commit["parents"] != [previous]:
            failures.append({"kind": "recorded_commit_chain", "sha": commit["sha"]})
        previous = commit["sha"]
    if previous != snapshot["recovered_tip"] or len(history["commits"]) != snapshot["recovered_commits"]:
        failures.append({"kind": "recorded_recovery_boundary"})
    if not args.skip_ancestry:
        for commit in history["commits"]:
            parent_line = subprocess.check_output(["git", "rev-list", "--parents", "-n", "1", commit["sha"]], cwd=ROOT).decode().split()
            if parent_line != [commit["sha"], *commit["parents"]]:
                failures.append({"kind": "actual_commit_chain", "sha": commit["sha"]})
        for source in (snapshot["organized_main"], snapshot["recovered_tip"]):
            if subprocess.run(["git", "merge-base", "--is-ancestor", source, args.ref], cwd=ROOT, check=False).returncode:
                failures.append({"kind": "source_not_ancestor", "sha": source})
        report["ancestry"] = "Both source tips and the seven original commit parents checked in Git"
    else:
        report["ancestry"] = "NOT CHECKED in tree-JSON mode; verify separately against GitHub"

    claims = load_json(ROOT / "docs/research/claims.json")["claims"]
    ids = [claim.get("id") for claim in claims]
    if any(not isinstance(value, str) or not value for value in ids) or len(set(ids)) != len(ids):
        failures.append({"kind": "claim_ids_invalid_or_duplicate"})
    for claim in claims:
        audit_paths, audit_blobs = claim["audit_paths"], claim["audit_blobs"]
        if not isinstance(audit_paths, list) or not isinstance(audit_blobs, list):
            failures.append({"kind": "claim_audit_list_type", "claim": claim.get("id")})
            continue
        if len(audit_paths) != len(audit_blobs):
            failures.append({"kind": "claim_audit_length", "claim": claim.get("id")})
        pairs = [(claim.get("source"), claim.get("source_blob")), *zip(audit_paths, audit_blobs)]
        for path, sha in pairs:
            valid_path = isinstance(path, str) and path in current
            valid_sha = isinstance(sha, str) and re.fullmatch(r"[0-9a-f]{40}", sha)
            if not valid_path or not valid_sha or current[path]["sha"] != sha:
                failures.append({"kind": "claim_version", "claim": claim.get("id"), "path": path})
    report["curated_claim_records"] = len(claims)

    source_text = {}
    for path in ("launch_message.txt", "checkpoint.md", "docs/research/TARGET.md", "SUMMARY.md"):
        data = (ROOT / path).read_bytes()
        if current.get(path, {}).get("sha") != blob_hash(data):
            failures.append({"kind": "navigation_bytes_differ_from_tree", "path": path})
        source_text[path] = data.decode()
    target = target_block(source_text["launch_message.txt"])
    for path in ("checkpoint.md", "docs/research/TARGET.md"):
        if target_block(source_text[path]) != target:
            failures.append({"kind": "target_block_changed", "path": path})
    summary_text = source_text["SUMMARY.md"]
    blocks = list(re.finditer(r"(?m)^FILE:\s*([^\n]+)$", summary_text))
    summary_entries = []
    for number, block in enumerate(blocks):
        path = block.group(1).strip()
        body = summary_text[block.end():blocks[number + 1].start() if number + 1 < len(blocks) else len(summary_text)]
        hashes = re.findall(r"(?m)^SOURCE_HASH:\s*([^\n]*)$", body)
        if len(hashes) != 1 or not re.fullmatch(r"[0-9a-f]{40}", hashes[0].strip()):
            failures.append({"kind": "summary_hash_missing_or_invalid", "path": path})
            continue
        summary_entries.append((path, hashes[0].strip()))
    if not blocks:
        failures.append({"kind": "summary_index_missing"})
    summary_paths = [block.group(1).strip() for block in blocks]
    if len(set(summary_paths)) != len(summary_paths):
        failures.append({"kind": "summary_duplicate_path"})
    for path, sha in summary_entries:
        if current.get(path, {}).get("sha") != sha:
            failures.append({"kind": "summary_version", "path": path})
    report["current_summary_hash_entries"] = len(summary_entries)
    report["target_blocks_equal"] = not any(f["kind"] == "target_block_changed" for f in failures)
    report["failures"] = failures
    print(json.dumps(report, indent=2))
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
