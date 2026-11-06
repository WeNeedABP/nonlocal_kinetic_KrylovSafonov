# Independent audit of the nonlocal semiconcave residual lemma

Audited source: `semiconcave_nonlocal_positive_residual_20261026b.md`, Git
`594a4db14327feba93ed9ff74de82388c22f8c84` (SNR).
Verdict: **NO GAP FOUND** in the stated fixed-order approximation result.
The reverse-Fatou strategy and whole-velocity requirement were suggested
by this reviewer; the complete source, including its independent Hessian-
measure proof, was reconstructed.

## SNA1. The two convergence proofs

At an Alexandrov point, every centered velocity second difference is
`O(|w|^2)` as w tends to zero. The actual centered integral is therefore
absolutely finite for each fixed order below two. Shrinking a patched
quadratic lower test gives the a.e. inequality for the actual function.
The concave-cusp example correctly distinguishes an exceptional infinite
negative value from local integrability of the operator.

Mollifications have a uniform upper second-difference bound
`C|w|^2` locally, and boundedness controls their tails. These dominate the
extremal integrands **from above**, which is exactly what reverse Fatou
needs. Ordinary convergence of first derivatives at a.e. point and the
supersolution inequality then give a positive residual tending to zero
a.e. Its uniform upper bound yields convergence in every finite Lp.
Neither absolute domination of all negative terms nor full Hessian Lp
convergence is assumed.

The second proof is also valid. The distributional second-difference
identity, integrated over a compact set, costs `|w|^2` times the Hessian
measure variation on a slightly larger compact set. This estimate holds
uniformly for mollifications. The extremal scalar integrand is
Lambda-Lipschitz, so dominated convergence in w proves strong local L1
operator convergence. This is a stronger fixed-order conclusion, but
its rate is not asserted uniform as the order approaches two.

## SNA2. Whole-velocity inf convolution

The restricted shift set is fixed, whereas minimizing endpoints are not
confined to a velocity ball. Bounded nonnegative data and the zero-shift
competitor force all near-minimizers into the interior of that shift set
for sufficiently small epsilon. At core basepoints their endpoints lie
in the continuous equation region, so an actual minimizer exists there.

For all velocity increments, the same minimizing left shift remains an
admissible competitor: its time and spatial image are independent of
the increment. Equality at the center and the global off-center
inequality give the required nonlocal lower supersolution property.
No PDE or continuity of the original exterior data is used.

At arbitrary exterior basepoints an attained minimum is unnecessary.
Freeze an arbitrarily close minimizing endpoint and vary the basepoint;
interiority of the corresponding shifts permits the comparison. Uniform
first-derivative and Hessian bounds for the penalty on local compact
pairs give Lipschitz continuity and semiconcavity of the envelope. This
also establishes its measurability without appealing to a possibly
non-Borel raw infimum theorem. Thus subsequent whole-velocity
mollification has the continuity and boundedness it needs.

## SNA3. Optional smooth selection and remaining scope

The source's Borel increment-even selector exactly realizes the lower
extremal. If smooth dependence on phase is desired for a process
construction, an additional approximation is available. Put
`chi(w)=|w|^2/(1+|w|^2)` and, for `tau>0`, replace that selector by

\[
 k_\tau(z,w)=\lambda+\frac{\Lambda-\lambda}{2}
 \left[1-\frac{\delta_w^2U_\delta(z)}
 {\sqrt{(\delta_w^2U_\delta(z))^2+\tau^2\chi(w)^2}}\right],
 \qquad w\ne0.
\]

It remains even and between lambda and Lambda, and is smooth in phase
when U_delta is smooth. Eigenvalue-style scalar calculation gives

\[
 0\le k_\tau(z,w)\delta_w^2U_\delta(z)
       -F(\delta_w^2U_\delta(z))
 \le \tfrac12(\Lambda-\lambda)\tau\chi(w).
\]

The integrated error is `O(tau)` because chi has quadratic behavior at
zero and is bounded at infinity. This bound is uniform for orders in
`[sigma_*,2)` after including the normalization `(2-sigma)`. On compact
phase sets its phase derivatives are bounded uniformly over w: near
zero divide the smooth centered difference by chi, and use Taylor's
formula; for large increments use bounded derivatives of a mollified
bounded function. This optional selection does not produce a uniform
occupation estimate.

The residual is small in finite Lp and generally not in L-infinity.
Therefore it cannot be discarded along arbitrary admissible nonlocal
paths without a separate coefficient-uniform occupation or equivalent
one-sided estimate. The classical two-sided near-local Holder theorem
does not establish that premise. The source correctly leaves this as
an unresolved mathematical obligation rather than claiming a nonlocal
viscosity weak Harnack theorem.
