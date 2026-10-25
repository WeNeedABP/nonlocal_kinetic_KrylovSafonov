# A velocity Frostman bound for the active causal contact budget

Version CCFM2, 2026-10-25. Author: `/root/signed_flux`.
**Author-checked auxiliary estimates, with a power bound in every dimension.** This retains a consequence
of the full nonlocal contact cost which is lost if one records only the
total canonical budget J_L. It does not give spatial fan uniform
integrability and does not prove the target estimate.

## CCFM1 — Curvature mass near a finite-gap contact

Let Gamma be concave on an interval containing [v0-r0,v0+r0], and let
mu=-D_v^2 Gamma be its nonnegative distributional curvature measure.
Suppose

    N0=int_(|w|<r0) [-delta_w^2 Gamma(v0)]
                                      |w|^(-1-sigma)dw <infinity.

The exact second-difference formula is

    -delta_w^2 Gamma(v0)
       =int_(|y-v0|<w) (w-|y-v0|) mu(dy),       w>0. (CCFM1.1)

Tonelli therefore gives

    N0=2 int_(|y-v0|<r0) K_sigma(|y-v0|) mu(dy),
    K_sigma(r)=int_r^r0 (w-r)w^(-1-sigma)dw.      (CCFM1.2)

For 1<sigma<2 and 0<delta<=r0/4,

    mu([v0-delta,v0+delta])
       <=C_sigma N0 delta^(sigma-1).            (CCFM1.3)

Indeed integrate w only over [2delta,4delta]. For |y-v0|<=delta,
w-|y-v0|>=w/2, so the resulting factor is bounded below by a positive
sigma-dependent constant times delta^(1-sigma). This also proves that
mu has no atom at v0 when N0 is finite.

For sigma=1, the exact kernel is

    K_1(r)=log(r0/r)-1+r/r0.

Consequently, for 0<delta<r0/e,

    mu([v0-delta,v0+delta])
       <=N0/[2(log(r0/delta)-1)].                (CCFM1.4)

The right side tends to zero logarithmically. For sigma<1 the kernel
has a finite limit at r=0; no analogous vanishing power follows from
this one-contact bound. These distinctions match the known rounded-tip
scaling and are not assumptions on the original kernel.

## CCFM2 — The active Legendre budget inherits this velocity bound

Use the CLM/CFG setting on an outer interval [-R,R] with obstacle
supported in [-r,r], r<=kappa R. On one of the full-measure spacetime
fibers supplied by the source repair, let

    A(p)=F_t-F_p F_x>=0,      V(p)=-F_p,
    J_L=int A(p)dp,
    nu_active(E)=int_(A>0) A(p) 1_(V(p) in E) dp.

At almost every p with A>0, CLM gives a genuine positive contact in
[-r,r]. The full nonlocal source inequality gives

    0<A(p)<=g,
    N_Gamma(V(p))<=4g/lambda.                    (CCFM2.1)

Fix r0>0 smaller than the common distance of [-r,r] to the velocity
boundary. For 1<sigma<2 and 0<delta<=r0/8, every interval I_delta of
radius delta satisfies

    |{p:A(p)>0, V(p) in I_delta}|
       <=C_(sigma,lambda) g delta^(sigma-1),
    nu_active(I_delta)
       <=C_(sigma,lambda) g^2 delta^(sigma-1).   (CCFM2.2)

If the active slope set in this interval has zero Lebesgue measure,
there is nothing to prove. Otherwise choose one of its full-measure
valid actual contact velocities v0. The interval
lies within radius 2delta of v0, and CCFM1.3 applies with N0 bounded
by the full N_Gamma. The measure of supergradient slopes attained in
that interval is at most its curvature mass mu there, with endpoint
atoms included. Every active contact has a unique supergradient equal
to the smooth obstacle's derivative, so its p-values form a subset of
that slope range. This proves the first inequality; A<=g proves the
second. The same argument gives the logarithmic version from CCFM1.4
when sigma=1.

No determinant change of variables for the nonsmooth envelope is used.
The elementary monotonicity of the one-dimensional supergradient is
sufficient. Endpoint atoms cause no problem because the curvature bound
uses closed intervals.

## CCFM3 — The active-measure power bound in every dimension

The power conclusion has a direct all-dimensional form. In the CLM/CFG
setting in dimension d, define

    nu_active(E)=int_(A>0) A(p) 1_(-D_pF in E) dp.

If 1<sigma<2, then for every sufficiently small velocity ball B_delta,

    |{p:A(p)>0, -D_pF in B_delta}|
       <=C_(d,sigma,lambda) g^d delta^(d(sigma-1)),
    nu_active(B_delta)
       <=C_(d,sigma,lambda) g^(d+1)
                                      delta^(d(sigma-1)). (CCFM3.1)

The permissible delta is a fixed fraction of the distance of B_r to
the outer velocity boundary. To prove this, choose one valid active
contact v0 in B_delta, unless the active slope set has zero measure.
Its supporting-plane gap

    W(y)=Gamma(v0)+p0 dot(y-v0)-Gamma(y)

is convex and nonnegative. The contact negative-gap bound gives

    int_(B_(8delta)(v0)) W(y)dy
                     <=C delta^(d+sigma) g/lambda.

Jensen's inequality on interior balls of radius comparable to delta
bounds W by C delta^sigma g/lambda on B_(4delta)(v0). Supporting-plane
comparisons to y+/-delta e then bound every subgradient of W on
B_(2delta)(v0) by C delta^(sigma-1)g/lambda. The chosen receiving
ball B_delta lies inside that latter ball. Thus all its active slopes
p lie in a Euclidean slope ball of the stated radius around p0.
Taking its volume proves the first estimate and A<=g proves the second.
This proof needs neither a curvature determinant nor a smooth envelope.

In particular the retained source bound gives a positive velocity
nonconcentration exponent d(sigma-1) in dimensions two and three as
well. It remains strictly below the ambient velocity dimension d.

## CCFM4 — Scope and a concrete use restriction

The estimate forbids placing a fixed amount of active slope budget into
a velocity interval of radius delta tending to zero while keeping the
full contact source bounded. In particular it retains information which
a bound on J_L alone forgets in the rounded-tent example.

It does not imply an absolutely continuous active velocity measure.
The exponent d(sigma-1) is strictly less than the ambient dimension d;
fractal measures with larger dimension are compatible with it. The actual Cantor contact-fan
obstructions in CFE/TCF therefore do not contradict CCFM2, and CCFM2
cannot be used as an unweighted projected spatial occupation estimate.
A successful causal-contact argument would still need to combine this
velocity information with the transport and the original gap Gamma-u.
No such combination is proved here.
