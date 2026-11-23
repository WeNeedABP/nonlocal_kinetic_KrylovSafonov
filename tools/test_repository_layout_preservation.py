#!/usr/bin/env python3
"""Regression checks for preservation overlays from independent branches.

Run from any directory with:
    python -B tools/test_repository_layout_preservation.py
No Git checkout, research execution, network access, or third-party package
is required. Fixtures retain the four real duplicate version identities
found when integrating the 20--22 November research branches.
"""
from __future__ import annotations

from pathlib import Path
import unittest

import repository_layout as layout_tools


MAIN = "0a04d2e31ea495a6d9a360483f42154d694d959e"
ARCHIVE = "docs/research/archive/"
ACTUAL_VERSIONS = (
    ("README.md", "2e4199fdb1a488592b74a4c3cf09d6010ba8b49b", 6650),
    ("SUMMARY.md", "c08471c47b3a89ad398a309f776aefff959350cb", 251591),
    ("checkpoint.md", "a2d8597d1094cf59529d6f47643878d706dd4d86", 22986),
    ("tools/repository_layout.py", "dfb562bbeed19856f7261da33e568bf40e4fc60a", 25825),
)


def record(original: str, saved: str, sha: str = ACTUAL_VERSIONS[0][1],
           size: int = 6650, source: str = MAIN) -> dict:
    return {
        "original_path": original, "preserved_path": saved,
        "source_commit": source, "git_blob_sha": sha,
        "mode": "100644", "object_type": "blob", "size_bytes": size,
    }


def actual_duplicates() -> list[dict]:
    return [
        record(path, ARCHIVE + branch + "/" + path, sha, size)
        for path, sha, size in ACTUAL_VERSIONS
        for branch in (
            "2026-11-20-before-duality-contact",
            "2026-11-22-rigorous-transfer/initial-navigation",
        )
    ]


def make_layout(archives: list[dict]) -> layout_tools.Layout:
    # The migration baseline is deliberately empty: these tests exercise
    # archive integration independently of the unchanged 5,267-file baseline.
    metadata = {
        "schema_version": 1, "repository": "lukasniebel/nonlocal_kinetic_KrylovSafonov",
        "baseline_commit": MAIN, "baseline_tree": layout_tools.tree_hash({}),
        "baseline_files": 0,
    }
    return layout_tools.Layout(Path(__file__).parent, metadata, [], archives)


def archive_tree(archives: list[dict]) -> dict:
    return {
        row["preserved_path"]: {
            "path": row["preserved_path"], "sha": row["git_blob_sha"],
            "mode": row["mode"], "type": row["object_type"],
            "size": row["size_bytes"],
        }
        for row in archives
    }


