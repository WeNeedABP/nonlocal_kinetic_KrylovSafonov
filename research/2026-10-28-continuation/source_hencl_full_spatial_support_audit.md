# Independent audit of full spatial support in the Hencl diagnostic

Date: 2026-10-28. Auditor: /root/l1_quantile.
Result: NO_GAP_FOUND.
Audited source: source_hencl_full_spatial_support.md,
Git blob 5ef110d4bb159bc99b9436a1fe353ee1ccac2c43.
HTC was separately audited at 74f96d1165ada4c328b1a3a56380c77d5e8ce458.
HBP's BV/cadlag upgrade is supported by its separate independent audit.

The strict-spatial-monotonicity argument is valid at every time. A flat
spatial interval, propagated through the bounded cone inequalities,
would make one component constant on an open spacetime diamond. The
two-component homeomorphism is open, so this is impossible. No lower
bound on the almost-everywhere derivative is inferred.

The positive Cauchy rank profile gives continuous strictly increasing
CDFs, hence full support and no atoms at every deterministic time. The
tiled map differs boundedly from the identity. On bounded time strips,
the profile factor is bounded by C_T/(1+x^2), and the same Sobolev norm
is repeated on each unit tile. The global Lp and beta<1 moment claims
therefore follow by summation; no compact spatial support is asserted.

For HBP's expected variation, only finitely many second tile indices
can pair with each first index on a bounded physical time interval.
The active-rank interval is the corresponding unit coordinate interval
because every stage preserves each tile. Replacing the global rank
density bound by its supremum on that interval yields the convergent
Cauchy-weight sum displayed in HFS3. The identical estimate pays sup
norms as well as total variations.

Finally, strict increase of color-zero position combined with spatial
strict increase and temporal nondecrease of the color-one CDF proves
strict cross-rank increase on every interval. This uses only order,
not a trace chain rule. The source retains the essential absence of a
velocity martingale and stable production.
