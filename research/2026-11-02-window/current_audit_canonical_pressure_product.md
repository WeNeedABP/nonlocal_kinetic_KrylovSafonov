# Independent reconstruction of the canonical pressure product

Date: 2026-11-02. Auditor: /root/signed_current.
Candidate: rank_canonical_pressure_product.md, Git blob
9a7dcc53d745e234faa5c76c93d28e9276808273.
Verdict: NO_GAP_FOUND in the stated scalar, nonatomic, finite global
second-moment actual-martingale scope. This does not audit the unstated
full-tail extension or an entropy energy closure.

## ACP1. The actual rank coupling preserves both conditional moments

Use a single Gaussian N independent of the entire actual process and
set X_e=X+eN. Its velocity remains V. The ranks R and R_e have the
same uniform marginal at each time and converge in probability, since
the original spatial CDF is continuous. Nonatomicity also gives
X=Q(R) almost surely at deterministic times. Given (t,R), the added
N carries no further information about V. Thus the conditional
operator T_e g=E[g(t,R)|t,R_e] sends u to u_e and e to e_e exactly.

For continuous g the coupling proves T_e g->g in Lr; contraction and
density prove it for every finite r. In particular u_e->u in L2,
e_e->e in L1, and the observed conditional variances converge in L1.
The time coordinate is retained throughout this disintegration; no
pointwise continuity in time of u or e is assumed.

## ACP2. Check the Legendre density factors

The actual martingale identity gives U_xx=rho, U_tx=-J, U_tt=P for
the spatially observed hinge. For each fixed positive observation
scale these entries are locally bounded; rho is bounded below on
compact physical rectangles using the uniformly bounded first moment.
The partial Legendre chain rule therefore yields

    H_mm=1/rho,
    H_tm=J/rho=u_e,
    -H_tt=P-J^2/rho=rho(e_e-u_e^2),

all evaluated at x=Q_e(t,m). Hence

    (-H_tt) H_mm=e_e-u_e^2,
    det D2 H=-e_e.

This explicitly checks that the final variable is uniform rank m.
There is no remaining factor rho on the determinant's right side.
The identity is valid in the locally W^(2,infinity) observed setting,
or after interior smoothing with its limit taken before changing the
spatial observation scale.

## ACP3. The limiting determinant is a gradient-product distribution

The hinge is 1-Lipschitz, so adding eN changes U and its partial
Legendre transform H by at most e E|N| uniformly. On a compact mass
buffer, first position moments bound Q_e and first velocity moments
bound (H_e)_t=integral_0^m u_e. Convexity in m, concavity in t, and
uniform convergence then imply almost-everywhere convergence of both
first derivatives; these bounds give strong local L2 convergence.

For a smooth H the explicit expansion gives

 det D2 H=partial_tm(H_t H_m)
          -(1/2)partial_tt(H_m^2)
          -(1/2)partial_mm(H_t^2).

Strong L2 convergence makes every product here converge in L1. The
observed determinant identities therefore pass to Det D2 H=-e.
This is a distribution defined by gradient products, not a declared
product of the limiting diagonal Hessian measures.

Direct two-variable convolution of H has mixed derivative u_delta,
which tends strongly to u in L2. Applying the same distributional
identity gives

    pi_delta q_delta -> e-u^2

distributionally. Positivity of pi_delta and q_delta upgrades this to
local weak convergence of measures using a cutoff equal to one on a
compact set. Under the whole ordinary graph the right side is zero,
so the integral of the positive product on each compact set tends to
zero. No rate or derivative-weighted product follows from this step.

## ACP4. Scope retained

The square moment assumption is used for the strong conditional-moment
limits and observed second derivatives. The note correctly does not
claim this merely from an H^p bound with p<2. The product limit alone
does not bound pi_delta partial_t q_delta; a temporal derivative can
still cost an inverse smoothing scale. That remaining obligation is
stated explicitly in the candidate.
