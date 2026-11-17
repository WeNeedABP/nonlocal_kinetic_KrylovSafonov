# Independent audit of the bounded-slope native clock gate

Date: 2026-11-17 UTC. Auditor: `/root/material_time`.
Identifier: **ABSC28**, version 1.
Verdict: **NO_GAP_FOUND in the stated conditional reduction.**

Audited source: `../notes/receiving_bounded_slope_native_integrable_clock_gate.md`,
BSC28 v1, exact blob `3495e4ed5b58307b5464441ac178d7af788392e2`.
The source was read completely. The actual native stopping, fine-face,
horizon-integration and receiver conventions were checked against the
GEC27, SGC27 and GRD27 versions identified below. This audit does not
construct the entropy family required by BSC28.

## 1. First variations and the true removal measure

For `R(a,b)=(a+b) phi(b/(a+b))`, direct differentiation gives

    R_0=phi-u phi',       R_1=phi+(1-u)phi'.

The tangent-line inequalities at the two zero endpoints give
`R_0,R_1>=0`. Also `dR_0/du=-u phi''>=0` and
`dR_1/du=(1-u)phi''<=0`. Their largest endpoint values are
`-phi'(1-)` and `phi'(0+)`, so both are at most the same slope cap S.
These bounds do not depend on a posterior denominator or on the
relation between ordinary and receiving posteriors.

For a nonatomic removal, integrate these actual ordinary first
variations against the two Gaussian-convolved colored receiver
measures. The resulting debit is at most S times the removed mass.
For an atom, integrate the same bound along the actual decreasing
density segment. This remains valid if one entire color is removed
or the remaining total mass vanishes. Concavity and homogeneity give
the continuous extension of R to those boundary cases. Thus neither
using the terminal posterior in place of the segment nor discarding
a receiving overshoot is needed.

The physical source must retain all receiving gains before this sink
is subtracted. BSC2 explicitly assumes that complete source inequality;
BSC6 then subtracts the true receiver cost. In particular this is not
the invalid inference that a killed conservative current retains its
complete receiving reserve at no charge.

At fixed alpha and a positive covariance floor, each first variation
is bounded by S_alpha. Convolution with the Gaussian gives bounded
first and second derivatives, with constants allowed to depend on
that fixed floor and S_alpha. The even generator is therefore
dominated by a constant times `min(|w|^2,1)`, which is integrable
against the full stable measure for every 0<sigma<2. This verifies
the claimed full-tail and small-mark legality for the physical and
receiver terms. The entropy chain rule for the copy derivative is
an explicit hypothesis of BSC28, not an unproved consequence of
bounded slopes alone.

## 2. Fine face and coarse face

The tangent bound from either endpoint gives

    phi(u)<=S min(u,1-u)<=2S u(1-u).

The GEC27 native Brier fine face can thus be multiplied by 2S.
All entropy parameters and alpha are fixed before the classical
index j tends to infinity, so `S_alpha o_j(1)` remains `o_j(1)`
at that stage. No positive axis baseline is present.

For the coarse face, the original compact color cores survive the
small initial removals and retain structural positive masses. The
fixed upper and lower covariance-amplitude bounds make both
Gaussian-convolved colors uniformly positive and their total
uniformly bounded on one fixed output ball. Its posterior therefore
stays in some fixed compact interval `[eta_0,1-eta_0]`.

Even if this interval is larger than the particular interval used
in BSC28's first hypothesis, there is no missing assumption: that
hypothesis gives `phi(1/2)>=c_*`, and concavity from the zero endpoints
gives `phi(u)>=2 c_* min(u,1-u)` everywhere. Hence the same output
ball still gives a structural positive entropy lower bound. The
stated posterior interval is understood to be nonempty and inside
(0,1), as in the source's intended hypothesis.

This lower bound does not use a continuity modulus proportional to
S_alpha. A covariance amplitude allowed to degenerate with alpha
would invalidate the present argument; BSC2 expressly excludes it.

## 3. Integrating factor, atoms, and logarithmic parameters

From `dE>=-gamma E/(T-s) ds-S dK`, multiplication by
`(T-s)^(-gamma)` gives the nondecreasing lower comparison after
adding the weighted removal measure. Integrating from zero to
`T-r_f`, then rearranging, yields

    T^(-gamma) E(0,T)
       <= r_f^(-gamma) E(T-r_f,T)
          +S integral_(0,T-r_f] (T-v)^(-gamma) dK(v).

For the SAME K at every T, Tonelli and `gamma<=gamma_*<1` give

    integral_(T_a)^(T_b) integral_(0,T-r_f]
        (T-v)^(-gamma) dK(v) dT
       <=C(H,gamma_*) K((0,H]).

No density in time is required for K. Initial gray removals belong
to the initial alive law; they are not lost from this formula or
silently treated as a positive-time density. The source also retains
the paid initial-wrong/direct-flip removals and fixed-alpha box error.

For `L=log(1/alpha)`, `delta=alpha log L`, `R_f=L^(-K_f)` and
`r_f=R_f^sigma`, the inherited true-stop mass bound is
`limsup_j K_j<=C/log L`. The two surviving errors are therefore

    C alpha S_alpha L^(sigma K_f gamma_*)
      +C S_alpha/log L.

They tend to zero under exactly BSC3. All exponents and gamma_* are
fixed structural quantities. There is no extra `log(1/r_f)` because
the horizon weight is integrable uniformly below exponent one.
The order is first j to infinity at fixed alpha and fixed entropy,
then alpha to zero. No uniform-in-alpha classical approximation is
assumed.

For the proposed slope schedule, `M^2=a log log L` implies
`S<=C(log L)^(a(1-p))`. If `a(1-p)<1`, the second error vanishes;
the factor alpha in the first error dominates every fixed power of
L and log L. The bookkeeping therefore works conditional on the
complete integrable current clock.

## 4. Scope of the unproved current and posterior stopping

Writing `e=u phi'/phi`, differentiation gives exactly

    -u^2 phi''/phi=e(1-e)-u e'.

At a downward crossing through e=1/2 this is at least 1/4.
Consequently an assertion of a uniformly small current clock cannot
be inferred from the small terminal power or the long logarithmic
ramp. BSC28 correctly states the complete-clock property as an
unresolved hypothesis, and its final section does not equate
observation-dependent survival with a fresh independent Gaussian
copy. The possible selection/refit cost is explicitly retained as
a separate obligation.

Thus BSC28 supplies a sufficient native theorem with a clear unpaid
premise. It does not prove the target, does not prove that the suggested
slow-ramp family satisfies the premise, and does not bypass native
temporal constraints by an all-prior assertion.

## Supporting versions checked

- GEC27 v1: `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`, in
  `../../2026-11-17-morning-continuation/notes/audit_pressure_gaussian_exact_score_clock_and_averaged_gray_exits.md`.
- SGC27 v2: `c7d805706ca3e8d5ef6f011b11ea43845c3a13bf`, in
  `../../2026-11-17-morning-continuation/notes/audit_pressure_gaussian_joint_cutoff_clock_and_small_gray_gate.md`.
- GRD27 v1: `c8bc647796d48f2f3ba0612e2eca07560d3cfd91`, in
  `../../2026-11-17-morning-continuation/notes/audit_pressure_gray_receiving_posterior_refit_and_denominator_gate.md`.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
