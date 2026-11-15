# An augmented source pool still misses a certified continuous peak

Date: 2026-11-15 UTC. Author: `/root`.
Abbreviation: **ACP**, version 1.
Status: completed diagnostic search and exact point obstruction to its
small-source interpretation. No full-domain source upper bound and no
regularity counterexample are asserted.

## Frozen computation and what changed

The v4 search is the previously audited v3 algebra on an enlarged finite
point pool. The only algorithmic additions are the old continuous peak
witnesses, their simultaneous position/velocity inversions, and 6000
fixed-seed random points. Every extra point remains in the completely
evaluated pool. Only a subset is initially constrained in the LP, with
adaptive cuts as before. Extra-pool bytes are hashed, and resumed extra
indices require the same pool hash. The frozen v3 code is unchanged.

Exact files:

- Code `../code/piecewise_c1_full_band_inverse_search_v4.py`, blob
  `77d497246770afb3ee839cfeaf94da32878cd9c3`.
- Candidate `../results/piecewise_v4_time_f32_augmented_pool.json`, blob
  `d21074a75db1786d7185756f3d6d2673199abbbd`.
- Exact-profile export
  `../results/piecewise_v4_time_f32_augmented_pool_certificate_input.json`,
  blob `2f09c41a5fe396054721f1b050bf9da54f80acb5`.
- Continuous search
  `../results/piecewise_v4_time_f32_continuous_source_peaks.json`, blob
  `d8c3f49f68cc5d90b90b10f67596c5dec0f12535`.
- Exact point certificate
  `../results/root_piecewise_time_f32_v4_exact_source_peak_point.json`,
  blob `5694ea3b0a2373bc3becf3e7ecfb6a2d05964a03`.

The search uses frequency32, three spatial harmonics, velocity degree8,
eight C1 physical-time pieces, radius4, normalized ellipticity[1,16],
and 256 complete Cauchy mark bands. Its target is unit time oscillation
at distance1/32. It starts from the saved v3 time profile. The extra
point source is v3's continuous-peak diagnostic; random seed911 fixes
the additional points. Exact parameters and pool hashes are in the
candidate. Thirteen completed iterations, numbered0 through12, took
1430.548241993998 seconds of measured computation.

The selected candidate reports the floating full-norm-pool estimate
M=2.933975256106521 and augmented source-pool value
H_pool=0.00000557383606471294. The legacy JSON key `fine_grid_source`
now refers to this augmented finite pool, not just the original
rectangular grid. Neither value is a continuum certificate.

## Continuous probe and exact physical point

The existing full-Cauchy continuous probe used 60000 random points,
the prescribed additional faces and time knots (84000 total), and
96 bounded local optimization starts. Its best floating inverse-source
value was 0.2538468662982467, at physical coordinates

    t=0.7389144541592746,
    x=0.023478780730223983,
    v=0.5908276220523347.

This lies in the sixth physical time piece [5/8,3/4]. The full absolute
mark integral has one sign crossing near theta=0.0419225; the floating
root calculation is used only to locate the point. Its independent
1024-node quadrature differs by about 4.8e-9 in that integral, and
gradient checks are recorded in the diagnostic. Those floating checks
are not the proof of the lower bound.

The already audited exact point wrapper then treated the displayed
decimal coordinates as exact rational numbers, used the exact C1
profile export, and applied outward 128-bit dyadic interval arithmetic.
It retained all physical Cauchy marks, subdividing their compactified
interval into25 cells, including the unresolved sign cell. It proved

    0.253846866292261292793242
       <= optimal point source
       <=0.253846866301802539199004.

The point lower bound applies to EVERY admissible row for this exact
profile. Continuity of the optimal inverse-source residual also makes
it a lower bound on the full-domain essential source supremum. The
certificate does not say that this is the global maximum, and supplies
no global source upper bound.

Thus the small augmented-pool value cannot be used to normalize this
candidate as an almost-homogeneous solution. Adding a previous peak
and thousands of random points moved the missed peak but did not
eliminate it. A future search should incorporate continuous separation
or a certified complete cover before making any uniform source claim.
The exact finite-scale example and all diagnostics are retained; none
defeats every positive Holder exponent at one fixed ellipticity tuple.
