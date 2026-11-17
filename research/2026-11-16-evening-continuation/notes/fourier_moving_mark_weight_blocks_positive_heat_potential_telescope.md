# Moving mark weights obstruct a positive coefficient-heat telescope

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **MPT26**, version 2.
Status: reconstruction and Gaussian variant of the inherited SMT
countercalibration; independent audit required for the added formulas.

SMT (13 November) ALREADY disproves this normalized positive telescope
with the same balanced annular mechanism, a genuine stable kinetic
copy, and an actual stationary projected law on every positive physical
time interval. Its full source was recovered after MPT v1 was frozen.
The main obstruction below is therefore a reconstruction, not a new
result. The additional calculations are the Gaussian-copy specialization,
the full-real Gaussian initial snapshot, and the explicit total variation
of the changing mark weight. Exact SMT provenance appears in Section 8.

This tests the proposed jump analogue of the Hao--Zhang positive
coefficient-potential telescope. The normalized mark weight has bounded
total mass, but changes with copy age. That change can produce one
positive heat-amplitude gap at EVERY mark scale. The resulting logarithmic
sum is not bounded by one fine potential face.

The example uses finite-head smooth actual rows with fixed ellipticity.
It is not CRP's mismatch between a frozen mark and a new auxiliary mark:
every coefficient is smoothed by the SAME common Gaussian observation,
and the physical mark in its weight is retained exactly. The failure is
the moving-weight telescope itself. No negative occupation theorem or
failure of L^(1+epsilon) regularity is claimed.

## 1. The proposed normalized positive potential

Work first in one velocity dimension, with 0<sigma<2 and the full
symmetric stable measure nu(dw)=c_sigma|w|^(-1-sigma)dw. Put

    a_tau=tau^(1/sigma),
    omega_tau(w)=tau min(1,|w|^2/a_tau^2),
    dmu_tau(w)=omega_tau(w)nu(dw).                      (MPT1)

Its total mass is exactly independent of tau:

    int dmu_tau
      =2c_sigma[1/(2-sigma)+1/sigma]=:C_sigma.          (MPT2)

Fix 1<gamma<2 and 0<theta0<theta1. At a fixed physical input law mu,
pass mu and each markwise coefficient measure q_w mu through the
SAME Gaussian observation g_(theta Sigma_tau). Write

    f_(theta,tau)=mu*g_(theta Sigma_tau),
    B_(w,theta,tau)=((q_w mu)*g_(theta Sigma_tau))/f_(theta,tau),
    V_w(theta,tau)=int f_(theta,tau)^gamma B_(w,theta,tau)^2.

The Gaussian convention is actual covariance 2theta Sigma_tau. The
phase covariance may be the kinetic-shaped positive matrix

    Sigma_tau=a_tau^2 [[tau^2/3,tau/2],[tau/2,1]],       (MPT3)

or just the scalar velocity variance a_tau^2 when only that coordinate
is being observed. Both have velocity variance a_tau^2. For sigma<2,
the matrix in MPT3 increases in Loewner order with tau: writing
r=2/sigma>1, the determinant of its derivative is
tau^(2r)(r+3)(r-1)/12>0, with positive diagonal entries.

The proposed markwise aggregate and its amplitude gap are

    P_theta(tau)=int V_w(theta,tau)dmu_tau(w),
    D(tau)=int[V_w(theta0,tau)-V_w(theta1,tau)]dmu_tau(w).
                                                               (MPT4)

For every fixed w, common-heat convexity makes its bracket nonnegative.
Also P_theta<=Lambda^2 C_sigma int f_(theta,tau)^gamma. These facts
alone do NOT imply a uniform bound of

    int_(tau_min)^tau_c D(tau) d tau/tau                (MPT5)

by one fine potential value or by one fine L^gamma face. Sections 2--5
give explicit finite-head actual rows for which MPT5 grows linearly in
the number of available scales while both faces stay bounded.

## 2. One fixed balanced annular coefficient profile

This is SMT's balanced finite-annulus construction, with harmless
changes of annulus width and frequency ratio.

