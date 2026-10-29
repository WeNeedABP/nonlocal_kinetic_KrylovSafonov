# Independent audit of the exact stable concentration-clock countertest

Date: 2026-10-29. Reviewer: `/root/coupling`.

**Verdict: NO_GAP_FOUND in the stated composition.** This audit does
not cover the separate product-start strengthening, and does not
assert failure of the exact Holder estimate.

## ASC1. Frozen inputs and review scope

Candidate read in full:

- `root_stable_concentration_clock_countertest.md`, Git blob
  `c05a0d2b85664f2e27d80967b8ed46dfe43be87e`.

The exact realization source was reread in full for this review:

- `root_nonlocal_subsolution_realization.md`, Git blob
  `e0d60aaaa37b3b0b3fa403748f12b392847bdce1`, especially NSR2.

Other exact inputs already read and reconstructed in this window:

- NSA `292227a25792001eea041490b653049cc5182ca5`;
- NTP `d1211bfccf13ce382aa6177521c0f0328aa5de91`, independently
  audited by this reviewer in
  `coupling_audit_trace_nonlocal_tempering.md`;
- NSH `b4e632ad4d44aa79df0b848454f879555fac5855`, independently
  audited in `coupling_audit_near_two_superharmonic_hitting.md`,
  blob `c0165a639461de16e9b5c780be168127aaf825fe`;
- OCE `ed96e8b17678d4240d2f3aaf8c3507948005dcd3` and PCC
  `4af8c18e370aa9efa79149d34116546cb4009f0b`.

This is a composition audit of the specified proven interfaces,
including their coefficient identities and pathwise clock versions.
It does not re-audit the published superposition theorem used by NSR.

## ASC2. One fixed nonlocal coefficient and a finite density law

One can fix sigma<2 sufficiently close to two to satisfy NSA, NTP
and NSH simultaneously, retaining gamma=11/4 and eta=3/8. At that
fixed order the physical kernel bounds (2-sigma)a_* and
(2-sigma)a^* are strictly positive and finite.

NTP's probability q obeys the exact bounded-potential identity
A_sigma* q=Bq and integral Bq=0. NSR2 therefore applies with the
same coefficient, not merely the relaxed scalar class of NSR3.
Its bounded inverse-survival martingale construction preserves all
physical jumps and gives the asserted two-sided marginal bounds.
The bound from above proves absolute continuity of every phase
marginal and of the full phase occupation; spatial projection
then gives the required joint spatial occupation density.

Near x=0 the NTP weight is bounded below by a positive constant
(indeed uniformly over v on a fixed small spatial interval).
Thus its spatial marginal retains a lower bound by
c|x|^(-(gamma-1)/(1+sigma)). The bounded-potential domination makes
the constant uniform over the prescribed finite time horizon.

## ASC3. Hitting and the correct clock exponent

The exact coefficient used by NSR2 is also the one used in NSH's
superharmonic inequality and hitting theorem. The initial q gives
positive mass to every sufficiently small phase neighborhood.
Conditioning only on such initial information preserves the actual
martingale problem. NSH7.1 gives a uniform positive probability of
an origin hit on that event before T/2; for a strict time margin
one can apply its estimate with horizon T/4.

The OCE exponent requirement is paid with

    sigma-eta=sigma-3/8<13/8<7/4=gamma-1<1+sigma.

The last inequality follows from the chosen near-two range. The
strict inequality on the left leaves a fixed margin. NSH supplies
all the derivative, full receiving-tail and origin-positivity
hypotheses of OCE. Consequently the spatial-power clock explodes
immediately after the stopping-time origin hit. The proof only
uses optional sampling after that hit; it does not condition on
the future hit event and then reuse its original compensator.

## ASC4. Density versions along paths and Gaussian clocks

The lower bound rho>=c_T f holds dt dx-almost everywhere. Its
exceptional set has zero actual spatial occupation because that
occupation has density rho. Fubini therefore makes the inequality
valid along almost every actual path for almost every physical
time. It may be restricted to the positive-probability hit event
after this null set is removed. This justifies the self-density
clock divergence without selecting a special density version on
the singular point.

For Gaussian clocks no such density-version step is needed. The
one-time measure domination gives

    (law(X_t)*phi_epsilon)(x)>=c_T(f*phi_epsilon)(x)

pointwise. The chosen f is continuous away from zero and locally
integrable, with an integrable singular power. Its Gaussian
convolutions converge to f away from zero and tend to infinity
at zero. Fatou along each path with the exploding f clock proves
the divergent liminf for every deterministic sequence of blur
scales tending to zero. A fixed exceptional endpoint time has no
effect on this time integral.

## ASC5. Exact implication

SCC supplies one original actual full-stable law with the exact
autonomous scalar coefficient, two-sided absolutely continuous
marginals, and pathwise clock divergence on a positive-probability
event. This is stronger than an infinite mean clock or failure of
an unweighted L2 estimate. It refutes generic finiteness of PCC's
extra clock premises; it does not refute the conditional rank
criterion itself.

The initial law is not asserted to have a product factorization.
No immutable spatial tag, vanishing nearbinary color energy, or
classical sharp failure family is supplied. Those limitations are
essential to the stated research interpretation and are retained.
