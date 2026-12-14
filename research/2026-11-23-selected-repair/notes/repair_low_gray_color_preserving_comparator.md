# Only low-gray color-preserving repair remains after an explicit feasible comparison

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **LCR37**.
Status: **self-reviewed exact comparator and current reduction;
independent audit requested**. The remaining low-gray current is
unestimated. No target conclusion is asserted.

## 1. Same actual law and frozen inputs

Use ACK37, `repair_complete_current_and_averaged_knapsack.md`, exact
blob `65edddc55ca7611ab0347c268f35e01bee519765`, and RGC37,
`repair_relative_gray_clock_with_retained_decision_reserve.md`, exact
blob `a2f0a7e6c755c3016a639dc9f61ec1aa20dafbeb`. These two complete
local sources were read. Their inherited NCA, NFR, RTO, PGC, CFC and
SLO sources and matching audits were also read in full.

Keep one FIXED terminal T, one classical stage and finite controlled
annulus E. The actual SLO row `q_*=a+r_*1_E` optimizes the
covariance-averaged raw objective on its actual prior mu_t, wherever
the fixed-terminal positive-part multiplier is positive. The observer
has RGC's intensity a/2 and its stated structural lower bound on R.
This note makes no individual-terminal optimality assertion for a
row instead optimized for a nontrivial combination of terminal times.

Write `D=min(f_0,f_1)`, `Q=b-a`, `m=nu/2`, and
`L_1 f=int delta_w^2 f m(dw)`. All marks outside E retain the full
constant floor a in the ACTUAL law and in every comparator.

The comparator below is only a sourcewise test of the actual
optimization. It is not declared to generate the actual prior, and no
PGC history is evaluated on a different law.

## 2. One explicit feasible residual row

At a source with active cap i, put

    d(w)=delta_w^2 f_i,
    c=C+eta-delta J_i-Yf_i-aL_1f_i,
    N_E=int_(E,d<0)|d(w)|m(dw).                            (L1)

If c>=0, set `r_c=0`. If c<0, set

    r_c(z,w)=(-c/N_E)1_(d(w)<0), w in E.                 (L2)

Feasibility of the original finite-annular constraint implies

    -Q N_E <= c.                                        (L3)

Thus c<0 implies N_E>0 and `0<-c/N_E<=Q`. In that case
`int_E r_c d dm=c`, so the active source constraint is exactly
saturated. If c>=0, the floor itself is feasible. The inactive cap
has all paired increments nonpositive and its constraint is automatic.
At a both-inactive source, choose r_c=0.

This defines one Borel even row `q_c=a+r_c1_E` satisfying BOTH
pointwise source constraints. It depends on the actual fields and
calendar source allowance, but not on a realized future covariance.
There is no zero denominator on the branch where L2 is used.

For D=0, nonnegativity of the active cap gives d>=0 on every mark;
thus N_E=0 and L3 forces c>=0. In particular the comparator never
uses an excess row at an exact zero-gray source.

## 3. Complete averaged-current comparison

At a fixed actual marginal, all material terms and the covariance-copy
term are independent of the chosen physical row. Actual raw optimality
therefore gives

    complete_current(q_*) >= complete_current(q_c)         (L4)

AFTER averaging over the independent covariance. L4 does not hold
separately at each covariance in general, and that stronger assertion
is not used. The same nonnegative fixed-terminal multiplier can be
removed on its positive region.

The pointwise source inequalities for q_c allow the exact completion
of ACK37 and the NFR/RGC comparison. Although q_c is not the actual
law's generator, this instantaneous use of its source inequality is
valid: it is a comparator inside L4 on the unchanged actual prior.
No Dynkin formula for q_c is invoked.

Split

    r_low=r_c 1_(D<H/2),
    r_high=r_c 1_(D>=H/2).                                (L5)

For a fixed covariance let J_frozen(r) be RGC's full frozen-source
L_0 current, and let P_Gamma be its shifted same-prior decision
reserve. The exact proof of RGC sections 2--4 gives

    complete_current(q_c)
       >= (a/4)P_Gamma+J_frozen(r_low)+J_frozen(r_high),     (L6)

