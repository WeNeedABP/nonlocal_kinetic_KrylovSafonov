# Exact current for a martingale solution color inside a frozen jump

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

The terminal-value color used in SCB is a Brownian martingale, not a
passive label. This note retains its extra cross-variation current and
shows that the current has an integrated cost paid by the ORIGINAL
outgoing solution energy. The coefficient/color covariance term remains
explicit; no fixed-prior replacement of the current location is made.

Complete sources read: SCB `solution_color_clock_bridge_20261026.md`,
frozen `f1644c66d1232169415e58be1322de02b0316580`; TTC frozen
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0`; TCG frozen
`861db9db54b33cb30c83610f8904eae8525c6709`; RV1--8 frozen
`854be8fe588980b148089e34f8250469fbaabb62`.

## SIC1. Hidden frozen state and the terminal color

Sample a pre-jump state H=(t,x,v) from an arbitrary probability law,
independently of a Brownian motion B. The odd tail map T_H may depend
measurably on H, but has uniform derivative bounds 0<l<=T_H'<=L.
Fix a current clock size q>0, and for 0<s<q put rho=q-s and

    M_s=P_rho T_H(B_s),       Z_s=(x,v+M_s),
    zeta_s=P_rho [f(t,x,v+T_H(.))](B_s).

The Brownian heat convention is covariance s. At positive residual
length the heat convolutions are smooth. With the hidden state H
retained in the filtration, the two heat martingales satisfy

    dM_s=a_s dB_s,       a_s=P_rho T_H'(B_s),
    d zeta_s=b_s dB_s,   b_s=partial_b P_rho[f(t,x,v+T_H(.))](B_s),
    l<=a_s<=L.                                      (SIC1.1)

The formulas hold up to endpoints in the L2 martingale sense. For
bounded f, no derivative of f is needed. In particular, conditionally
on H,

    E integral_0^q b_s^2 ds
      =Var(f(t,x,v+T_H(B_q))|H)
      <=E|f(t,x,v+T_H(B_q))-f(t,x,v)|^2.             (SIC1.2)

The initial martingale color zeta_0 need not equal f(t,x,v). SIC1.2
does not make that identification.

## SIC2. The two projected weak equations

Let p_s=Law(Z_s), Q_s=E[zeta_s delta_(Z_s)], and use the finite signed
or nonnegative measures

    A_s=E[(a_s^2/2) delta_(Z_s)],
    C_s=E[(a_s^2/2) zeta_s delta_(Z_s)],
    J_s=E[a_s b_s delta_(Z_s)].

Here 0<=f<=1, so 0<=Q_s<=p_s; J_s may be signed. Applying Ito to
phi(Z_s) and zeta_s phi(Z_s) gives, in distributions,

    partial_s p_s=partial_vv A_s,
    partial_s Q_s=partial_vv C_s-partial_v J_s.    (SIC2.1)

The mixed term in the second identity is exactly
E[a_s b_s partial_v phi(Z_s)]. Thus omitting J_s would be incorrect,
even though zeta itself is a martingale. Physical position is frozen
during this noise interval; no transport term belongs in SIC2.1.

## SIC3. Exact Gaussian-smoothed posterior identity

Independently sample the future clock covariance C_h from TCG. For a
fixed realization and h>0 choose 0<theta<l^2/2 and convolve with the
centered Gaussian G_s of covariance

    2 theta [rho E_v+C_h].

The derivative of its covariance as s increases contributes
-theta partial_vv. Write

    P=G_s*p_s,       Q=G_s*Q_s,       m=Q/P,
    F=G_s*(A_s-theta p_s),
    U=G_s*(C_s-theta Q_s),
    J=G_s*J_s,       K=U-m F.

These are smooth densities in phase space, with P>0. Furthermore

    (l^2/2-theta)P<=F<=(L^2/2-theta)P,
    K=P Cov(a_s^2/2,zeta_s | Z_s+Gaussian=observed point).

The smoothed equations are

    partial_s P=partial_vv F,
    partial_s Q=partial_vv U-partial_v J.          (SIC3.1)

Whenever the displayed spatial integrations are justified, the
posterior second moment R(s)=integral Q^2/P satisfies exactly

    R'(s)=-2 integral F |partial_v m|^2
           +2 integral K partial_vv m
           +2 integral J partial_v m.             (SIC3.2)

One can first take bounded pre-state support, compact phase-space
cutoffs, and s in a closed subinterval of (0,q); the Gaussian formulas
then justify differentiation and integration by parts. The same identity
holds more generally when these terms are integrable and the cutoff
boundary terms vanish. No automatic original unsmoothed chain rule is
being inferred for arbitrary singular laws.

For the algebra, substitute U=mF+K into
integral [2m partial_vv U-m^2 partial_vv F]
and use (m^2)''=2(m')^2+2m m''. The remaining first-derivative current
integrates to +2 integral J m'. The signs in SIC3.2 are therefore fixed.

## SIC4. The extra martingale-color current is paid by original Gamma

Set c_*=l^2/2-theta>0. Conditional Cauchy--Schwarz gives

    integral J^2/P
        <=E[a_s^2 b_s^2]<=L^2 E b_s^2.

Consequently, for every eta>0,

    2 integral J partial_v m
      <=eta integral F |partial_v m|^2
         +(L^2/(eta c_*)) E b_s^2.                (SIC4.1)

In particular eta=1 absorbs half the first negative term in SIC3.2.
This estimate is independent of the realized future covariance and h.
It involves NO inverse-covariance leverage.

Integrate SIC4.1's remainder over 0<s<q and over the actual stable clock
measure c_alpha q^(-1-alpha)dq. The exact tail-map representation of
the SAME actual marginal kernel and SIC1.2 give

    integral_0^infinity c_alpha q^(-1-alpha)dq
          E integral_0^q b_s^2 ds
                    <=E_H Gamma_K(f)(H).          (SIC4.2)

This includes all clock sizes; unlike SCB's leverage-weighted estimate,
no current-size cap Q is required. The analogous statement for LTB's
q-dependent linear repair uses its actual repaired marginal kernel.
Integrating over an auxiliary horizon 0<h<H_aux merely multiplies the
right side by H_aux. Integrating over the original physical pre-jump
occupation then yields at most

    C H_aux E integral Gamma_K(f)(physical age,Z) d age.
                                                           (SIC4.3)

Thus the extra current introduced by a legitimate terminal martingale
color is quantitatively affordable in the near-extremal original-law
regime. It is not an unpaid singular Palm/leverage term.

## SIC5. The coefficient/color covariance is still a separate term

After SIC4 the remaining noncoercive term in SIC3.2 is exactly

    2 integral P Cov(a_s^2/2,zeta_s | observation) partial_vv m.

SCB allows replacing zeta by the start solution color in suitable
two-amplitude variance differences, with a leverage-weighted error paid
by original Gamma. It does not, by itself, bound this Hessian pairing.
In particular Gaussian posterior Hessians cannot be bounded pointwise
by a covariance leverage times a uniform posterior variance constant
for an arbitrary prior; an additional integrated argument is needed.

Even after freezing the color, the observed prior location Z_s still
depends on q and s through the actual state-dependent tail map. FPV's
fixed-prior telescope is therefore not yet applicable. SIC supplies
the correct original-observable current and pays its additional energy
term; it does not resolve the covariance/Hessian or spatial-overlap
interfaces, and does not prove the target estimate.
