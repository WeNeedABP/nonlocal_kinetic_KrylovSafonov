# Independent audit: future-birth power bracket and relative-current energy

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `root_future_birth_power_bracket.md`, frozen Git blob
`06cfed72d3036acd393c32e8182fd39ae53b57c5`.
Status: **NO GAP FOUND in FPB1--9 for 1<p<=2.**

## FPBA1. Exact bounded-supermartingale power budget

For Phi_delta(r)=(r+delta)^p-delta^p, Ito's formula with terminal
R_b=0 gives the stated identity for the convex bracket. Its martingale
integrand is bounded for fixed delta; the increasing drift is integrable.
Jensen at the initial value and the upper derivative bound yield

    E A_(p,delta)<=-Phi_delta(m)+p(K+delta)^(p-1)m.

For p<=2, the continuous second derivative and each jump Taylor
remainder increase as delta decreases. Monotone convergence therefore
gives E A_p<=pK^(p-1)m-m^p. Its derivative in m is
p(K^(p-1)-m^(p-1))>=0 on [0,K], so its maximum is (p-1)K^p.
Zero mass is interpreted by continuity. At p=2 the regularized Bregman
already equals (y-x)^2, consistent with the same argument.

The background-contraction identity follows from the decreasing
second derivative r^(p-2). For joint convexity of D_p, its Hessian
determinant after positive factors is

    t^(p-2)[(p-1)+(2-p)t]-1.

With q=2-p, weighted arithmetic-geometric mean gives
(1-q)+qt>=t^q, proving nonnegativity. The diagonal Hessian entries are
positive. D_p has a continuous extension to the boundary since p>1,
so joint convexity holds there as well. Neither property is asserted
outside this power range.

## FPBA2. Endpoint energy and its numerical constant

Conditional Jensen gives the endpoint power entropy at most the
physical jump Bregman minus D_p(m_j,c). Dropping that nonnegative
last term is legitimate even when the endpoint mean differs from the
pre-jump value. Such a mean change must still be carried as a state
source; this energy estimate alone does not erase it.

For the stationary reversible Stein semigroup, the Dirichlet-form
chain rule has the exact coefficient p(p-1)/2. Integrating its
power decrease to the stationary mean, then using u=exp(-t) and
y=sqrt(u)z, gives

    integral rho_u h_u^(p-2)|grad h_u|_tau^2 du dy
       =2/[p(p-1)] [integral b^p rho-m^p].

Positive shifts of b justify zero values; the spectral gap and bounded
payoff give convergence at the stationary endpoint. Summing actual
jump posterior energies and applying the preceding bracket bound
therefore yields exactly 2K^p/p, not a bound with an untracked factor
1/(p-1).

## FPBA3. Density scaling and mixing

The intrinsic energy must retain the unweighted reference density:

    n^(p-2)rho^(1-p)J^T C^(-1)J
       =rho h^(p-2)|grad h|_C^2,
    n=rho h, J=rho C grad h.

Under physical velocity y=sqrt(Q)z and operational length l=q u,
the gradient contributes Q^(-1), covariance C contributes Q/q, and
dl contributes q. These cancel exactly; density times spatial volume
is invariant. This verifies the scale-free energy asserted in FPB.

The denominator n^(2-p)m^(p-1) is a concave homogeneous geometric
mean. Since |J|^2/a is jointly convex and decreasing in a, their
composition is convex and homogeneous of degree one. Thus common
observation and history mixing decrease the displayed ordinary-vector
energy by Jensen, including its lower-semicontinuous boundary values.

For a component n=(c+h)rho and m=G rho with c>=0, G>=1,

    |J|^2/[n^(2-p)m^(p-1)]
       =rho(c+h)^(p-2)G^(1-p)|C grad h|^2
       <=L rho h^(p-2)|grad h|_C^2

when C<=L Id. Both exponent signs are correct. Apply this vector bound
BEFORE mixing different covariance matrices. SDK's operational rate
Q/q is uniformly bounded, so the required L is structural. No common
posterior covariance or hidden reference-density lower bound is used.

## FPBA4. Reduced-clock strip application

NAC's conditional remainder has exact cap
K=a_max(1-exp(-epsilon/h)). Its non-A times are predictable and its
drift is continuous, so the bridge left means equal R_pre. The old
terminal posterior lies in [1,2], and the full recent weight is a
nonnegative fixed background plus the R posterior. The preceding
energy estimate therefore gives C_p K^p for the summed additional
future-remainder current, uniformly under common observation.

After division by the strip width, the bound is at most
C_p epsilon^(p-1)/h^p, which tends to zero for fixed h and p>1.
This is an ordered fixed-age statement. It does not control the
centered increment/history current, remove finite A jumps, or create
the matching positive relative-power Fisher term needed for a Young
inequality. The exact original target remains unresolved.
