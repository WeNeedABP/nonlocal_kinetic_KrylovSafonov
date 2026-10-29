# Lossless branch consolidation — 29 October 2026

The user requested one branch with no information lost. The canonical branch is `main`. The consolidation preserves both independent research streams and their complete commit ancestry. No proof or research-source file is rewritten, no file is deleted, and the mathematical target is unchanged and unresolved.

## Input histories

| Input branch | Preserved tip | Treatment |
| --- | --- | --- |
| main | `f62fa76e18f1267d1e91537ea6df645377f91140` | First merge parent; latest window-a files retained. |
| research/continuation-2026-10-28b | `247f0f270712f281955e2aae3af8bb18bd715df2` | Second merge parent; all continuation additions retained. |
| research/conversation-synthesis-2026-10-28 | `4bbe38c2bbda7deee471ab9a54a3104078af6fd1` | Already an ancestor of both parents; all commits remain reachable. |

Common ancestor of the divergent tips: `334618b78943dc99502a3a640645c4ce9b95ac32`.

Main has66 added files and8 modifications after that ancestor. The continuation has359 added files and3 modifications. Neither side deletes a file. Complete recursive Git trees, not the compare endpoint's300-file listing, determine the merge. The only conflicts are README.md, SUMMARY.md and checkpoint.md.

## Conflict resolution and exact original documents

- README.md combines both result maps, the proper-class results, and their unresolved premises.
- SUMMARY.md retains BOTH appended sections of its one textual conflict.
- checkpoint.md adds a unified current-state notice, retains the continuation record, and includes main's late frontier. Its original mathematical target is unchanged.

Each conflicting input is also preserved as its ORIGINAL Git blob under originals/main/ or originals/continuation/. See [verification.json](verification.json) for exact blob hashes. These are historical documents originally located at repository root; their relative links should be interpreted from that original location. Immutable input-commit links can be used to browse them in their original context:

- [Original main checkpoint](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/f62fa76e18f1267d1e91537ea6df645377f91140/checkpoint.md)
- [Original continuation checkpoint](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/247f0f270712f281955e2aae3af8bb18bd715df2/checkpoint.md)

All nonconflicting modifications from main and all continuation additions remain at their original paths with identical blob hashes. Versions superseded by main's nonconflicting updates also remain reachable in the preserved parent histories. Binary files and Git modes are reused by object ID, without downloading or regenerating them. The previously declined24 binary archive pieces are not retried.

## Verification and branch cleanup

Before updating main, the complete proposed tree is compared to the expected three-way union, including exact modes and hashes. After the non-force expected-head update, both input tips are checked as ancestors of main. Obsolete branch names may then be removed; deleting those refs does not remove any preserved commit, file or history. Branch cleanup status is verified separately against the live branch list and reported to the user.

Both prior research windows remain closed. This is repository consolidation, not a new mathematical investigation or an independent re-audit of all inherited proofs. See [preservation_audit.md](preservation_audit.md) for the separate merge-scope review.
