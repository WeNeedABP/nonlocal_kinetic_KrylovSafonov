# Gaussian output pair moments and a high-density entry estimate

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **complete auxiliary candidate, author checked; separate review
pending.** The pointwise entropy remainder is estimated on a specified
high-density region. Localizing the physical entropy to that region has
additional fluxes and is not asserted for free.

Inputs: SPD at `666ea96f3fb19da777c96b303329f48712413fdc`, independently
checked; GCE at `26c53c81431ba9b09a13c18b4e917b8da093953d`; CDE at
`8f3bad2bbed49fe68ed4bad5b4ed115dac23068b`, independently checked.
Work in d=1, sigma>1, with a fixed power 2<P<1+sigma and an actual full
law or the product surviving law under independent stopping. The physical
entropy identities retain their own source/regularity hypotheses.

## GPM1 — Exact Gaussian output transfer

Let m_a(x)=integral G_a(x-y)dmu(y,v) and let pi_(a,x) be its velocity
posterior. Two independent copies W,W' of this same posterior satisfy

    integral_R m_a(x)^2 E_(pi⊗pi)|W-W'|^P dx
      =double_integral G_(2a)(y-z)|v-w|^P
                                      dmu(y,v)dmu(z,w).  (GPM1.1)

This is Tonelli and the exact Gaussian product integral
integral G_a(x-y)G_a(x-z)dx=G_(2a)(y-z). In particular SPD gives

    integral_0^T integral_R m_a(t,x)^2
                   E_(pi⊗pi)|W-W'|^P dxdt<=C(1+T),      (GPM1.2)

uniformly in a>0. This is a Gaussian-output statement, not a change of
measure on an actual receiving path. Its density weight is m_a squared.

## GPM2 — Recentring the P moment at the compatible robust root

Let b be the canonical high-core maximizer of the GCE profile, and put
q=E_pi psi_r(V-b), d=1-q, u=E_pi V. Normalize the compatible score chi_r
so it equals its argument in a fixed neighborhood of zero. Stationarity
gives E_pi chi_r(V-b)=0. The score difference
(V-b)-chi_r(V-b) vanishes in that neighborhood and is bounded by C|V-b|
elsewhere. The posterior mass of that complement is at most Cd.
Holder therefore gives

    |u-b|^P<=C d^(P-1) E_pi|V-b|^P.

For a sufficiently high fixed core threshold, depending also on P,

    E_pi|V-b|^P
      <=2^(P-1)[E_pi|V-u|^P+|u-b|^P]
      <=C E_pi|V-u|^P
      <=C E_(pi⊗pi)|W-W'|^P.                           (GPM2.1)

The last inequality is Jensen conditional on W. The absorption requires
only a fixed small deficit, not a small velocity moment. Finite posterior
pair moment implies finite P moment about some point and hence a finite
ordinary mean; by GPM1 this holds almost everywhere on the integrated
positive-density region. The inequalities are applied there.

Writing M_P^b=E_pi|V-b|^P, GPM1–2 prove

    integral_0^T integral_(q>q_core) m_a^2 M_P^b dxdt
                                      <=C(1+T)=:B_P.    (GPM2.2)

No unweighted global P-th velocity moment is needed or inferred.

## GPM3 — The tail covariance has a collision-absorbable weighted form

Choose 0<epsilon<1-2/P, and use the regularized CDE entropy eta_kappa.
Set u_P=2/P in (0,1), and at a high-core point write

    B=m_a^2 M_P^b,
    F_kappa=m_a(d+kappa)^(-epsilon),
    R_kappa=m_a eta''_kappa(q)
                             |Cov_pi(V,psi_r)|^2.

The covariance bound |Cov|^2<=d S and the conditional tail estimate give

    S<=C r^2d+C(M_P^b)^(u_P)d^(1-u_P).

Consequently

    R_kappa<=C r^2 d F_kappa+R_(tail,kappa),
    R_(tail,kappa)
      <=C m_a(M_P^b)^(u_P)
                  d^(2-u_P)(d+kappa)^(-1-epsilon).      (GPM3.1)

The core term follows from d^2/(d+kappa)<=d. On the region m_a>=M>0,

    R_(tail,kappa)
       <=C M^(-u_P) B^(u_P) F_kappa^(1-u_P).             (GPM3.2)

Indeed the ratio of the left side to the same expression with m_a^(-u_P)
in place of M^(-u_P) is

    d^(2-u_P)(d+kappa)^(-1-epsilon*u_P)
          <=d^(1-u_P-epsilon*u_P)<=1.

The last exponent is positive under epsilon<1-u_P. This proves the estimate
uniformly in kappa, including zero deficit by its zero covariance.

For any theta>0 and any fixed small collision fraction c_0>0, Young gives

    theta^(-1) R_(tail,kappa)
       <=c_0 r^(-sigma)F_kappa
         +C B r^(sigma(P/2-1))/(M theta^(P/2)).           (GPM3.3)

The constant depends on c_0 and the structural parameters. The root-gradient
Young remainder has the additional bound

    eta'_kappa K^2/D<=C r^2d^2 F_kappa.

Thus the core part of GPM3.1 and this root part are also absorbed by a small
fraction of r^(-sigma)F_kappa whenever

    theta>=C_* r^(2+sigma),                            (GPM3.4)

with C_* chosen from the fixed core threshold and collision constant.
The Gaussian heat-Fisher term theta H is retained exactly as in GCE.

## GPM4 — Integrated scale and its actual limitation

Integrating GPM3.3 on any measurable subset of the high-core/high-density
region, and using GPM2.2 for B, gives a genuine uniform bound on this tail
remainder. At a kinetic Gaussian variance and smoothing speed

    a=L^2 r^(2+2sigma),        theta=a/r^sigma,

the remainder after multiplying by the core time r^sigma is

    C B_P/(M L^P r^P).                                  (GPM4.1)

This follows exactly from
r^sigma r^(sigma(P/2-1)) theta^(-P/2)
=r^(sigma P)a^(-P/2)=L^(-P)r^(-P).
Because P<1+sigma, a density threshold M=r^(-P-b), with
0<b<1+sigma-P, makes this cost tend to zero while remaining below the
maximal spatial smoothing size O(a^(-1/2)).

This is an estimate of an existing signed-flux remainder on the specified
region. It is not a global localized entropy theorem: multiplication of
the physical entropy by a density cutoff, or taking its positive part at
a density-dependent threshold, introduces its own spatial/core-entry
fluxes. Those must be derived and paid before GPM4 can be used as a closed
recursion. Likewise the Gaussian auxiliary characteristic still points
toward increasing variance. GPM does not prove the zero-variance trace,
fixed-threshold uniform integrability, or the target Holder estimate.
