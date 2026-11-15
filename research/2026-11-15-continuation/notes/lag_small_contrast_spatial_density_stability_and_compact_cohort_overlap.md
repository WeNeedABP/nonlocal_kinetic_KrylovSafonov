# Small contrast gives quantitative spatial-density stability against the full stable baseline

Date: 2026-11-15 UTC.
Author: /root/lag_flux.
Abbreviation: **SDS**, version 1.
Status: complete candidate lemma and scoped overlap corollary; fresh audit requested.

Provenance: the author extracted the nonzero-order estimate from CFR after its fresh audit. /root requested a separate quantitative stability statement and suggested the self-contained Gaussian-subordination lower bound used below. The broader AFC-plus-controllability route is being investigated separately by /root/independent_route. No assertion from that unfinished route is used.

## 1. Main actual-law estimate

Use the full-mark fixed-envelope row CFE1, with all its hypotheses. In particular the finite phase centers are fixed, the complex Borel amplitudes are dominated by a common fixed positive mark envelope of total mass at most one, and the complete original row is driven throughout by global transport X'=V. Write

    kappa=|epsilon|/a_0.

Let P^q and P^0 denote respectively the ACTUAL original evolution and the complete constant-row stable kinetic evolution of coefficient a_0. Start both from the same arbitrary finite signed phase measure mu of total variation at most M. Write rho_q and rho_0 for their spatial densities.

After reducing the structural small-contrast threshold if necessary, on every fixed strip h<t<2h,

    integral_h^(2h)||rho_q(t)-rho_0(t)||_(C_b^alpha)dt
                       <=C_alpha kappa M,
                          0<=alpha<1/4.                    (SDS1)

More generally,

    ||rho_q-rho_0||_(L^q_t C_b^alpha_x)
                       <=C_(q,alpha) kappa M,              (SDS2)

for the same range as AFC:

    1<=q<1+1/(4d),
    0<=alpha<(d+1/4)/q-d.

All norms are essential in time. The constants retain CFE's uniformity in the finite phase library, complete mark activity, coefficient variation and initial distribution. Individual state-Lipschitz constants are used only in the existing full-mark convergence step and do not enter SDS1--2.

This is a quantitative comparison of the two spatial laws on their genuine common physical time strip. It is not a pointwise comparison of phase-space transition densities.

## 2. Removing the zero-order term

First restore the baseline below a physical cutoff delta, exactly as in CFE5. The actual finite-activity perturbation has the exact Dyson expansion. Its zero-order term is precisely the full constant-row evolution from the SAME initial measure. Hence, with Phi the spatial Fourier transform,

    |Phi_(q_delta)(t;k)-Phi_0(t;k)|
             <=M sum_(K>=1)|epsilon|^K W_K(t,k).             (SDS3)

The complete positive-word weights are those used in CFR/CFE. In particular the bound W_K<=a_0^(-K) gives

    |Phi_(q_delta)-Phi_0|
                      <=M kappa/(1-kappa)                 (SDS4)

at every fixed frequency and time, without an initial moment.

