# Spatial annular spread gives a positive focal-affine face at actual aged product sources

Date: 2026-11-17 UTC. Author: /root/alternative_route.
Identifier: **APF27**, version 1.
Status: complete auxiliary candidate; independent audit requested.
The remaining focal physical-current estimate is NOT proved here.

At an atomic initial birth the focal observation X+tau V can make
the original binary bit exactly affine in V. That diagnostic does not
apply to a literal product reset whose parent has already evolved for
a fixed positive time. Actual annular jumps give each original color
a spatial covariance floor on one compact endpoint submeasure. The
fresh product receiver then gives a positive affine risk even as the
additional observation noise tends to zero. This note keeps the full
ordinary parent, original S/I, true reset receiving law and all later
physical jumps.

## 1. Full actual law and statement

Fix D>=m>=1 and 0<sigma<2. Use NLA's constructed smooth full natural
law, with full position X and velocity V in R^D,

    X'=V,
    Q(t,X,V,W)=q(t,X,V,W)g(V+W)/g(V),
    lambda<=q<=Lambda,     q(W)=q(-W),
    g(V)=c(1+|V|^2)^(-(D+sigma)/2).                    (APF1)

The multiplier is relative to |W|^(-D-sigma)dW. Its complete
canonical ground drift is retained. P:R^D->R^m is the fixed
coordinate projection. The actual marked product reset has constant
rate a_*>0 and receiver

    eta_D(V)=c_D(1+|V|^2)^(-(D+sigma)).                 (APF2)

For the usual finite-second-moment affine regression formulation
assume D+2sigma>2; a fixed NML dimension lift can arrange this.

Start from the original first-source cohort, retaining its actual
birth S and immutable bit I. Choose a fixed positive age interval
c in [c_0,c_1], with s+c before the NLA reward strip. For each original
birth fiber s and color i, suppose the normalized ordinary parent
phase laws are uniformly tight on this age interval and a slightly
earlier interval. The exact native first-source construction supplies
this condition, as proved in Section 5 below. The per-color source
proportions are denoted pi_i(s), with both positive.

At time t=s+c let mu_(s,t) be the ACTUAL finite ordinary parent law
at original birth fiber s, with its unchanged mass M(s), and let

    B_(s,t)(dX,dV,di)=mu_(s,t)^X(dX,di)eta_D(V)dV.     (APF3)

This is precisely the receiving distribution of the actual constant
reset at that time, divided by its constant rate. It is not the
ordinary correlated parent law and not an independent refit.
Only the expectation in APF5 is normalized to mass one. All later
integrals in ds retain the original factor M(s), and all symbols
R(B_(s,t)) in those integrals denote homogeneous finite-measure loss.

For fixed 0<tau_0<=tau<=tau_1<infinity and 0<=epsilon<=epsilon_0,
observe under this literal product law

    Y=PX+tau PV+epsilon Z_m,                          (APF4)

where Z_m is an independent centered radial Student variable. Its
shape exponent is any fixed b>m. Regress I affinely on the FULL
velocity V, with arbitrary output-dependent coefficients. Then

    BOX:
    inf_(A,B) E_(B_(s,t)) |I-A(Y)-B(Y) dot V|^2
                              >=c pi_0(s)pi_1(s).     (APF5)

The constant is independent of epsilon, the individual smooth-row
derivatives, and the original color masses. It depends on the fixed
tightness bounds, positive age buffer, tau interval, epsilon_0,
Student shape and structural full-law parameters. The source is
normalized only within this displayed probability statement; the
finite-measure version is obtained by multiplying by its total mass.

For the native original first-source fibers, pi_i(s) have structural
positive lower bounds. Integrating APF5 over their original birth
measure and over c in a fixed positive-length interval gives a
structural positive coarse face. No later source timestamp is
revealed, and no future survival conditioning is imposed.

## 2. A compact spatial spread submeasure from one actual annular mark

Choose r<=1/8 and h=c_t r^sigma, with h<c_0/4. The constants r,h are
fixed before any defect or observation-noise limit. The small-process
decomposition in MAL/KCS gives, uniformly over every parent state:

    small drift <=C r^(2-sigma),
    small quadratic rate <=C r^(2-sigma),
    total rate of marks |W|>r <=C r^(-sigma).         (APF6)

