# Subunit determinant entropy and the optimized positive noise-band budget

Date: 2026-11-17 UTC. Author: /root/fourier_contrast.
Identifier: **QUD26**, version 1, frozen for independent audit.
Status: complete scoped auxiliary estimate. It yields a uniform-width
inverse-pressure noise-band budget, but its determinant interpolation
does not improve the trivial spatial probability smoothing bound.
The authoritative kinetic regularity problem remains OPEN.

## 1. Same actual law, moment assumptions, and exact parameters

Use one conservative ordinary NLA natural continuation on a fixed
physical strip J=[S,T]. Its complete receiving jump measure is

    Q(t,x,v,w)nu_d(dw),
    Q=q_row(t,x,v,w)g(v+w)/g(v),
    nu_d(dw)=|w|^(-d-sigma)dw,
    g=c<v>^(-d-sigma),
    lambda<=q_row<=Lambda, q_row(v,w)=q_row(v,-w).

The canonical natural drift, full receiving tail, and actual constant
eta reset are retained once. No recent population is substituted for
the ordinary law. No colored or harmonic-field source is added here.
An injected/recent law would have its additional literal moment-source
terms and is outside the conservative identity below.

Choose p>4 and a subunit exponent

    q=1-r,      0<r<2/(d+2).

Put

    b=2/(p-4),   s=(p-2)/(p-4),   u_*=s/(s+1)
                                           =(p-2)/(2(p-3)).       (QUD1)

Assume that

    b+dr/p<=q,                                             (QUD2)

and that, for some k>dr/q, the actual joint moment

    sup_(t in J) E[<X_t>^k <V_t>^p] < infinity.            (QUD3)

The moment bound, physical horizon, row constants and parameters are
fixed structural data. Compact initial X and an actual velocity path
moment of order p+k imply QUD3. The inherited NML theorem supplies
every strict path moment below d+2sigma.

For example, after a FIXED exact target lift and native rebuild in
dimension D>=max(original dimension,8), one can use

    r=1/(3D), q=1-1/(3D), p=7, k=1.

Then b+Dr/p=5/7<q, k>Dr/q, and p+k=8<D+2sigma.
The dimension does not vary with a later small-defect or noise limit.
This is a compatibility example, not a projected-posterior argument.

Choose a fixed positive Student density k with finite kth moment and
bounded relative first and second derivatives. Write

    K_(epsilon,a)=k_epsilon*gamma_(2a),
    0<epsilon<=1, 0<=a<=1,

where gamma_(2a) has covariance 2a Id. The actual law is independent
of epsilon and a. Define its output density and posterior moments by

    m=E K_(epsilon,a)(y-X),
    vbar=E_y V, A=V-vbar,
    Sigma=E_y[A tensor A], C=Sigma+zeta Id, 0<zeta<=1,
    D0=tr(C^(-1)),
    T_l=m E_y[A_l A tensor A],
    B=E_y[Gamma_Q(V)+A tensor L_QV+L_QV tensor A].        (QUD4)

All these are uncolored moments of the SAME ordinary actual law.
The fixed positive ridge makes every inverse well defined. Set

    H=m^q(det C)^(r/2), E_q(t,a)=int H dy,
    P_q(t,a)=int H D0 dy.                              (QUD5)

## 2. Uniform entropy and weighted-moment bounds without m-infinity

Let M_p=E_y|A|^p and F_p(y)=m E_y<V>^p. Centering gives
M_p<=C_p E_y<V>^p. Since zeta<=1, the determinant arithmetic-geometric
mean inequality gives

    (det C)^(r/2)<=C_(d,p,r)(E_y<V>^p)^(dr/p).

Consequently QUD2 implies both

    H<=C F_p^q,     H M_p^b<=C F_p^q.                  (QUD6)

For any nonnegative F and 0<q<1, weighted Holder gives

    int F^q dy
      <=[int F<y>^kdy]^q
                   [int <y>^(-kq/r)dy]^r.

The last integral is finite because kq/r>d. The output noise has a
uniform kth moment for epsilon<=1 and a<=1, so QUD3 proves

    BOX:
    0<=E_q(t,a)<=C,
    int H M_p^b dy<=C,                                (QUD7)

