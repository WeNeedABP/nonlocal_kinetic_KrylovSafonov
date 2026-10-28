# Independent audit of the inverse-pressure rank-trace criterion

Date: 2026-10-28. Auditor: `/root/entropy_approximation`.
Source: `inverse_pressure_rank_trace_criterion.md`, frozen Git blob
`1bef2bc4c52807268a3714e3459bfad669186ad8`.
Verdict: **NO_GAP_FOUND** in IPR1--5 at the stated conditional scope.

The whole source was read. I also reread CPT1's product-space trace
passage and RTB1--4's rank rigidity argument. Their already stated actual
support/nonatomicity hypotheses remain premises of the final composition;
this audit does not silently derive the unpaid inverse-pressure budget.

## 1. Compression cancellation and source sign

From p_t+j_x=0, j_t+P_x=0, P_t+Q_x=a, with u=j/p and
C3=Q-3uP+2u^3p, direct algebra gives

    Dp=-p u_x,
    Dtheta=a/p-2theta u_x-(C3)_x/p,
    D=partial_t+u partial_x.

For H=p^3/theta,

    DH=-H u_x-p^2 a/theta^2+p^2(C3)_x/theta^2.

Adding H u_x gives exactly IPR2. Integrating the C3 derivative by parts
gives the NEGATIVE sign in IPR3. Since a>=c p, its dissipative term
controls c int p^3/theta^2. The initial inverse pressure plus the positive
part of the spatially integrated flux is a sufficient bound after
discarding the nonnegative terminal inverse pressure. The source explicitly
requires finite-integral/cutoff justification; no unproved global boundary
passage is hidden in the stated conditional implication.

Positive theta at positive time is consistent with the actual laws:
a strictly positive Gaussian gives positive conditional weight to every
part of a non-Dirac velocity marginal. The local-to-positive-theta
formulation is also available. No deterministic initial-velocity law is
incorrectly asserted to have finite initial inverse pressure.

## 2. Pair curvature factor and actual-path Jensen identity

The identity p^2 theta=pP-j^2 is exact. Integrating products of two
Gaussian spatial kernels gives phi_(sqrt(2)s)(X-X'). Symmetrizing the
velocity quadratic factor yields precisely one half times (V-V')^2,
so IPR5 and its normalization are correct. The cited convex pair-potential
estimate pays its spacetime integral for the actual bounded-jump kinetic
martingale with the stated finite moments.

For r=sqrt(2)s, Gaussian convolution gives

    p_r(X)V-j_r(X)=E_G[p_s(X+G_s)V-j_s(X+G_s)|X,V].

After Jensen in the added Gaussian, Y=X+G_s has density p_s and its
ACTUAL conditional velocity mean and variance are u_s and theta_s.
Thus, for 1<=ell<=2,

    E|q_r|^ell<=int p_s^(ell+1) E[|V-u_s|^ell|Y]
               <=int p_s^(ell+1) theta_s^(ell/2).

This uses the genuine joint law (Y,V) obtained from the first path plus
independent Gaussian. It never replaces the first-path distribution by
an independent smoothed density. That distinction is essential and is
handled correctly.

## 3. Exponents and product-space trace

At ell=8/7, the target integrand is p^(15/7)theta^(4/7). The factorization

    (p^2 theta)^(6/7) (p^3 theta^(-2))^(1/7)

has exactly those powers. Holder on spacetime gives the bound
A_s^(6/7)D_s^(1/7), hence a uniform L^(8/7)(P dt) bound for q_r. Since
the time interval has finite length, this implies uniform integrability
on the required first-path/time PRODUCT space, rather than only an
averaged Rice-measure bound.

CPT1 then gives a weak L1 subsequential derivative of the actual smoothed
rank paths. Their L1 convergence and actual-rank continuity supply an
AC representative with locally finite expected variation. Under the
remaining RTB actual support, nonatomicity and immutable-tag hypotheses,
this excludes the spatial label. The conclusion is one dimensional and
within the stated bounded-jump reduction; no all-dimensional assertion
is made by the source.

## 4. The lower inverse power and the general family

For H=p^(1-2aExp)theta^aExp, the coefficient of u_x in
partial_t H+partial_x(uH) is zero. Its source term is
`aExp p^(-2aExp)theta^(aExp-1) a_source`; for aExp<0 its sign is
negative, and a_source>=c p gives production proportional to
p^(1-2aExp)theta^(aExp-1).

At aExp=-1/2, pairing this production with p^2 theta gives only
p^2 sqrt(theta), hence ell=1 and no product-space uniform integrability.
For aExp<-1/2, matching both p and theta exponents yields exactly

    ell=(2-6aExp)/(3-4aExp),

which lies between one and three halves; aExp=-1 gives 8/7. These
algebraic comparisons correctly explain why the stronger inverse pressure
is a genuine sufficient improvement over the borderline L1 criterion.

## 5. Scope

The initial inverse pressure, its positive cubic-flux budget and the
boundary justification are explicit UNPAID assumptions. Positive actual
quadratic production alone does not control the flux or prohibit very
small conditional variance. No conditional symmetry is assumed and C3
is not set to zero. The note identifies a precise source-sensitive
estimate which would close the existing one-dimensional rank route;
it does not prove that estimate for arbitrary stable coefficients.
No source repair was requested.
