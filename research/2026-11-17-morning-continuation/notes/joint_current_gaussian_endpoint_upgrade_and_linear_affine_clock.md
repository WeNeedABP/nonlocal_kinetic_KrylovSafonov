# Bounded cutoffs give the stronger Gaussian endpoint and a paid affine clock

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: GEL27, version 2.
Status: complete scoped auxiliary proof. Version 1 and the faster-schedule
extension were independently checked; version 2 incorporates that
reviewer-derived extension and retains the time-face qualification.
This improves GAC's weighted-current payment on the SAME new Gaussian
cohort. It does not remove the exact Student observation boundary cost.

## 1. Same law and notation

Use GSN27 and GAC27 without changing their source, original immutable
bit I, true birth record S, full Gaussian natural row, or observations.
Thus

    g(v)=g_max exp(-a|v|^2), p0=D+sigma,
    Q=q g(v+w)/g(v) |w|^(-D-sigma)dw,
    lambda<=q(v,w)=q(v,-w)<=Lambda,

with the true constant rate `a_* eta` reset and eta proportional to g
squared. The common source measure in (S,X_S,I) is normalized only
once. Conditional calculations at a true birth anchor are integrated
before taking any posterior quotient.

Let `Y=PX+epsilon Z_m` have the Student kernel with exponent beta>m,
`nu=beta-m`, and `ell=1+log(1/epsilon)`. Regression uses the FULL V.
Work after all births on a fixed physical strip with every age in
[tau,H], tau>0. The endpoint theorem below also holds at age zero.

Constants depend only on the fixed GSN/GAC parameters and on the
explicitly chosen exponents below. In particular an exponent approaching
2a, or theta approaching 1/2, is not treated with a uniform constant.

GSN supplies the exact bounds

    E exp(a|V_t|^2)<=C_H,
    E exp(b sup_(S<=r<=S+H)|V_r|^2)<=C_(H,b), b<a,
    L_qg(v)>=c<v>^(-p0)-C g(v).                     (GEL1)

The first bound holds at bounded stopping times. The endpoint upgrade
proved next will be claimed only at deterministic physical times or
deterministic elapsed ages, conditional on the true birth information.

## 2. A bounded cutoff proves an endpoint exponent below 2a

For R sufficiently large, choose a smooth radial function psi_R with

    0<=psi_R<=1,
    psi_R=0 on {|v|<=R-1/R},
    psi_R=1 on {|v|>=R},
    |grad psi_R|<=C R, |D^2 psi_R|<=C R^2.

For example use a fixed smooth step of `R(|v|-R)+1`; the transition
is away from the origin. Gaussian differentiation gives

    ||g psi_R||_(Cb2)<=C R^2 exp(-aR^2).            (GEL2)

The possible factor from R-1/R is bounded by a constant depending on a.
The full original paired operator therefore satisfies

    |L_q(g psi_R)(v)|<=C R^2 exp(-aR^2)             (GEL3)

at EVERY sender. The estimate includes the entire large receiving tail
and uses no derivative of q.

Exact conjugation and GEL1 now yield

    L_Q psi_R
      =[L_q(g psi_R)-psi_R L_qg]/g
      <=C R^2 exp(-aR^2) exp(a|v|^2)
           -c psi_R exp(a|v|^2)<v>^(-p0)+C psi_R.

For large R the function `exp(ar^2)<r>^(-p0)` is increasing on
r>=R-1/R. Thus, after enlarging the fixed lower threshold for R,

    L_Q psi_R <=A_R exp(a|v|^2)-k_R psi_R,
    A_R=C R^2 exp(-aR^2),
    k_R=c exp(aR^2)R^(-p0).                        (GEL4)

All constants here are uniform in the physical state and time.

For any fixed true Gaussian product birth, put h_R(t)=E psi_R(V_t).
The bounded-test current is absolutely integrable by GSN23/GLG19, so
Dynkin and GEL4 imply the scalar absolutely continuous inequality

    h_R'(t)<=C_H A_R-k_R h_R(t).

The actual initial eta satisfies
`h_R(S)<=C R^(D-2)exp(-2aR^2)` for large R, with an adjusted constant
also in D=1. Solving the inequality gives, uniformly for 0<=t-S<=H,

    P(|V_t|>=R)<=h_R(t)
      <=exp[-k_R(t-S)]h_R(S)+C_H A_R/k_R
      <=C_H R^(p0+2)exp(-2aR^2).                   (GEL5)