The first bound uses the COMPLETE natural canonical drift. Rewriting
the generator with cutoff r leaves the drift

    int_(|W|<=r) W q(t,Z,W)[g(V+W)/g(V)-1]nu_D(dW),

because the original q is increment-even. The logarithmic gradient
of g is bounded, so this integral is O(r^(2-sigma)). The full
receiving-tail convolution bound pays the rate in APF6. No receiving
symmetry of Q is assumed.

For a fixed sufficiently small delta>0, the small-process velocity
stays within delta r of its initial value over any interval of
length at most h with probability at least 1-C c_t/delta^2. Its
actual no-large killing factor is between exp(-C c_t) and one.
Choose delta first and c_t afterward, so both good killed prefix
and good killed suffix have mass bounded below uniformly.

For a parent (x,v) at t-h, retain exactly the following actual event:

    one and only one physical mark |W|>r in [t-h,t];
    its time u lies in [t-2h/3,t-h/3];
    its mark lies in r<|W|<2r;
    the small prefix and suffix are good as just described.

It is the genuine positive Duhamel submeasure
S_r(t-h,u)J_(r,2r)(u)S_r(u,t), with both actual no-large killings.
Call it E_r. Condition on its good prefix through u and put a=t-u.
Its actual premark position and velocity are x_u,v_u. On the good
suffix,

    |PX_t-[Px_u+a Pv_u+a PW]|<=a delta r.            (APF7)

Fix any xi in R^m and any affine center b_0 in R. Since the loss is
nonnegative, the uniform positive lower bounds for the annular
multiplier and killed good-suffix probability can be applied to

    (|xi dot (Px_u+a Pv_u+a PW)-b_0|
                                  -a delta r|xi|)_+^2.

The unit full-D annulus has a positive isotropic second moment in
every projected direction. Reflection symmetry gives

    int_(r<|W|<2r)
       [xi dot (Px_u+a Pv_u+a PW)-b_0]^2nu_D(dW)
                        >=c a^2 r^(2-sigma)|xi|^2.   (APF8)

The inequality (|z|-e)_+^2>=z^2/2-e^2, together with
int_ann nu_D=C r^(-sigma), absorbs the error after delta is fixed
sufficiently small. Since a lies between h/3 and 2h/3, integrating
the good prefix and the jump time proves

    E_(x,v)[1_(E_r)(xi dot PX_t-b_0)^2]
                       >=c h^3 r^(2-sigma)|xi|^2.    (APF9)

This holds for EVERY center b_0 and every parent (x,v). The event
also has mass at least c h r^(-sigma). The proof uses no output
likelihood and no future conditioning of the original full law;
E_r is only a nonnegative submeasure used inside a lower bound.

Now choose a fixed compact parent set K={|X|+|V|<=M} having mass at
least 1/2 under each normalized color parent at t-h. Uniform tightness
permits one M for all admitted s,t,j. On K intersect E_r the endpoint
PX_t lies in a fixed ball B_R: the kinetic identity and the two good
velocity tubes give |PX_t|<=M+h(M+3r), after increasing R if needed.
Integrating APF9 over K gives

    int_(|x|<=R)(xi dot x-b_0)^2 mu_(s,t,i)^x(dx)
                                      >=kappa|xi|^2,             (APF10)

for every xi,b_0, with kappa>0 structural. Here mu_(s,t,i)^x is
the normalized per-color marginal of PX_t. Each restricted marginal
has mass at least a_0>0, conditional mean in B_R and covariance at
least kappa Id (dividing by a mass at most one only improves this
particular lower bound). No global spatial second moment is required.

## 3. Affine prediction of the bit from the spatial core

Write mu_i for the two normalized projected spatial marginals at
the product birth and let a_i=mu_i(B_R), beta_i=pi_i a_i. Then
a_i>=a_0 and the conditional core covariances are at least kappa Id.
Their means mu_i^core lie in B_R. For every affine predictor a+b dot x,

    sum_i pi_i int_(B_R)(i-a-b dot x)^2 mu_i(dx)
       >=sum_i beta_i[(i-a-b dot mu_i^core)^2+kappa|b|^2].

