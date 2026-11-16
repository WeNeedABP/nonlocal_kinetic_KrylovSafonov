# Review of finite stationary entropy and the explicit product benchmark

Date: 2026-11-16 UTC. Reviewer: `/root`.

Frozen sources read completely:

- FSE26 v1, `fourier_finite_group_stationary_entropy_ceiling_and_lp_diagnostic.md`,
  `b749b9e78b25ec58b216c32f9add67385df60d89`.
- PGE26 v1, `fourier_product_group_exact_stationary_entropy_benchmark.md`,
  `ec5a78a77cc9704bf92bef2fcf3d60bcb60d16f6`.
- SSC26 review, `fourier_review_stationary_shell_path_closure_and_entropy_scope.md`,
  `5bc391e6cee4e8eeaf019791f1f44183c1261e77`.

Verdict: **NO_GAP_FOUND in the exact FSE/PGE theorems and the new stationary
entropy consequence SSC5.** The numerical LP sweep is not a premise and
is not certified as a global entropy maximum. Root did not repeat every
inherited IM/GSF/GSL construction in this review; their actual circle-law
closure has the separately written reconstruction SSC26.

## FSE and the circle stationary consequence

For a stationary row law pi, convolution with the symmetric reference
kernel produces rho_h and a posterior coefficient A_h satisfying the
convolved stationary equation. Original increment evenness is retained
in each physical mark. The full latent pair is k_h(x-Y), with the SAME
q(Y,z) at both observation outputs. LMS26 therefore gives

    0 >= c[D(rho_h)-theta D(k_h)].

Integrating the reference entropy derivative from h to infinity is
legitimate on an irreducible finite group: both densities tend to Haar
and their limiting entropies are zero. Thus Ent_H(rho_h)<=theta Ent_H(k_h),
and continuity at h=0 gives Ent_H rho<=theta log|G|. This also handles
lambda=Lambda correctly. A stationary theorem is being proved here,
not inferred from the finite optimization.

The same argument proves SSC5 on the circle at every positive h.
The smoothed kernel is positive and smooth on a compact group, and
its full stable paired generator is integrable. Translation invariance
again identifies the full latent dissipation. Integrating to equilibrium
has the same sign and endpoints. Consequently an existing singular
stationary component is compatible with this strict smoothed entropy
deficit; a uniform-integrability conclusion would contradict the weak
limit's singular component. The assertion remains nonkinetic and does
not identify outgoing-coordinate occupation with actual spatial
occupation.

## Exact product-group calibration

For each coordinate, p0 lambda=p1 Lambda. Product detailed balance
therefore gives exactly the invariant law in PGE1, independently of
the positive reference rates. The support generates the finite group,
so ordinary finite-state irreducibility gives uniqueness. Evenness is
automatic for the self-inverse coordinate increments.

Entropy adds over the coordinates, yielding eta(r) log N. Differentiating
the numerator or expanding log(1+/-r) gives

    eta(r)/r^2=(1/log2) sum_{k>=1}
                         r^(2k-2)/[(2k)(2k-1)].

The positive series increases from 1/(2log2) to 1, proving the claimed
two-sided comparison with theta. The largest atom is p0^m, so its
exponent is 1-log(1+r)/log2. Strict concavity of
log(1+r)-r^2 log2, with zero values at both endpoints, proves that this
exponent is smaller than delta=1-r^2 for every nontrivial contrast.
The resulting failure of a uniform same-exponent cell bound is exact.

The reference geometry is a product group and its dimension grows.
This is not a fixed-dimensional Euclidean stable construction, a
continuous spatial small-ball theorem, or a target counterexample.
The sources keep these distinctions explicit.