The first inequality uses psi_R=1 on the target tail. No unbounded test
with exponent greater than a has been inserted in the generator.
Indeed `L_Q exp(b|v|^2)` has an infinite positive receiving part when
b>a; that fact is fully compatible with the bounded-test argument.

Integrating GEL5 proves

    sup_(0<=t-S<=H) E exp(b|V_t|^2)<=C_(H,b),
                                      every 0<b<2a.       (GEL6)

This holds uniformly conditional on each true birth time, location,
color and incoming history before its independent eta receiver. It
therefore survives their actual mixture. It is not a maximal-path or
arbitrary-stopping-time estimate at exponent b>a. GEL1 remains the
separate maximal-path statement with its smaller exponent.

## 3. Conditional exponential moments and a sharper actual-reset floor

Fix any c<2a and choose c<c_1<2a. The displacement
`D_t=P(X_t-X_S)` is bounded by H times the velocity path supremum.
Holder using GEL6 at exponent c_1 and GEL1's polynomial maximal moments
therefore gives, at every true birth anchor,

    E[exp(c|V_t|^2)<D_t>^beta]<=C.                  (GEL7)

This does NOT require a maximal exponential moment greater than a.
The same anchored Student comparison as GSN25, followed by integration
over the unchanged original color birth measure before quotient, gives

    E_i[exp(c|V_t|^2)|Y=y]<=C_c epsilon^(-beta),
                                      every c<2a.         (GEL8)

The original GSN moment bound `E_i|V|^q|Y<=C_q ell^(q/2)` is retained.

There is also a sharper covariance floor than the deliberately coarse
GAC6. Let rho_i(t,y) be the copied density of either fixed original
color, normalized or unnormalized consistently in time. Physical
collisions leave X unchanged, so

    partial_t rho_i=-div_y E[PV k_epsilon(y-PX); I=i].

The Student relative score and the conditional first moment give

    |partial_t rho_i(t,y)|
                  <=C epsilon^(-1)sqrt(ell) rho_i(t,y).     (GEL9)

This identity is justified by X'=V and the integrable first moment;
it requires no phase-space density. It holds with a time absolutely
continuous representative, locally uniformly in y. The copied density
is strictly positive for every nonzero original color. Hence, whenever
`t-delta<=s<=t` and

    delta=c_0 epsilon/sqrt(ell),                    (GEL10)

with c_0 fixed small enough that delta<=tau/2,

    rho_i(s,y)>=c rho_i(t,y).                      (GEL11)

Use the ACTUAL last marked reset in
`s in [t-delta,t-delta/2]`. Its exact last-reset density is
`a_* ds exp(-a_*(t-s))` times the prehistory and the residual post-reset
law. Restrict its fresh eta receiver to B_1 and the post-reset velocity
path to B_2. GAC7--8 give, uniformly in the incoming X and history,

    int_(B1) eta(dv) E[(A+b dot V_t)^2; no exit]
                                  >=c(A^2+|b|^2)

for all A,b. On this event |PX_t-PX_s|<=2delta. Since delta<=C epsilon,
the Student kernel at the actual endpoint is bounded below by a
structural multiple of the kernel at the ACTUAL incoming X_s.
There is no birth-anchor tail comparison at this step. Compensation
and GEL11 therefore yield

    E[(A+b dot V_t)^2 k_epsilon(y-PX_t);I=i]
        >=c int_(t-delta)^(t-delta/2)rho_i(s,y)ds
                                                (A^2+|b|^2)
        >=c delta rho_i(t,y)(A^2+|b|^2).

After division and centering A this proves

    Sigma_i(t,y)>=kappa_epsilon Id,
    kappa_epsilon=c epsilon/sqrt(ell).              (GEL12)

The row, last-reset record and original color have all remained actual.
No reset is inserted at a selected spatial point, and the source is not
restarted. The time buffer ensures the entire reset window is after
every declared original birth. No inverse original-color mass occurs.

## 4. Weighted covariance interpolation pays the Gaussian force linearly

Use GAC's exact full-V optimizer and write, at one current output,

    r=p(1-p), W=(1-p)Sigma_0+p Sigma_1,
    a_I=V-mu_I, tau_b=(1+r Delta^T W^(-1)Delta)^(-1),
    e=tau_b(I-p)-b dot a_I,
    R_y=tau_b^2 r+b^T Wb=r tau_b.

