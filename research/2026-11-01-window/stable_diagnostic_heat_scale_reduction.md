# The remaining heat-scale comparison: exact reductions and diagnostics

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: exact algebraic reductions are self-checked; quantitative
arbitrary-prior coercivity is OPEN. Numerical material is not a proof.

## HSR1. The proposed inequality and an exact decomposition

For the common Gaussian heat semigroup `G_q`, a positive measure pair
`M=(m,n)`, and the integrated entropy perspective `H`, put

    L_q=H(M)-H(G_q M),
    B_q=B_H(G_q M||M),
    J_q=DH(M)[M-G_q M].

Whenever these expressions are finite,

    J_q=L_q+B_q.                                        (HSR1)

The hoped-for strict lower-activity gain is, for fixed `0<alpha<1`,

    integral_0^infinity q^(-1-alpha) B_q dq
       >=c_(d,alpha) integral_0^infinity q^(-1-alpha)L_q dq,
    c_(d,alpha)>0,                                      (HSR2)

or a suitably localized finite-upper-q version with an explicitly
paid coarse error. HSR2 is NOT proved here.

At a smooth nonstationary pair, `L_q` is generally first order in q
whereas `B_q` is second order. Therefore no positive uniform
pointwise-q comparison is possible. With invariant m and a quadratic
color Fourier mode, direct integration gives

    integral B / integral L =2^(1-alpha)-1>0.            (HSR3)

Indeed the mode multipliers are `(1-exp(-a q))^2` and
`1-exp(-2a q)`, and
`integral q^(-1-alpha)(1-exp(-b q))dq=Gamma(1-alpha)b^alpha/alpha`.
This invariant-denominator constant is not justified for arbitrary m.

## HSR2. Relative logarithmic entropy is an integral of quadratic perspectives

For `r>0`,

    r log r-r+1
       =(r-1)^2 integral_0^infinity
                         a/[(1+a)^2(r+a)] da.           (HSR4)

One proof differentiates the right side twice: its second derivative
is `2 integral_0^infinity a/(r+a)^3 da=1/r`; its value and first
derivative at r=1 vanish. Multiplying by m yields

    n log(n/m)-n+m
       =integral_0^infinity [a/(1+a)^2]
                                  (n-m)^2/(n+a m) da.  (HSR5)

For each a, the transformed numerator `A=n-m` and positive denominator
`B=n+a m` undergo the SAME linear heat semigroup. Entropy differences
and their Bregman remainders are linear in the nonnegative integral
representation; first work with positive smooth densities and finite
integrals, then use positive regularization/truncation where needed.
Thus a quadratic-perspective HSR2 uniform over the transformed pairs
would imply the logarithmic version. No invariant denominator is
introduced by this reduction.

## HSR3. Quadratic perspective is a Bayesian bias/variance split

Let `H(m,n)=integral n^2/m`, `r=n/m` (signed r is allowed),
`m_q=G_qm`, `r_q=G_q(mr)/m_q`. Take `X~m` and observe
`Y=X+sqrt(q)Z`; for a nonprobability m all formulas scale by its mass.
Then

    L_q=E[(r(X)-r_q(Y))^2],
    B_q=E[(r_q(Y)-r(Y))^2],
    J_q=E[(r(X)-r(Y))^2].                              (HSR6)

HSR1 is the conditional-mean orthogonality identity. Integrated over
the stable q measure, J is exactly the one-sided weighted fractional
jump energy

    integral m(dx) integral c_(d,alpha)|y-x|^(-d-2alpha)
                                      [r(x)-r(y)]^2 dy. (HSR7)

Accordingly HSR2 would say that posterior conditional variance
consumes uniformly less than all of this fractional jump energy.
Ordinary data processing gives only the non-strict inequality.

A tempting intermediate estimate `J_q>=2 L_(q/2)` is not available
for general convex entropies merely from symmetry and Jensen. For
scalar `u log u`, a conditional variable U taking values 100 and 1
with probabilities .01 and .99 gives

    Cov(U,log U)<2[E(U log U)-E(U)log E(U)].

Thus the corresponding conditional symmetrized-Bregman argument
fails. This is a failure of that auxiliary step, not a refutation
of HSR2 for the heat semigroup integrated in q.

