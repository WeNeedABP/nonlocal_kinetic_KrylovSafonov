# Weighted future stable copies: exact convolution order and its clock cost

Date: 2026-11-13. Author: /root/current_bound.
Abbreviation: WFC.
Status: proved auxiliary construction and a precise critical-clock limitation;
independent audit requested. No current estimate or target resolution is claimed.

This note tests one specific nonlocal replacement for the Gaussian covariance
order in HPR. Terminally weighted future noise restores an exact amplitude /
horizon convolution comparison. Its physical smoothing scale, however, changes
the critical clock. Normalizing the clock restores the physical scale and adds a
favorable entropy term, while losing the displayed Levy-measure comparison.

## WFC1. Fixed-terminal actual-law identity

Fix d>=1, 0<sigma<2, beta>0, nu(dw)=|w|^(-d-sigma)dw, and
L_u w=(-u w,w) in free coordinates. Write

    psi_u(xi)=int [1-cos(xi.L_u w)]nu(dw).

For s<t, r=t-s, define a symmetric infinitely divisible future copy by

    K_(s,t)^(theta,beta)^hat(xi)
       =exp[-theta int_s^t (t-u)^beta psi_u(xi)du].           (WFC1)

Equivalently its Levy measure is

    N_(s,t)^(theta,beta)
       =theta int_s^t (t-u)^beta (L_u)_#nu du.                (WFC2)

These are genuine probability kernels. Their Levy integrability follows by
integrating min(1,|L_u w|^2) on a finite time interval. No Gaussian clock is
observed. At fixed terminal t,

    partial_s K=-(theta r^beta/2) int delta_(L_s w)^2 K nu(dw).
                                                                  (WFC3)

The sign follows directly from differentiating the exponent: removing a
positive initial piece of future noise runs that piece backward.

Let an existing conservative kinetic process have X'=V, zero symmetric
truncation drift, no continuous velocity martingale, and an even predictable
row k_s(w) in [lambda,Lambda]. Let mu_s=Law(X_s-sV_s,V_s) and

    Q_(s,w)(A)=E[k_s(w) 1_{(X_s-sV_s,V_s) in A}].

Its weak forward equation is

    partial_s mu_s=(1/2)int delta_(L_s w)^2 Q_(s,w) nu(dw).  (WFC4)

After convolution by WFC1 and an additional fixed smooth probability
mollifier R_epsilon, write P=mu_s*K*R_epsilon and
Q_w=Q_(s,w)*K*R_epsilon. Then, with t fixed,

    partial_s P
       =(1/2)int delta_(L_s w)^2 [Q_w-theta r^beta P]nu(dw). (WFC5)

This differentiates the original law only through its true generator.
There is no derivative of k_s(w). For r<=T and theta T^beta<lambda,
the posterior residual row Q_w/P-theta r^beta remains uniformly positive.
NPD's scalar physical-power inequality therefore applies with its subtraction
parameter equal to theta r^beta. Full marks and full tails remain present.

The weak identities are first tested on smooth compactly supported functions.
For the smoothed equation, the same L1 Taylor / finite-tail argument as NPD
justifies the signed spatial integral and paired mark cutoffs. No assertion
about local exits, sources, or the sharp family's two-color endpoints is
inserted into this conservative auxiliary identity.

## WFC2. Exact amplitude/horizon order

Fix s, theta1>theta0>0, and put

    C=(theta1/theta0)^(1/beta)>1.

On u in [s,s+r], writing a=u-s, one has

    (Cr-a)/(r-a)>=C,

and consequently

    theta0(Cr-a)^beta>=theta1(r-a)^beta.             (WFC6)

On the additional interval (s+r,s+Cr], the larger-horizon Levy measure is
nonnegative. Therefore

    N_(s,s+Cr)^(theta0,beta)
           >=N_(s,s+r)^(theta1,beta)                 (WFC7)

as Levy measures, and

    K_(s,s+Cr)^(theta0,beta)
       =K_(s,s+r)^(theta1,beta)*H_(s,r)              (WFC8)

for a genuine symmetric infinitely divisible probability H_(s,r).
Increasing r at fixed theta also increases the Levy measure.

The factor C is the smallest possible for this Levy-measure argument.
At u=s the weights have ratio theta0 C^beta/theta1, and continuity gives
a set of slopes of positive measure on which domination fails if this
ratio is smaller than one. The map (u,w)->(-u w,w) is injective for
w!=0, so this slope comparison is a comparison of the actual Levy
measures, not only of their characteristic exponents.

## WFC3. A genuine logarithmic telescope for fixed labels

Let mu be any probability and b any fixed bounded real or finite-dimensional
label carried by it. For 1<gamma<2 define

    V(K)=int |(b mu)*K*R_epsilon|^2
                   /(mu*K*R_epsilon)^(2-gamma).

The integrand Phi(p,q)=|q|^2 p^(gamma-2) is convex. Common convolution and
Jensen imply V(K*H)<=V(K), and conditional Jensen gives

    0<=V(K)<=||b||_infinity^2 int (mu*K*R_epsilon)^gamma.

Keep the SAME mu and SAME b for every r. With
F(r)=V(K_(s,s+r)^(theta0,beta)), WFC7--8 give

    0<=F(r)-V(K_(s,s+r)^(theta1,beta))
                         <=F(r)-F(Cr).             (WFC9)

For every 0<epsilon<R,

    int_epsilon^R [F(r)-F(Cr)]dr/r
       =int_epsilon^(C epsilon) F(r)dr/r
                    -int_R^(CR) F(r)dr/r
       <=log(C) F(epsilon).                        (WFC10)

