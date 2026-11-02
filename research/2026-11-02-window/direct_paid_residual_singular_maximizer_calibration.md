# A uniformly paid residual permits a singular maximizer map

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: self-contained calibration, self-checked; independent review
requested. This tests an auxiliary inference, not the Holder target.

For EVERY fixed 0<sigma<2 there are smooth bounded velocity-only exact
solutions, with uniformly bounded source and uniformly paid full
self-envelope residual, whose quadratic-envelope maximizer maps have
no uniform Lipschitz or upper volume-distortion bound. Their limiting
maximizer map sends a null set to a set of positive measure. The
solutions themselves have a uniform C^(1,1) velocity bound.

This sharpens the scope of RMM in `direct_residual_maximizer_modulus.md`
and shows that QFD/QDC's structural lower bound for D is an additional
premise; it cannot be inferred from bounded height and the paid residual.

## SMC1. A singular increasing map with compact displacement

Start in one dimension. Fix

    max(0,sigma-1)<alpha<1,       0<a<=1,       B>0,
    r=2^(-1/alpha)<1/2.

Let K be the two-branch Cantor subset of [0,1] whose level-k intervals
have length r^k. Put equal mass 2^(-k) on each such interval and let
C be the resulting continuous distribution function, extended by 0
to the left and 1 to the right. The set K is null because its level-k
cover has length (2r)^k. The elementary interval estimate

    |C(x)-C(y)|<=C_alpha |x-y|^alpha                    (SMC1.1)

follows by choosing k with r^k<=|x-y|<r^(k-1): an interval of this
length meets at most a number depending only on r of the level-k
intervals, each of mass 2^(-k)=(r^k)^alpha. On any family with
alpha bounded above by a fixed number below 1, C_alpha can be
chosen uniformly, including as alpha decreases to 0.

Choose a smooth increasing S with S=0 on (-infinity,2], S=1 on
[6,infinity), and 0<=S'<=1/2. Let b=C-S, so 0<=b<=1 and b is
supported in [0,6]. Let eta_epsilon be a standard nonnegative smooth
unit mollifier, supported in [-epsilon,epsilon], and put

    b_epsilon=b*eta_epsilon,
    beta_epsilon(c)=c+a b_epsilon(c),
    beta(c)=c+a b(c).                                   (SMC1.2)

Distributionally db=dmu-S' dc. Consequently

    beta_epsilon'>=1-a/2>=1/2.                          (SMC1.3)

Each beta_epsilon is a smooth increasing bijection of R; its inverse
Psi_epsilon is globally 2-Lipschitz. The same inverse bound holds for
the limiting increasing homeomorphism beta. All these maps equal the
identity outside one fixed compact interval for epsilon<1/4.

## SMC2. Reconstruct the exact common potential

Define

    F_epsilon(v)=2B integral_(-infinity)^v
                              [z-Psi_epsilon(z)]dz,
    H_epsilon(v)=Bv^2-F_epsilon(v).                      (SMC2.1)

The integrand is nonnegative, at most a, and supported in
[-epsilon,6+epsilon]. Thus

    0<=F_epsilon<=13Ba,
    |F_epsilon'|<=2Ba,
    |F_epsilon''|<=2B.                                  (SMC2.2)

