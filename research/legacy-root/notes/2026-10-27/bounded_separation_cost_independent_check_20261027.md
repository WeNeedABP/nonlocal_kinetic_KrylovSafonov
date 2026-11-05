# Independent check of the bounded separation-cost extension

Date: 2026-10-27. Reviewer: `/root/recover_obstruction/audit_bounded_extension`.
Provenance: `/root/recover_obstruction` proposed replacing the properness
condition in QST by a positive outer-cost floor and vanishing cost at the
origin. The reviewer read QST and SCF completely and reconstructed this
extension before seeing a completed writeup by the proposer.

Final source subsequently read in full:
`bounded_separation_cost_obstruction_20261027.md`, Git blob
`29c446d245c8f4543965dff92ca67e6746224cdf` (BSC). Its statement,
parameter order, finite-selector interface, cap and stopping events
agree with the independent reconstruction below. No correction was
required on reading that final source.

Inputs reviewed: `qualitative_signed_truncation_proper_cost_20261026b.md`,
Git blob `1a622736c88f555a70c43ee4dca62766feb2fc0c` (QST), and
`stable_corrected_barrier_finite_cutoff_interface_20261026b.md`,
Git blob `783f55d03b459b02dde3dcaebe1b2bd82d4bd86c` (SCF).
This report checks the extension using those established inputs; it does
not replace their separately recorded audits of the singular barrier.

Verdict: **NO_GAP_FOUND for the precise extension below.** The conclusion
is a high-contrast coupling-cost obstruction, not a counterexample to
the original kinetic Holder estimate.

## Statement checked

Fix the scalar order and sufficiently unequal constant marginals of QST2.
Write `rho=|Y|^(1/(1+sigma))+|W|`. Suppose G satisfies QST1: global
continuity, locally continuous `C1_Y C2_W` derivatives off the origin,
and `|G|<=C(1+rho^beta)` for some `0<beta<sigma`. In place of properness,
assume

    G>=0, G(0)=0,
    a_R:=inf_(rho>=R) G>0 for some finite R>0.

Then it is impossible that at every off-origin state

    inf_Pi [W G_Y+J_Pi G]<=0,

where all original joint measures with the two prescribed constant
marginals are admitted, with original coordinate compensation. Neither
measurable full-plan selection nor attainment is assumed.

## Reconstructed parameter order and contradiction

Fix the R in the hypothesis first. By continuity at the origin, choose
one nonzero start z0 with `rho0<R` and `G(z0)<=a_R/8`. Keep this start
fixed throughout the subsequent inner-radius limit. No lower comparison
for G near the origin, and no homogeneity, is required.

The unequal-tail hazard of QST3 supplies `kappa>0`, independent of the
control and small cutoff. Choose one finite T with
`exp(-kappa R^(-sigma)T)<=1/4`. Next fix `d>0` so small that
`2dT<=a_R/8`. All these choices precede the choice of inner radius ell.

For each `0<ell<rho0`, QST2's qualitative action convergence is uniform
over all joint plans on the fixed annulus. Pointwise full-plan
near-minimizers therefore give finite-plan objectives at most d after
choosing the cutoff sufficiently small. SCF4's countable dense family
of couplings of the fixed padded marginals then gives a Borel finite
policy with objective at most 2d. The spare d handles nonattainment and
density approximation. The selected cutoff may depend on ell and can
simultaneously be made small enough for the singular-barrier estimate.

Choose a cap B greater than both a_R and the maximum of G on the compact
ball `rho<=R`. Before the geometric stop, capped G equals G with the
same derivatives; receiving capping only decreases its action. Every
outer landing, including a velocity overshoot, retains cost at least
a_R. Finite-flight Dynkin therefore bounds the probability of outer
exit strictly before the inner stop and T by

    [G(z0)+2dT]/a_R<=1/4.

The hazard bounds the probability of no geometric stop strictly before
T by 1/4. Here the left limit of `P(t<tau_g)` is `P(T<=tau_g)`, so any
continuous geometric exit exactly at T is included among time failures.
Inner and outer stops cannot coincide because `ell<R`. Thus the
probability of inner entry before outer exit and strictly before T is
at least 1/2.

SCF's same actual finite policy instead gives an upper bound
`C(ell/rho0)^p`, with rho0 fixed and p>0. Sending ell to zero is a
contradiction. No limiting rough coupled process is involved.

## Scope and examples

This includes bounded continuous separation costs comparable to
`min(rho^gamma,1)`, provided they have the stated off-origin smoothness.
The growth condition is automatic for bounded G, with any selected
positive beta below sigma. Positivity away from zero alone is not
enough: a uniform positive infimum outside some finite radius is the
precise assumption that pays arbitrarily large exit overshoots.

The argument does not exclude bounded costs that fall back toward zero
at infinity, costs carrying an additional time or memory variable, or
local comparisons that do not assume the global optimized inequality.
It supplies no irregular classical solution and does not refute the
repository's exact target.
