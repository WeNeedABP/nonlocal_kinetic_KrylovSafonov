# A sublinear source budget for the one-sided selector

Date: 2026-11-19. Author: `/root`.

Status: new auxiliary estimate candidate; independent audit requested.
It strengthens the source and retention side of the common-row argument.
It does not close the native retention/common-mass comparison.

## 1. Exact inputs and an enlarged power range

Use the fixed guarded original envelope, full receiving reserve and
one-sided selected law in
`root_one_sided_semiconcave_selector.md`,
blob `dc05113153b9880f6b186273d927c896046d660e`.
Its source passage is now proved separately in
`duality_same_row_semiconcave_source_passage.md`,
blob `1a8d2f565af07108adc231acdea6e15f523a0f61`,
reviewed in `challenge_audit_same_row_semiconcave_source.md`,
blob `e7e33c614041335970267ab7a6c159581aebb565`.

Write c=T-t, u=U+Sc and

    F=min(u^beta,M^beta),       0<beta<1.                 (N1)

The earlier restriction beta<min(1/2,sigma/2) was needed for the
global 2beta modulus and its sub-sigma stable-copy moment. There is
NO stable copy in the one-sided fixed-law source passage. The analytic
inverse-Gramian estimate I1--I17 in
`challenge_inverse_gramian_concave_metric.md`,
blob `b4de799641688913e86d9eed0c8eb0ff447a529f`, has the explicitly stated range
0<beta<1, its full concavity reserve, and its I16--I17 metric payment.

For clarity, the enlargement can also be checked directly. On every
preterminal interval u>=m_u>0. The derivative beta u^(beta-1) is
bounded, the capped field is bounded and globally Lipschitz, and a
concave nondecreasing function of a semiconcave nonnegative envelope
has the tangent upper support used below. The gradient-ball concavity
reserve contains the strictly positive factor beta(1-beta); Young's
inequality in I14 works for every fixed beta in (0,1). The global guard
and the inequalities retaining the full original receiving reserve
do not use 2beta<1 or 2beta<sigma. The finite-perturbation source passage
only needs the preceding preterminal bounds. Thus the SAME analytic
source is valid in this larger range, with constants depending on beta:

    partial_t F+P^-F <= a0(t)F-R,
    R>=c_R int |delta^2_(J_c w) F| nu(dw).              (N2)

This extension is for the unsmoothed capped construction. It does not
retroactively enlarge the stable-copy theorem's moment range.

## 2. Retain the local height in the upper curvature bound

At a nonplateau sender, semiconcavity and the concave tangent inequality
give, with D(w)=delta^2_(J_c w)F,

    D(w)_+ <= 2 beta u^(beta-1) K(c)|w|^2.             (N3)

Indeed each receiving F is at most
F+beta u^(beta-1)[U(receiver)-U(sender)], including a receiver above
the cap. Sum the two inequalities and use delta^2 U<=2K|w|^2.
At a plateau sender F=M^beta and D<=0, so the positive part vanishes.
The cap boundary is included in this second case.

For the SAME one-sided selector with denominator e(t)F, the complete
radial calculation U3--U4 therefore yields

    0<=L_qF-P^-F
      <= C beta^(sigma/2) e(t)^(1-sigma/2)
                    K(c)^(sigma/2) u^(beta-sigma/2).  (N4)

This bound concerns a nonplateau sender. On the plateau the error is
zero, and it is harmless to bound it by any nonnegative expression
below. No replacement of u by its lower floor has occurred in N4.

Choose now

    sigma/2<beta<1,     r=sigma/(2beta) in (0,1),
    b(t)=C beta^(sigma/2)e(t)^(1-sigma/2)K(c)^(sigma/2).

Since F=u^beta off the plateau, the full source becomes

    (partial_t+L_q)F <= a0(t)F+b(t)F^(1-r)-R.          (N5)

In contrast to the multiplicative global bound, this does not contain
the factor (Sc)^(-sigma/2) in b. The reserve R is exactly the one in
N2. This is a source inequality for the actual fixed q-law.

## 3. A stopped expectation lemma retaining the whole reserve

Here is the elementary probabilistic estimate needed for N5. Suppose
a bounded nonnegative process F_t on an actual law satisfies, before
an honest stopping time theta, the integrated source inequality

    d E F_t <= E[1_(t<theta)(a0(t)F_t
                              +b(t)F_t^(1-r)-R_t)]dt

