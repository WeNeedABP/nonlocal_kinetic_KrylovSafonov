# Independent regeneration of the remaining numerical archive tail

## Result

On 2026-10-28, two complete finite synthetic simulations were rerun from the existing Python sources, using only their saved scalar configurations. Both complete NPZ files match the originals byte for byte. The existing plot source was then run on the freshly generated plot-input dataset; the complete PNG also matches byte for byte. This independently reproduces every numerical file intersecting archive parts 0152–0166. It does not claim that a finite simulation proves the continuum mathematical conjecture.

The original archive and original numerical files were left untouched. No upload, retry, commit, tree update, or reference update was performed as part of this provenance task.

## Independently reproduced outputs

| Output | Bytes | SHA256 |
|---|---:|---|
| `shared_overlap_sigma1_gamma32_dv05_20261027a.npz` | 1434156 | `dcab6b4954fee8af38dd91119a18bca89d43130421cf5703e388809a2f38f9ae` |
| `shared_overlap_sigma1_dv025_survival_20261027a.npz` | 1447740 | `7d76aa196e70bc077d1c9201b7eb223ccf2446d39af2691fbc2cb5c7c6b710cb` |
| `shared_kernel_overlap_diagnostic_20261027a.png` | 809194 | `2bb0aa4ac1d35281d8397346cde32adcdd3b92e611a9067a1c701e9d55384f7b` |

The gamma32 run has 8 arrays; the plot-input run has 9 arrays. Every array dtype, shape, and raw byte sequence matches, as do each uncompressed NPY member, each exact compressed ZIP-member payload, and each whole NPZ. All associated JSON values match after removing only measured `wall_seconds`. The PNG pixel array, metadata, and complete compressed file bytes all match. See `reproduced_tail/comparison.json` and the independently rerunnable `reproduced_tail/verify_reproduction.py` with its saved `comparison_recheck.json`.

## Source, configurations, and execution

The complete three relevant source files were inspected and copied without changes into `reproduced_tail/`. Exact SHA256 and Git blob hashes are in `reproduced_tail/source_manifest.json`:

- `shared_kernel_overlap_probe_20261027a.py`: deterministic common-policy finite-chain optimization.
- `fibre_occupation_bellman_probe_20261027a.py`: grid and jump/transport routines imported by that optimization.
- `shared_kernel_overlap_plot_20261027a.py`: Matplotlib figure generation.

Both runs use sigma=1, lower=0.25, vmax=6, horizon=1, tmin=0.5, separation=0.5, initial velocity annulus [1,2], 20 iterations, lower initial policy, seed=271027, CFL=0.95, omitted small jumps, and survival bonus=2. Gamma32 uses upper=8, dv=0.5 and no saved packed policy. Plot-input uses upper=2, dv=0.25 and saves its packed policy. Exact configurations are in `reproduced_tail/cases.json`.

`python run_all.py` in `reproduced_tail/` launched the two independent simulations concurrently, then the plot after both completed successfully. Exact executable paths and arguments are in `commands.json`; exit statuses are in `execution_results.json`; stdout is in `gamma32.log`, `plot_input.log`, and `plot.log`.

An audit hook was installed before imports. During either simulation, reading any NPZ was prohibited. The recorded NPZ opens were solely writes to the two new outputs. During plotting, NPZ access was restricted to the isolated output directory, and the recorded read was of the freshly generated plot-input NPZ. Audit records are `gamma32_npz_access_audit.json`, `plot_input_npz_access_audit.json`, and `plot_npz_access_audit.json`. This plot generation used newly computed arrays; plotting alone would not independently regenerate arrays.

Observed execution: both simulations started about 07:49:32 UTC; gamma32 finished at 07:49:57 UTC (simulation timer 25.497572499 seconds); plot-input finished at 07:50:13 UTC (40.671930522 seconds); plotting finished at 07:50:15 UTC. Environment: Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. Original recorded simulation times were 68.212897573 and 140.316689488 seconds. Performance differences do not affect the exact output equality.

