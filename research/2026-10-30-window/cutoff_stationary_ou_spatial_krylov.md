# A uniform stationary spatial Krylov estimate for one-dimensional kinetic OU laws

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete quantitative actual-law theorem; author reconstructed;
independent audit requested. No ancient stationarization or tag-retention
step is asserted.

This strengthens the all-order qualitative SOA theorem. It uses a
terminal linear-noise concentration estimate and a positive stationary
current, and does not need the matrix-measure rank theorem.

## QSP1. Statement

Fix 0<sigma<2, beta>0, kappa>0 and 0<lambda<=Lambda. Let an EXISTING
conservative kinetic semimartingale on [0,infinity) satisfy

    dX_t=(V_t-kappa X_t)dt,
    dV_t=-beta V_t dt+dM_t,

where M has no continuous martingale part and zero symmetric-truncation
drift, and its predictable jump compensator is

    k_t(w)|w|^(-1-sigma)dw dt,
    k_t(w)=k_t(-w),                  lambda<=k_t(w)<=Lambda.

The row may depend on the entire retained past. Suppose the one-time
phase law is one fixed probability pi for every t>=0. Joint path
stationarity, a Markov property, uniqueness, initial moments and
initial densities are not assumed.

There is a structural exponent vartheta in (0,1), depending only on
sigma,lambda,Lambda,beta,kappa, with the following property. For every
R<infinity there is C_R<infinity, with the same parameter dependence
and dependence on R, such that every Borel E subset [-R,R] satisfies

    pi_X(E)<=C_R |E|^(vartheta/(vartheta+2)).           (QSP1.1)

In particular pi_X has a density r(x), and with

    q_*=1+vartheta/2>1,

    ||r||_(L^(q_*,infinity)([-R,R]))<=C_R,             (QSP1.2)
    ||r||_(L^p([-R,R]))<=C_(R,p),        1<=p<q_*.    (QSP1.3)

The bounds are UNIFORM over all actual laws and predictable rows in
the stated class. Equivalently, for p'>q_*'=1+2/vartheta,

    integral_0^T E |f(t,X_t)|dt
       <= C_(R,p') integral_0^T ||f(t,.)||_(L^p'([-R,R]))dt (QSP1.4)

for measurable f supported in [-R,R] in space. The endpoint Lorentz
dual formulation also follows from (QSP1.2), but is not needed here.

A bounded physical-time source or an approximate stationarity defect
has NOT been inserted in this theorem. Their norms would have to be
paid in the positive-current identity below.

## QSP2. Frozen external-to-this-note input and its exact applicability

The already checked repository theorem PTC1 is

    ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
    Git blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.

It was read in full for this proof. It says that an actual real
pure-jump semimartingale U with zero symmetric-truncation drift and
predictable even stable bounds lambda_0,Lambda_0 satisfies

    sup_a P(|U_t-a|<=r)
       <=min{1,C[r/t^(1/sigma)]^vartheta}.            (QSP2.1)

The initial value may be arbitrary and random. The coefficient can
depend on the full retained past. The same estimate holds after a
legitimate initial conditioning or restart. The exponent and constant
depend only on the stable bounds and sigma. Reducing its exponent
if necessary gives vartheta<1.

We use this PURE-JUMP terminal theorem on a deterministic stochastic
integral, not on an OU process with an unremoved drift.

## QSP3. Every stationary relative velocity has a power concentration bound

Put Y_t=V_t-kappa X_t. Define, for h>=0,

    a_h=integral_0^h exp[-kappa(h-r)]exp(-beta r)dr,
    g(h)=exp(-beta h)-kappa a_h.

The mild linear equations give, at any terminal time T,

    Y_T=-kappa exp(-kappa T)X_0+g(T)V_0
                                +integral_0^T g(T-s)dM_s. (QSP3.1)

This formula is valid also when beta=kappa; its integral definition
requires no division by their difference.

Choose

    tau0=min{1,[2(beta+kappa)]^(-1)}.

Since 0<=a_h<=h and exp(-beta h)>=1-beta h,

    1/2<=g(h)<=1,                          0<=h<=tau0. (QSP3.2)

For the fixed terminal time T=tau0 define the adapted auxiliary process

    U_s=-kappa exp(-kappa tau0)X_0+g(tau0)V_0
                                +integral_0^s g(tau0-r)dM_r,
                           0<=s<=tau0.

Its terminal value is exactly Y_tau0. For a transformed mark z=g w,
its actual compensator multiplier is

    |g|^sigma k_r(z/g),

so it lies between 2^(-sigma)lambda and Lambda and remains even.
Changing the symmetric truncation introduces only an odd integral
over a bounded annulus, which is zero. There is no continuous
martingale part. Thus every hypothesis of PTC1 holds for U with
structural constants and arbitrary initial scalar value.

It follows that

    sup_c P(|Y_tau0-c|<=r)<=C r^vartheta,             0<r<=1.

By the assumed one-time phase stationarity, Y_tau0 has the law of
V-kappa X under pi. Hence

    pi{|V-kappa X|<=r}<=C r^vartheta,                0<r<=1. (QSP3.3)

This pays the small-relative-velocity region at every jump order.
No first moment and no convex linear-tail barrier is used.

The same last-window argument, starting at T-tau0, gives the
corresponding bound at every T>=tau0 for a NONSTATIONARY OU law as
well. Stationarity is still essential in the next section.

## QSP4. The positive stationary energy current has a bounded density

