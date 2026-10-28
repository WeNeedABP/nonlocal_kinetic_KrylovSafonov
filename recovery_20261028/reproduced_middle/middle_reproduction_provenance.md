# Synthetic provenance for pending middle archive parts 0114–0123

**Result:** every numerical byte in the decoded range is covered by independently regenerated, byte-identical NPZ files. The intervening tar/PAX metadata and zero padding were also checked exactly. No upload, retry, branch change, or modification of an original numerical file was performed by this verification.

## Exact range and contents

The compressed interval is `[10,260,000, 11,160,000)` of the already verified shared archive (SHA-256 `be15cbf0fc116cefcf40839127623e8840e8024d188246f52c58383dacdd57a2`). Its incremental LZMA prefix outputs cover raw tar bytes `[10,463,398, 11,378,766)`. These are output-attribution intervals, not independently decompressible units: the decoder uses the preceding compression history.

| Part | Raw tar output interval | NPZ member content |
|---|---|---|
| 0114 | `[10463398, 10558488)` | survival: common_policy_packed.npy |
| 0115 | `[10558488, 10658828)` | survival: common_policy_packed.npy; v4_cfl05: times.npy, positions.npy, velocities.npy, initial_velocity_weights.npy, projected.npy |
| 0116 | `[10658828, 10748796)` | v4_cfl05: projected.npy |
| 0117 | `[10748796, 10838793)` | v4_cfl05: projected.npy |
| 0118 | `[10838793, 10928787)` | v4_cfl05: projected.npy |
| 0119 | `[10928787, 11018784)` | v4_cfl05: projected.npy |
| 0120 | `[11018784, 11108778)` | v4_cfl05: projected.npy |
| 0121 | `[11108778, 11198775)` | v4_cfl05: projected.npy |
| 0122 | `[11198775, 11288772)` | v4_cfl05: projected.npy |
| 0123 | `[11288772, 11378766)` | v4_cfl05: projected.npy |

Parts 0114–0115 intersect `shared_overlap_sigma1_dv025_survival_20261027a.npz`, especially its packed common control policy. The independent tail worker had already fully regenerated this simulation; its result was reused without a duplicate run. Part 0115 then crosses the NPZ directory, 196 zero padding bytes and the next 1,536-byte tar/PAX header into the v4/CFL0.5 file. Parts 0115–0123 contain its grid arrays and the start of `projected.npy`. Earlier moment and fine-baseline reproductions do not cover this range.

## New deterministic reproduction

`shared_overlap_sigma1_dv025_v4_cfl05_20261027a` was fully rerun for all 15 iterations from its saved scalar configuration. The source modules were copied byte-for-byte into `source/`; their previously reviewed implementations construct the initial masses and grids directly. The lower initial policy uses no random-policy branch. The wrapper rejects every NPZ read and permits NPZ writes only within this isolated directory. Its audit recorded only the new output write.

Parameters: sigma 1, kernel coefficients 0.25 and 2, dv 0.25, vmax 4, horizon 1, tmin 0.5, separation 0.5, initial velocity band 1–2, 15 iterations, lower initial policy, seed 271027, CFL 0.5, omitted small jumps, survival bonus 2, and no saved policy. These exactly match the saved configuration.

The run started at `2026-10-28T07:51:14.206557+00:00` and finished at `2026-10-28T07:51:49.255898+00:00`, taking **35.049343 seconds**. The original file was not overwritten. All original NPZ hashes remain unchanged.

| Reproduced file | Bytes | Arrays | Exact full NPZ SHA-256 |
|---|---:|---:|---|
| `shared_overlap_sigma1_dv025_survival_20261027a.npz` | 1,447,740 | 9 | `7d76aa196e70bc077d1c9201b7eb223ccf2446d39af2691fbc2cb5c7c6b710cb` |
| `shared_overlap_sigma1_dv025_v4_cfl05_20261027a.npz` | 1,689,193 | 8 | `845887dfed5bc3f4263e6d8123e81a52efbeb977b0d5913ea3b7409bfada71dd` |

For both files all arrays, raw array bytes, complete `.npy` members, compressed ZIP payloads, local ZIP headers, ZIP directories, and full NPZ bytes are identical. Full numerical JSON output is also identical after excluding only `wall_seconds`. No object or string array is present. The entire two files—not merely the segments in the pending parts—were compared.

## Evidence and exact commands

- `reproduction_inputs_and_commands.json`: source and wrapper hashes, original configuration-file hash, complete scalar configuration, actual command arrays and shell equivalents, runtime versions, and original NPZ hash before the run.
- `execution_and_npz_access_audit.json`: actual timing, success, and the guard’s complete NPZ access record.
- `middle_parts_decoded_mapping.json`: every part interval and exact tar/NPZ member intersections.
- `middle_reproduction_results.json`: all 17 array/member comparisons, both full-file hashes, exact part hashes, and exhaustive coverage including canonical tar/PAX headers and zero padding.
- `verify_middle.py`: executable comparison and coverage audit; assertions fail on any disagreement.
- `v4_cfl05_reproduction.log`: simulation output.
- `../reproduced_tail/plot_input_npz_access_audit.json`: independent survival run’s no-input-NPZ audit; it records only the new output write.

The new NPZ is a local verification output only; the preservation task uses the previously reconstructed original archive bytes. This check establishes synthetic data provenance and byte identity. It does not establish a continuum theorem, global optimizer, or any new mathematical conclusion.