CFR22, at the small-contrast choice giving block exponent -1/4, bounds the K-th integrated block by

    C M c^(-K) (K+1)^B (D C_beta)^(K/p') N^(-1/4),

where B and all constants are structural apart from the stated strip dependence. Fix a structural contrast threshold for which

    r=(|epsilon|/c)(D C_beta)^(1/p')<=1/2.

Then sum_(K>=1)(K+1)^B r^K<=C_B r. Multiplying by the initial variation factor and summing SDS3 gives

    integral_h^(2h) integral_(N<=|k|<2N)
       |Phi_(q_delta)-Phi_0| dk dt
                         <=C kappa M N^(-1/4).             (SDS5)

The factor kappa is not lost into a uniform constant. The baseline and cutoff law have not been replaced by different initial data.

For full activity, MTS gives pointwise convergence Phi_(q_delta)->Phi_q for each fixed (t,k), uniformly in the starting state. The baseline Phi_0 is independent of delta. Fatou passes SDS4 and SDS5 to the full original law, with the same constants. This passage uses no frequency-uniform coupling error and no full-law formal Dyson expansion.

Set A_N(t)=integral_(N<=|k|<2N)|Phi_q-Phi_0|dk. Equations SDS4--5 give

    ||A_N||_L1<=C kappa M N^(-1/4),
    ||A_N||_Linfinity<=C kappa M N^d.

The identical scalar interpolation and dyadic Fourier inversion used in AFC prove SDS1--2. Low frequencies are controlled by SDS4 and their finite volume. The baseline Fourier transform is absolutely integrable at positive times, and CFE already identifies rho_q with the actual measure; equivalently the inverse of the absolutely integrable Fourier difference identifies their difference directly.

## 3. Uniform starts and literal birth-time mixtures

A deterministic start at time s is covered by replacing physical time r by s+u. The phase centers become xi_j and zeta_j-s xi_j, while the amplitudes become a_j(s+u,w). The same fixed envelopes still dominate them, so every constant in SDS1--2 is uniform in s on a prescribed finite time strip.

Let nu_i(ds,dz), i=0,1, be finite positive birth measures, with all birth times in a fixed compact interval I and all initial phase states z=(x,v) in a fixed compact set K. Let J be a fixed observation-time interval lying strictly after I. Assume

    0<h<=t-s<=H<infinity,    s in I, t in J.

Continue EVERY retained birth with the SAME original full row q. Define the unnormalized spatial cohort measure

    m_i^q(t,dx)=integral nu_i(ds,dz)
                         P^q_(s,t,z){X_t in dx},

and define m_i^0 similarly for the stable baseline. Write their densities as rho_i^q,rho_i^0 and their total cohort masses as M_i.

A finite dyadic cover of the lag range [h,H], followed by Fubini and the triangle inequality, gives

    integral_J ||rho_i^q(t)-rho_i^0(t)||_Linfinity dt
                              <=C_(h,H,J) kappa M_i.        (SDS6)

The births are not moved to a common time and their labels are not resampled. Positivity permits the indicated Fubini bound; all later paths remain in the original continuation. More generally the same statement holds for a finite signed birth measure using its variation.

## 4. The compact baseline lower bound, proved with complete tails

For the constant row a_0, the spatial noise accumulated over a lag tau has characteristic function

    exp[-s_tau |k|^sigma],
    s_tau=a_0 tau^(1+sigma)/(1+sigma).                       (SDS7)

Indeed, the velocity stable noise at elapsed time r enters X_tau with multiplier tau-r; its complete stable symbol integrates to a_0 integral_0^tau (tau-r)^sigma dr.

For completeness its spatial density has a strictly positive uniform lower bound on any prescribed compact set of displacements and any compact positive lag interval. Put alpha=sigma/2 in (0,1). The Poisson sum with Levy measure

    [alpha/Gamma(1-alpha)] u^(-1-alpha)du

defines a finite positive subordinator value S_s whose Laplace transform is exp(-s lambda^alpha). Finiteness follows from integrability of u near zero and finite large-jump rate; positivity follows by letting lambda tend to infinity in that Laplace transform. Its scaling is S_s equal in law to s^(1/alpha)S_1.

Conditional on S_s, take a centered Gaussian with Fourier transform exp(-S_s|k|^2). The resulting Gaussian mixture has characteristic function exp(-s|k|^sigma), exactly SDS7. Choose an interval [u_0,u_1] contained in (0,infinity) carrying positive probability for S_1. If s varies in a fixed compact positive interval, the corresponding S_s values on this event lie in one fixed interval [a,b] contained in (0,infinity).

For |y|<=R,

    p_s(y)>=P{S_1 in [u_0,u_1]}
            min_(a<=u<=b, |y|<=R)
                 (4 pi u)^(-d/2) exp[-|y|^2/(4u)] >0.        (SDS8)

This is a lower bound from the full stable law, not a truncation or a replacement of its tails. Fourier integrability supplies its continuous representative.

For compact birth states K, lags in [h,H], and a prescribed bounded output ball B, the displacements x-x_s-(t-s)v_s remain in a compact set. Thus SDS8 gives

    rho_i^0(t,x)>=c_K M_i,     t in J, x in B,               (SDS9)

where c_K>0 depends only on the indicated compact geometry and structural parameters.

## 5. A scoped averaged spatial-overlap consequence

For nonnegative functions a,b,A,B,

    min(a,b)>=min(A,B)-|a-A|-|b-B|.

Using SDS6 and SDS9,

    integral_J integral_B min(rho_0^q,rho_1^q) dx dt
       >=c_K min(M_0,M_1)|J||B|
                       -C kappa(M_0+M_1)|B|.               (SDS10)

In particular, if 0<m_*<=M_i<=M^* and kappa is further restricted by the explicit positive right-hand side of SDS10, the two actual spatial cohort laws have a uniform positive overlap on J times B. The extra smallness may depend on K, h, H, J and the mass ratio; it is not silently identified with the original universal CFR threshold.

This is a genuine lower communication statement for the stated compact cohorts and small-contrast row. It does not require the two initial phase measures to overlap, and does not compare two independently chosen rows.

## 6. Endpoint-ground and spatial-decoder version

A bounded final-velocity restriction can be imposed at a controlled cost using the ORIGINAL even row. If the initial velocities belong to a fixed ball and the time horizon is at most H, then uniformly in all such rows,

    P{sup_(s<=r<=t)|V_r|>R}<=C_H R^(-sigma)                (SDS11)

for sufficiently large R. To verify this, split physical marks at a fixed multiple of R. The probability of at least one larger proposal is at most C_H R^(-sigma). The remaining original-even compensated martingale has quadratic variation at most C_H R^(2-sigma); Doob's inequality gives the same tail power. No moment of the untruncated large jumps is taken.

Let rho_(i,R)^q be the spatial density restricted to |V_t|<=R. It is dominated by rho_i^q, and its omitted spacetime mass is at most C_H |J| M_i R^(-sigma). Therefore

    integral_(J times B) min(rho_(0,R)^q,rho_(1,R)^q)
       >=integral_(J times B)min(rho_0^q,rho_1^q)
                         -C_H |J|(M_0+M_1)R^(-sigma).       (SDS12)

Choose R once so this loses at most half of the positive overlap in SDS10. For any bounded continuous ground g>0, its minimum g_R on the velocity ball is positive. The actual endpoint-ground spatial measures

    m_i^g(t,dx)=integral nu_i(ds,dz)
                    E^q_(s,t,z)[g(V_t)1_(X_t in dx)]

have densities rho_i^g>=g_R rho_(i,R)^q. Hence they retain a positive averaged spatial overlap. The same conclusion holds if an additional positive path weight is bounded below by a fixed constant; no change of the driving row is involved.

Consequently every measurable ONE spatial decoder theta(t,x) in [0,1] satisfies

    integral_J sum_(i=0,1) integral
           |theta(t,x)-i|^2 m_i^g(t,dx) dt >=c>0,           (SDS13)

because the minimum of a theta^2+b(1-theta)^2 is ab/(a+b)>=min(a,b)/2. This statement concerns the actual common spatial output and the immutable cohort labels.

SDS13 does not by itself transfer an arbitrary full-phase native field to such a spatial decoder. That receiving-curvature/velocity-alignment interface must still be proved or supplied with its exact native work budget. Nor does SDS establish communication for unrestricted contrast or arbitrary measurable q.

## Exact bindings

- CFR v1: 2e3a9f0d9fbad985aba2f755fc876d95b40967ec.
- Fresh CFR audit: d364de737e1cfd4dc1c6dacb68d2d269c0e047d7.
- AFC v1: e8911003f79a18cefee97b453b59452e7c199a2e;
  exact-version collaborative review a8be05f7b2fee69a7888f1f874fdd22cf41a55e8.
- CFE v1, lag_full_mark_fixed_envelope_rows_inherit_small_contrast_spatial_columns.md:
  507aa2ee372ac5c58b9d1588c354b09478fbb8e7;
  fresh extension audit 0cda352b824a9775f9060191e44cad8fd29bcde4.
- MTS original-law coupling: 829a206ea3694248868a90b38d7df827371eae99.

This new version was created through the authorized GitHub connector after executor access became unavailable. No inaccessible local write or new shell computation is claimed. The fixed deadline remains 2026-11-16 00:37:22 UTC.
