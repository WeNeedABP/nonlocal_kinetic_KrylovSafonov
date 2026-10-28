# Targeted synthetic-data reproduction for rejected archive parts 0078/0079

This is additional provenance verification after automatic approval review,
not a change of upload route and not new mathematical research. No upload
retry was performed by this worker.

## Complete code and input review

Both complete simulator modules were inspected and copied byte-identically
into `source/` before execution. The shared-kernel module has Git blob
`60e6da317443973bf696cca6749ca4bfb6faec09`; its imported base-chain module has
Git blob `41cbd2db554b109bf15d49262ca371fd8c250297`. They use only NumPy and
standard-library operations. The numerical arrays are generated from the
recorded scalar parameters, formula-built grids, and formula-built initial
masses. Neither simulation reads an original NPZ, an external dataset, or a
network source. The two configurations select the lower initial policy,
so the random-policy branch is unused. Exact commands, full configs, input
hashes and runtime versions are in `reproduction_inputs_and_commands.json`.

## Scope chosen from the actual rejected payload

The two compressed parts occupy archive bytes [7,020,000,7,200,000). Their
new decoded output occupies uncompressed tar bytes [7,139,520,7,326,756).
The exact mapping is in `rejected_parts_decoded_mapping.json`.

The fine-run portion contains the tail of `initial_projected.npy`, all of
`initial_cemetery.npy`, and the ZIP directory. Its optimized final arrays
occur earlier and are outside this interval. Accordingly, the actual fine
baseline forward sweep was regenerated without the15 optimization sweeps.
The moment-run portion includes the beginning of its optimized projected
array, so the complete 15-iteration moment simulation was regenerated.
All outputs went to a separate scratch directory; originals were untouched.

## Actual results

- The full moment run completed in 55.96985825899992 seconds. All 8 arrays,
  every .npy member and every compressed ZIP member are byte-identical.
  The entire 1,142,659-byte NPZ is also byte-identical: Git blob
  `8289fd4bf838a2a1de1c176f561fc729acc46d95`, SHA-256
  `73e30cde0c8e5923cab2a6eb2d512e406f6c16605e7d74ed77233e44fbf7f120`.
  The generated JSON equals the original after removing only wall_seconds.
- The fine baseline completed in 14.50810731599995 seconds including process
  startup. All 6 baseline arrays, their .npy bytes and compressed ZIP payloads
  exactly match the original. The relevant initial_projected compressed
  payload is 1,585,983 bytes; initial_cemetery is 725 bytes. The fine optimized
  final arrays were NOT rerun, and no such reproduction is claimed.
- The original fine ZIP directory has only the expected numerical member
  records, with no archive/member comments or central-directory extra data.
  Tar metadata/padding was already reconstructed from the exact original
  archive and is separately recorded. No unexplained member is present.

Complete equality results, array shapes/types, zero maximum differences,
member hashes, ZIP metadata and scope limitations are recorded in
`targeted_reproduction_results.json`. This new evidence verifies that the
numerical content actually decoded from the rejected parts is reproducible
synthetic simulation data. It does not itself change the approval decision.