Here b is the affine slope, and K is GAC's sharp matrix sector factor,
`K<=C exp(a|V|^2)<V>^(-p0)`. Fix once and for all

    1/2<theta<1,

and choose an exponent c with `a/theta<c<2a`. Constants below retain
these fixed choices. GEL8 and conditional Holder give

    E_i K<=C epsilon^(-beta theta).                 (GEL13)

For the within-color affine fluctuation Z=b dot a_I, interpolate with
its ACTUAL variance before applying any covariance floor:

    E_y[K Z^2]
      <=C (E_y Z^2)^(1-theta)
            (E_y[exp(a|V|^2/theta)Z^2])^theta.      (GEL14)

This is Holder with the factors `(Z^2)^(1-theta)` and
`(exp(a|V|^2/theta)Z^2)^theta`. Conditional mean velocities have squared
size at most C ell. The strict gap `c-a/theta>0` absorbs |V| squared
in the larger exponential moment in GEL8. Thus

    E_y[exp(a|V|^2/theta)Z^2]
                             <=C |b|^2 epsilon^(-beta)ell.

Moreover `E_y Z^2=b^T Wb` and
`|b|^2<=(b^T Wb)/kappa_epsilon`. Inserting these relations into GEL14
gives the weighted covariance comparison

    E_y[K(b dot a_I)^2]
      <=C epsilon^(-beta theta)ell^theta
                              kappa_epsilon^(-theta)b^T Wb.  (GEL15)

The binary part has

    E_y[K tau_b^2(I-p)^2]
         =tau_b^2 r[p E_0K+(1-p)E_1K]
         <=C epsilon^(-beta theta)tau_b^2 r.

Consequently

    E[e^2K]<=C epsilon^(-beta theta)
                   [1+ell^theta kappa_epsilon^(-theta)]R
              <=C epsilon^(-eta)ell^(3theta/2)R,
    eta=theta(beta+1).                             (GEL16)

The cases p=0 or 1 have e=0. The proof uses the original per-color
exponential moments and the actual W; it is not a generic weighted
residual estimate for an arbitrary future field.

Combining GEL16 with GAC's COMPLETE immutable collision identity yields
the true fixed-width linear clock

    C_I<=C epsilon^(-eta)ell^(3theta/2)R-J/2.       (GEL17)

All full receiving tails and the canonical Gaussian drift are retained.
The physical coefficient is explicitly width dependent. GAC's prior
integrated square-root estimate remains valid, but GEL17 is stronger
for this purpose because GEL6 supplies information it did not use.

## 5. A bounded total physical cost along a shrinking-noise path

PJD's purely algebraic pressure payment on this SAME Gaussian law is

    Pcal<=C ell R+C ell^2 J.

Retain SSC's exact Student scale production, including its negative
noise-core square L2. Choose

    z=-log epsilon, ell=1+z,
    z'=K_0 epsilon^(-2)ell^2,                       (GEL18)