Let chi_R be a smooth nonnegative cutoff equal to one on [-R,R],
with compact support in a slightly larger fixed interval. Define

    f_R(x,v)=chi_R(x)(v-kappa x)/(1+v^2),

and the nonnegative spatial measure

    E_R(dx)=chi_R(x) integral
                    (v-kappa x)^2/(1+v^2) pi(dx,dv).  (QSP4.1)

The function f_R is bounded. Its first two velocity derivatives are
bounded, and all of the following quantities are bounded uniformly
in x,v, with constants depending on R,beta,kappa:

    (v-kappa x) partial_x f_R,
    beta v partial_v f_R,
    L_(k_t) f_R.

For the last assertion, the bounded Hessian pays |w|<=1 and the
bounded function pays |w|>1. The first assertion follows explicitly
from

    (v-kappa x)partial_x f_R
       =chi_R'(x)(v-kappa x)^2/(1+v^2)
                         -kappa chi_R(x)(v-kappa x)/(1+v^2).

On the spatial support of the cutoff each displayed velocity ratio
is bounded. No velocity moment is hidden in these estimates.

Use the actual generator on f_R(x,v) psi(x), where psi is any compact
smooth spatial test. The product has no spatial jump. Stationarity
makes its expected endpoint increment zero. Integrating the
martingale identity over, say, the physical interval [0,1] gives

    integral psi'(x) E_R(dx)+integral psi(x) B_R(dx)=0, (QSP4.2)

where B_R is the time average of the finite signed measures

    E{[(V_t-kappa X_t)partial_x f_R
                 -beta V_t partial_v f_R+L_(k_t)f_R]
                                      delta_(X_t)(dx)}.

The rows need not be stationary: their time average is retained
literally. The uniform pointwise generator bounds imply

    ||B_R||_TV<=C_R,
    ||E_R||_TV<=C_R,
    partial_x E_R=B_R              in distributions.  (QSP4.3)

A finite measure on the line whose distributional derivative is
another finite measure has a BV density. Here one obtains the
required L-infinity bound directly: convolve E_R and B_R with a
compact smooth probability mollifier. The resulting nonnegative
smooth density e_epsilon has total variation of its derivative
at most C_R and vanishes at infinity. Therefore
||e_epsilon||_infinity<=C_R. Weak-star compactness and testing the
approximate identity identify

    E_R(dx)=e_R(x)dx,                  0<=e_R<=C_R.    (QSP4.4)

In particular, on [-R,R],

    integral_(E times R_v) (v-kappa x)^2/(1+v^2) pi(dx,dv)
                                                  <=C_R |E|. (QSP4.5)

This positive weighted-flux estimate is stronger than merely knowing
that the first stationary flux is zero.

## QSP5. Split fast and slow relative velocities

For |x|<=R write y=v-kappa x. Then

    1+v^2<=1+2y^2+2kappa^2 R^2.

Consequently, for 0<r<=1 and |y|>r,

    y^2/(1+v^2)
       >= y^2/[1+2y^2+2kappa^2R^2]
       >= c_R r^2.                                   (QSP5.1)

No velocity-tail cutoff is needed. From (QSP4.5),

    pi{X in E, |Y|>r}<=C_R r^(-2)|E|.

The complementary set has mass at most C r^vartheta by (QSP3.3).
Thus

    pi_X(E)<=C_R[r^(-2)|E|+r^vartheta].                (QSP5.2)

For 0<|E|<=1 choose r=|E|^(1/(vartheta+2)).
For |E|=0 let r decrease to zero, and for |E|>1 use total mass one.
This proves (QSP1.1), including absolute continuity.

For the weak-L^q bound, apply (QSP1.1) to
E={x in [-R,R]:r(x)>L}. Then

    L|E|<=C_R |E|^(vartheta/(vartheta+2)),

so |E|<=C_R L^(-(vartheta+2)/2). The L1 mass and the bounded
length of [-R,R] pay the other layer-cake ranges. This proves
(QSP1.2)--(QSP1.3), and Holder duality gives (QSP1.4).

## QSP6. Exact comparison with inherited statements

SOA, scalar_stationary_kinetic_ou_spatial_ac.md, proved qualitative
stationary spatial absolute continuity by a zero-flux/PSH route;
its all-order extension uses the bounded escape test and the
finite-variation argument below order one. QSP gives a different
proof and a UNIFORM positive Lp gain, using only PTC and a bounded
positive stationary current.

The inherited TPD theorem,

    ../../time_erased_projection_density_20261027a.md,
    2f18035b5d5d50bea2a50e4a7326f9326bd9c693,

already proves weak-Lq time-ERASED scalar occupations for bounded
pre-stop velocity paths, by upcrossings, coarea and velocity slabs.
QSP is a stationary-time consequence with no velocity or initial
moment assumption and a direct positive-current proof. Its time
coordinate is retained because the phase law is genuinely constant
in physical time.

For a general nonstationary law the same positive-current identity
has an additional temporal derivative of
integral f_R(x,v)law_t(dx,dv). A density for the time-averaged
spatial measure does not remove that term or supply a joint
(t,x) density. Moving singular graphs remain a relevant obstruction
to that inference.

Finally, applying QSP to a limit of an ancient sharp family requires
a genuine stationary OU reduction. If log-time averaging mixes
different spatial decoders, stationarity alone does not retain the
immutable spatial bit. No such averaging/retention result is
included here, and no unrestricted target resolution is claimed.
