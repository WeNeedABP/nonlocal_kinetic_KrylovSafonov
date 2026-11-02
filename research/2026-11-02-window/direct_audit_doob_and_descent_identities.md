# Independent audit of complementary Doob centers and the descent improvement

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Sources:

- `current_complementary_doob_center_identity.md`, blob
  `3e91c7ffc9af2c969ccfe5850445cfc0736ff9b7`;
- LJB7 in `current_legendre_jacobian_balance.md`, full blob
  `68b5987ca80d97481fdbbdb2e6ebe62a4d53c182`.

Verdict: **NO_GAP_FOUND** in the stated generator, soft-envelope,
and descent identities, with the integrability, fixed-temperature,
derivative-domination and actual-common-state qualifications retained.

## A1. Exact weighted generator cancellation

Write A=-T+L and define
A_i phi=U_i^(-1)[A(U_i phi)-phi A U_i]. This definition incorporates
the jump product term and therefore all compensation changes. Its
jump rate is exactly (U_i(v+w)/U_i(v))K(v,dw); it is not generally
even in the transformed law.

The identity sum U_i Psi_i=Cv follows immediately from
sum grad_v U_i=0. Apply A and use A U_i=-h_i:

    0=sum [U_i A_i Psi_i-Psi_i h_i].

The vanishing sum of h_i removes the v part of the right side,
giving exactly CDC3. This proof does not differentiate a kernel row.
The weighted row cancellation follows separately by summing U_i(v+w).

The use of A v=0 is legitimate under the source's explicit
generator-integrability or bounded-mark hypotheses. A full stable
tail of order sigma<=1 does not automatically make the unbounded
linear test v admissible in an absolutely convergent convention.
The note's bounded-mark option is consequently material, and no
unqualified full-tail martingale claim is extracted from this audit.

## A2. Mixture statement and its exact filtration scope

For stopped positive bounded homogeneous U_i martingales, the
terminal density of their Doob law relative to the original law is
U_i(terminal)/U_i(initial). Multiplying by initial weights
U_i(initial)/C and summing gives density 1, proving the asserted
mixture. Conditional on the common original physical history, the
hidden label has probabilities U_i/C. The projected center barycenter
is then the original physical velocity.

This optional projection identity does not make either labelled
center a martingale in the filtration where its label is known. It
does not compare states that have separated. These distinctions are
explicit in the candidate and are essential to its valid scope.

## A3. Soft-coordinate covariance and transport

For P_c proportional to exp(F(v)-B|v-c|^2), direct Gaussian-dominated
center differentiation yields grad_c g=2B(E[V]-c) and
beta_c=2B Cov_P(V). The normalized density relative to the centered
Gaussian lies between exp(-L) and exp(L). For every unit vector e,

    Var_P(e.V)=inf_a E_P[(e.V-a)^2]
                      >=exp(-L)/(2B),

whereas using a=e.c gives the upper bound exp(L)/(2B). These prove
both matrix bounds in CDC5 without incorrectly replacing the two
different Gaussian/posterior means.

Also KL(P||gamma_c)<=L. The entropy variational inequality with
t.(V-c) gives
KL>=t.(beta-c)-|t|^2/(4B); optimizing in t proves
B|beta-c|^2<=L.

Under the additional dominated time/space differentiation hypothesis,
g_t=E[F_t], g_x=E[F_x], and
partial_(c_j)g_(x_j)=2B Cov(V_j,F_(x_j)). Summing reconstructs
CDC6 with its positive mixed term and coefficient 1/(2B). At
temperature kappa the factor is 1/(2kappa B), while posterior/Gaussian
comparison deteriorates to exp(plus/minus kappa L), as the source
states. The hard-limit coefficient cannot be used with fixed
ellipticity constants.

## A4. The improved descent bound needs no convexity of H

For H=B|v|^2-F with Hess H<=d1I, the function H(y)-p.y has the
global trial-point decrease

    f_p(a-grad f_p(a)/d1)
          <=f_p(a)-|grad f_p(a)|^2/(2d1).

Its infimum is finite because F is bounded. The Fenchel gap therefore
dominates the displayed gradient square even if H is nonconvex.
At a=v+w, p=2B(c+w), the mismatch is
grad H(a)-p=2B[Psi(v+w)-c-w]. The exact RMM Fenchel identity and
R_self>=exp(-L) times that gap prove LJB13 with constant
exp(L)d1/(2B^2). The actual source maximizer's first-order condition
is Psi(v)=c.

A local Hessian premise pays this trial only when its actual segment
remains in the controlled patch. The source includes this qualification.
It also correctly treats the original-F lower Hessian bound as an
additional premise. The later DEG result obtains a different valid
payment by using a real second-envelope residual and its exact
positive same-row telescope; it does not retrospectively supply the
original-F hypothesis of LJB12.

## A5. Remaining scope

These audited identities remove fictitious differentiated-row debt
from the common-state weighted sum and improve the conditional jump
mismatch payment. They leave the actual history-dependent rows,
individual center drifts, mixed transport term, and the need for a
common physical receiving region. No complete target conclusion
follows from the identities alone.