uniformly in epsilon,zeta,a and physical time. There is no spatial
density maximum or logarithmic incoming entropy in this bound.

The same estimate controls the global flux and collision integrals
at fixed positive epsilon,zeta. Indeed b>2/p and b>1/(p-2), so the
additional centered second moments and normalized third-tensor moment
below are covered by QUD6. The complete natural bounds
|L_QV|<=C<V> and tr Gamma_Q(V)<=C<V>^2 are retained.
The Student relative scores justify the output derivatives and the
usual spatial cutoff removal. All time identities can equivalently be
read weakly using the ordinary moment equations.

## 3. Exact heat sign and its strict concavity range

For each output coordinate l set

    ell_l=partial_l log m,
    B_l=C^(-1/2)(partial_l C)C^(-1/2),
    b_l=C^(-1/2)partial_l vbar,
    tau_l=tr B_l.

The inherited MPE/NME matrix heat calculation is algebraic in q.
For q=1-r it gives

    (partial_a-Delta_y)H=r H W,                        (QUD8)

where W=sum_l W_l and

    W_l=q[ell_l+r tau_l/(2q)]^2
          +[1/(2d)-r/(4q)]tau_l^2
          +(1/2)||B_l-(tau_l/d)Id||_F^2+|b_l|^2.

The coefficient of tau_l^2 is strictly positive precisely when

    q>d/(d+2), equivalently r<2/(d+2).

Thus W controls ell^2, the complete symmetric matrix B_l, and b_l,
with a constant depending on the fixed strict parameters. In this
range the heat form is nonnegative; it is not an indefinite form.
At the equality threshold one trace direction degenerates, and below
the threshold the form is indefinite.

Integrating QUD8 gives

    partial_a E_q=K_q:=r int H W dy >=0.              (QUD9)

In particular, uniformly in epsilon,zeta,

    int_J int_0^A K_q(t,a) da dt
       =int_J[E_q(t,A)-E_q(t,0)]dt <=C,  0<A<=1.      (QUD10)

This finite total heat variation is the useful distinction from the
logarithmic member LME. Both endpoints are kept; QUD7 bounds them.

## 4. Full physical production, third flux, and ridge term

Let G_(i,l)=partial_l vbar_i. The exact ordinary covariance equation,
including the complete natural drift, is

    (partial_t+vbar dot grad)Sigma
       =B-m^(-1)div T-G Sigma-Sigma G^T.

The same compression cancellation as MPE/NME yields

    partial_t H+div(vbar H)
       =(r/2)H tr(C^(-1)B)
          -(rH/(2m))C^(-1):div T
          +r zeta H tr(C^(-1)G).                     (QUD11)

Hence, with the physical endpoints retained,

    partial_t E_q=(r/2)int H tr(C^(-1)B)+F_q+R_q,

    F_q=(r/2)sum_l int T_l:
                          partial_l[(H/m)C^(-1)]dy,
    R_q=r zeta int H tr(C^(-1)G)dy.                   (QUD12)

NVR/NME supplies the full natural directional sector and true reset:

    tr(C^(-1)B)>=D/2-2C_Ld,
    D=E_y tr(C^(-1)Gamma_Q(V))>=c_R D0,
    c_R=a_* lambda_min(Sigma_eta)>0.

Therefore

    partial_t E_q>=(r c_R/4)P_q-r C_Ld E_q+F_q+R_q. (QUD13)

Physical inverse-pressure production and auxiliary heat both have
positive signs. Applying a monotone scalar function to E_q, including
a reciprocal on a positive range, changes both signs together. It
does not reverse this relative noise direction.

## 5. Exact high-moment payment for the third-pressure flux

Let Z=C^(-1/2)A and define the normalized third tensor

    mathcal T_l=E_y[A_l Z tensor Z].

Since E_y|Z|^2<=d, splitting at |A|=R and optimizing R gives

    |mathcal T|<= (d+1)(D0 M_p)^(1/(p-2)).            (QUD14)

For clarity, the small-A part is at most d R, and the large-A part
is at most D0 M_p R^(-(p-3)). Choosing
R=(D0 M_p)^(1/(p-2)) proves QUD14; the zero case is immediate.