Choose nonnegative nonzero smooth even functions b_+,b_- with disjoint
compact supports in {1<|z|<3/2}. Put

    I_+=int b_+(z)(1-cos z)nu(dz)>0,
    I_-=int b_-(z)(1-cos z)nu(dz)>0.

Normalize b_+/I_+-b_-/I_- by one fixed positive constant so that the
resulting smooth even b satisfies ||b||_infinity<=1. Then

    int b(z)(1-cos z)nu(dz)=0.                         (MPT6)

There are a fixed subset E of positive mark measure inside that
annulus and b_*>0 with |b|>=b_* on E. No discontinuous sharp mark
cutoff is needed in this construction.

Let n_j=2^j. The supports of b(n_j w) are disjoint as j varies. Fix
one a0>0 and one 0<delta<a0, and, for every finite J, define

    q_J(v,w)=a0+delta sum_(j=1)^J b(n_j w)cos(n_j v).   (MPT7)

All rows have the SAME fixed ellipticity interval
[lambda,Lambda]=[a0-delta,a0+delta]. They are increment-even in w,
smooth in v and in every nonzero physical mark, and independent of
x and physical time. Every receiving mark is retained; outside the
finite union of annuli the multiplier is exactly a0.

For a finite J, q_J-a0 has finite physical mark mass. The actual
process is a stable process with a bounded finite-mark perturbation,
equivalently the finite-mode case of FMP. Thus existence and the actual
law/characteristic identification do not require an infinite-band
construction. No conclusion below relies on an infinite-head limit.

## 3. Exact actual stationarity on the velocity circle

Consider the actual velocity process modulo 2pi. For a smooth periodic
test phi, its generator is

    L_J phi(v)=PV int[phi(v+w)-phi(v)]q_J(v,w)nu(dw).

Lebesgue/Haar averaging of the jth coefficient gives its adjoint action
on the constant density proportional to

    cos(n_j v) int b(n_j w)[cos(n_j w)-1]nu(dw).

The sine part vanishes by mark evenness. The displayed integral is
n_j^sigma times MPT6 with opposite sign, and is zero. Hence

    L_J^*1=0                                           (MPT8)

exactly, not approximately. The baseline stable part also preserves
Haar. To justify stationarity without a formal adjoint assertion, write
the generator as the constant stable generator plus its bounded
finite-mark perturbation. The forward Duhamel equation has a unique
finite-measure solution by the bounded-operator iteration. Haar is a
constant solution because both adjoint actions vanish, so it is the
ACTUAL invariant probability law on the circle.

This can also be realized on the original kinetic real-space process.
Start V_0 from any smooth compact probability density whose 2pi
periodization is Haar, and choose an independent X_0 with the same
property. Because q_J is independent of x, X_0 modulo 2pi stays uniform
conditional on the entire velocity path. V_t modulo 2pi is Haar by
MPT8. Thus (X_t mod 2pi,V_t mod 2pi) has Haar product law at EVERY
physical time. The underlying velocity jumps and X'=V are the original
full real-space dynamics; only this auxiliary observation is periodized.
We do not assert a closed kinetic drift using a wrapped velocity.

## 4. The stationary common-Gaussian gap is exact

Use the actual Haar product phase law just described and a common
periodized Gaussian with covariance MPT3. Its smoothed density is
constant f=(2pi)^(-2). At a mark in the jth annulus,

    B_(w,theta,tau)(x,v)
       =a0+delta b(n_j w)
                      exp[-theta a_tau^2 n_j^2]cos(n_j v).

Consequently the exact potential is

    V_w(theta,tau)
       =C_gamma[a0^2+(delta^2/2)b(n_j w)^2
                                   exp(-2theta a_tau^2 n_j^2)],
    C_gamma=(2pi)^[2(1-gamma)].                         (MPT9)

The same formula in the velocity circle alone uses
C_gamma=(2pi)^(1-gamma). Marks outside all active annuli have only
the constant a0 term. That term cancels from every theta gap.

Fix a number 1<kappa<3/2, for example kappa=11/10, and consider the
disjoint age intervals

    I_j=[n_j^(-sigma), kappa^sigma n_j^(-sigma)].       (MPT10)

