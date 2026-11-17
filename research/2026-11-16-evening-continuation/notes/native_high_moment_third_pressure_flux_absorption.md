# High actual velocity moments pay the third-pressure flux against heat and production

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **HMP26**, version 2.
Status: complete scoped auxiliary estimate; independent audit requested.
The unsmoothed terminal-face and unrestricted communication gates remain OPEN.

This continues NME's full-natural-row determinant ledger. A sufficiently
high ACTUAL unconditional velocity moment pays its complete third-pressure
flux against two terms of the SAME ledger: auxiliary heat dissipation and
inverse-pressure production. It does not bound the conditional fourth
moment by a constant, and it does not discard the direction of the heat
characteristic. The direct dimension/moment regime is explicit; the
inherited fixed-dimension lift is distinguished from reuse of any
already selected lower-dimensional law.

## 1. Same actual law, entropy, and additional moment

Keep the ordinary conservative natural law, fixed birth fiber, full
physical row, actual eta reset and spatial observation of NME26 v1:

    Q=q g'/g,     g=c<v>^(-d-sigma),
    lambda<=q<=Lambda,   q(v,w)=q(v,-w),
    K_a=k_(epsilon_0)*gamma_(2a),   epsilon_0>0 fixed.

The actual law does not depend on the observation parameter a. All
physical receiving marks and the natural canonical drift remain.

Write

    m=output density,      u=E_y V,       A=V-u,
    Sigma=E_y[A tensor A], C=Sigma+zeta Id, 0<zeta<=1,
    H=m^q(det C)^(-kappa), kappa=(q-1)/2, q>1,
    D0=tr(C^(-1)),        k0=kappa d.                   (HMP1)

Let mathcal_Q be the nonnegative exact heat metric in NME14--16, so

    -partial_a int H=int H mathcal_Q.

The symbol q in the entropy exponent is a fixed real number; the
physical kernel coefficient also called q above is unchanged. No
kernel exponent is being varied.

Assume for one p satisfying

    p>=6+d(q-1)=6+2k0                                (HMP2)

that the SAME actual law has a uniform p-th velocity moment on the
fixed physical strip J. In the native natural class BCV supplies this
when p<d+2sigma. Thus a sufficient explicit parameter condition is

    d+2sigma>6+d(q-1).                               (HMP3)

This is a restriction on the DIRECT unlifted dimension. The inherited
NML construction can furnish the required moment after an exact fixed-
dimensional lift and a complete native rebuild, as detailed in Section 7.
That operation does not reuse the old posterior or solve the endpoint
problem. The moment p is strictly larger than four, as needed below,
and supplies the third-moment legality required by NME.

Set M_p(y)=E_y|A|^p. Conditional Jensen gives

    int m M_p<=2^p E|V|^p.                            (HMP4)

The complete physical production in NME dominates a positive
structural multiple of int H D0. This is the actual full natural
production, not a reference propagator or fresh source trace.

## 2. A normalized third-tensor bound using only that moment

Put Z=C^(-1/2)A and define, with Hilbert--Schmidt tensor norm,

    mathcal_T_(l,i,j)=E_y[A_l Z_i Z_j].

Then

    E_y|Z|^2=tr(C^(-1)Sigma)<=d,
    |Z|^2<=D0 |A|^2.                                 (HMP5)

For any radius L>0, split at |A|=L. The triangle inequality gives

    |mathcal_T|
      <=E_y[|A||Z|^2]
      <=d L+D0 E_y[|A|^3 1_(|A|>L)]
      <=d L+D0 M_p L^(3-p).                          (HMP6)

If M_p=0 the tensor vanishes and the next inequality is immediate.
Otherwise take L=(D0 M_p)^(1/(p-2)). Both terms have that same power,
so

    BOX:
    |mathcal_T|<=(d+1)(D0 M_p)^(1/(p-2)).             (HMP7)

This argument requires neither simultaneous diagonalization nor an
anisotropy bound for Sigma. In particular it avoids replacing every
third moment directly by an inverse-weighted conditional fourth moment.

## 3. Exact flux coefficient and first heat payment

NME's centered third density is
T_l=m E_y[A_l A tensor A]. Define

    ell_l=partial_l log m,
    B_l=C^(-1/2)(partial_l C)C^(-1/2),
    t=q-1=2kappa.

Differentiating the COMPLETE flux coefficient gives

    partial_l[(H/m)C^(-1)]
      =(H/m) C^(-1/2)
          [(t ell_l-kappa tr B_l)Id-B_l] C^(-1/2).

