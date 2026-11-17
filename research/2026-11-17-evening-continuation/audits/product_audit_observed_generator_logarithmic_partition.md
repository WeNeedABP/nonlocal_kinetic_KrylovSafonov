# Independent audit of the logarithmic mark partition

Date: 2026-11-17 UTC. Reviewer: `/root/product_current`.
CANDIDATE_VERSION: OGQ28 v2,
`notes/root_observed_generator_logarithmic_mark_partition.md`,
blob `145d6b46de510e0bc0c8dd5dad341936d9149aab`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by
another active agent; no numerical or formal-proof certificate.
VERDICT: **NO_GAP_FOUND in the observed-generator theorem and corrected
endpoint-only calibration.**

## Scope checked

I read all of v1, reconstructed its Gaussian translation/cell cancellation,
radial integrals, count, time integration and endpoint powers, and requested
one granularity correction in its endpoint calibration. I then read v2's
changed section and verified the new source hash. The generator proof was
unchanged. No approximation of the actual classical equation, new-law
construction, unbounded-gradient pairing, or target closure is certified.

## Gaussian estimates and fixed partition

Whitening C makes each translation Lw have norm at most kappa|w|.
The paired Gaussian difference is O(min(kappa^2|w|^2,1)) in L1.
Its mark derivative has both the first-derivative bound Ckappa and,
after using its cancellation at zero, the bound Ckappa^2|w|. Integrating
along the segment between marks gives both OGQ7 bounds. Evenness permits
the representative a or -a without changing its paired operator.
Thus the relative-cell error is exactly bounded by
`C min(epsilon u^2,epsilon u,1)`, u=kappa|w|.

The three radial intervals (0,1), (1,1/epsilon), and (1/epsilon,infinity)
give respectively epsilon/(2-sigma),
`epsilon int_1^(1/epsilon) u^(-sigma)du`, and epsilon^sigma/sigma.
These reconstruct all three cases of rho_sigma, with the declared
fixed-sigma constants. The bound is uniform in Gaussian anisotropy
and in the prior translation; it has no coefficient regularity premise.

The small radius r=tau^(1/(2-sigma))/kappa_1 yields
`kappa^2 r^(2-sigma)<=tau kappa^sigma` throughout the family.
The large radius R=tau^(-1/sigma)/kappa_0 yields
`R^(-sigma)<=tau kappa^sigma`. Radial ratio 1+c epsilon needs
O(epsilon^(-1)[1+log(R/r)]) shells; a projective angular partition
needs O(epsilon^(-(d-1))) cells. This proves the stated count, including
d=1. Null-boundary pieces can be assigned measurably without changing
positive finite cell masses.

## Most fragile step reconstructed: exact sender-cell cancellation

For each latent sender separately, the label q_j is the exact nu-cell
average. Therefore int_Ej(q-q_j)nu=0 before any colored-law or history
average. Subtracting the paired Gaussian generator at the representative
is an exact algebraic identity, OGQ12. It does not assert q is nearly
constant or substitute an atomic jump law. The Gaussian difference then
supplies the small factor after L1 integration. This remains valid for
each nonnegative original-color prior, and for retained history, because
the cancellation occurs before those integrations.

The complementary small and large pieces are genuine signed errors,
not discarded physical tails. Their displayed bounds pay both. The
explicit finite factor b=(lambda,q_1,...,q_N), c=(cell indicators)
has the claimed norms and is only a factorization of q_hat.

## Time integration and corrected endpoint granularity

With one partition fixed over the entire declared positive-floor family,
q_j may vary with actual physical time/history but does not acquire an
observation-parameter derivative. The same-law observed equation has the
literal source A^q mu-A^q_hat mu; integrating the pointwise L1 bound gives
OGQ13. The actual law stays q. The kinetic kappa^sigma integral is the
already reconstructed logarithm, so choosing polynomial epsilon in the
maximal log width Z gives vanishing L1 source and polynomial cell count.
The asymptotic choice is read for sufficiently large Z to meet the stated
epsilon,tau<=1/8 range.

I flagged that v1 used a rank built at maximal width Z alongside a fine
risk at width z without explicitly relating z and Z. V2 now states the
actual mixed factor `Z^[m(1+r0 d)] z^(-k/2)` and restricts the simpler
k-condition to z>=cZ. It explicitly excludes claiming that condition
uniformly over SFF's broader log-uniform interval. This fully repairs
that narrow endpoint issue; the main generator theorem was unaffected.

The remaining limitations are accurately retained: an L1 error cannot be
paired for free with a singular sublinear posterior derivative; the finite
rank still grows; no classical W_j derivative bound is created; and a
product covariance/current theorem needs its own physical/source ledger.
No further repair is requested at these bytes.
