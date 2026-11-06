# Fractional actual Galilean reset pressure

Date: 2026-10-25. Author: /root/solution_overlap, following a suggestion from
/root/signed_transport.
Status: auxiliary derivation, author checked; separate review requested.

Dependencies reconstructed: OPI1--2 in odd_power_interaction_20261025.md
(97f4aa8f35cfdefe05679692ab2ec09e51225576), SVB2--3 in
sublinear_velocity_barrier_20261025.md
(151c350cd656a8dbadee88bc50f1bc9d625b7c50), and the audited GPR/GJB record
and marking interfaces. All statements below are one-dimensional.

## FGR1. Admissible fractional pressure and its inverse budget

Let p_0<min(1,sigma) be the full-class velocity-barrier power supplied by
VS/SVB for the original bounds lambda,Lambda. Choose

    p_0<beta<min(1,sigma),     p=1+beta,
    kappa_0=sigma-p_0>sigma-beta>0.                  (FGR1.1)

For every fixed receiving u in [-r,r], the shifted actual velocity V-u
has the same predictable even stable bounds before an arbitrary extra
stop. The VS/SVB estimate and bounded initial velocity therefore imply

    sup_(|u|<=r) E integral_0^tau
                         (|V_t-u|+epsilon)^(-(sigma-beta))dt <=C,
                 0<epsilon<=1, tau<=T.              (FGR1.2)

Constants may depend on T and the fixed initial/source velocity bounds.
This is an actual single-particle shifted velocity estimate; no independent
second particle or conditional mean velocity is substituted.

Use GPR's bounded source |V|<R, receiving H in [-r,r], D=R+r, stopping
rule admitting all receiving marks, and BV gate 0<=a<=1. Replace its added
first-reset intensity by

    j_p(t,x,v,u)=q a(t)|v-u|^p H(u)/D^p.             (FGR1.3)

The total rate h_p is at most q, and again

    j_p<=A K,     A=q||H||_infinity D^(1+sigma)/lambda. (FGR1.4)

Let xi_t=exp(-integral_0^t h_p(s,V_s)ds). The survival factor is fixed by
this actual p-pressure clock, independently of the regularization used
in the next proof.

## FGR2. Uniform fractional ray BV

For fixed u and real BV psi define

    M^p_(u,psi)(dy)=E integral_0^tau xi_t psi(t)
                                  |V_t-u|^p delta_(X_t-ut)(dy)dt.

It has a BV density m^p_(u,psi), uniformly over |u|<=r, and

    ||m^p_(u,psi)||_infinity+||D_y m^p_(u,psi)||_TV
                       <=C [||psi||_infinity+TV(psi)],           (FGR2.1)
    ||m^p_(u,psi)||_L1 <=D^p||psi||_L1.             (FGR2.2)

Here C is structural in the fixed source geometry, q,T,beta and the
barrier constants; it is independent of microscopic coefficient scales.

Proof: use OPI's smooth odd function

    h_epsilon(z)=z(z^2+epsilon^2)^((beta-1)/2).

Its full original generator obeys

    |L h_epsilon(V-u)|
             <=C(|V-u|+epsilon)^(-(sigma-beta)),     (FGR2.3)

including the far tail, since beta<sigma. Test Dynkin with

    xi_t psi(t) F(X_t-ut) h_epsilon(V_t-u).

The transport measure has weight

    (V-u)^2[(V-u)^2+epsilon^2]^((beta-1)/2),

which increases to |V-u|^p as epsilon decreases to zero and is at most
D^p before the stop. The generator term is paid by FGR1.2. Endpoint
beta moments, including the stopping overshoot, are bounded by the
VS/SVB stable Lyapunov argument; before the stop |h_epsilon|<=D^beta,
which pays the clock variation and bounded hazard terms. Thus the spatial
distributional derivatives of the regularized transport measures have
uniform finite variation. Their total-variation convergence as epsilon
decreases to zero follows from dominated convergence in the path-time
integral. The limit is BV, with the stated L-infinity bound obtained by
mollification and vanishing at spatial infinity, as in PWR/GPR.

This proof retains the original lower stable bound up to a possible killing
or exit stop and retains the stopping jump. It does not apply that lower
bound to a generator from which killing jumps were deleted.

## FGR3. Actual record, common measure, and joint BV

At the first reset record (Y,U)=(X_S-U S,U). Its exact density is

    zeta_p(y,u)=(q/D^p)H(u)m^p_(u,a)(y).             (FGR3.1)

On GPR's actual crossing event of probability p_G, with V>=c_*>r,
a>=a_*, and all-u endpoint margins, coarea gives

    integral |V-u|^p 1_E(X_t-ut)dt
                   >=(c_*-r)^beta |E|,    E subset I.

Hence

    zeta_p(y,u)>=c_p 1_I(y)H(u),
    c_p=q exp(-qT)a_*(c_*-r)^beta p_G/D^p.          (FGR3.2)

For the CLR cap, the same current-mark and stopping rules as GPR apply.
The loss is at most epsilon_cap=exp(AqT)/C_cap per labeled record, so
two capped laws have common Galilean phase mass at least

    c_p |I|-2epsilon_cap.                           (FGR3.3)

For a bounded BV receiving density H of compact support, joint BV in
(y,u) follows by the exact parameter identity

    partial_u m^p_(u,psi)
       =-p E integral_0^tau xi_t psi(t)
          sign(V_t-u)|V_t-u|^beta delta_(X_t-ut)dt
                      +partial_y m^p_(u,t psi).     (FGR3.4)

The first term is a finite measure of norm at most p D^beta||psi||_L1;
FGR2 controls the second. The GJB smooth-H approximation/product argument
then applies. The capped pre-reset stop is independent of the external
receiving parameter u, and a triggering reset is included, so the same
joint BV conclusion holds after capping.

As in revised GPR, backward near-extremal applications use the absolute
physical record Y=X-U s, with s=s_i-elapsed_time and dX=-V d(elapsed_time).
The coarea orientation reverses; the common physical coordinate, energy
interface, and actual source-cylinder crossing margins must be retained.

## FGR4. The improved tangent weight and the unresolved endpoint

For a deterministic straight path X_t=x_i+c t, the literal fractional
record density away from u=c has the factor

    (q/D^p)H(u)|c-u|^beta a(t_i)xi_(t_i),
    t_i=(y-x_i)/(c-u),

on its clock interval. Thus the tangent degeneracy improves from the
quadratic factor |c-u| to |c-u|^beta. It does not disappear: beta must
strictly exceed the available positive barrier power p_0.

The formal beta=0 test is sign(V-u). Its original collision charge has
inverse scale |V-u|^(-sigma), outside the proved velocity occupation budget.
The above absolute-value proof does not give that endpoint. Signed
integration in u could have cancellations, but no endpoint BV or clock
affinity estimate is asserted here.

Finally these are linear record bounds. Convex mixtures of arbitrarily
many cold path components can retain the same BV ray bounds, so no packing
bound or uniform joint clock overlap follows merely by counting components.
The actual-energy-to-physical-clock comparison left in GPR4 remains open.
