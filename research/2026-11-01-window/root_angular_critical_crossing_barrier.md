# A transport-adapted angular barrier crosses the scalar power threshold

Date: 2026-11-02. Author: `/root`, independently reconstructed by
`/root/carrier_packing` before this write-up. Status: complete candidate;
exact-source independent audit requested. This is an auxiliary crossing
theorem, not a resolution of the unrestricted Holder target.

## ACB1. Statement

Fix 1<sigma<2 and scalar amplitude bounds 0<a_min<=a_max. There are
q in (0,sigma-1), epsilon_0>0, and structural constants such that the
BPT conditional crossing and buffered pair-tube conclusions hold with
p_0=1+q<sigma whenever the actual predictable even velocity row is

    K_t(w)=a_t |w|^(-1-sigma)+R_t(w),
    a_min<=a_t<=a_max,
    |R_t(w)|<=epsilon_0 |w|^(-1-sigma).

Choose epsilon_0<a_min so the row is positive. No regularity of a_t or
R_t, no state-Markov property, and no independence from the prior path
is assumed. For two independent paths the sum of their rows has the
same form, with doubled amplitude/perturbation bounds.

The conclusion remains true if this representation is imposed only
for |w|<=r_*, with an arbitrary even globally stable-bounded row outside;
the potential inequality then has a constant error depending on r_*.

In particular the critical trace p=sigma is paid for all predictable
scalar stable rows, and openness pays an interval strictly below it.
This is stronger than GPC's sufficient scalar-power test. It is NOT a
claim for arbitrary ellipticity contrast, nor does it exclude arbitrary
partial carriers or pay the signed physical spatial current.

## ACB2. A positive angular profile at q=sigma-1

