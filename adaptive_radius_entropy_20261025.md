# Density-adapted core radii: exact heat defect and a convexity obstruction

Date: 2026-10-25. Author: `/root/signed_flux`, with the adaptive-radius
proposal and exact two-atom probe supplied independently by `/root` and
`/root/uniform_switching`. Status: **auxiliary identities and obstruction,
author checked; independent review pending.** This does not refute the
target estimate or all density-adapted methods.

The proposal is to choose the velocity radius r=m^(-theta), theta>0,
inside a bounded core entropy. Collision would then pay m^(1+theta sigma)
on a coherent core. On the complement, S>=c r^2 and the quadratic pair
budget would pay that same power whenever theta(sigma+2)<=1. The missing
issue is the exact transport and Gaussian smoothing of this adaptive
functional. The fixed-radius convexity from GCE cannot be transferred.

## ARE1 — Exact Gaussian identity on the canonical branch

Use GCE's smooth compact profile psi, Gaussian spatial variance a, and

    m=integral G_a(x-y)dmu(y,v),
    F(a,x,b,r)=integral psi((v-b)/r)G_a(x-y)dmu(y,v).

At a point on a unique, nondegenerate high-core maximizing branch, set

    r=r(m)>0,    Z=F(a,x,b(a,x),r(m(a,x))),
    F_b=0,      D=-F_bb>0,      q=Z/m.

All displayed partial derivatives of F hold b,r fixed unless explicitly
composed. Let H=partial_a-(1/2)partial_xx. Since Hm=0,

    Hr=-(1/2)r''(m)m_x^2,
    b_x=(F_xb+F_rb r_x)/D.