where K_0 is fixed large enough to absorb the pressure J part. GEL17
then gives

    -dR/dt <=[nu z'+c_epsilon]R-J/4-beta z'L2,
    c_epsilon=C[1+epsilon^(-eta)ell^(3theta/2)].     (GEL19)

Suppose now

    m<beta<3,
    1/2<theta<min(1,2/(beta+1)).                    (GEL20)

These are nonempty parameter ranges for observed dimensions m=1 and
m=2. The full ambient dimension D remains fixed and arbitrary subject
to D>=m. No dimension goes to infinity with the native defect.

Because eta=theta(beta+1)<2, along GEL18

    int c_epsilon dt
      <=C/K_0 int_(z0)^(z1)
          [exp(-2z)/(1+z)^2
             +exp(-(2-eta)z)(1+z)^(3theta/2-2)]dz
      <=C_(z0,theta,beta),                          (GEL21)

uniformly in the positive final width epsilon_1. The elapsed time
`K_0^(-1)int exp(-2z)/(1+z)^2 dz` is finite; choose the initial width,
start time and fixed K_0 so the entire path stays inside the buffered
physical strip. No zero-width identity is asserted.

Put `A(t)=int_(t0)^t c_epsilon(s)ds+nu(z(t)-z0)`. The retained
integrating-factor inequality is

    exp(A(t1))R(t1)
       >=R(t0)+int_(t0)^(t1)exp(A(t))
                                  [J(t)/4+beta z'(t)L2(t)]dt. (GEL22)

In particular the uniform physical-cost bound gives

    R(t1)>=c (epsilon_1/epsilon_0)^nu R(t0).       (GEL23)

Thus this particular schedule pays the complete physical clock in
observed dimensions one and two. There is no upper bound on z' in the
proved positive-width ledger. A faster schedule removes this parameter
restriction, as follows.

For ANY fixed observed dimension m, choose any fixed beta>m and
theta in (1/2,1), and retain eta=theta(beta+1). Set instead

    z'=K[exp(2z)ell^2+exp(eta z)ell^(3theta/2+2)],
    ell=1+z, z>=z0>=0.                              (GEL24)

The first term absorbs the pressure J part exactly as before. The
physical coefficient in GEL19 now satisfies

    c_epsilon/z'
       <=(C/K)[exp(-2z)ell^(-2)+ell^(-2)].           (GEL25)

Its integral from z0 to any finite z1 is uniformly bounded, for every
eta. The physical duration is at most
`K^(-1)int_(z0)^infinity exp(-2z)ell^(-2)dz`. Choose the fixed K so the
whole positive-width path remains inside the same buffered strip.
Every finite final z is reached at a positive physical time; no actual
zero-width operation is introduced.

The exact observation cost is unchanged:
`int nu z' dt=nu(z1-z0)`. Therefore GEL22--23, with their retained
negative work and noise-core integral, hold for GEL24 in EVERY fixed
observed dimension. In particular this is a complete bounded-total-
physical-cost Gaussian affine path without a changing dimension.

A native fine budget is integrated in physical time. To use it here,
retain a compatible interval of translated starting times and integrate
the same inequality over that interval; each fixed final width then
has the corresponding translated endpoint interval. The speed depends
only on width, not on the selected start time. No pointwise fine trace
is inferred from a time-integrated estimate.

## 6. Exact remaining issue

GEL23 still has the exact power `nu=beta-m` from the Student observation.
The genuine product-birth calibration in SSC shows that this bare
observation power is real. A polynomial fine lower face and PFF's
logarithmic fine upper budget remain compatible. The retained J and
L2 terms, or a different complete observable/source mechanism, would
have to supply the missing gain.

This note proves a deterministic-time endpoint upgrade, an actual
positive-age conditional covariance floor, and a complete paid Gaussian
affine path. It proves neither a global classical Gaussian adjoint nor
unrestricted spatial graph exclusion nor the target Holder theorem.
The immutable ledger needs no such classical adjoint: its fixed-width
moment legality was proved directly in GAC.

Sources read and used:

- GSN27 v1, `52f55be84a1069fdd195627714488a30d665ca57`, and root audit
  `e84736bb76670498bb5881b9d3a90140f4f5b7c5`.
- GLG27 v1, `6b1c9bd46e05b4bc651b473158e90b86c73b57b8`, and independent
  audit `d851ab5170645ba0dfee6a0933eb4189abc50ef9`.
- GAC27 v1, `c5ed7b56f27c1e7e12edbe338dce85758e9c38df`, and root audit
  `4204124051f1f1e394f7324817002d2d4a0bd250`: sharp matrix sector, exact
  immutable current, and full fixed-width legality.
- SSC27 v1, `7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90`; PJD27 v1,
  `7c4456fac3bac84b92c570fd5897ce467114bdbb`: noise/pressure identities
  and actual retained feature work.

Root independently checked the bounded-cutoff mechanism at its first
derivation and suggested testing weighted covariance rather than losing
an entire inverse floor. Audit_pressure independently checked version 1
at `40f5c07803bd11eee8a950cee804f95d0f271626`, and derived the all-dimensional
faster schedule in Section 6 of
`audits/audit_pressure_gaussian_endpoint_and_linear_affine_clock.md`,
blob `23e08358576cd85d6b41f0e94d5b1f9d81bfb449`. Version 2 incorporates
that explicit corollary as GEL24--25. The author independently checked
its absorption, finite time, clock integral, and time-face qualification.
The byte-exact version 1 is preserved in
`versions/joint_current_gaussian_endpoint_upgrade_and_linear_affine_clock_v1.md`.

Fixed authorized window: 2026-11-17 08:04:46--18:04:46 UTC.