For the last estimate use
F_epsilon''=2B(1-Psi_epsilon') and
0<Psi_epsilon'<=2. All functions are smooth. Their higher derivatives
need not have uniform bounds, and none are needed below.

Moreover H_epsilon'=2B Psi_epsilon is strictly increasing. Hence the
unique maximizer of

    g_epsilon(c)=sup_v [F_epsilon(v)-B(v-c)^2]

is EXACTLY v=beta_epsilon(c): its first-order equation is
H_epsilon'(v)=2Bc, and strict convexity gives global uniqueness.
The envelope derivative and an explicit antiderivative are

    g_epsilon'=2B a b_epsilon,
    g_epsilon(c)=2B a integral_(-infinity)^c b_epsilon(z)dz.
                                                               (SMC2.3)

The additive constant is fixed by the common zero value on the far
left. In particular g_epsilon has a uniform C^(1,alpha) bound, and
g_epsilon'(c)=F_epsilon'(beta_epsilon(c)). The limiting inverse
construction gives a bounded C^(1,1) potential F with the unique
maximizer map beta, although beta is not absolutely continuous.

## SMC3. The FULL actual residual is uniformly paid at every center

At v=beta_epsilon(c), set

    Delta F=F_epsilon(v+w)-F_epsilon(v),
    Delta g=g_epsilon(c+w)-g_epsilon(c),
    R_epsilon(c,w)=exp(-Delta F)-exp(-Delta g).

The translated competitor v+w for center c+w proves R_epsilon>=0.
The common first derivative p=F_epsilon'(v)=g_epsilon'(c) and
(SMC2.2)--(SMC2.3) give

    0<=Delta g-Delta F
       <=(2Ba [b]_alpha/(1+alpha)) |w|^(1+alpha)+B|w|^2.
                                                               (SMC3.1)

Convolution does not increase the Holder seminorm. Writing L=13Ba,
the exponential factor therefore satisfies, for |w|<=1,

    0<=R_epsilon(c,w)
       <=e^L [(2Ba [b]_alpha/(1+alpha))|w|^(1+alpha)+B|w|^2].
                                                               (SMC3.2)

For |w|>1, simply R_epsilon<=e^L. Thus for every actual row with
K_c(w)<=Lambda |w|^(-1-sigma),

    E_epsilon(c):=integral R_epsilon(c,w)K_c(w)dw
      <=2 Lambda e^L [
           2Ba [b]_alpha/((1+alpha)(1+alpha-sigma))
                        +B/(2-sigma)+1/sigma].           (SMC3.3)

This is uniform in epsilon AND c. It is the full receiving energy,
not a truncated or putative residual. The smooth global upper test
phi=g_epsilon is admissible at every center, so this is also a paid
actual receiving-test residual. No issue concerning an upper test at
a nonsmooth limiting corner is involved.

## SMC4. These potentials come from exact smooth target-class solutions

Fix any constant kappa in [lambda,Lambda] and the increment-even
stable row K(w)=kappa |w|^(-1-sigma). Let

    f_epsilon(t,x,v)=exp(-F_epsilon(v)),
    h_epsilon(v)=-L_K f_epsilon(v).                      (SMC4.1)

Then T f_epsilon=0=L_K f_epsilon+h_epsilon exactly. The functions
are smooth, bounded between exp(-13B) and 1, and

    |f_epsilon'|<=2B,
    |f_epsilon''|<=4B^2+2B.

Pairing the stable increments and splitting at |w|=1 gives a uniform
bound for ||h_epsilon||_infinity for every fixed sigma<2. Thus the
height, original source, original velocity C^(1,1) norm, and actual
full self-residual are simultaneously bounded.

The potentials F_epsilon are exactly -log f_epsilon. Their kinetic
derivative is zero, so even an interval-wide bound on T F does not
remove this calibration. This is not a Holder counterexample: the
original f_epsilon are uniformly C^(1,1) and independent of t,x.

## SMC5. Singular volume distortion and failure of a common density floor

On [0,1], S=0 and beta(c)=c+a C(c). The complement of K is a
countable disjoint union of gaps. On each gap C is constant, so beta
preserves that gap's length. Since |K|=0, the total image length of
the gaps is 1. But beta([0,1])=[0,1+a]. Therefore

    |beta(K)|=a>0,       |K|=0.                         (SMC5.1)

In particular beta is not absolutely continuous, and no uniform
Lipschitz or upper volume-distortion bound for beta_epsilon can hold.
Equivalently the quantities

    D_epsilon=2B-F_epsilon''(beta_epsilon(c))
                     =2B/beta_epsilon'(c)

have no positive lower bound uniform in epsilon.

There is also an exact measure consequence. If
nu_epsilon=(beta_epsilon)_#(1_[0,1] dc), then uniform convergence of
beta_epsilon gives weak convergence to nu=beta_#(1_[0,1]dc). The
positive-measure set beta(K) has nu-measure zero. Choose
I=(a/4,1+a-a/4); then |beta(K) intersect I|>=a/2.
The interval I lies in beta_epsilon([0,1]) for all sufficiently small
epsilon. There cannot be a single m>0 with

    nu_epsilon>=m 1_I dv   for every small epsilon,       (SMC5.2)

because this inequality would pass weakly to nu, contradicting the
null value on beta(K) intersect I. This rules out an unconditional
positive density floor on the covered interval based only on the
uniform height/source/residual bounds above.

It does not rule out a diffuse component on some other receiving
subset. Nor does it contradict STC/MSM: those results use switching
times and do apply to bounded-displacement velocity-only drifts such
as beta, without requiring an upper Lipschitz bound in the center.

## SMC6. Sharpness of the RMM power exponent

At the leftmost Cantor scales delta_k=r^k,

    beta(delta_k)-beta(0)>=a 2^(-k)=a delta_k^alpha.

Consequently beta is not gamma-Holder for any gamma>alpha, and the
smooth beta_epsilon cannot satisfy a gamma-Holder bound uniform in
epsilon. For 1<sigma<2, let delta=sigma-1. Given any gamma>delta,
choose

    delta<alpha<min(gamma,(1+delta)/2),
    a=alpha-delta.

The ratio a/(1+alpha-sigma) equals 1. In this restricted alpha range
the Cantor Holder constants are uniformly bounded, so (SMC3.3) has
ONE upper ceiling, depending on sigma and the fixed structural choices
but not on alpha. Thus no exponent greater than sigma-1 follows
uniformly from that energy ceiling and the other bounds above.

At sigma=1, the same family with a=alpha keeps one energy ceiling
while alpha decreases to zero. It rules out any universal positive
Holder exponent for maximizer maps based only on those bounds. A
single critical example defeating every positive exponent is given
separately in `direct_critical_dini_maximizer_calibration.md`.

## SMC7. Dimension and buffering

For d>1 take F_epsilon(v)=F_epsilon(v1). Then

    beta_epsilon(c)=(beta_epsilon^1(c1),c2,...,cd).

All second-derivative and remainder estimates above hold with |w|
in place of |w1|. Polar integration gives (SMC3.3) with the harmless
sphere-area factor in dimension d. The set K times a fixed box in
the other center coordinates is null, and its image has positive
d-dimensional measure. The velocity-only solution and source argument
is unchanged for the isotropic d-dimensional stable row.

If the actual envelope contacts are required inside the original unit
velocity equation ball, apply the fixed rescaling

    F^rho(v)=rho^2 F(v/rho),
    beta^rho(c)=rho beta(c/rho)

with sufficiently small structural rho, and place the passive center
coordinates in a buffered box. All asserted uniform bounds and the
singular-volume conclusion persist. This is a calibration of an
actual interior common-potential interface, not an exterior-data effect.