Put beta=beta_0+beta_1 and r=beta_0 beta_1/beta^2. Minimizing in a
and then b gives the lower bound

    beta r/[1+r|mu_1^core-mu_0^core|^2/kappa]
                                         >=c pi_0 pi_1.        (APF11)

Indeed beta_i>=a_0 pi_i, beta<=1, r<=1/4, and the mean difference
is at most 2R. The covariance used here is that of the restricted
spatial submeasure; APF10 supplies it even if the whole spatial law
has infinite second moment.

## 4. Lower-bound the actual product likelihood BEFORE the affine infimum

Decompose V=(w,u) into the observed m coordinates and D-m dummy
coordinates. At a fixed output y, substitute

    w=(y-x-epsilon z)/tau,

where x=PX. The exact unnormalized squared-loss density is

    sum_i pi_i int mu_i(dx) int du int k_1(z)dz
       tau^(-m)eta_D((y-x-epsilon z)/tau,u)
       [i-A-B_o dot (y-x-epsilon z)/tau-B_h dot u]^2. (APF12)

For D=m the u integral and its unit-ball volume are simply omitted.
Restrict x to B_R, |y|<=1, |z|<=1 and |u|<=1. For the declared
compact positive tau interval and bounded epsilon interval,

    tau^(-m)eta_D((y-x-epsilon z)/tau,u)>=c>0.         (APF13)

The Student measure k_1(z)1_(|z|<=1)dz is symmetric with positive
mass. Lebesgue measure on the u ball is symmetric as well. After
using APF13 on the NONNEGATIVE loss, integrate these two symmetric
variables. Their cross terms vanish, and their remaining quadratic
terms are nonnegative. Thus APF12 is bounded below by a constant
times

    sum_i pi_i int_(B_R)
       [i-(A+B_o dot y/tau)+(B_o/tau) dot x]^2mu_i(dx).

The infimum over all A,B is at least c pi_0 pi_1 by APF11.
Integrating over |y|<=1 proves APF5. This argument includes epsilon=0
directly: the product receiver itself supplies the output density.
It also proves the full-feature assertion; adding the D-m dummy
affine features cannot remove the lower bound.

The lower bound is uniform as epsilon decreases. It does not rely on
continuity of optimized risks under weak convergence, on a density
of the ordinary spatial law, or on propagation of a receiver score.

## 5. Native first-source fibers provide the required tightness

The original compact tagged phase family has, on a fixed horizon,
uniform stable maximal tails conditional on either original color.
For any fixed p_0 in (0,min(1,sigma)),

    sup_t E[|X_t|^p_0 | I=i]<=C,                    (APF14)

and the analogous original velocity tail holds. These follow by
the same large-mark/small-martingale decomposition as NML5--8.

For NLA's first product mark, whose original hazard is g(V),
g_max is finite and g is bounded below on |V|<=R_v. The actual
first-source density at s is

    nu_(s,i)(dx)=E[1_(S>=s)1_(admitted native gates)
                  g(V_(s-))1_(I=i)delta_(X_s)(dx)].

FPC7's proof applies directly with this hazard: choose R_v so its
original conditional tail is small, and a fixed source strip with
g_max times its length small. Then absence of an earlier source,
the compact velocity event and the inherited gray/box gates give

    nu_(s,i)(1)>=c P(I=i),                          (APF15)

uniformly for almost every s in that strip, for small alpha and
sufficiently large j at fixed alpha. The gray/box exclusions cost
their already paid probabilities times g_max in this density;
they do not require pointwise-in-s exit probabilities. This is the
same per-color birth-strip condition recorded explicitly in NLA1.

The numerator of the source spatial moment is at most g_max times
the original moment in APF14. Dividing only by APF15 therefore
gives a uniform normalized per-(s,i) spatial p_0 moment. At the
true receiver the velocity factor is exactly r, independently of
(s,x,i). Its natural transformation replaces only that factor by
eta_D; the spatial/birth/bit marginal is unchanged. NML gives
uniform full natural velocity moments, and

    |X_t|<=|X_S|+(t-S)sup_(S<=r<=t)|V_r|