## HSR4. Exact finite-atomic reformulation after optimal off-support extension

Let `m=sum_i p_i delta_(x_i)` with finitely many distinct x_i and
colors r_i. At a center `y` away from those points, put

    J_i(y)=integral_0^infinity q^(-1-alpha)g_q(y-x_i)dq
           =c_(d,alpha)|y-x_i|^(-d-2alpha),
    A(y)=sum_i p_i J_i(y),
    pi_i(y)=p_i J_i(y)/A(y).

If the raw color extension r(y) off the prior support is free, the
integrated total energy is minimized by

    rbar(y)=sum_i pi_i(y)r_i.

This follows by completing the square separately at each y. Under
the joint probability on `(i,q)` proportional to
`p_i g_q(y-x_i)q^(-1-alpha)dq`, the conditional clock law is

    q | (i,y) ~ inverse-gamma(d/2+alpha, |y-x_i|^2/2).   (HSR8)

Let the inner expectations below use that joint law. Then

    E_min=integral A(y) Var(r_i|y)dy,
    L_int=integral A(y) E_q Var(r_i|y,q)dy,
    B_min=integral A(y) Var_q E[r_i|y,q]dy.              (HSR9)

All three quantities are finite for distinct finite support and
bounded colors. Near x_i, `A Var(r_i|y)` is bounded by the finite
contribution of the other atoms; at infinity it has an integrable
`|y|^(-d-2alpha)` tail.

The scale q reveals only distance from the center. At one center,
equal-distance atoms with different colors give zero scale gain.
Therefore any positive coercivity must use integration over centers;
a pointwise-in-y inverse-gamma strong-data-processing bound is false.
No uniform integrated bound has yet been obtained from HSR9.

## HSR5. Material finite-chain probe

`stable_diagnostic_sparse_heat_probe.py` and its JSON output inspect a
reversible 256-site heat circle. The stable total jump energy is
computed from the exact finite-matrix fractional generator. For each
finite prior support, the off-support color is optimized exactly by
a Schur complement; only the heat posterior-variance matrix is
quadrature-approximated. The stationary large-q tail is included
analytically at the stated cutoff, without interval certification.

The tested family includes two-atom distances 1 through 128, masses
.5 through .00001, and random supports of size 3,4,6,8. For each
alpha=.25,.5,.75 a positive minimum was observed, substantially below
the invariant-denominator constant. The exact output records values,
supports, masses, colors, seed, q endpoints and quadrature size.
This is neither a continuum theorem nor a counterexample certificate.
Finite support/grid coverage is not exhaustive over arbitrary priors.

## HSR6. A local eigenpair test and the role of coarse scales

The nonintegrable positive pair on the line

    m(x)=2 cosh(kx), n(x)=exp(kx),
    r(x)=1/(1+exp(-2kx))

has `G_qm=exp(k^2q/2)m` and the same factor for n. Thus `r_q=r`
and the local Bregman integrand vanishes for every q. Its prior has
infinite mass, so integrated entropy differences are not admissible
finite-prior expressions. It is NOT a counterexample to HSR2.
It does show why a local eigenfunction calculation or a proof that
forgets integrability at large spatial/heat scales cannot establish
the desired strictness. Truncation and normalization introduce
coarse-scale information; that information must be retained.

## Source check and next action

Targeted searches inspected primary abstracts/introductions for
`Beurling-Deny formula for Sobolev-Bregman forms`
(ScienceDirect article S0362546X25000628) and `Polarized Hardy-Stein
identity` (S0022123625000096). They concern symmetric-semigroup
Sobolev-Bregman identities, not an inspected theorem giving HSR2 for
this moving arbitrary denominator. No external inequality was
imported. A title or abstract is insufficient to certify the needed
comparison.

Next executable task: prove a positive structural ratio in HSR9
uniformly over finite atomic priors, or construct a fixed-alpha
vanishing family; then justify approximation to positive densities.
An alternative is a direct quadratic-perspective weighted heat
inequality with the exact finite-upper-q coarse term, followed by
HSR5's log representation. Neither is presently established.