Direct differentiation gives

    partial_l[(H/m)C^(-1)]
      =(H/m)C^(-1/2)
          {[-r ell_l+(r/2)tau_l]Id-B_l}C^(-1/2).

The bracket is bounded by C W_l^(1/2). Thus ordinary Young, followed
by Young with exponent 2/(p-2)<1 on D0, gives for eta,chi>0

    BOX:
    |F_q|<=eta K_q+chi P_q
           +C eta^(-s)chi^(-b)int H M_p^bdy.          (QUD15)

The exponents are exactly those of QUD1. The constant may depend on
the fixed d,q,p; no epsilon, a, zeta or output maximum appears.
Using QUD7 bounds the final integral uniformly.

The ridge is paid in the SAME heat metric. Since
zeta^2 D0<=d zeta and W>=sum_l|b_l|^2,

    |R_q|<=sqrt(r d zeta E_q K_q)
           <=eta_R K_q+[r d zeta/(4eta_R)]E_q.        (QUD16)

This is a fixed-ridge bound with its exact positive remainder, not a
claim that the physical ridge compression has a favorable sign.

## 6. Optimized noise-band production budget

Fix chi=r c_R/8 in QUD15, take eta_R=eta with 0<eta<=1,
and use QUD7 and zeta<=1. Combining QUD13--16 gives

    c P_q <=partial_t E_q+2eta K_q+C(1+eta^(-s)),      (QUD17)

with c=r c_R/8>0. At each fixed auxiliary a, integrate over J.
The physical endpoint difference is bounded above by QUD7 because
E_q is nonnegative. If

    Pbar(a)=int_J P_q(t,a)dt,
    Kbar(a)=int_J K_q(t,a)dt,

then

    Pbar(a)<=C[1+eta Kbar(a)+eta^(-s)].               (QUD18)

Optimizing eta, or taking eta=1 when Kbar<=1, gives

    Pbar(a)<=C[1+Kbar(a)^(u_*)].

Together with QUD10 this yields the stronger mixed bound

    int_0^A Pbar(a)^(1/u_*)da<=C,  0<A<=1.           (QUD19)

In particular, with normalized noise-band measure,

    BOX:
    (1/A)int_0^A int_J int
        m^q(det C)^(r/2)tr(C^(-1))dy dt da
                      <=C A^(-u_*).                 (QUD20)

The same estimate holds on [A/2,A], with normalization 2/A.
All constants are independent of epsilon and zeta. This estimate is
stronger than taking an increasing noise path of slope A, which would
give the larger cost A^(-s) by the same flux Young inequality.

No physical derivative of a(t) has been introduced in QUD20. This
matters when using the positive determinant budget: each a is FIXED
in that budget, so there is no extra moving-noise contribution to the
spacetime matrix divergence.

## 7. Combining with the positive determinant budget

Now also assume

    0<r<2/(3d).

This implies the strict heat condition already imposed. Arithmetic-
geometric mean gives the negative determinant estimate

    H D0>=d m^q(det C)^(-(1/d-r/2)).                  (QUD21)

NPB26 supplies, at every fixed a, the positive budget

    int_J int m^(q_*) (det C)^(1/d)dy dt<=C,
    q_*=1+1/d,                                       (QUD22)

uniformly in a and epsilon whenever 0<zeta<=epsilon<=1.
The complete actual natural force and both physical endpoint fluxes
are included in that constant; the added ridge divergence costs only
C zeta/epsilon.

Define

    omega=1/(2-rd/2),
    q_out=1+omega(1/d-3r/2)>1.                        (QUD23)

These exponents solve both the determinant cancellation and the
density-power interpolation exactly. Holder in the full normalized
(a,t,y) measure, using QUD20--22, gives

    BOX:
    (2/A)int_(A/2)^A int_J int m^(q_out)dy dt da
                         <=C A^(-u_* omega).         (QUD24)

This is a complete actual-law estimate at positive observation scale.
It is not yet a useful spatial density bound as A decreases.