propagates the weak spatial moment. This proves the phase tightness
used to choose K in Section 2, uniformly in the retained original
birth fibers. No high spatial moment, fixed spatial birth gate or
projected natural process is needed.

The original first-source bit probabilities are structural and
positive in the native construction. Equation APF15 and the bounded
source density therefore give a structural lower bound for both
pi_i(s) for almost every retained s. Integrating APF5 over those
original fibers and a fixed positive-age interval preserves a
structural positive lower bound.

## 6. The SAME live harmonic field has this integrated source face

Use either NLA's original classical future reward or CND27's repaired
cylindrical reward, consistently throughout. Its pre-reward harmonic
field U_j has actual receiving fidelity

    int ds int dt a_* int mu_(s,t)^X(dX,di)eta_D(V)dV
                                  |U_j(t,X,V)-i|<=C alpha+o_j(1).
                                                               (APF16)

This is NLA19 with the original first-source measure retained. It
uses the actual receiving value of every later genuine reset. On
the SAME focal observation and product law, the affine losses obey

    R_I <=2R_U+2E|U_j-I|^2.

The field is bounded in [0,1], so APF16 pays the integrated squared
error. Combining with APF5 yields, on a fixed positive-age product
source strip,

    int ds dt a_* R_U(B_(s,t);tau,epsilon)
                                   >=c_*>0                    (APF17)

for sufficiently small alpha after the fixed-alpha classical passage,
uniformly in 0<=epsilon<=epsilon_0 and tau in [tau_0,tau_1].
All losses here are homogeneous in the original finite source mass.
No new normalization by a vanishing birth fiber or a recent age is
inserted. This is a source face, not the risk of the ordinary parent.

## 7. Exact unresolved use-point

At initial atoms X=+-a, the bit can be affine in X. For epsilon=0
and tau>0, substituting X=Y-tau V then makes it affine in V at fixed
Y, so no generic first-birth focal affine floor is possible. APF17
avoids this example by using the ACTUAL positive-aged spatial spread
before a literal fresh product reset.

For a focal clock tau'(t)=-1, physical free transport cancels in
Y=X+tau V. A physical velocity mark W nevertheless changes both
coordinates by

    (Y,V)->(Y+tau PW,V+W).

For F(y,v)=A(y)+B(y) dot v its increment is therefore

    Delta F=A(y+tau PW)-A(y)
       +[B(y+tau PW)-B(y)] dot v+B(y+tau PW) dot W.

The complete natural canonical drift acts in the same joint
direction. In a legitimate affine-risk evolution this entire
collision increment, its negative square, and the literal source
refit must remain. APF17 does not bound that current, sign the full
ordinary source, or pay a shrinking-noise boundary. The next action
is to put this now-proved aged product face into that exact joint
ledger and derive a physical-current bound uniform enough to connect
it to the native raw-position fine end. No target resolution is
claimed before that obligation is proved.

## Sources actually read

- MAL26 v2, native_multiscale_annular_covariance_and_critical_log_gain.md,
  339fb2fb8f461747a991a78c011f0af2b1660066: full-law small-process,
  killed-prefix/suffix and exactly-one-annular-mark construction.
  APF7--10 are the spatial, positive-age variant proved here.
- NML v2, sharper_natural_path_moments_and_fixed_dimension_lift.md,
  4e3c82f3e99140dcb5623cce6f500514d923e758: actual original/natural
  path moments, receiver and fixed-dimensional lift.
- NLA v2, natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9: exact r-to-eta first
  source, original birth/color strip, full row and actual receiving
  harmonic fidelity.
- FPC, first_product_source_cohort_native_ledger.md,
  df7c59b45683c4dee3b570780eceb1469e283adc: first-source predictable
  compensation and per-birth-time two-color lower masses.
- CCA27 v1, alternative_compact_core_affine_risk_and_improved_clock.md,
  f88bee9d488a9030eff7947e557bec39240f2a27: lower likelihood BEFORE
  the affine infimum; the present argument applies it to a different
  literal focal product law.

No external source, numerical evidence or novelty assertion is used.
Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
