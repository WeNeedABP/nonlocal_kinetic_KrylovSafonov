# An alternative doubled-maximum proof of the established scalar flatness bound

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Status: alternative proof of an EXISTING auxiliary theorem, not a new theorem or a target resolution.
Ancestry: `compactness_rigidity_20261025.md`, frozen Git blob `628bba883f666f40e5646874a589cdd99139be3c`, already proves the derivative-free scalar spatial/time modulus through velocity envelopes and crossing paths. This note replaces only its spatial crossing argument by a direct maximum argument. The parent `/root/clock_hessian` supplied the candidate-centered quadratic and linear-time localization below. `/root/alternative_analysis/flatness_independent` independently checked the scalar mechanism and identified the higher-dimensional angular obstruction.

## DFM1. Scope

Use exactly the hypotheses and classical/essential-norm conventions of CR1: `d=1`, `sigma in (0,2)`, increment-even nonnegative kernel with stable upper bound `Lambda`, `M=||f||_infinity`, `H=||h||_infinity`, and

    osc_(|v|<3/4) f(t,x,v)<=epsilon

for `(t,x) in (1/4,1) times (-3/4,3/4)`. Set `g(t,x)=f(t,x,0)`. We re-prove

    |g(t,x)-g(t,y)| <=3epsilon+C(M+H)|x-y|          (DFM1.1)

for `t>1/2`, `|x|,|y|<5/8`. The numerical coefficient of epsilon is not significant. The lower ellipticity bound is unused. The temporal statement follows from the already established CR6 argument, so it is not reproved here.

We may assume `0<epsilon<=2M` and `M>0`. The case epsilon zero follows by applying the result with arbitrarily small positive epsilon; the case M zero is immediate.

## DFM2. Pointwise contact inequalities from the almost-everywhere equation

The essential-norm interface is exactly CR2. For a fixed sufficiently small `m>0`, define the positive and negative truncated extremal integrals using the positive and negative parts of the symmetric velocity second difference. Their continuity follows from compact-continuous velocity Hessians and the integrable bound `C|w|^(1-sigma)`. The tail has absolute bound `C Lambda M m^(-sigma)` at almost every good source fiber. Thus the original almost-everywhere equation implies everywhere in the comparison compact

    T f <= P_m^+ f+H+C Lambda M m^(-sigma),
    T f >=-P_m^- f-H-C Lambda M m^(-sigma).

This removes the measurable coefficient and essential source before evaluating a contact point. Equivalently, approach the contact point by good source points: continuity of the local velocity Hessians transfers the local symmetric-increment bound with an error `o(1)|w|^2`; the exterior contribution needs only its essential bound. No continuity of the original kernel is used.

In particular, if `f(t,x,v)-A epsilon(v-c)^2` has a velocity maximum in a fixed interval around c, attained a fixed distance from its boundary, then

    T f(t,x,v)<=C(M+H+epsilon).

At a corresponding minimum of `f+A epsilon(v-c)^2`, the reverse lower bound holds. The constant depends on the fixed interval and A. Indeed the local symmetric second difference is bounded by `2A epsilon w^2` with the appropriate sign; the remaining tail is bounded by M.

## DFM3. Localized scalar double maximum

Fix a candidate time `t_* >1/2` and points `x_*,y_* in (-5/8,5/8)` with `x_*>y_*`. Let

    R=11/16,   tau=1/16,   a=1/4,   b=1/8,
    A=4/b^2,   B=1024M,   B_t=4M/tau.

On the compact set

    t in [t_*-tau,t_*],   -R<=y<=x<=R,
    v in [a-b,a+b],       w in [-a-b,-a+b],

maximize

    W=f(t,x,v)-f(t,y,w)-K(x-y)
       -B[(x-x_*)^2+(y-y_*)^2]-B_t(t_*-t)
       -A epsilon[(v-a)^2+(w+a)^2].                (DFM3.1)

Suppose the tested gap exceeds `K(x_*-y_*)+3epsilon`. At the candidate with `v=a,w=-a`, fiber flatness gives `W>epsilon`.

A maximizer with value greater than epsilon cannot lie on `x=y`, because the same-fiber difference there is at most epsilon. It cannot lie on the spatial outer boundary: either boundary coordinate is at least `1/16` from its candidate center, so its quadratic penalty is at least `4M`, while the f difference is at most `2M`. Nor can it lie on the initial time boundary, where the time penalty is `4M`.

Comparison with the velocity centers, with all other variables fixed, gives

    A epsilon(v-a)^2<=epsilon,
    A epsilon(w+a)^2<=epsilon.

Thus `|v-a|,|w+a|<=b/2`; both are interior velocity extrema with a fixed available increment neighborhood. In particular `v-w>=2a-b>=a`.

At this maximizer, spatial differentiation gives

    f_x(t,x,v)=K+2B(x-x_*),
    f_x(t,y,w)=K-2B(y-y_*).

The common-time maximum, including the possible right endpoint `t=t_*`, gives the one-sided inequality

    f_t(t,x,v)-f_t(t,y,w)>=-B_t.

Apply the two contact inequalities from DFM2 and subtract. The PDE therefore implies

    (v-w)K
       <=C(M+H+epsilon)+B_t
           +2B[|v||x-x_*|+|w||y-y_*|]
       <=C_0(M+H).                                (DFM3.2)

All quantities in the last localization term are structurally bounded, and `epsilon<=2M`. Since `v-w>=a`, choosing `K>C_0(M+H)/a` contradicts (DFM3.2). This proves the upper bound in (DFM1.1). Reflecting the scalar spatial and velocity coordinates, or reversing the two velocity centers for the opposite ordering, proves the reverse bound.

The argument is direct and finite. It does not iterate on progressively smaller spatial scales, invoke an individual spatial derivative bound, or accumulate an epsilon cost over multiple comparisons. These are proof features of this alternative argument; the derivative-free scalar conclusion was already established by CR1–6.

## DFM4. Why this does not extend automatically to all dimensions

With `e=(x-y)/|x-y|`, the natural velocity penalty in higher dimensions is

    Phi=A epsilon[|v-ae|^2+|w+ae|^2].

Its spatial derivative contributes to the transport difference the term

    (v-w) dot grad_x Phi
       =-2aA epsilon |P_(e-perp)(v-w)|^2/|x-y|.

It has the adverse sign and need not be uniformly bounded as `|x-y|` tends to zero. Fixing the direction e instead introduces transverse spatial localization gradients, which are not controlled by the scalar calculation. This note supplies no repair of that obstruction and makes no higher-dimensional claim.

As in CR1, obtaining uniform velocity-fiber flatness from the original weighted energy remains unresolved. The maximum argument requires flatness at the diagonal and at the selected velocity extrema, not merely along one occupation measure.