On I_j, the number zeta=a_tau n_j lies in [1,kappa]. The exponential
difference

    exp(-2theta0 zeta^2)-exp(-2theta1 zeta^2)

has a fixed strictly positive minimum. On the physical subannulus
n_j w in E, the factor min(1,|w|^2/a_tau^2) is bounded below, and
tau n_j^sigma is between one and kappa^sigma. Therefore MPT9 gives

    D_J(tau)>=c delta^2,    tau in I_j,
                           1<=j<=J,                   (MPT11)

where c>0 is independent of J and j. Each I_j has the fixed logarithmic
length sigma log kappa, and the intervals are disjoint because kappa<2.
For tau_min=n_J^(-sigma) and a fixed tau_c containing I_1,

    BOX:
    int_(tau_min)^tau_c D_J(tau)d tau/tau>=c delta^2 J. (MPT12)

By contrast

    sup_(theta,tau) P_theta(tau)
                          <=C_gamma Lambda^2 C_sigma,  (MPT13)

and every smoothed L^gamma face is just C_gamma. Thus no uniform
positive-potential telescope of MPT5 into a single fine potential or
entropy face can hold. Multiplying MPT12 by a fixed gamma-1>0 does
not repair it as J tends to infinity. Delta may be any fixed small
positive coefficient contrast.

The conclusion remains true for the centered coefficient potential
int f^gamma(B_w-a0)^2, whose amplitude gap is exactly the nonconstant
term of MPT9. It is not caused by the constant coefficient baseline.

## 5. A real-space Gaussian initial snapshot has the same failure

For a second, distinct realization, start the actual full kinetic law
with a standard Gaussian probability density on real phase R^2 and
the same q_J. At the genuine physical initial time s=0, apply the common
Gaussian observation with covariance 2theta Sigma_tau. This is an
actual reachable input law, but this paragraph does not assert that
it remains Gaussian at later physical times.

Put C_theta=I_2+2theta Sigma_tau,

    m_theta=e_v^T C_theta^(-1)e_v,
    s_theta=1-m_theta,
    l_theta=C_theta^(-1)e_v.

The exact conditional Gaussian formula gives, for a mark in annulus j,

    B_w(y)-a0
      =delta b(n_j w) exp(-n_j^2 s_theta/2)
                                      cos(n_j l_theta dot y).

If H_theta=int f_theta^gamma, then the centered quadratic potential is

    V_w^cent(theta,tau)
       =(delta^2/2)b(n_j w)^2 H_theta exp(-n_j^2 s_theta)
                                  [1+exp(-2n_j^2 m_theta/gamma)],

    H_theta=C_(gamma,2)(det C_theta)^[(1-gamma)/2].       (MPT14)

On I_j, n_j a_tau is in [1,kappa], and as j tends to infinity,

    n_j^2 s_theta=2theta(n_j a_tau)^2+O(n_j^(-2)),
    m_theta>=1/2,    H_theta->C_(gamma,2)>0,

uniformly over theta in the fixed interval. Therefore for all
j>=j0, the theta0--theta1 gap in MPT14 is bounded below by
c delta^2 b(n_j w)^2. This gives the same c delta^2(J-j0) lower
bound in MPT12. The faces remain bounded because |B_w-a0|<=delta
and Gaussian convolution contracts the L^gamma norm.

For the uncentered V_w, the a0^2 H_theta difference is nonnegative,
and its linear cosine cross term has size at most C delta exp(-c n_j^2).
It cannot cancel the fixed quadratic gap on the high annuli. Thus the
uncentered potential also fails the proposed fixed-input telescope
in full real space. This is a frozen initial-time statement, separate
from the all-physical-time periodic stationary realization in Section 3.

## 6. The exact weight derivative omitted by a false telescope

For each fixed w and almost every tau,

    partial_tau omega_tau(w)
       =1_(|w|>=a_tau)
          +(1-2/sigma)(|w|^2/a_tau^2)1_(|w|<a_tau).    (MPT15)

There is no delta boundary term for this particular min weight, because
its two formulas agree at |w|=a_tau. The derivative is nevertheless a
signed redistribution of mass between large and small marks:

    int partial_tau omega_tau nu=0,
    int |partial_tau omega_tau|nu=4c_sigma/(sigma tau).
                                                               (MPT16)

