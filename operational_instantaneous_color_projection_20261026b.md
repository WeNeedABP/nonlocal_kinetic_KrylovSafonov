# Instantaneous solution color gives a paid local projection defect

Date: 2026-10-26. Author: /root/clock_hessian.
Status: auxiliary positive interface proved below; observability remains
open. This uses actual original solution energy, not an arbitrary frozen
label hypothesis. It does not assert a strong local PDE for the solution.

Read inputs: GCL actual_graph_completed_clock_lift_20261026.md;
GSC global_solution_color_clock_20261026.md (c899cd0764ae0305ac26064ef22319db8f578479);
SIC solution_color_interpolation_current_20261026.md
(957a5aada3964f428f389fce9cee75af0ec5a645); FCR
full_clock_color_replacement_20261026b.md
(ee5580d7671a020f3b6d2cdf5066f05970c1f1c1).

## OIP1. Project before adding the observation Gaussian

At fixed physical age r, current size q and interpolation time 0<s<q,
use the existing actual prestate H=(t,x,v), frozen odd tail map T_H,

    rho=q-s, M_s=P_rho T_H(B_s), Z_s=(x,v+M_s),
    zeta_s=P_rho[f(t,x,v+T_H(.))](B_s),
    a_s=P_rho T_H'(B_s), kappa_s=a_s^2/2,
    d zeta_s=b_s dB_s.

The instantaneous solution color is f_r(Z_s)=f(t,x,v+M_s). It is a
single-valued function of CURRENT phase, unlike the heat-martingale color.
All conditional expectations below keep r,q,s fixed. Let p=Law(Z_s) and
use measures absolutely continuous with respect to p:

    Q=E[zeta_s delta_Z], A=E[kappa_s delta_Z],
    C=E[kappa_s zeta_s delta_Z], J=E[a_s b_s delta_Z],
    abar=dA/dp, D=Q-f_r p, R=C-f_r A,
    K=C-abar Q=R-abar D.                                  (OIP1.1)

Here ell^2/2<=abar<=L^2/2 p-almost everywhere. The letter K in (OIP1.1)
is a projected memory defect, not the original Levy kernel.
The covariance identity is EXACT:

    dK/dp=Cov(kappa_s,zeta_s | Z_s)
          =E[(kappa_s-abar)(zeta_s-f_r(Z_s)) | Z_s].       (OIP1.2)

Thus the coefficient/color covariance due to the hidden PRESTATE memory
vanishes if the martingale color equals the instantaneous phase color.
This assertion is before an external observation Gaussian; adding that
Gaussian again mixes distinct current states and creates another covariance.

For a measure D<<p, write ||D||_(p,2)^2=integral |dD/dp|^2 dp.
Conditional Jensen and bounded kappa give

    ||D||_(p,2)^2+||R||_(p,2)^2+||K||_(p,2)^2
        <=C E|zeta_s-f_r(Z_s)|^2.                        (OIP1.3)

Also E Var(zeta_s|Z_s)<=E|zeta_s-f_r(Z_s)|^2. These estimates require
no density for p, which may be singular in x.

## OIP2. Full actual-energy payment of the projection defects

Let A_h be the vertical Schur complement of an independent FULL stable
copied covariance, and integrate along the original physical prestate
occupation up to T. Write E for its original Gamma energy. Since

    |zeta_s-f_r(Z_s)|^2
       <=2|zeta_s-f(H)|^2+2|f_r(Z_s)-f(H)|^2,

the two all-clock FCR estimates imply

    E_copy integral_0^T dr integral_0^H dh integral nu(dq)
       integral_0^q ds
       [||D||_(p,2)^2+||R||_(p,2)^2+||K||_(p,2)^2]
                         /(q-s+A_h)
       <=C H E [1+log(1+C T/(H E))].                    (OIP2.1)

Interpret the right side continuously as zero when E=0. All q>0 and
all copied h in (0,H) are retained; no leverage threshold is discarded.
The priors inside the norms remain the actual current interpolation
priors. No fixed-prior replacement has occurred.

Separately SIC's quadratic variation and conditional Jensen give

    integral_0^T dr integral nu(dq) integral_0^q ds
                           ||J||_(p,2)^2<=L^2 E.        (OIP2.2)

Thus hidden-memory coefficient errors have a quantitatively small
weighted L2 norm, while the first-order martingale current has a directly
paid L2 norm. This is stronger information than merely knowing the
projected diffusion coefficient lies in an ellipticity interval.

## OIP3. The precise local weak equations

SIC's exact equations can now be written with the SAME projected local
coefficient for mass and martingale color:

    partial_s p=partial_vv(abar p),
    partial_s Q=partial_vv(abar Q+K)-partial_v J.          (OIP3.1)

