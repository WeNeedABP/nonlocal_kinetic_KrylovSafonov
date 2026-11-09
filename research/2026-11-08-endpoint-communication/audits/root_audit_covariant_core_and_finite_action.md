# Independent audit of covariant core overlap and finite row action

Date: 2026-11-09. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the stated additional-hypothesis scopes.**

Exact candidates read and reconstructed:

- GRC, `../notes/common_core_galilean_row_overlap.md`,
  `ff03b2f9a8f99a6c53317aaf292426fa8a9aaa25`.
- GFE, `../notes/common_core_finite_energy_row_overlap.md`,
  `742046e5ed1249ac52aeef8bb5bf318dfb2b3a2d`.

CCA was independently reviewed at
`63e2d4351ff4dfb4124679ea362681a162dcccb6`; its source and true-exit
requirements are retained here.

## Covariant selector and actual common component

Under the additional original-row dependence k(t,x-tv,w), Fubini gives
one row satisfying the two original inequalities for almost every
velocity at almost every invariant source (t,y). Continuity of the
classical profiles extends those inequalities to all velocities in
the fixed compact boost orbit. Weighted L1 continuity of their physical
second differences and weak-star compactness pass this simultaneous
family to arbitrary (t,y). A partition of unity only in (t,y) preserves
the symmetry and the common epsilon source slack. No second difference
at fixed y replaces the required physical fixed-position difference.

On each finite jump cutoff, adding the SAME independent U to velocity
and tU to position leaves x-tv unchanged and hence leaves every proposal
acceptance unchanged. The transport identity is exact. Taking the base
law limit jointly with the independent U preserves this pathwise
covariance without requiring martingale-problem uniqueness.

The event bounding the entire base velocity path is independent of U.
Its probability follows from the actual bounded-core quadratic estimate.
On that event all boosts survive in the prescribed true source cylinder.
The conditional endpoint density is exactly the uniform-ball density
1/(|B_V|t^d), translated by the base endpoint. The stated geometric
intersection therefore gives the common SAME-TIME Lebesgue component
in GRC6--7. Inserting it into CCA19 gives the finite-height contradiction
under the fixed row symmetry, seed frame, domain and initial-mean
hypotheses. Source derivatives do not enter its constants. The chosen
positive rho remains fixed through the native limit and its exponential
height cost is retained.

The time origin is material: a row k(t,x-(t+t_c)v,w) changes the initial
position under a boost. A single initial receiving fiber does not supply
that different spatial/velocity mixture. No full interior theorem for
an arbitrarily time-shifted class follows from GRC as written.

## Finite-action likelihood and true source law

GFE starts with the covariant reference law, then changes its row to the
selected source-compatible row. The reference action bound is pathwise,
and the ratio r lies in [lambda/Lambda,Lambda/lambda]. On finite annuli,
the exact jump product factorization of L^p has compensator
int[r^p-1-p(r-1)] n. Its ratio to (r-1)^2 has the stated finite c_p;
for p=2 it equals one, and for p=-1 it equals 1/r, with supremum
Lambda/lambda. The displayed moment bounds follow from the positive
local-martingale factor and the pathwise action bound.

The logarithmic compensated integral converges in L2 and its finite
variation remainder is absolutely controlled by the same action. The
likelihood is positive. Uniform integrability from the p=2 bound gives
expectation one, also conditional on the initial sigma field, preserving
the original receiving distribution. The compensator change includes
an exit-causing jump because the alive flag is predictable and incoming.
The finite absolute drift change follows by Cauchy--Schwarz against the
core second moment; its integral vanishes by evenness. No continuous
velocity martingale is added. CCA's source ledger is rebuilt on the
changed law from its own pointwise selected inequality.

Cauchy--Schwarz under P gives P(F)>=exp[-(Lambda/lambda)A] Q(F)^2.
After adjoining an independent uniform observation time this applies
to normalized stopped occupations. A Hahn partition of their minimum
measure and a^2+b^2>=(a+b)^2/2 yield the exact common-mass bound
one half times exp[-(Lambda/lambda)A] q^2. The final unnormalized
occupation mass has the additional interval-length factor displayed
in GFE10. This is a lower common-mass result and does not assert a
pointwise density floor for the changed laws.

The sufficient |w|^gamma row remainder has finite action exactly when
2 gamma>sigma, with the stated polar-integral constant. The diagnostic
with a smooth strictly increasing a(v) is also correct: normalized
dyadic small-jump counts recover int a(V_s)ds for one path law and
int a(V_s-u)ds for its shifted counterpart. Summable Doob bounds give
almost-sure uniform convergence, and the two path functionals are
strictly different. Hence smooth source dependence alone cannot pay
this path likelihood. This says nothing about endpoint singularity
or failure of common spatial occupation.

These notes close CCA's overlap premise only under explicit covariance
or finite row-action assumptions. Neither assumption follows from the
unrestricted stable bounds, and the exact target remains open.