Direct differentiation, including the envelope term, gives

    HZ=-R_ad-F_xr r'(m)m_x
          -(1/2)[F_rr r'(m)^2+F_r r''(m)]m_x^2,
    R_ad=(F_xb+F_rb r_x)^2/(2D)=D b_x^2/2.       (ARE1.1)

Consequently, for the same convex increasing high-core cutoff eta as GCE,

    H[m eta(q)]
      =-eta' R_ad-(1/2)m eta'' q_x^2
       -eta' F_xr r'(m)m_x
       -(eta'/2)[F_rr r'(m)^2+F_r r''(m)]m_x^2. (ARE1.2)

For r=m^(-theta),

    r'=-theta r/m,    r''=theta(theta+1)r/m^2.

The first two terms of ARE1.2 are the favorable fixed-radius terms. The
last two are real additional terms, including a spatial derivative of a
different profile moment F_r. Neither has a sign in general. A cutoff
supported on the canonical branch handles branch boundaries as in GCE;
it does not change this local identity. No integration in x can remove
the resulting indefinite Hessian in general, as the next exact probe shows.

## ARE2 — Exact high-core mass-ray probe

Choose psi to equal 1-z^2 in a neighborhood of zero, with its usual smooth,
even, nonincreasing compact continuation. This is a compatible core
profile. At fixed x consider phase measures of the form

    f_m(dv)=m[delta_(-ell)+delta_ell]/2,

where ell>0 is sufficiently small and m is in a neighborhood of one.
The canonical maximum is b=0 and both atoms remain in the quadratic
part. Thus, with c=ell^2,

    q(m)=1-d(m),       d(m)=c m^(2theta),
    Phi(m)=m eta(1-c m^(2theta)).

The exact second derivative is

    Phi''(m)=m^(-1)[-2theta(1+2theta)d eta'(q)
                              +4theta^2 d^2 eta''(q)]. (ARE2.1)

Take the unregularized CDE entropy on its active region, with 0<epsilon<1
and d_core=1-q_core:

    eta'(q)=d^(-epsilon)-d_core^(-epsilon),
    eta''(q)=epsilon d^(-1-epsilon).

Equivalently,

    eta(q)=eta(1)-d^(1-epsilon)/(1-epsilon)
                            +d_core^(-epsilon)d.

Writing A=1+2theta(1-epsilon) and B=1+2theta gives the exact identity

    Phi(m)=eta(1)m-c^(1-epsilon)m^A/(1-epsilon)
                              +d_core^(-epsilon)c m^B. (ARE2.2)

At m=1 the negative second derivative in the c^(1-epsilon) term
dominates the positive O(c) term as c tends to zero. Equivalently the
leading coefficient in ARE2.1 is

    -2theta[1+2theta(1-epsilon)]d^(1-epsilon)<0.

This is strict concavity inside an arbitrarily coherent canonical core.
For each fixed sufficiently small c the same strict sign holds for the
regularized eta_kappa when kappa is sufficiently small, by convergence
of eta_kappa',eta_kappa'' at q=1-c. Replacing both atoms by narrow smooth
symmetric bumps preserves the strict sign. The obstruction therefore
does not rely on singular velocity data or on a degenerate center.

For a spatially varying positive mass m(x) with this same fixed velocity
posterior, Gaussian smoothing changes m alone. Therefore

    H Phi(m)=-(1/2)Phi''(m)m_x^2>0

where the probe is concave and m_x is nonzero. After integration over x,
the adaptive entropy can increase under smoothing, in direct contrast
to the fixed-radius bounded Fisher identity. Such profiles are legitimate
instantaneous smooth data for a full stable kinetic evolution; this is
an algebraic obstruction, not a stationary solution or a target
counterexample.

## ARE3 — General ray test and exact scope

For any functional Phi defined on positive velocity measures with Phi(0)=0,
convexity implies that Phi(m pi)/m is nondecreasing in m for each fixed
probability pi. Indeed convexity applied between 0 and m_2 pi gives
Phi(m_1 pi)/m_1<=Phi(m_2 pi)/m_2 for 0<m_1<m_2.

Here Phi(m pi)/m=eta(max_b integral psi((v-b)m^theta)dpi(v)).
Since psi is nonincreasing in absolute value, this quantity is
nonincreasing in m, and is strictly decreasing for many narrow spread
posteriors in the active region. Thus global convexity is impossible
for this simple shrinking-radius entropy, independently of the special
power form used in ARE2.

The adaptive collision/moment power match remains a valid motivation.
ARE1 identifies what a successful argument must additionally pay: the
mixed radius-profile derivative and adverse mass Hessian. No cancellation
with physical transport, controlled replacement entropy, or uniform
zero-smoothing density estimate is established here.

## ARE4 — A complementary exact pair-profile transport identity

The following identity was supplied by `/root/uniform_switching` and
reconstructed here. It has no optimized center and is a separate useful
test of adaptive-radius transport. For a smooth kinetic density f(x,v)
with m(x)>0, finite first velocity moment, and sufficient spatial flux
decay for the displayed integrations by parts, consider only its
transport part f_t=-v f_x. Equivalently, the local identity below holds
on {m>0}, followed by cutoffs whose boundary fluxes are justified to
vanish; no vacuum division is implied. Set

    m=integral f_v dv,       b=m^(-1)integral v f_v dv,
    J(x,r)=m^(-2) double_integral psi((v-w)/r)f_v f_w dvdw,
    r=m^(-theta),           I=integral m J(x,r(m))dx.

Then, with J_r denoting the derivative at fixed f,

    I_t=integral m[2J+theta r J_r]b_x dx
        -2 integral m^(-1) double_integral
             psi((v-w)/r)(v-b)(partial_x f_v)f_w dvdw dx. (ARE4.1)

To check all adaptive terms, let A=m^2J and
P=double_integral psi((v-w)/r)(v-b)(partial_x f_v)f_w.
Differentiation gives A_t=-2b(A_x-A_r r_x)/2-2P+A_r r_t.
Combining this with m_t+(bm)_x=0 and
r_t+b r_x=theta r b_x yields the local identity

    partial_t(A/m)+partial_x(bA/m)
       =m[2J+theta r J_r]b_x-2P/m,

which proves ARE4.1 after boundary cutoffs. Thus spatial radius-gradient
terms cancel in this particular integrated transport identity, but a
new compression term remains.

Writing z=(v-w)/r and zeta=1-psi, it becomes

    I_t=integral m[-2 E(zeta)+theta E(-z psi'(z))]b_x dx
       +2 integral m^(-1) double_integral
                  zeta(v-b)(partial_x f_v)f_w dvdw dx. (ARE4.2)

Here expectations use two independent draws from the local posterior.
No sign is assigned to either compression or the last flux. Collision
and killing terms must be added from the actual equation; ARE4 only
isolates the exact transport contribution. Its cancellation does not
cancel the adverse auxiliary heat Hessian in ARE1–3.