class PreservationOverlayTests(unittest.TestCase):
    def test_real_cross_branch_duplicates_preserve_both_destinations(self):
        archives = actual_duplicates()
        layout = make_layout(archives)
        reverse = make_layout(list(reversed(archives)))
        self.assertEqual(len(layout.archives), 8)
        self.assertEqual(len(layout.archive_by_version), 4)
        self.assertEqual(len(layout.archive_by_preserved), 8)
        for path, sha, _ in ACTUAL_VERSIONS:
            expected = ARCHIVE + "2026-11-20-before-duality-contact/" + path
            self.assertEqual(layout.preserved_path(path, sha), expected)
            self.assertEqual(reverse.preserved_path(path, sha), expected)
        for row in archives:
            self.assertEqual(
                layout.original_context(row["preserved_path"], row["git_blob_sha"]),
                row["original_path"],
            )
        report = layout_tools.verify_layout(layout, archive_tree(archives))
        self.assertEqual(report["failures"], [])
        self.assertEqual(report["preserved_overlay_versions"], 4)
        self.assertEqual(report["preserved_overlay_destinations"], 8)

    def test_duplicate_object_identity_must_agree(self):
        for changed in (
            {"mode": "100755"},
            {"size_bytes": ACTUAL_VERSIONS[0][2] + 1},
            {"mode": "160000", "object_type": "commit"},
        ):
            with self.subTest(changed=changed):
                archives = actual_duplicates()[:2]
                archives[1].update(changed)
                with self.assertRaisesRegex(ValueError, "Conflicting preservation version"):
                    make_layout(archives)

    def test_destination_cannot_hide_another_path_or_version(self):
        first = actual_duplicates()[0]
        for changed in (
            {"original_path": "another.md"},
            {"git_blob_sha": "a" * 40},
        ):
            with self.subTest(changed=changed):
                second = dict(first, **changed)
                with self.assertRaisesRegex(ValueError, "Different source versions"):
                    make_layout([first, second])

    def test_every_noncanonical_copy_is_verified(self):
        archives = actual_duplicates()
        layout = make_layout(archives)
        noncanonical = archives[1]["preserved_path"]
        for damage in ("missing", "hash", "mode", "size", "unknown_size"):
            with self.subTest(damage=damage):
                tree = archive_tree(archives)
                if damage == "missing":
                    del tree[noncanonical]
                elif damage == "hash":
                    tree[noncanonical]["sha"] = "a" * 40
                elif damage == "mode":
                    tree[noncanonical]["mode"] = "100755"
                elif damage == "size":
                    tree[noncanonical]["size"] += 1
                else:
                    tree[noncanonical]["size"] = None
                report = layout_tools.verify_layout(layout, tree)
                self.assertEqual(len(report["failures"]), 1)
                self.assertEqual(report["failures"][0]["preserved_path"], noncanonical)
                self.assertEqual(report["preserved_overlay_versions"], 3)
                self.assertEqual(report["preserved_overlay_destinations"], 7)

    def test_noncanonical_cycle_is_rejected(self):
        start = ARCHIVE + "start.md"
        leaf = ARCHIVE + "a-terminal.md"
        alternate = ARCHIVE + "z-alternate.md"
        archives = [record(start, leaf), record(start, alternate), record(alternate, start)]
        # The lexicographically preferred edge goes directly to a leaf;
        # following only canonical edges would miss the other branch's cycle.
        for ordering in (archives, list(reversed(archives))):
            with self.subTest(ordering=ordering[0]["preserved_path"]):
                with self.assertRaisesRegex(ValueError, "Cycle in preservation archives"):
                    make_layout(ordering)

    def test_split_acyclic_chains_keep_reverse_provenance(self):
        a, b, c, d = [ARCHIVE + name + ".md" for name in ("a", "b", "c", "d")]
        archives = [record("README.md", a), record("README.md", b), record(a, c), record(b, d)]
        layout = make_layout(archives)
        sha = ACTUAL_VERSIONS[0][1]
        self.assertEqual(layout.preserved_path("README.md", sha), c)
        self.assertEqual(layout.original_context(d, sha), "README.md")
        self.assertEqual(layout_tools.verify_layout(layout, archive_tree(archives))["failures"], [])

    def test_repeated_attestations_are_deterministic_and_retained(self):
        first = actual_duplicates()[0]
        second = dict(first, source_commit="f" * 40)
        for archives in ([first, second], [second, first]):
            layout = make_layout(archives)
            self.assertEqual(len(layout.archives), 2)
            self.assertEqual(len(layout.archive_by_preserved), 1)
            key = (first["original_path"], first["git_blob_sha"])
            self.assertEqual(layout.archive_by_version[key]["source_commit"], MAIN)

    def test_distinct_hashes_have_separate_resolution(self):
        first = actual_duplicates()[0]
        second = dict(first, git_blob_sha="a" * 40,
                      preserved_path=ARCHIVE + "other-version/README.md")
        layout = make_layout([first, second])
        for row in (first, second):
            self.assertEqual(layout.preserved_path("README.md", row["git_blob_sha"]), row["preserved_path"])
        self.assertEqual(layout.preserved_path("README.md", "b" * 40), "README.md")

    def test_long_archive_chain_does_not_need_python_recursion(self):
        paths = [ARCHIVE + "chain-" + str(i) + ".md" for i in range(1201)]
        layout = make_layout([record(a, b) for a, b in zip(paths, paths[1:])])
        self.assertEqual(layout.preserved_path(paths[0], ACTUAL_VERSIONS[0][1]), paths[-1])

    def test_actual_shortened_eight_digit_window_version(self):
        original = "research/2026-11-22-rigorous-transfer/notes/communication_long_horizon_decaying_native_height_source.md"
        saved = "research/2026-11-22-rigorous-transfer/versions/communication_long_horizon_source_version_33ed9a2a.md"
        sha = "33ed9a2adbde6bad60d535d31fe2e0a6360b8164"
        row = record(original, saved, sha, 9799, "e3ec2fb081174c39870447eab5579f89a019f683")
        layout = make_layout([row])
        self.assertEqual(layout.preserved_path(original, sha), saved)
        self.assertEqual(layout.original_context(saved, sha), original)
        self.assertEqual(layout_tools.verify_layout(layout, archive_tree([row]))["failures"], [])
        altered = archive_tree([row])
        altered[saved]["sha"] = "a" * 40
        self.assertEqual(len(layout_tools.verify_layout(layout, altered)["failures"]), 1)

    def test_hashed_window_versions_keep_strict_scope(self):
        window = "research/2026-11-22-rigorous-transfer/"
        sha = "33ed9a2adbde6bad60d535d31fe2e0a6360b8164"
        for category in ("notes", "audits"):
            for length in (7, 8, 40):
                with self.subTest(category=category, length=length):
                    old = window + category + "/long_original_name.md"
                    saved = window + "versions/short_" + sha[:length] + ".md"
                    row = record(old, saved, sha)
                    self.assertEqual(make_layout([row]).preserved_path(old, sha), saved)
        invalid = (
            (window + "notes/source.md", "research/another-window/versions/source_33ed9a2a.md"),
            (window + "notes/source.md", window + "versions/source_00000000.md"),
            (window + "notes/source.md", window + "versions/source.md"),
            (window + "notes/source.md", window + "versions/source_33ed9a.md"),
            (window + "notes/source.md", window + "versions/source_" + sha + "0.md"),
            (window + "notes/source.md", window + "versions/source_33ed9a2a.txt"),
            (window + "notes/source", window + "versions/source_33ed9a2a"),
            (window + "scripts/source.md", window + "versions/source_33ed9a2a.md"),
            (window + "notes/source.md", window + "versions/nested/source_33ed9a2a.md"),
            (window + "notes/source.md", window + "notes/source_33ed9a2a.md"),
            (window + "notes/source.md", window + "versions/bad label_33ed9a2a.md"),
        )
        for old, saved in invalid:
            with self.subTest(old=old, saved=saved):
                with self.assertRaisesRegex(ValueError, "Preservation destination"):
                    make_layout([record(old, saved, sha)])


if __name__ == "__main__":
    unittest.main()