with the nonnegative source-completion terms retained if desired.
The actual source gradients and the common future buffer occur on
both sides of the derivation; L6 is not an estimate for passive
weighted feature laws.

## 4. High-gray sources already have an R-independent H^{-1} cost

The Gaussian paired-kernel estimate in RGC is sourcewise. Applied
only to r_high it yields

    J_frozen(r_high)
      >=-C Q kappa(Gamma)^sigma
                    int_(D>=H/2) C_0,Gamma(z)mu(dz).       (L7)

Here `C_0,Gamma(z)` is the nonnegative Gaussian average of the
source's frozen-height loss L_0. Because the old decision is in
`[-B/2,B/2]` and the shifted source features are at most one,
`0<=C_0,Gamma<=2exp(B/2)`. Consequently

    J_frozen(r_high)
      >=-C_B Q kappa(Gamma)^sigma mu{D>=H/2}.              (L8)

The source set and its mass are independent of the realized clock.
CFC's inverse moment and the ACTUAL PGC law give

    E_Gamma J_frozen(r_high)
      >=-C Q (T-t)^(-1) mu{D>=H/2}
      >=-C Q [H(T-t)]^(-1) int D(t)dmu_t.                 (L9)

The last mean height is bounded by
`d_0+int_0^t(C+eta)` on the unchanged actual law. Thus this entire
high-gray contribution has an acceptable H^{-1} prefactor, with no R.
It has not been bounded by the O(R)-sized raw gauge.

## 5. Every remaining excess mark preserves the active color

At a source of r_low, there is an active i with `D=f_i<H/2`, and
the selected paired curvature is negative. Hence

    f_i(z+L_t w)+f_i(z-L_t w)<2D<H.                       (L10)

Both receiver values are nonnegative, so each is strictly below H.
By exact cap complementarity, the other cap equals H at BOTH
receivers. Thus both receiving phases have the same active color i
as the source. The common future buffer does not alter this statement
about original cap activity.

Moreover, with `D_+=D(z+L_t w)` and `D_-=D(z-L_t w)`,

    0<=D_+,D_-<2D,
    D_++D_--2D=d(w)<0.                                  (L11)

For every increasing concave differentiable function Phi on [0,H],
the full paired inequality on these selected marks is

    Phi(D_+)+Phi(D_-)-2Phi(D)
                          <=Phi'(D)d(w)<=0.              (L12)

Consequently `L_(r_low) Phi(D)<=0` in its finite-annular paired
meaning. This is only the excess generator's instantaneous property;
transport and the constant stable floor have not vanished.

In particular a measurable active-color indicator chi has zero
receiving increment on every r_low mark. This allows it to be held
fixed when interpreting THAT excess current. It does not make the
source-dependent rows equal between colors, and it does not imply
that a Gaussian-observed color entropy is nondecreasing under those
color-preserving motions.

## 6. The reduced hard obligation

Combining L4, L6 and L9 proves, on the actual fixed-terminal positive
region,

    dF/dt >= (a/4) E_Gamma P_Gamma
               +E_Gamma J_frozen(r_low)
               -C [H(T-t)]^(-1)
                           [d_0+int_0^t(C(v)+eta)dv].     (L13)

All constants are independent of R,H, the prior, the annulus and the
classical stage under the inherited structural hypotheses. The
source-completion terms may be added to the right side.

The remaining row r_low is supported simultaneously on:

* sources where the constant floor violates the active source
  allowance (`c<0`);
* original gray heights `0<D<H/2`;
* negative active-height paired curvature;
* marks whose two actual receivers retain that same active color.

L13 is an exact reduction, not a bound of its remaining term. The
posterior-pair hard determinant from PGR37 can still be adverse for
a source-dependent color-preserving row; freezing the color is not
the same as freezing the source coefficient. Nor is the Gaussian
posterior pair an independent pair of actual kinetic histories.

A closing proof must control this low-gray repair current using the
retained decision/source reserves, the raw optimality beyond the
single comparator L2, or genuine preceding native history. Replacing
it by the unselected constant-row integral, or paying it merely by
the mass of `{D>0}`, would be unjustified. The unrestricted target
remains open.
