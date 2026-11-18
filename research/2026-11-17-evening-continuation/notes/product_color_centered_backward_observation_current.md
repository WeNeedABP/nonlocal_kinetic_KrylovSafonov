# Color-centered backward observation: exact residual and positivity gate

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **CCK28**, version 1.
Status: exact observation-flow identity and normalization tests.
This is a new observation of one fixed actual law, not a replacement law.
No signed integrated coefficient-current estimate is proved.

## 1. Original law, fixed colors and deterministic conditional means

Let the actual full-even kinetic law have its unchanged original bit
I in {0,1}, with fixed positive masses pi_i. In the free kinetic chart
Z_t=(X_t-t V_t,V_t), a velocity mark w has injection
L_t w=(-t w,w). Write mu_i(t) for the original unnormalized colored
law. The original row q_t(z,w) lies in [lambda,Lambda] and is even
in w; predictable history dependence can also be retained by taking
the joint latent measure in the formulas below.

For almost every t,w define the deterministic conditional mean

    a_i(t,w)=pi_i^(-1) E[1_(I=i) q_t(w)].

Then lambda<=a_i<=Lambda, a_i is even, and

    int (q_t(z,w)-a_i(t,w)) mu_i(t,dz)=0.             (CCK1)

The same formula on an enlarged latent space covers history-dependent
q. No derivative of a_i in time or phase is assumed.

Fix c in (0,lambda). For a terminal horizon T, let K_i(t,T) be the
probability convolution kernel of the deterministic additive process
with characteristic function

    exp{-int_t^T int [1-cos(xi.L_s w)]
                        [a_i(s,w)-c] nu(dw) ds}.     (CCK2)

A common positive observation floor may be convolved at T. Since
a_i-c>=lambda-c>0, these are legitimate positive kernels. The complete
small and large stable marks enter the Levy exponent. In particular,
the construction does not replace a rough row by its conditional mean
in the physical process.

The lower constant stable family in CCK2 gives smooth kernels at every
positive remaining time. A time derivative is meant in the weak,
almost-everywhere sense for the deterministic measurable a_i.

## 2. Exact cancellation and the centered physical remainder

Define

    P_i(t)=K_i(t,T)*mu_i(t),
    N_i^w(t)=K_i(t,T)*[(q_t(w)-a_i(t,w))mu_i(t)].

The backward kernel equation and the actual weak forward equation give

    partial_t P_i
      =L_(c,t) P_i+(1/2)int delta_(L_t w)^2 N_i^w nu(dw),
    int N_i^w dy=0.                                  (CCK3)

Here L_(c,t)=(c/2)int delta_(L_t w)^2 nu. The material derivative
vanishes in the free chart. At finite annuli this is direct convolution
algebra; the complete generator follows for smooth tests by the paired
small-mark second difference and the finite large-mark tail.

There is no term involving partial_t a_i. The derivative of the
integral lower limit in CCK2 uses the actual current value a_i(t,w).

The two colors generally have DIFFERENT kernels K_0 and K_1. The
densities P_i still define a common output experiment, but it is an
experiment whose added noise depends on the original color. A result
requiring a single color-independent convolution cannot simply be
quoted for it. All Euler and entropy identities that use only the
two positive output densities remain algebraically valid.

## 3. Why this is not a new positive-row current at arbitrary contrast

Put

    A_i(y,w)=K_i*(q_t(w)mu_i)(y)/P_i(y),
    B_i(y,w)=N_i^w(y)/P_i(y)=A_i(y,w)-a_i(t,w).

The effective coefficient multiplying P_i in CCK3 is

    c+B_i=c+A_i-a_i.                                 (CCK4)

Although A_i and a_i both lie in [lambda,Lambda], its guaranteed lower
bound is only c+lambda-Lambda. It may be negative. Thus CCK3 cannot
be inserted as a uniformly positive physical row into PEA or the
positive Bregman part of CAC merely because the original q was positive.

The loss is real even for a smooth common-row snapshot. In one color,
put a small mass at one phase region where q=lambda and the rest at a
well-separated region where q=Lambda. The unconditional mean a_i is
arbitrarily close to Lambda, while a sufficiently fine positive
observation near the small cohort has A_i arbitrarily close to lambda.
One common smooth row can take these values on the two regions. This
is a coefficient/output calibration, not a future-strip counterexample.

