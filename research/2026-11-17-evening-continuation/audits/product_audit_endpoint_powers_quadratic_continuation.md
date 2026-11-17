# Independent audit of EQT28 v1

Date: 2026-11-17 UTC. Auditor: `/root/product_current`.
Source: `notes/receiving_endpoint_powers_with_quadratic_continuation.md`,
blob `c684a95b39398b361f545001e32f50c3ea6afc6c`.

**Verdict: NO_GAP_FOUND in the amplitude, native moment, and static-face
claims.** The evolving-weight Fisher reserve is explicitly unproved.

The piecewise amplitude is convex and C^1 for k>=4: its derivatives
agree at zero and one, and the derivative is locally Lipschitz. Since
the amplitude is nonnegative, its square is convex. Expanding the
square gives the exact convex birth inequality in EQT4, including true
overshoots. On either exterior side only one endpoint weight is
nonzero and its value is exactly `(1+k O/2)^2`; on the interior the
two powers sum to at most one. This verifies EQT3 without a tail
truncation or a renormalization of the colored measures.

For k=ceil(K/alpha), the stated first and second native overshoot
moments give a total colored mass bounded by C(1+K+K^2). A second
moment suffices, so the forbidden k-th raw stable moment is not used.
At a true box exit the growth is bounded by a fixed multiple of
`1+k^2|W_j|^2`; the existing exponent `2alpha-beta<0` is therefore
the relevant box condition, at fixed alpha and k. The source correctly
retains the classical and box limits before any new small-parameter
limit.

Convex Jensen applied conditional only on each original initial color
gives the coarse mass lower bound `(1-C alpha)^k`, which is bounded
below by `exp(-C'K)` for small alpha. Its original compact phase
support and the total-mass upper bound give a positive coarse Gaussian
entropy face. No lower bound independent of K is asserted. The sum of
convex births is bounded using the final weighted mass after removing
the raw drift; it is O(K+K^2), not claimed to vanish. The fixed-fence
procedure is necessary: the bare fact `g_j->0` cannot be multiplied by
an uncontrolled derivative on an expanding phase region.

For the fine face, gray values carry at most `2 exp(-k delta)` total
weight. In either endpoint band the wrong color is at most `delta^k`,
which is no larger than `(1-delta)^k` when delta<=1/2. Outside [0,1]
the wrong endpoint color is exactly absent. Thus the nearest-good-set
classifier gives the displayed Brier risk against the actual weighted
colors. Its Gaussian error is bounded by their total mass times the
ordinary Gaussian tail, and the frozen-after-box population contributes
its actual weighted mass. The entropy inequality
`E_p<=m^(1-p)B_endpoint^p` is Jensen under the normalized total
observation density. Every normalization factor is accounted for.

With delta=alpha log L, k delta=K log L+o(1). Choosing the Gaussian
width exponent above the structural good-set-gap exponent makes its
tail smaller than every fixed power of L, so the static entropy is
indeed at most C_K L^(-Kp). The conditional comparison with a multiplier
L^(C p) requires the complete current's coefficient C to be known
before choosing K, or requires an explicit gate K>C(K) if that
coefficient itself depends on K. The note does not claim such a
current or assume this gate is already satisfied.

Finally, the local Schur warning is correct. The quadratic form
`sum a_i[delta_i^2-2xi_i delta_i+(1-1/k)xi_i^2]` has minimum
`-sum a_i delta_i^2/(k-1)`. Hence spending convex birth can consume
the entire frozen Fisher term; the scalar convexity of the weights
alone does not establish a usable copy reserve. This diagnostic is
kept separate from an actual Gaussian or full native realization.

The construction is useful because it permits arbitrarily large fixed
K without a k-th raw tail moment. It has not paid the mixed source,
proved the missing evolving-weight clock, or resolved the target.