Put k=1+sigma and q_*=sigma-1 in (0,1). Let P denote convolution with
the standard one-dimensional Gaussian, and fix any a>0. Define

    E_q(u)=P(|.|^q)(u+a),
    O_q(u)=P(sgn(.)|.|^q)(u+a),
    T_q F(u)=(u/k)[qF(u)-uF'(u)].

Write L_0 for the generator with row |w|^(-1-sigma). At q=q_*,

    L_0 E_(q_*)(u)=c_sigma exp(-(u+a)^2/2)>0.       (ACB1)

Here constants absorb Gaussian normalization. An elementary integral
verification fixes both the sign and the endpoint. For 0<q<1,

    |y|^q=c_q integral_0^infinity
                  (1-cos(xi y))xi^(-1-q)dxi,  c_q>0.

Gaussian convolution replaces cos(xi y) by
exp(-xi^2/2)cos(xi y). The symmetric jump difference eliminates the
constant. Absolute Fubini is justified by
integral_0^infinity exp(-xi^2/2)xi^(sigma-q-1)dxi<infinity.
Using the multiplier -c|xi|^sigma of L_0 gives

    L_0 E_q(u)=c c_q integral_0^infinity
       exp(-xi^2/2)cos(xi(u+a))xi^(sigma-q-1)dxi.

At q=q_* the power of xi is zero, and the Gaussian cosine integral
is strictly positive. This proves ACB1 by classical integrals, without
an unregularized endpoint interchange. Equivalently the distributional
identity is L_0 |y|^(sigma-1)=c' delta_0 with c'>0. No convolution of
the actual coefficient row is made.

For u tending to either infinity, Gaussian Taylor expansion on
|Z|<=|u+a|/2, with exponential control of the complement, gives

    E_q(u)=|u+a|^q+O(|u|^(q-2)),
    E_q'(u)=q sgn(u+a)|u+a|^(q-1)+O(|u|^(q-3)),
    O_q(u)=sgn(u+a)|u+a|^q+O(|u|^(q-2)),
    O_q'(u)=q |u+a|^(q-1)+O(|u|^(q-3)).

These bounds, including differentiated remainders, are uniform when
q ranges in a compact subinterval of (0,1). Consequently

    T_q E_q(u)=(qa/k)|u|^q+O(|u|^(q-1)),
    T_q O_q(u)=(qa/k)sgn(u)|u|^q+O(|u|^(q-1)).       (ACB2)

In particular the negative set of T_(q_*) E_(q_*) is contained in a
compact interval. On that interval ACB1 has a strictly positive minimum.
Choose a fixed b>0 sufficiently small that

    G_A(u):=A L_0 E_(q_*)(u)+b T_(q_*)E_(q_*)(u)>0

for every A in [a_min,a_max] and every u. Outside a larger compact
interval, ACB2 gives G_A(u)>=(b q_* a/(2k))|u|^q_*.
Compactness therefore improves this to

    G_A(u)>=c(1+|u|)^q_*                             (ACB3)

uniformly in A. This is the useful kinetic gain: the translated angular
profile has favorable transport at BOTH velocity tails.

## ACB3. Openness in the exponent and in the row

For q in a sufficiently small compact neighborhood of q_*, the smoothed
profiles and their first two derivatives vary continuously on compact
u sets. Their generator integrals do too, by uniform C2 bounds near
w=0 and the common integrable growth bound C(1+|w|^q_max), q_max<sigma.
Also, uniformly in this neighborhood,

    integral |delta_w^2 E_q(u)| |w|^(-1-sigma)dw
      +integral |delta_w^2 O_q(u)| |w|^(-1-sigma)dw
             <=C(1+|u|)^(q-sigma).                  (ACB4)

For large |u| split at |w|=|u|/2. The first part uses the local second
derivative bound C|u|^(q-2); the second uses
C(|u|^q+|w|^q+1). Bounded u follows from smoothness and q<sigma.

The positive growing transport tails in ACB2, together with ACB4,
are uniform in q. The compact positivity in ACB3 therefore persists
for all q in some open interval around q_*. Choose ONE q<q_* there,
still q>0. For a sufficiently small epsilon_0, ACB4 further gives,
for EVERY row in ACB1's perturbation class,

    L_K E_q+b T_q E_q>=c'(1+|u|)^q,
    |L_K O_q+b T_q O_q|<=C'(1+|u|)^q.                (ACB5)

The normalization/rescaling of a row preserves the same class. Choose
M>C'/c'+1 and set F=M E_q+O_q. Since |O_q|<=E_q,
F>=0, and ACB5 gives L_K F+b T_q F>=0 for every admissible row.
Strict slack can be retained by increasing M.

## ACB4. Lift to the kinetic plane, including the interface

For D!=0 set r=(b|D|)^(1/k), u=sgn(D)Y/r, and

    U(D,Y)=r^q F(u).

Evenness of the row handles reflection on D<0. Direct differentiation
gives, away from D=0,

    (Y partial_D+L_K)U
       =r^(q-sigma)[L_(rescaled K)F+b T_q F]>=0.     (ACB6)

As D decreases to0 or increases to0, the leading asymptotic coefficients
of U are M+1 and M-1, interchanged according to the sign of Y. Hence

    U(0+,Y)-U(0-,Y)=2 sgn(Y)|Y|^q.

The distributional transport contribution is exactly

    2 delta_0(D)|Y|^(q+1).                          (ACB7)

Values assigned at D=0 itself do not affect convolution. The profiles
have the uniform growth and regularity bounds

    0<=U(D,Y)<=C(|Y|^q+|D|^(q/k)),
    |partial_YY U(D,Y)|<=C(|Y|+r)^(q-2),
    |L_K U(D,Y)|<=C r^(q-sigma)(1+|Y|/r)^(q-sigma).

The last bound follows from ACB4. The transport remainder near D=0,
for fixed bounded Y, is at worst C|D|^(-sigma/k)(1+|Y|^q), plus a
locally integrable term near Y=0, as follows from ACB2 and scaling.
All displayed singularities are locally integrable in D. For the
second Y derivative the worst exponent is (q-2)/k>-1 because
q+k>2 (sigma>1 and q>0). For the generator it is
(q-sigma)/k>-1. Thus convolution of the WHOLE U in D by a compact
smooth one-sided nonnegative kernel gives a C1_D,C2_Y test. Dominated
convergence proves continuity of its Y derivatives, including Y=0.

At each observed D hold the actual row K(w) fixed under this convolution.
ACB6 holds for every translated D and every such fixed row; transport
commutes with the convolution. Therefore no coefficient convolution
or frozen-law substitution occurs, and

    (Y partial_D+L_K)(eta_delta *_D U)
                    >=2 eta_delta(D)|Y|^(q+1).       (ACB8)

The profile is uniformly q-Holder in Y: Gaussian convolution preserves
the q-Holder constants of the powers, and scaling cancels them. Changing
the row outside |w|<=r_* consequently costs at most
C integral_(|w|>r_*) |w|^q |w|^(-1-sigma)dw
=C' r_*^(q-sigma). This proves the stated small-mark-only variant.

## ACB5. Actual-law passage and remaining limits

Apply stopped Ito to the nonnegative smoothed potential. Its endpoint
growth is bounded uniformly in delta by
C(1+|Y|^q+|D|^(q/k)). Choose q<q'<sigma; the usual stable upper-row
maximal q' moment estimate, and D'=Y, give uniform integrability on
each finite conditional horizon starting with D=0, |Y|<=B. Remove
localization using Fatou for the positive tube integral and uniform
integrability for the endpoint. No moment of order q+1 is assumed.

The resulting uniform one-sided tube bound gives the weighted outgoing
crossing sum by the same disjoint outgoing-interval and area-formula
argument as BPT4, including an initial right-moving visit. Applying
the BPT/CPT first-hit argument and the inherited buffered spatial PTC
estimate then gives the time-Frostman tube estimate for every p>=1+q
after bounded-velocity restriction. All these transfers keep their
original actual-law and buffered-strip hypotheses.

This supplies a stronger crossing exponent on a genuine perturbative
class. The source domination of mixed graph/complement pair traces,
arbitrary Borel carrier exclusion, and the unrestricted Holder estimate
remain open. The construction does not claim a uniform q as sigma
decreases to1 or the critical unweighted exponent p=1.
