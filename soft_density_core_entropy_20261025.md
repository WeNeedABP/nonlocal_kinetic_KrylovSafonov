# A soft density cutoff pays its own core-entry flux

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **complete auxiliary candidate, author checked; separate review
pending.** This gives a global density-cutoff core-entropy inequality with
all new transport terms paid. Its scale-dependent density consequence is
weaker than the independently developed MSE energy estimate. No fixed-
threshold UI or target estimate is asserted.

Use GCE/CDE notation in d=1, sigma>1, with 2<P<1+sigma,
0<epsilon<1-2/P, and the CDE regularized canonical-cutoff entropy eta=eta_kappa.
The velocity bump, robust root b, Gaussian variance a and bump radius r are
unchanged. The fixed high-core threshold q_core may be increased below.
Write d=1-q, d_core=1-q_core. All estimates are uniform in 0<kappa<=1.
The reference law is the full actual law, or a bounded-hazard/first-large-
jump killed law with the actual source retained. Hard boundary exit sources
are not inserted into the physical entropy identities without derivation.

Inputs: GCE at `26c53c81431ba9b09a13c18b4e917b8da093953d`; CDE at
`8f3bad2bbed49fe68ed4bad5b4ed115dac23068b`; GPM at
`1fc760b423099b4f21ad941f33473aca996fb6ce`; and independently checked SPD
at `666ea96f3fb19da777c96b303329f48712413fdc`.

## SDE1 — A convex cutoff without a density-boundary delta

For a density parameter M>0 define

    L=m eta(q),
    zeta_M(L)=L-M log(1+L/M),
    Phi_M(m,Z)=zeta_M(m eta(Z/m)).

Then

    0<=zeta_M<=L,
    zeta'_M=L/(M+L),
    zeta''_M=M/(M+L)^2,
    L zeta''_M<=zeta'_M,
    zeta'_M<=min(1,L/M).                              (SDE1.1)

The perspective L=m eta(Z/m) is convex in (m,Z); composition with zeta_M
preserves convexity. Both derivatives in Z are supported within the same
canonical high-core branch. Thus no hard density-boundary trace or
multimodal center continuation is required.

Set U=(m,Z), relative flux F=(J,M_c), where M_c is GCE's compact velocity
flux (distinguished here from the density parameter M), and

    S=(-a_0,C),
    Q_Phi=Phi_M-grad Phi_M dot U+(Phi_M)_Z K.

The exact conservative equations from GCE give

    partial_t Phi_M+partial_x[b Phi_M+grad Phi_M dot F]
      =grad Phi_M dot S
          +U_x^T D^2Phi_M F+b_x Q_Phi.                 (SDE1.2)

The exact Gaussian identity is

    partial_a Phi_M-(1/2)partial_xx Phi_M
       =-(Phi_M)_Z R-(1/2)U_x^T D^2Phi_M U_x.          (SDE1.3)

These follow by the ordinary/AC chain rule on the canonical branch, then
extension by the zero cutoff, exactly as in GCE/CDE. Integrating in x and
using the first-moment spatial-flux cutoffs gives

    E_M=integral Phi_M dx,
    H_M=-partial_a E_M>=0,
    0<=E_M<=eta(1)||mu||.

## SDE2 — Every new density-cutoff transport term is controlled

Let W=M_c-qJ=m Cov(V,psi_r), and put

    G=grad L dot F=eta' W+eta J,
    B_M=zeta'_M L-zeta_M,       0<=B_M<=zeta'_M L.

Then

    U_x^T D^2Phi_M F
       =zeta'_M eta'' W q_x+zeta''_M G L_x,
    Q_Phi=zeta'_M eta'K-B_M.                           (SDE2.1)

The heat defect contains exactly

    zeta'_M eta'D b_x^2/2
       +zeta'_M m eta'' q_x^2/2+zeta''_M L_x^2/2.

