# Independent audit: uniform periodic-shape degree floor

Date: 3 November 2026. Reviewer: `/root/counterexample`.

CLAIM_UNDER_REVIEW: UPD1--10 and the stated bounded-period radial
power-profile scope in `root_uniform_periodic_shape_degree_floor.md`.

CANDIDATE_VERSION: frozen Git blob
`d95f58a5f56bb4957548c0ca8de47575e15177dc`.

VERDICT: **NO_GAP_FOUND** in the stated scope.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete frozen source;
independently reconstructed the exact source radii, both full receiver
increments, stable radial Jacobian, favorable curvature bound,
complementary-period lower estimate, ellipticity signs, essential-source
extension, and quantifier order. This is a written mathematical audit,
not formal verification. No stochastic theorem or external source is
needed for this proof.

## 1. The two sources and all actual receiving values

At v=0, choosing
`|x|^2=rho^(2q)-r^(2q)` realizes every radius rho>=r. Hence one
logarithmic period is attained within rho in [r,e^L r], and both
extreme phases occur at actual interior points when r is sufficiently
small. Their spatial size O(r^q) is uniform over the stated period
range. Both material derivatives vanish there, because the profile
is stationary and v=0; no claim about grad_x f being zero is needed.

For w=rho y, substitution into the complete regularized kinetic radius
gives exactly

    rho_r(x,w)/rho=[1-a^(2q)+(a^2+|y|^2)^q]^(1/(2q)),
    a=r/rho.

Both receivers agree at zero velocity, so positive and negative parts
of the ordinary increment are precisely those of the half centered
second increment. The cutoff bounds in UPD6 are valid for either sign:
at a +1 departure a positive increment is at most Phi_a^p-1; at a -1
departure a negative increment has magnitude at most Phi_a^p-1. The
receiver cutoff in [0,1] cannot violate either inequality, even when
the receiving phase is negative.

## 2. Uniform favorable mass and exact Jacobian

For |y|<=1,

    (a^2+|y|^2)^q-a^(2q)<=C_q|y|^2

uniformly in 0<=a<=1. Taking the 1/(2q) power after adding one gives
Phi_a-1<=C_q|y|^2. At infinity Phi_a<=C_q(1+|y|). Thus
`Phi_a^p-1<=p log(Phi_a)Phi_a^p0` supplies the precise O(p) bound,
with near-zero radial majorant r^(1-sigma) and far-tail majorant
`(1+log r)r^(p0-sigma-1)`. They are integrable because sigma<2 and
p0<sigma. This estimate is independent of all derivatives of chi.

Writing B=e^(2q tau)-1+a^(2q) gives
`|y|^2=B^(1/q)-a^2` and

    d|y|/d tau=e^(2q tau)B^(1/q-1)/|y|.

Multiplication by the polar stable radial weight |y|^(-1-sigma)
gives UPD7 exactly. In particular there is no missing q or angular
factor. The resulting W_a is positive and continuous on the compact
rectangle a in [0,1], tau in [1,1+L1], so its positive lower bound
is justified even if the regularization ratio a tends to zero.

## 3. Complementary period integral and error signs

For c in [-1,1] and z>=0,

    [1-e^z c]_+ >= 1-c-(e^z-1),
    [1+e^z c]_+ >= 1+c-(e^z-1).

The leading terms 1-c and 1+c are nonnegative, so they can be
multiplied by the uniform lower bound on W_a. The two adverse
curvature errors retain their actual W_a weights and are each
bounded by the already proved favorable-gain integral O(p).

Each leading term is integrated over one full period, with its own
source phase. Periodicity makes those two integrals complementary:
their sum is 2L. This is valid even if the max/min sets have measure
zero, their widths shrink, or the derivatives of chi diverge along
the family. L>=L0 then gives a structural lower bound after reducing
p0. All receiving marks used in this compact tau window are inside
the genuine cutoff-one set at sufficiently small r, uniformly in chi.

## 4. PDE signs, essential source norm, and quantifiers

At the positive extreme, the actual generator is at most
`A rho_+^(p-sigma)(Lambda P_+-lambda N_+)`. Its value is -h,
which is bounded below by -H in the continuous extremal sense.
This yields the first inequality in UPD10 with its stated sign.
At the negative extreme the generator is at least
`A rho_-^(p-sigma)(lambda P_--Lambda N_-)` and is bounded above
by H. This yields the second inequality in UPD10. Adding them gives
UPD1; the factor rho^(sigma-p)<=e^(sigma L1)r^(sigma-p) is correct
because 0<p<sigma.

Using an essential H at two points is legitimate here. For each
fixed r and each fixed C2 shape, the extremal operators of the full
bounded smooth profile are continuous: a local second derivative
majorizes small marks and the complete bounded exterior majorizes
large marks. The material derivative is continuous. The extremal
inequalities holding almost everywhere therefore hold everywhere.
There is no uniform-in-shape continuity assumption in that step.

The fixed-p limit r->0 is taken only after the pointwise estimate has
been proved uniformly in chi. Allowing chi to vary with r does not
change any constant. Allowing the amplitude A to vary does change the
meaning of bounded forcing, and the source correctly keeps H/A in its
quantitative conclusion. No claim of a full target theorem or a
fixed-tuple counterexample is made.

## 5. Optional strengthening identified during review

The positive lower period bound L0 is not necessary for this method.
This is a strengthening, not a gap in the frozen claim. If 0<L<=L1,
choose the integer m=ceil(1/L) and T=mL. Then

    1<=T<1+L<=1+L1.

Integrate the complementary leading terms over [1,1+T], which
contains m full periods. Their sum is exactly 2T>=2. Replace UPD8
by the positive lower bound on the fixed compact interval
tau in [1,2+L1]. The same proof then gives constants depending only
on the upper period bound L1. The two actual source phases still
lie in [r,e^L r], so all source and cutoff geometry remains uniform.

This modification should be separately recorded if adopted. It does
not cover periods tending to infinity, or nonperiodic profiles.

## Audit conclusion

The frozen UPD estimate is sound and stronger in scope than a fixed
smooth-shape obstruction: it controls arbitrary changing C2 periodic
shapes with no derivative-size bounds. Together with FPL it identifies
the matching order 1/p of necessary and sufficient contrast within
the stated radial periodic power-profile class. The unrestricted
kinetic regularity target remains unresolved.