A partial cancellation retains a positive coefficient. If the backward
kernel uses zeta a_i with 0<=zeta<=lambda/(2Lambda), then

    partial_t P_i
       =(1/2)int delta^2[(A_i-zeta a_i)P_i]nu,
    A_i-zeta a_i>=lambda/2.                           (CCK5)

However its deterministic remaining mean is (1-zeta)a_i. The color
mean contrast has not vanished. Full mean cancellation and a positive
effective row are therefore distinct requirements.

## 4. The centered coarse face really is smaller

There is nevertheless a useful exact coarse improvement. At the
initial time suppose each original colored phase measure is supported
in one fixed compact set of diameter at most R. For any bounded
centered label b_i(z) with integral b_i dmu_i=0, |b_i|<=B, let

    N_i=K_i(0,T)*(b_i mu_i).

Choose any source point z_* in that compact set. Centering gives

    N_i(y)=int b_i(z)[K_i(y-z)-K_i(y-z_*)]mu_i(dz).

The constant lower stable family in CCK2 and kinetic scaling imply

    ||K_i(. -z)-K_i(. -z_*)||_1
       <=C min(1, |S_T^(-1)(z-z_*)|),
    S_T=diag(T^(1+1/sigma)I,T^(1/sigma)I),

up to the fixed shear convention in the free chart. Indeed convolution
with the remaining probability law does not enlarge the L1 translation
modulus, and the fixed kinetic stable kernel has finite L1 first
derivatives. Consequently, for T>=1,

    ||N_i||_1<=C B pi_i R T^(-1/sigma).                (CCK6)

The constants depend on lambda-c, d,sigma and the fixed source compact
set, not on the measurable time/mark oscillation of a_i. Also |N_i|<=B P_i,
so

    int P_i |N_i/P_i|^2
             <=B||N_i||_1
             <=C B^2 pi_i R T^(-1/sigma).             (CCK7)

Thus a coarse term bounded by Z times this centered posterior variance
does vanish if a declared horizon T=Z^r has r>sigma. This observation
does not assert that the native approximation/barrier budgets remain
uniform under that growing horizon; those constants must be tracked
separately. Nor does it give a current inequality for the variance.

The bound is specifically an initial compact-source coarse face.
It is not a claim that every future physical source has remained in
the same compact set.

## 5. A concrete joint-convexity check for a candidate correction

The fixed-reference density potential

    P F(u) log(P/M),        F(u)=[u(1-u)]^theta,

has the useful radial convexity described in RRC28 on a declared
upper-density strip. Multiplying it by a centered coefficient square
does not preserve that joint convexity. At fixed positive P,u, with
a scalar centered numerator N,

    Q=P F(u) log(P/M) (N/P)^2

has

    partial_N^2 Q=2 F(u) log(P/M)/P<0                 (CCK8)

whenever P<M. Coefficient gradients occur only linearly in the physical
binary entropy current, so an all-gradient lower-current payment by
a single convex auxiliary potential cannot ignore this negative
coefficient square.

Replacing the square by M_*^2-(N/P)^2 changes that coefficient sign but
introduces the nonzero background M_*^2 P F log(P/M). Its coarse dilation
must then be retained, exactly as in RRC28. CCK8 is only this candidate
test, not a no-go theorem for signed integrated or observation-dependent
corrections.

## 6. Remaining executable interface

The new centered experiment removes the constant nonzero residual
coarse test that drove SCG, and CCK6--7 quantify that improvement.
The remaining obligation is a spatially integrated signed identity
for the centered fluctuations that survives CCK4's possible negative
effective coefficient and includes the two different kernel flows.
A proof cannot obtain that identity by subtracting unpolarized
finite-factor inequalities.

Sources used at their exact points: CAC28 v1
9a0eec6bfb74193c7f775e928a6df3f89bf89950; MOM28 v1
ce55e32a8b50e593893916261fbb5f8dfbb0be6f for the fixed lower-family
derivative bound; RRC28 v1 ea511f4b939e3d02e450b8ae4f74e8a8a1045c7e
for the reference-density calibration. The conditional-mean backward
flow and positivity distinction are reconstructed here.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