The compatible score and high core give
|J|^2+|W|^2<=C m^2 dS. Also eta<=d_core eta', and

    (eta')^2<=2 eta eta''.                             (SDE2.2)

For CDE's eta, eta'' is nondecreasing above the threshold. Its upper bound
eta''(q) on the preceding interval implies
eta(q)>=eta'(q)^2/(2 eta''(q)), by integrating the triangle under eta'.
This proves SDE2.2, including the threshold by continuity, uniformly in kappa.
Consequently

    zeta''_M G^2<=C zeta'_M m eta'' dS.                 (SDE2.3)

Thus the new L_x flux is paid by its own additional Gaussian Fisher term,
with the same covariance remainder as the original core entropy.

Furthermore D>=c m/r^2 and K<=C md give

    Q_Phi^2/(zeta'_M eta'D)
       <=C zeta'_M m r^2[eta'd^2+eta^2/eta']
       <=C r^2 d_core^2 zeta'_M m eta'.                 (SDE2.4)

This pays the new density-cutoff compression term. It is not discarded or
assigned a favorable sign. Young's inequality therefore controls all physical
transport terms by theta H_M plus the covariance and root remainders in
SDE2.3–4 divided by theta.

## SDE3 — Full-law pair moments pay the remaining covariance globally

Put

    u_P=2/P,
    mathcal B(t,a,x)=m^2 E_pi|V-b|^P,
    mathcal P_M(t,a,x)=zeta'_M m eta'.

GPM1–2 and SPD give

    integral_0^T integral_core mathcal B dxdt<=C(1+T),  (SDE3.1)

uniformly in a. The conditional variance has the bound
S<=C r^2d+C(M_P^b)^(u_P)d^(1-u_P).

Choose a fixed q_mid strictly between q_core and one. On q>=q_mid,
eta''d^2<=C d eta', so the r^2d part of SDE2.3 is absorbed in collision
whenever theta>=C_* r^(2+sigma). Its tail part obeys

    zeta'_M m eta''(M_P^b)^(u_P)d^(2-u_P)
       <=C M^(-u_P) mathcal B^(u_P)
                              mathcal P_M^(1-u_P).     (SDE3.2)

Indeed zeta'_M<=m eta/M reduces this to boundedness of

    eta^(u_P) eta'' d^(2-u_P)/(eta')^(1-u_P).

Near q=1 the power is bounded by C d^(1-u_P-epsilon*u_P); on compact
subintervals it is bounded directly. On the remaining transition region
q_core<q<q_mid, use S<=(M_P^b)^(u_P) instead. The analogous profile factor
eta^(u_P)eta'' d/(eta')^(1-u_P) is bounded: as q approaches q_core it has
order (q-q_core)^(3u_P-1), and 3u_P-1>0 since P<3. These comparisons are
uniform in kappa; away from q_core, eta' is comparable, with fixed constants,
to (d+kappa)^(-epsilon). Thus the transition creates no baseline source.

Young's inequality in SDE3.2 yields

    theta^(-1) covariance_remainder
       <=c_0 r^(-sigma)mathcal P_M
         +C mathcal B r^(sigma(P/2-1))/(M theta^(P/2)).  (SDE3.3)

Unlike a hard high-density restriction, this is global. The factor M^(-1)
comes from the soft density weight, which suppresses low m sufficiently.

## SDE4 — Closed global entropy inequality and paid parameter drifts

The high-core full collision is at most -c lambda r^(-sigma)m. Its entropy
coefficient is zeta'_M eta'. Ordinary bounded killing contributes the exact
covariance from CDE3 multiplied by zeta'_M; its upper bound is at most
2Q d_core mathcal P_M. For first-large-jump killing, the full-generator
comparison leaves at most Q mathcal P_M, as in CDE4. Assume r is small enough
that the applicable killing cost is absorbed; for the full law Q=0.

After choosing theta>=C_* r^(2+sigma) and the Young fraction small enough,
SDE1–3 prove

    partial_t E_M+theta partial_a E_M
          +c lambda r^(-sigma)P_M
       <=C r^(sigma(P/2-1)) B_a(t)/(M theta^(P/2)),      (SDE4.1)

where P_M=integral mathcal P_M dx and B_a=integral_core mathcal B dx.
This is a genuinely closed global density-cutoff entropy inequality. Its
right side is controlled by the actual pair-moment budget at each fixed a.
The Gaussian auxiliary drift is still toward increasing a.

Two exact parameter identities are also useful:

    r partial_r E_M=integral zeta'_M eta'K dx
                                      <=C d_core P_M,
    -M partial_M E_M=integral B_M dx<=d_core P_M,
    E_M<=d_core P_M.                                  (SDE4.2)

For the second, directly differentiate zeta_M; it gives
-M partial_M zeta_M=zeta'_M L-zeta_M. Therefore a fixed finite positive
radius drift and a fixed finite negative density-threshold drift can be
added to the left of SDE4.1 by using part of the collision damping, after
choosing d_core sufficiently small. This is a paid parameter change, not
an ignored diagonal derivative.

## SDE5 — An actual diagonal bound, and why it is still not UI

Fix P<k_dens<1+sigma. Take

    a=L^2 r^(2+2sigma),      theta=a/r^sigma,
    M=r^(-k_dens),

with L sufficiently large. Along this curve,

    theta dr/da=r^(1-sigma)/(2+2sigma),
    theta dM/da=-k_dens M r^(-sigma)/(2+2sigma).

Choose the fixed core threshold sufficiently high that SDE4.2 pays these
two drifts, retaining half of the collision term. Let G(a) be the physical
time integral of E_M along this parameter curve on a fixed interval [0,T].
Using bounded entropy at both physical endpoints and the uniform B_a time
budget, SDE4.1 gives

    a G'(a)+c_1 G(a)
       <=C[r^sigma+r^(k_dens-P)].                     (SDE5.1)

Here c_1>0 is structural. The nonnegative G is uniformly bounded as a goes
to zero. Multiplying by a^(c_1-1) and integrating from zero is legitimate,
because a^(c_1)G(a) tends to zero. It yields

    G(a)<=C[r^sigma+r^(k_dens-P)].                     (SDE5.2)

The estimates are uniform in the CDE regularization and pass by monotone
convergence. Only small r satisfying the stated killing absorption is used.

For the full law, the independently checked quadratic pair estimate FQD
also gives integral_time integral m_a^2 S_a<=C. At q<=q_mid, maximality of
q and evaluation at the ordinary posterior mean imply S_a>=c r^2. Hence
the mass of {m_a>=H,q<=q_mid} is at most C/(H r^2). On q>=q_mid, eta(q)
has a fixed positive lower bound; zeta_M(m eta) controls a fixed multiple
of m whenever m>=C M. Combining with SDE5.2 proves

    integral_0^T integral_(m_a>=C r^(-k_dens)) m_a dxdt
       <=C[r^sigma+r^(k_dens-P)+r^(k_dens-2)].          (SDE5.3)

This is a scale-dependent tail estimate. The threshold diverges as the
smoothing width tends to zero. It does not bound a fixed-density tail at
arbitrarily fine smoothing, and high-dimension singular continuous measures
remain compatible with this type of bound. The new MSE Riesz-energy theorem
already gives a stronger scale-dependent consequence using p<2.

The value of SDE is the full global density-entry entropy identity and its
paid radius/density drifts. A mechanism reaching the fixed-threshold
zero-smoothing trace, or a complete oscillation estimate, is still absent.