There is also a clean zero-Student/ridge limit at each fixed positive
Gaussian band. Choose zeta=epsilon^2 and let epsilon decrease to zero.
For a>0 the smoothed mass, first and second moments converge to those
of the actual Gaussian observation gamma_(2a), because its kernel is
bounded and the actual second moment is finite. Conditional ratios
converge since the Gaussian-smoothed mass is positive. Fatou passes
QUD21, QUD22 and QUD24 to this actual Gaussian family, interpreting
a negative determinant power as infinity at a zero determinant.
No Gaussian relative-score estimate on its full output tail is
assumed in this limit. The fixed Student calculations supplied the
uniform bounds before the limit.

## 8. Exact spatial scaling test: still worse than critical

Take the actual Gaussian version of QUD24 with A=R^2, 0<R<=1.
For every a in [R^2/2,R^2], its kernel is bounded below by c R^(-d)
whenever the displacement has size at most 2R. Consequently, for
every fixed center z,

    int_J mu_t(B_R(z))^(q_out)dt
      <=C R^[d(q_out-1)-2u_*omega].                  (QUD25)

Using Holder in physical time would give the ball-occupation exponent

    [d(q_out-1)-2u_*omega]/q_out
      =-omega[3rd/2+1/(p-3)]/q_out <0.               (QUD26)

Thus this particular estimate yields NO positive spatial ball exponent.
The loss is not merely an unspecified constant: the exact excess
relative to critical probability scaling is displayed in QUD26.

Equivalently, QUD24 gives a Gaussian L^(q_out) smoothing cost
R^(-2u_*omega), while the elementary probability convolution estimate
already gives

    int_J int m_a^(q_out)dy dt
                  <=C R^[-d(q_out-1)]

uniformly on the same band. The estimate derived from the subunit
determinant budget is strictly weaker, by the positive exponent

    omega[3rd/2+1/(p-3)].

At the formal simultaneous limits r down to zero and p up to infinity,
this excess approaches zero from above; it never becomes a positive
gain for fixed allowed parameters. The concrete compatibility example
r=1/(3d), p=7 has omega=6/11, q_out=1+3/(11d), and noise cost
R^(-15/22), whereas trivial probability smoothing costs only
R^(-3/11). Their difference is R^(-9/22).

This calculation rules out a spatial gain FROM QUD15, positive
noise-band averaging and this determinant interpolation alone. It
does not prove impossibility for a different signed pressure identity,
a coefficient-aware correction or genuine additional native chronology.

## 9. Provenance, remaining obligation and continuation

The compression-free moment family and its Gaussian matrix heat
calculation are inherited from MPE,
`research/2026-10-29-window/root_matrix_pressure_entropy.md`,
blob `2cfd792ddee298a6fb368978e95f2f5f427ad6a4`.
The complete full-natural drift sector and positive-ridge ledger are
NME26 v1, blob `75b33d8e8b1f2a0f8e560e155166d711ee565f85`,
with notation-only v2 `1d9511906b8095b536f55a7a3b620685c9b53f1a`,
and NVR26 blob `9076534d2c74641282dcd294fae3d4d1a6f0c625`.

The normalized tensor cutoff and high-moment Young mechanism are the
same calculation used in HMP26 and LME26; LME v1 is
`bb113fa22cfe94e868ed373b4f28402794f4f984`, notation-only v2
`03c2bd70dafe632c1c60de78351309e3356ac12a`.
NPB26 v2, `c5772d2f513c6cbff58ea8ce57999e0ec08ff8a7`,
supplies the exact positive determinant budget.
NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`,
supplies the actual path-moment range and fixed-dimensional target lift.

The additions proved here are the strict q<1 heat threshold, the
uniform entropy/remainder bound using joint spatial moments instead
of an output maximum, the complete signed physical sector, and the
optimized positive noise-band budget with its exact failed spatial
scaling test. Root proposed checking this subunit branch and the
determinant interpolation; all estimates above are independently
written out rather than inferred from a formal q>1 continuation.

The next mathematical obligation is to improve the exact pressure/
noise cost beyond this critical barrier while retaining the actual
ordinary law, full physical collision and endpoints. A uniform upper
bound for E_q alone does not supply that improvement. The target
remains unresolved.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