in its legitimate stopped formulation, with a0,b>=0 deterministic
and integrable, 0<r<1, R>=0. Let A(t)=int_0^t a0. Set

    m(t)=E[e^(-A(t wedge theta)) F_(t wedge theta)],
    J(t)=E int_0^(t wedge theta) e^(-A(s)) R_s ds,
    n(t)=m(t)+J(t).

The stopped integrating factor and Jensen's inequality give

    n(t)<=F_0+int_0^t b(s)e^(-r A(s)) m(s)^(1-r)ds
         <=F_0+int_0^t b(s)e^(-r A(s)) n(s)^(1-r)ds. (N6)

For the Jensen step use
1_(s<theta)e^(-A(s))F_s^(1-r)
=e^(-rA(s))[1_(s<theta)e^(-A(s))F_s]^(1-r)
on the active set, followed by concavity; the expectation of the
bracket is at most m(s). Define the absolutely continuous right side
of N6 as N(t); then n<=N and N'<=b e^(-rA)N^(1-r).
Integrating the derivative of N^r, with a positive approximation if
F_0=0, proves

    n(t) <= [F_0^r+r int_0^t b(s)e^(-rA(s))ds]^(1/r).

Consequently both the true stopped value and the WHOLE reserve obey

    E F_(t wedge theta)+E int_0^(t wedge theta)R_s ds
       <= e^(A(t))[F_0^r+r int_0^t b(s)ds]^(1/r).     (N7)

There is no conditioning on future survival. Stopped values include
their literal jump overshoots. At a classical approximate birth replace
F_0 by its actual value before taking the prescribed j-first limit.

## 4. Integrable focusing with every positive selector power

Use the inverse-Gramian bound

    K(c)<=C Q0 c^(-2/sigma)log(eT/c)^p,
    e(t)=e0(c/T)^k,                 k>0.              (N8)

Put a=1-sigma/2>0. Then

    int_0^T b(t)dt
       <=C beta^(sigma/2)Q0^(sigma/2)e0^a
             int_0^1 s^(-1+ka)log(e/s)^(p sigma/2)ds
       <=C_(k,p,sigma,beta) Q0^(sigma/2)e0^a.         (N9)

This integral is finite for EVERY k>0. The stronger condition
k>sigma/(2-sigma) belongs to the former global multiplicative source
bound; it is not needed for N5--N9. The actual row and its finite
preterminal perturbation still exist for every k>0. Uniform bounded
stable characteristics supply the same consistent terminal law.

At an own exact zero birth F_0=(ST)^beta. Hence N7 yields

    E F_(T wedge theta)+E int_0^(T wedge theta)R_s ds
       <= B_sub,
    B_sub=e^(A0)[(ST)^(sigma/2)
                 +C Q0^(sigma/2)e0^(1-sigma/2)]^(2beta/sigma),
    A0=int_0^T a0(t)dt.                              (N10)

Terminal passage uses the same fixed-stage continuity and Fatou
argument as the source companion. The true source S remains in ST.

## 5. Consequence and the remaining obstruction

For the direct, uncopied union field, low-colour uniqueness and the
original receiving-gap reserve are unchanged. At an actual height exit
U>=h the stopped F is at least h^beta. If opposite low-colour jumps
have receiving gap gamma>0, the reserve pays their rate with coefficient
(3lambda/4) beta(H+ST)^(beta-1) gamma, as in C7--C14 with no copy.
Thus N10 replaces the previous e^(A0+Ae)(ST)^beta retention debit by
B_sub in the corresponding height and flip estimates. Guards and
region exits keep their exact declared treatment.

The preterminal common-component theorem U17--U18 remains valid, but
its deterministic proposal estimate still contains

    A_prop <= C (beta Q0/(ST))^(sigma/2)e0^(-sigma/2).

Therefore N10 does NOT itself produce a successful parameter choice:
making ST and e0 small can still worsen the certified common mass.
It does remove an exponential amplification by the global smoothing
reaction from the retention estimate and permits beta>sigma/2.
Any eventual closure must compare the actual improved estimates with
native separation and the same-row common measure, not drop this
remaining proposal dependence.