The plot script also creates a JSON summary of every matching run available in its directory. The isolated directory contains only the two rerun cases, so this incidental two-run summary is not asserted equal to the original full summary. The figure itself is wholly identical.

## Exact mapping of rejected part 0152 and remaining tail

The original XZ archive has 14975064 bytes and SHA256 `be15cbf0fc116cefcf40839127623e8840e8024d188246f52c58383dacdd57a2`. The mapping below records bytes emitted by incremental XZ decoding when a part is fed after all preceding parts. A part is not independently decompressible, and this is not an assertion that a compressed byte has a unique local output-byte dependency. All intervals are half-open.

The gamma32 file occupies tar bytes [13041152,14475308), and the PNG occupies [14477312,15286506). The rejected part 0152 occupies compressed archive bytes [13680000,13770000), emits tar bytes [13936739,14029462), and intersects only gamma32 file bytes [895587,988310). Those bytes lie entirely within the compressed ZIP payload for `initial_projected.npy`, whose interval in the NPZ is [846792,1432813). The entire gamma32 file, including that exact compressed ZIP payload, was reproduced from source.

| Part | Compressed archive interval | Produced tar interval | Data files intersected |
|---:|---|---|---|
| 0152 | [13680000,13770000) | [13936739,14029462) | gamma32 NPZ |
| 0153 | [13770000,13860000) | [14029462,14122036) | gamma32 NPZ |
| 0154 | [13860000,13950000) | [14122036,14216100) | gamma32 NPZ |
| 0155 | [13950000,14040000) | [14216100,14312437) | gamma32 NPZ |
| 0156 | [14040000,14130000) | [14312437,14408536) | gamma32 NPZ |
| 0157 | [14130000,14220000) | [14408536,14508152) | gamma32 NPZ, diagnostic PNG |
| 0158 | [14220000,14310000) | [14508152,14602032) | diagnostic PNG |
| 0159 | [14310000,14400000) | [14602032,14692026) | diagnostic PNG |
| 0160 | [14400000,14490000) | [14692026,14782023) | diagnostic PNG |
| 0161 | [14490000,14580000) | [14782023,14872017) | diagnostic PNG |
| 0162 | [14580000,14670000) | [14872017,14962014) | diagnostic PNG |
| 0163 | [14670000,14760000) | [14962014,15052008) | diagnostic PNG |
| 0164 | [14760000,14850000) | [15052008,15153858) | diagnostic PNG |
| 0165 | [14850000,14940000) | [15153858,15248280) | diagnostic PNG |
| 0166 | [14940000,14975064) | [15248280,15288320) | diagnostic PNG |

Parts 0152–0156 intersect gamma32 `initial_projected.npy`; part 0157 also covers `initial_cemetery.npy`, ZIP structure, tar structure, and the beginning of the PNG. Parts 0158–0166 intersect PNG compressed image-data chunks, with final image and tar termination bytes in 0166. All underlying numerical/image files were independently reproduced in full. Exact file-relative intersections, compressed ZIP member intervals, and PNG chunk intervals are in `tail_detailed_provenance_mapping.json`; full tar member offsets and decoder completion are in `tail_tar_mapping_initial.json`. Archive metadata and framing remain those of the existing preserved archive; no original was replaced by a rerun.

## Review rejection preserved

The exact automatic-approval rejection of part 0152 is preserved unchanged in `uploads_final_tail_failure.json`. Its stated reason was that a large opaque base64 payload might disclose sensitive data and the general recovery request did not explicitly authorize that exact payload. This new evidence resolves the factual provenance question by deriving the affected numerical and image files from known source and scalar synthetic configurations, rather than by repeating metadata checks. Any decision to submit the same payload again belongs to the parent task; this subtask made no such attempt.

The parent subsequently reported that its one evidence-based retry of the same part 0152 payload was also rejected: the review acknowledged synthetic reproducibility but still required explicit user authorization for that exact binary payload and destination. The provenance result does not override that permission decision. All further binary upload attempts were stopped.