Therefore the exact third-pressure flux is

    F_zeta=-kappa int H sum_l [
       (t ell_l-kappa tr B_l)tr(mathcal_T_l)
                                      -mathcal_T_l:B_l].        (HMP8)

The heat quadratic form in NME15 is positive definite in ell_l and
the symmetric matrix B_l for every fixed q>1. Its displayed completed
square, together with |tr B_l|<=sqrt(d)|B_l|, gives

    sum_l |(t ell_l-kappa tr B_l)Id-B_l|^2
                                     <=C_(q,d) mathcal_Q.

Using HMP7 and scalar Young's inequality yields, for every eta>0,

    |F_zeta|
      <=eta int H mathcal_Q
              +C_(eta,p,q,d) int H D0^a M_p^a,
    a=2/(p-2)<1.                                    (HMP9)

This estimate holds before any physical-time or heat-band integration.
The coefficient is uniform in zeta and in the actual row.

## 4. Absorbing the inverse weight without assuming a conditional bound

The remaining weighted product in HMP9 can be estimated against the
actual inverse-pressure production. Arithmetic-geometric mean gives

    (det C)^(-kappa)<=(D0/d)^k0.                     (HMP10)

For every K>0 and chi>0, a direct scalar threshold argument proves

    K H D0^a M_p^a
       <=chi H D0+C_(K,chi,p,q,d) m^q M_p^r,
    r=a(k0+1)/(1-a)=2(k0+1)/(p-4).                  (HMP11)

Here is a complete verification. If
D0>=(2K/chi)^(1/(1-a)) M_p^(a/(1-a)), then the left side is at most
(chi/2)H D0. On the complementary set, use HMP10 and the upper bound
on D0. The resulting power of M_p is

    a+(a/(1-a))(k0+a)=a(k0+1)/(1-a)=r.

The case M_p=0 is zero on both sides. No lower bound on m or Sigma
has been used.

Condition HMP2 is precisely r<=1. Since the smoothed density satisfies
m<=M_(epsilon_0) uniformly in a, one has

    int m^q M_p^r
      <=M_(epsilon_0)^(q-1) int m(1+M_p)
      <=C_(epsilon_0,q,p)[1+E|V|^p].                  (HMP12)

This is the point at which the ACTUAL unconditional moment suffices.
It is not an assertion that M_p(y), a conditional fourth moment, or
an inverse-weighted conditional moment is bounded pointwise.

Combining HMP9--12 proves the principal estimate:

    BOX:
    |F_zeta|
       <=eta int H mathcal_Q+chi int H D0
                   +C_(eta,chi,epsilon_0,p,q,d)
                                      [1+E|V|^p].    (HMP13)

It is uniform for 0<zeta<=1 and for a in a bounded range. In fact the
kernel maximum is uniform for all a>=0; only the chosen physical/
auxiliary domain and the supplied moment enter the stated use.

The sufficient high-moment threshold is not claimed optimal. For
example no conclusion for the full low-dimensional moment range
is inferred from this argument.

## 5. Composition with the complete physical and heat ledgers

Let E_zeta(t,a)=int H. NME10 and its true-reset lower production give

    partial_t E_zeta+c0 int H D0
       <=C0 E_zeta+F_zeta+R_zeta,                    (HMP14)

where c0=kappa a_* c_eta/2>0 and C0=2kappa C_L d.
The exact ridge compression defect is still

    R_zeta=-2kappa zeta int H tr(C^(-1)grad u).

Its sign is not changed. NME17 bounds it by

    |R_zeta|<=eta_R int H mathcal_Q
                    +(kappa d zeta/(2eta_R))E_zeta.  (HMP15)

Fix a positive auxiliary heat slope v_a>0 and the actual physical-time
path

    a(t)=a_0+v_a(t-t_0),  t>=t_0.                    (HMP16)

Choose eta=v_a/4 in HMP13, chi=c0/2, and eta_R=v_a/4 in HMP15.
As d_t E(t,a(t))=partial_t E-v_a int H mathcal_Q, the COMPLETE
inequality is

    d_t E_zeta(t,a(t))
       +(c0/2)int H D0+(v_a/2)int H mathcal_Q

       <=[C0+2kappa d zeta/v_a]E_zeta
          +C_(v_a,epsilon_0,p,q,d)[1+E|V|^p].        (HMP17)

All integrands on the left are those of the same actual law at the
same observation. There is no second use of the physical production.

At a true product birth, the observed conditional velocity covariance
is exactly Sigma_eta, independent of the source's spatial distribution.
Thus E_zeta(t_0,a_0) is uniformly bounded in 0<zeta<=1 for fixed
epsilon_0, by

    (det Sigma_eta)^(-kappa) M_(epsilon_0)^(q-1).

