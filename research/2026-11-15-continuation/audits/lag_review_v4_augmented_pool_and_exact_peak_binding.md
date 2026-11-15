# Scoped review: version-4 extra samples and the exact missed source peak

Date: 2026-11-15 UTC. Reviewer: /root/lag_flux.
Verdict: **CHECKED / NO GAP FOUND in the stated floating-search and binding scope.**

## Exact versions and review boundary

- Search v3: `91df87bbf73a1d7d6498266ce1aa0e52d8ee8a45`.
- Search v4: `77d497246770afb3ee839cfeaf94da32878cd9c3`.
- V4 candidate: `d21074a75db1786d7185756f3d6d2673199abbbd`.
- Exact C1 export: `2f09c41a5fe396054721f1b050bf9da54f80acb5`.
- Exact source point: `5694ea3b0a2373bc3becf3e7ecfb6a2d05964a03`.
- Reproduction receipt:
  `../results/lag_v4_augmented_pool_binding_review.json`,
  blob `4ec9682ac509a7df27db1e0aaf5387293c57e51d`.

I read the complete v3-to-v4 diff and the v3 complete-pool audit, and
reopened the unchanged shared-node export and point-certificate
interfaces. This is not a new audit of all search algebra. I authored
the frozen exact-point utility; its mathematical implementation was
already independently audited in `alternate_audit_exact_full_cauchy_source_point.md`.
The present check independently reproduces this new input/result and
its source bindings, rather than claiming fresh authorship-independent
verification of that unchanged utility.

## The implementation delta

V4 adds a static extra sample file and fixed-seed random points to the
existing complete source pool. It includes both each supplied phase
witness and its simultaneous phase/velocity reflection. All extra
points are retained in the complete-pool majorant and residual
evaluations; only a deterministic subset initially enters the LP.
Each original supplied witness is explicitly selected for the initial
LP. The source algebra, full Cauchy band symbols, physical transport,
norm oracle, majorant line search and rational export are unchanged.

The code rejects nonfinite or out-of-domain extra points, records the
source-file and realized sorted-pool hashes, and checks compatibility
of resumed extra-pool hashes and source indices. An older v3 checkpoint
with no extra-pool hash may contribute its valid base-pool indices.
The present v4 run used exactly that audited v3 warm start.

I reconstructed the extra pool from the saved witness file and seed.
It contains 12 witnesses and their reflections, plus 6000 fixed random
points, for 6024 unique extras after the 102960-point base pool. Both
the source-file hash and the complete extra-pool hash match exactly.
The saved candidate's implementation hash matches the frozen v4 file.

## Exact profile and point bindings

I recovered the floating shared nodal values and scaled slopes from
the exact exported Fourier controls. They reproduce the candidate's
saved values and physical slopes bit-for-bit under the original float
round trip. Calling the unchanged rational exporter on these recovered
nodes reproduces the ENTIRE exact input JSON structure identically.
All seven internal physical-time C1 knots pass the exact checks.

The point result's input SHA is the SHA of this exact export. A fresh
evaluation with the frozen exact point utility reproduces all 22 core
result fields identically, including the complete physical-mark
partition and the interval

    0.253846866292261292793242
           <= H_*(t,x,v) <=
    0.253846866301802539199004.

The physical point is
(0.7389144541592746, 0.023478780730223983, 0.5908276220523347),
interpreted as the exact decimal rationals recorded in the result.
It lies in the source cylinder and in the piece [5/8,3/4]. Its velocity
need not lie in the smaller Holder comparison cylinder: the PDE source
norm is required on the whole unit velocity ball.

## Supported finding

The saved augmented-pool residual is approximately
5.57383606471294e-6, while the exact full-class source at this unsampled
continuum point is greater than 0.253846866292261292793242. Thus adding
the prior continuous witnesses and fixed random samples did not make
the finite-pool value a global source certificate. The new point lower
bound applies to EVERY admissible row for the exact exported profile.

No optimization was rerun, no global source upper bound is inferred,
and no broader optional search test was needed to establish this
binding and finite-pool limitation. No implementation correction was
requested.