Hence, on every positive floor, the exact derivative of the aggregate
potential is

    P_theta'(tau)
      =int omega_tau(w) partial_tau V_w(theta,tau)nu(dw)
        +int partial_tau omega_tau(w)V_w(theta,tau)nu(dw).
                                                               (MPT17)

The first term has the common-heat monotonicity sign when Sigma_tau
increases. The second term has no favorable sign. Even though its
unweighted total mass is zero, V_w depends on the SAME mark and need
not be constant across the two parts. Its generic absolute scale is
C/tau, precisely the nonintegrable term hidden by an invalid
normalization argument.

Equivalently, if one compares V_w at tau and a dilated age K tau and
changes variables in the logarithmic integral, the weight becomes
mu_(tau/K), not mu_tau. That mismatch must be retained. Hao--Zhang's
unweighted identity int[F(tau)-F(K tau)]d tau/tau has no such moving
label measure. A sharp cutoff would additionally have its own moving
cutoff boundary; it cannot be removed merely by writing min in MPT1.

## 7. What this does and does not obstruct

For the actual stationary projected law in Section 3, the SIGNED
physical adjoint current is exactly zero by MPT6--8, while the positive
markwise coefficient-heat cost has the logarithmic lower bound MPT12.
Thus cancellation can be destroyed by estimating each mark separately
before integration. The example does not prove that the actual physical
L^gamma current is large, and it does not rule out a signed symbol or
matrix potential that preserves this cancellation.

This is also not a proof that a Gaussian observation is a subtractable
reverse physical copy for a pure-jump law. That separate generator
issue remains as identified in HZS/HPR. Nor is it a counterexample to
actual spatial L^(1+epsilon) occupation: the rows here are spatially
homogeneous, a class with stronger inherited spatial regularity.

The next executable test is to integrate the SIGNED physical mark
action first and ask whether its actual symbol/aggregate coefficient
admits a bounded potential with the required fine face. Any such
argument must still retain its full physical generator, time faces
and source terms. The positive markwise telescope disproved above
cannot be used as a substitute.

## 8. Exact provenance

- SMT, `../../2026-11-13-continuation/notes/actual_stationary_multiscale_mark_telescope_obstruction.md`,
  **d89d9d3fd760f6ad426570d90a2baad3838e5df0**, ALREADY gives the
  normalized mark weight, balanced smooth annular rows, actual Haar
  stationary kinetic realization, and the linear accumulation versus
  bounded fine face. Its genuine stable-copy version is stronger than
  a merely formal Gaussian calculation as an actual-copy countertest.
  Sections 2--4 here reconstruct that inherited obstruction with a
  Gaussian auxiliary amplitude; they are not a new method obstruction.
- HPR, `../../2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md`,
  gives the source-exact local-Brownian heat rectangle and the unweighted
  scale-difference telescope. Its four faces and final small-(gamma-1)
  absorption are not disputed here.
- PCH, `../../2026-10-30-second-window/age_power_coefficient_heat_potentials.md`,
  **6c2655ba1fcf8a13ef59bfcd09a990a66c2e76c0**, gives the exact common-heat
  convex coefficient potentials and already warns that differentiating
  an age-dependent coefficient normalization is an additional term.
- CRP, `../../2026-11-08-endpoint-communication/notes/coefficient_risk_potential_and_mark_diagonal.md`,
  **3da9aa7a228c9cd3232f34c7d77ee283fad1c1c5**, identifies a DIFFERENT
  mark-diagonal/refit issue. MPT keeps the diagonal and one common
  observation, and tests the subsequent normalized positive telescope.

The separately recorded additions are MPT14's real Gaussian initial
conditional calculation and MPT15--17's explicit weight derivative and
its 1/tau total variation. Infinite-band existence is not an input.
Version 1, blob a718390a1de2ac8b2295295e651b86a198cc9fd7, is preserved
at `../versions/fourier_moving_mark_weight_blocks_positive_heat_potential_telescope_v1.md`.
Version 2 corrects the provenance after the complete SMT source was
read; it does not alter the displayed countercalibration algebra.