Gronwall and HMP17 consequently give uniform positive-ridge entropy,
inverse-pressure production, and heat-metric budgets ALONG THIS
INCREASING HEAT PATH, on a fixed physical strip. More generally the
same conclusion holds from any supplied uniform initial E_zeta bound.
These statements retain the actual time endpoints.

This composition can pay the ridge defect even when its separate
absolute limit in NME18--19 does not vanish: it uses the positive
heat term and the bounded coefficient zeta<=1. If instead one wants
the standalone vanishing compression statement, NME's extra condition
1<q<1+1/d is still necessary for that particular estimate. The two
claims are not conflated.

## 6. Why this still does not reach the target boundary

The physical propagation in HMP17 moves toward LARGER auxiliary
spatial smoothing. It does not estimate a later time at an arbitrarily
small auxiliary width from a fixed initial line without encountering
the unknown a=0 boundary. Monotonicity E_a<=0 has the wrong direction
to infer the unsmoothed value from a positive-width value.

The fixed Student width also remains in HMP12, the initial entropy,
and the constants of the global moment chain. No uniform simultaneous
epsilon_0-down-to-zero limit has been proved here. A physical-time
choice with decreasing a would reverse the useful heat contribution.

Accordingly this note supplies an actual high-moment absorption of the
previously unpaid tensor flux against heat PLUS inverse-pressure
production. It does not supply the unsmoothed density interface,
the signed recent source, the NRT pressure transport payment, or the
two-color communication conclusion. No full-row or target counterexample
is asserted either.

## 7. Source reconciliation and novelty scope

Complete sources read for this calculation:

- NME26 v1, 75b33d8e8b1f2a0f8e560e155166d711ee565f85:
  full natural physical covariance, ridge defect, true-reset
  production and exact heat metric. Independently audited by this
  reviewer in b87dfda666b2f75f91ed18795e77b0d61a6ad2ee.
- MPE, research/2026-10-29-window/root_matrix_pressure_entropy.md,
  2cfd792ddee298a6fb368978e95f2f5f427ad6a4:
  determinant entropy and third flux are inherited.
- IPH, research/2026-10-28-window/entropy_approximation_inverse_pressure_heat_identity.md,
  3e14dd9b913f47b41692483bf389f43f45d32104:
  the scalar heat absorption exposes an inverse-pressure-weighted
  conditional fourth moment and records the same heat-direction
  endpoint obstruction. HMP does not dispute that ordinary
  unconditional fourth moments fail to bound that remainder.
- TFS, research/2026-10-29-window/trace_pressure_flux_sign_obstruction.md,
  bd0902711a535feb4479ee14309272f6be00712c:
  the third flux can have either instantaneous sign even with
  bounded velocity support. HMP pays it by a gradient heat metric,
  so it does not contradict that sign/production-only obstruction.
- NML v2, research/2026-11-13-continuation/notes/
  sharper_natural_path_moments_and_fixed_dimension_lift.md,
  4e3c82f3e99140dcb5623cce6f500514d923e758, read in full:
  the sharper natural moments p<d+2sigma, actual path/count versions,
  and exact fixed-dimensional target lift were already proved there.
- BCV26 v2, 8be4e3e3899e49b9e9d41c6d86144feef922d328:
  an independent full-row Lyapunov route and the moment ledger used
  by NME; no novelty for the moment range is claimed here.

A precise optional lift corollary is as follows. Before any small-
defect sequence, choose a fixed full dimension D greater than the
original dimension and at least eight. Apply NML's exact coefficient
normalization and paired-principal-value lift, then run the ENTIRE
native construction afresh in D dimensions. At
q_*=1+1/D, condition HMP2 is p>=7, and p=7<D+2sigma is available.
HMP therefore applies to that full-D law at its critical determinant
exponent. All ground, source, posterior and tensor objects are its
new full-D objects; no projection identifies them with an earlier
lower-dimensional transformed law. D does not grow along the native
limit. This corollary removes the finite-moment restriction from a
dimension-general continuation program, but leaves Section 6's
noise-direction and endpoint obligations completely unchanged.

The scoped addition is HMP7's normalized-tensor interpolation followed
by HMP11's determinant/production threshold, yielding HMP13 in the
explicit regime HMP2--3. No claim is made that an arbitrary finite
unconditional moment pays the inverse-weighted fourth-moment remainder.

Storage: GitHub blob only during the execution-server outage.
No tree, commit or ref changed here; root owns publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.

Version 2 preserves v1 and reconciles the already established NML moment
range and exact fixed-dimensional lift. The HMP tensor interpolation,
threshold, flux estimate and heat-path inequalities are unchanged.