The coarse edge is displayed before being discarded with its sign.
This works for a single fixed coefficient label or any bounded Hilbert label
by finite-dimensional approximation. It does not integrate infinitely many
physical mark labels against the infinite measure nu. A label changing with
r produces an additional term, as in SMT/NMV.

## WFC4. The restored order has a genuinely slower clock

The noise of WFC1 has velocity scale r^((beta+1)/sigma). Its velocity
characteristic exponent is exactly

    theta psi_0(0,eta) r^(beta+1)/(beta+1).           (WFC11)

After the shear at s, its position scale is
r^(1+(beta+1)/sigma). Thus its scale differs from the ordinary kinetic
stable future copy when beta>0.

There is a sharp elementary test for any proposed comparison of physical
vertical dissipation with this whole auxiliary amplitude dissipation.
For a velocity-only Fourier mode, the physical symbol is psi_0(0,eta),
whereas the auxiliary theta derivative has symbol

    J_r(0,eta)=r^(beta+1) psi_0(0,eta)/(beta+1).

Their ratio is

    psi_0(0,eta)/J_r(0,eta)
                    =(beta+1)r^(-beta-1).          (WFC12)

Hence an inequality of the form

    physical quadratic vertical energy
       <=(constant/r) auxiliary amplitude energy

cannot hold uniformly as r decreases. It would require
beta+1<=constant*r^beta. This Fourier test can be made with periodic
velocity modes and constant position, or with compactly localized wave
packets followed by a large-box limit. Linearizing any smooth convex
density potential around a positive constant gives the same quadratic
test.

Consequently, even if the separate mark-diagonal issue were solved, merely
substituting WFC into a comparison through its auxiliary generator demands
at least the stronger clock r^(-beta-1), not HPR's critical 1/r. WFC10 alone
does not pay that stronger clock. This is a limitation of that comparison
route, not a theorem that every possible use of WFC must fail.

## WFC5. Normalization restores scale and has a favorable exact term

Set

    Jbar_(s,t)=r^(-beta) int_s^t(t-u)^beta psi_u du,
    Kbar^hat=exp[-theta Jbar_(s,t)].

Now the velocity scale is r^(1/sigma). Direct differentiation at fixed t gives

    partial_s Jbar=(beta/r)Jbar-psi_s,
    partial_s Kbar=(beta theta/r)partial_theta Kbar
                         -(theta/2)int delta_(L_s w)^2 Kbar nu(dw).

Accordingly its actual-law smoothed density obeys

    partial_s Pbar
      =(1/2)int delta_(L_s w)^2[Qbar_w-theta Pbar]nu(dw)
                         +(beta theta/r)partial_theta Pbar. (WFC13)

For the absolute convex power E_gamma=int Pbar^gamma, the last term is

    (beta theta/r)partial_theta E_gamma<=0.          (WFC14)

Its sign must be retained. It is not a coefficient-variation error.

This normalized family no longer satisfies WFC7 for theta1>theta0 and any
fixed C. On the old slopes, its two densities relative to du nu are

    theta1(1-a/r)^beta,
    theta0(1-a/(Cr))^beta.

At a=0 they equal theta1 and theta0, respectively. By continuity the
larger-horizon minus larger-amplitude Levy measure is negative on an
interval of old slopes. Thus the positive Levy-difference construction
of WFC8 is unavailable. The same elementary issue occurs for beta=0,
the ordinary future stable copy.

This does NOT by itself exclude an arbitrary non-infinitely-divisible
convolution factor, nor a weaker comparison sufficient for a specific
potential. Such a stronger exclusion is not claimed.

## WFC6. What has actually changed

The useful exact result is WFC5 plus WFC8--10: one may build a same-law
future copy with a true amplitude/horizon convolution telescope and no
physical-time coefficient derivative. WFC12 identifies its exact price.
The normalized alternative preserves a favorable extra entropy dissipation
in WFC13--14, whose potential use has not been established.

Neither construction resolves the physical mark diagonal. In particular,
there is no inference to a full-phase L^gamma occupation estimate:
CSI already rules out every structural superlinear full-phase occupation
bound for unrestricted rows from one fixed smooth initial law. A successful
unrestricted application must instead preserve spatial-only or other native
information that CSI does not obstruct.

Frozen sources checked:

- HPR, research/2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md,
  21d444640e21f14562faea66169944a3793e6160.
- OSC, research/legacy-root/notes/2026-10-27a/one_sided_stable_copy_energy_geometry_20261027a.md,
  b77583fcec43a4c5ca078b037d7c12a7cb680c72.
- SFC, research/legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md,
  e408d5a447d86aa2e26fb8b807dcd2c12fbe1967.
- FIS, research/2026-11-03-window/alternative_full_row_information_split_and_spatial_cancellation.md,
  df0875f018aeacf1cc384dd48cc7ffca13bf2efb.
- CSI, research/2026-11-03-window/alternative_common_start_phase_density_obstruction.md,
  bea4f5ad4d49885a09fdae9fb51b3c94de65084d.
- NPD, same-window notes/nonlocal_power_current_and_markwise_convex_defect.md,
  cbd662110034bd91d4b046d6038b16ba055731ea.
- SMT, same-window notes/actual_stationary_multiscale_mark_telescope_obstruction.md,
  d89d9d3fd760f6ad426570d90a2baad3838e5df0.
- NMV, same-window notes/normalized_mark_variation_and_endpoint_power_loss.md,
  09c6659a22f59bfaf88c10f4c50cfc36f7cff251.