Equivalently, for a smooth test psi compactly supported inside 0<s<q,

    integral [f_r p partial_s psi+f_r A partial_vv psi]ds
       =-integral [D partial_s psi+R partial_vv psi
                                      +J partial_v psi]ds.             (OIP3.2)

The measures pair with the corresponding test functions in phase space.
No derivative of abar, the original state-dependent tail map, or p is
used. The equality follows by substituting Q=f_r p+D and C=f_r A+R
into the exact weak colored equation.

For a family of such tests, integrate over physical r, q and copied h.
Let dPi denote that product measure, including copy expectation. Put

    X=C H E [1+log(1+C T/(H E))].

Cauchy--Schwarz in (OIP3.2), using (OIP2.1--2), bounds its right side by

    C sqrt(X) [integral dPi integral p
           (q-s+A_h)(|partial_s psi|^2+|partial_vv psi|^2)]^(1/2)
      +C sqrt(H E) [integral dPi integral p|partial_v psi|^2]^(1/2).
                                                               (OIP3.3)

Here dPi includes ds over (0,q); tests are assumed to make the displayed
dual norms finite. This is an explicit weighted negative-order PDE
control, with a second-order defect and a first-order current. It is NOT
a bounded or Lp strong source estimate for f_r.

## OIP4. The instantaneous Ito source is not silently removed

Within a frozen Brownian interval, ordinary Ito gives

    d f_r(Z_s)=kappa_s f_vv(Z_s)ds+a_s f_v(Z_s)dB_s,
    d(zeta_s-f_r(Z_s))
       =(b_s-a_s f_v(Z_s))dB_s-kappa_s f_vv(Z_s)ds.       (OIP4.1)

Accordingly, even for a smooth solution the drift kappa f_vv is present.
The weak combinations of D,R,J in OIP3 encode it; OIP2 does not bound
its absolute value or the quadratic variation of the difference process.
The physical PDE controls the original nonlocal L_K f and transport,
which is a different quantity.

This distinction survives all actual target constraints. For the constant
stable kernel of order sigma in (0,2), take a stationary smooth solution

    f_N(t,x,v)=1/2+N^(-beta) sin(Nv), sigma<beta<2,
    h_N=-L_K f_N.

For sufficiently large N it lies in [0,1]. It is a classical solution of
the original equation, with ||h_N||_infinity=C N^(sigma-beta)->0 and
Gamma_K(f_N)<=C N^(sigma-2beta)->0 everywhere. Nevertheless the supremum
of |kappa f_N,vv| in the identity-map Brownian interpolation is a positive
constant times N^(2-beta), which diverges. Thus replacing the operational
source by the original small source/energy is false even for an actual
smooth constant-kernel solution. This example checks the interface only;
it does not contradict Holder regularity or OIP's weak defect estimates.

## OIP5. Graph-clock and local-theorem applicability

GCL gives operational characteristics dX=-b(u)Vdu and
 dV=sqrt(a(u))A_u dW, with a+b=1 and ab=0 almost everywhere.
The mass equation conditioned on the clock has a uniformly bounded
projected coefficient only on {a=1}; it has no diffusion on {b=1} and no
transport on each inserted noise interval. GSC's physical source cancellation
also includes the disclosure seams. It is valid in its nonanticipating
filtration, not after revealing the entire future clock.

Primary source checked on 2026-10-26:
Z. Hao and X. Zhang, Harnack estimates for nondivergence kinetic equations,
arXiv:2609.15534v1 (14 September 2026),
https://arxiv.org/html/2609.15534v1, especially (2.1), Theorem 2.8 and
Theorem 1.1. Their adapted-process result assumes velocity ellipticity
at every time and the usual simultaneous kinetic transport. GCL does not
meet these hypotheses. Moreover OIP3 supplies measure-valued derivative
errors, not their strong supersolution inequality. Therefore that theorem
cannot presently be applied to this lift or its instantaneous color.

## OIP6. The remaining positive observability task

OIP1--3 make the intended bridge precise: on the ACTUAL graph interpolation,
solution color is approximately a function of current phase, and its
prestate-memory failure is paid in weighted L2 by original Gamma. An
observability theorem compatible with the disjoint clocks, disclosure
seams and the weak defect norms could use this information without
requiring a generic frozen-prior current bound.

Such a theorem has not been proved here. Dividing Q by p formally
introduces a density-score drift 2 partial_v(abar p)/p; neither it nor
second derivatives of an adjoint test have an available uniform bound.
Discarding K because its undifferentiated norm is small, ignoring the
instantaneous Ito source, or applying simultaneous-clock Harnack would
each leave a real gap. The alternative common-reset relay investigation
is proceeding separately. The exact target remains unresolved.
