# A scalar Pucci-power criterion sharpens the kinetic crossing barrier

Date: 2026-11-02. Author: `/root/carrier_packing`.
Status: complete candidate sharpening of BPT, using Gaussian smoothing
for sigma>=1 and positive stable smoothing in GPC5 for sigma<1;
independent audits requested. The critical exponent and unrestricted
research target remain open.

## GPC1. An explicit admissible exponent criterion

Use the actual scalar pair-law assumptions of BPT, now with
1<=sigma<2. Choose

    sigma-1<q<1,

and define, for w>0,

    d_q(w)=(1+w)^q+|1-w|^q-2,
    A_q=integral_0^infinity
          [lambda(d_q)_+-Lambda(d_q)_-]w^(-1-sigma)dw.

If

    A_q>0,                                            (GPC1)

then all BPT conditional crossing and buffered time-tube conclusions
hold with trace exponent p_0=1+q. This is an explicit sufficient
criterion. The later note `lower_activity_pucci_power_threshold.md`
proves that this scalar test has a unique threshold by strict
monotonicity of A_q/q; no optimality among kinetic barriers is claimed.

The admissible set is nonempty. For sigma>1, at q=1 the increment is
2(w-1)_+, so its integral is 2lambda/[sigma(sigma-1)]>0; continuity
from below gives GPC1 for q sufficiently close to 1. At sigma=1 the
positive large-w integral diverges as q increases to 1, while its
negative part is uniformly bounded, as in BPT2.

For equal bounds lambda=Lambda, GPC1 holds for EVERY
sigma-1<q<1. Constant radial stable rows therefore admit every trace
exponent p>sigma. The same conclusion holds for predictable scalar
multiples of that row by the separate identity L_(a_t K_0)e=a_t L_0e;
it does not require their broader Pucci class to satisfy GPC1 at the
same q. These statements have the
usual bounded-velocity extension to larger p. The equality p=sigma
is not claimed. Each fixed q with A_q>0 also remains admissible under
a sufficiently small ellipticity contrast by continuity.

For clarity, the sign assertion in the equal-bound case can be checked
directly by Fourier powers. For 0<q<1 the Fourier coefficient of
|y|^q away from zero is

    -2 Gamma(q+1) sin(pi q/2) |xi|^(-q-1),

whereas for gamma=q-sigma in (-1,0) the Fourier transform of |y|^gamma
is

    -2 Gamma(gamma+1) sin(pi gamma/2) |xi|^(-gamma-1),

with POSITIVE coefficient. These formulas follow from the cosine
integral for -1<gamma<0 and an integration by parts, or exponential
regularization, for q>0. The symmetric stable generator has multiplier
-c_sigma|xi|^sigma with c_sigma>0. Consequently
L_0|y|^q is a strictly positive multiple of |y|^(q-sigma). All the
pointwise jump integrals here are finite away from zero because
0<q<sigma. Homogeneity excludes an extra distribution supported at
zero in this noncritical exponent range. This also verifies the sign
without assuming an unquoted fractional-harmonic identity.

## GPC2. Translate the test, keeping the actual row fixed

Put e(y)=|y|^q and o(y)=sgn(y)|y|^q. Homogeneity and GPC1 give, for
every even row K in the global ellipticity class and y!=0,

    L_K e(y)>=A_q |y|^(q-sigma),
    |L_K o(y)|<=C |y|^(q-sigma).                       (GPC2)

The second bound follows by scaling the absolutely convergent
symmetric-increment integral at y=1. The same bound controls the
absolute integral of the symmetric increments of e as well.

Let P_t be Gaussian convolution with variance t. Hold the CURRENT
row K(w) fixed and average GPC2 over translated test centers. Since
q-sigma>-1, the singularity |y|^(q-sigma) is locally integrable against
the Gaussian. Absolute Fubini is therefore valid and gives

    L_K(P_t e)(y)>=A_q P_t(|.|^(q-sigma))(y),
    |L_K(P_t o)(y)|<=C P_t(|.|^(q-sigma))(y).            (GPC3)

This is not a convolution of coefficients or a replacement of the
actual response. It works because GPC2 holds for EVERY admissible
row and EVERY translated center with that row fixed.

Writing S=|y|+sqrt(t), elementary Gaussian scaling gives

    c S^(q-sigma)<=P_t(|.|^(q-sigma))(y)
                                  <=C S^(q-sigma),
    |partial_t P_t e(y)|+|partial_t P_t o(y)|
                                  <=C S^(q-2).         (GPC4)

For the first estimate, scale t to one; bounded y is handled by the
integrable negative power and positivity of the Gaussian, while for
large y split at |Z|<=|y|/2 and use Gaussian tails for the remainder.
For the second estimate use partial_t P_t=(1/2)partial_yy P_t.
At |y|<=sqrt(t), differentiation of the Gaussian kernel and scaling
give t^((q-2)/2). At |y|>sqrt(t), split the Gaussian into a neighborhood
of y where both power functions have second derivative O(|y|^(q-2)),
and its exponentially small complement. A smooth cutoff permits
integration by parts on that neighborhood; the cutoff terms have the
same or smaller bound. These arguments also apply to the odd power.

## GPC3. Gaussian smoothing on the kinetic position scale

Fix a>0 and a small b>0, and set

    t_D=a^2+b|D|,
    E_a(D,Y)=P_(t_D)e(Y),
    O_a(D,Y)=sgn(D)P_(t_D)o(Y),
    S=|Y|+sqrt(t_D).

Away from D=0, GPC3--4 imply

    L_K E_a>=c S^(q-sigma),
    |L_K O_a|<=C S^(q-sigma),
    |Y partial_D E_a|+|Y partial_D O_a|
                                  <=C b S^(q-1).       (GPC5)

For S<=1 and sigma>=1, S^(q-1)<=S^(q-sigma). Choose b small enough
to absorb the even-profile transport into half its positive jump
curvature. For S>1, S^(q-1)<=1, so the transport costs only a constant.
Thus, with a fixed sufficiently large M,

    (Y partial_D+L_K)(O_a+M E_a)>=-C                 (D!=0).

The even profile is continuous at D=0. The odd profile has jump
2P_(a^2)o(Y). Its transport therefore gives

    (Y partial_D+L_K)(O_a+M E_a)
                >=2 delta_0(D)Y P_(a^2)o(Y)-C.         (GPC6)

The factor Y P_(a^2)o(Y) is nonnegative, since Gaussian convolution
preserves oddness and monotonicity of o. It converges to |Y|^(q+1)
as a decreases to zero. Fatou suffices; monotonicity in a is not needed.

The profiles remain uniformly q-Holder in Y, as Gaussian convolution
preserves the Holder constants of e and o. If the stable lower floor
holds only below r_*, extend the row outside that cutoff by replacing
K with max(K,lambda|w|^(-1-sigma)). This stays within the SAME global
lambda,Lambda bounds. Subtracting the added generator costs at most
C r_*^(q-sigma), independently of D,Y,a. Thus GPC6 persists with a
changed constant for the small-mark lower-floor scope as well.

## GPC4. Actual-law passage and the precise gain

Convolve the whole potential in D with the one-sided eta_delta of BPT.
The all-row inequality GPC6 permits the SAME actual-row passage as
BPT4. For a>0 the resulting test is smooth; it has growth

    |U_(a,delta)(D,Y)|<=C[1+|Y|^q+|D|^(q/2)]

for a,delta<=1. The exponent q/2 differs from the homogeneous BPT
profile but is still smaller than q<sigma. The same upper-row q'
moment estimate, with q<q'<sigma, pays localization and endpoint
uniform integrability. Ito, then a->0 and the one-sided outgoing visit
argument, prove the conditional trace bound with weight |Y|^q.

At an initial crossing D=0, |Y|<=B, all endpoint moments are uniformly
bounded over the fixed horizon. Consequently the BPT first-hit/PTC
argument gives the same buffered |I|^beta bound, and BPT6 gives the
same compact-graph quadratic-trace decay with exponent 2-(1+q).

The restriction sigma>=1 enters exactly in the small-S absorption in
GPC5. For sigma<1, Gaussian kinetic smoothing makes that ratio diverge
at the origin; BPT's all-order natural-scale barrier remains the paid
result in that regime. The endpoint q=sigma-1 for sigma>1 also lies
outside this proof: the convolution Fubini bound becomes the
nonintegrable power |y|^(-1), and the positive scalar coefficient
vanishes for the equal-bound row. Neither endpoint is silently included.

## GPC5. Positive stable smoothing supplies the sigma<1 extension

The explicit Pucci-power criterion extends to 0<sigma<1 as well, by a
different POSITIVE convolution kernel. Take 0<q<sigma with A_q>0 and
put kappa=1+sigma, so 1<kappa<2. Let P_t^kappa be the symmetric stable
convolution semigroup with Fourier multiplier exp(-t|xi|^kappa).
Replace the Gaussian definitions in GPC3 by

    t_D=a^kappa+b|D|,
    E_a=P_(t_D)^kappa e(Y),
    O_a=sgn(D)P_(t_D)^kappa o(Y),
    S=|Y|+t_D^(1/kappa).

The generator still acts with the ORIGINAL stable order sigma; kappa
is only the smoothing order of a deterministic test function.

The following elementary estimates replace GPC4:

    P_t^kappa(|.|^(q-sigma))(y) is comparable to
                            (|y|+t^(1/kappa))^(q-sigma),
    |partial_t P_t^kappa e(y)|+|partial_t P_t^kappa o(y)|
                     <=C (|y|+t^(1/kappa))^(q-kappa).  (GPC7)

Here is a direct verification, so no unproved stable-kernel derivative
bound is being imported. The unit-time stable density is bounded, and
is O(|y|^-2) for large y: integrate its Fourier cosine formula twice
by parts. The second derivative of exp(-xi^kappa) is integrable at
zero precisely because kappa>1, and at infinity by exponential decay;
the first derivative vanishes at zero. Positivity and total mass one
follow from the Levy--Khintchine representation of |xi|^kappa. For
gamma=q-sigma in (-1,0), this bounded density and its O(|y|^-2) tail
prove the first estimate by splitting into |Z|<=|y|/2, a neighborhood
of Z=-y, and the remaining tail. On the neighborhood of -y, the
integrable singularity contributes O(|y|^(gamma-1)), which is smaller
than |y|^gamma. The lower bound uses a fixed positive mass interval of
Z. Scaling supplies arbitrary t.

For the second estimate use the power representations

    |y|^q=C_q integral_0^infinity (1-cos(xi y))xi^(-1-q)dxi,
    sgn(y)|y|^q=C'_q integral_0^infinity sin(xi y)xi^(-1-q)dxi.

Both constants are positive. After applying the stable convolution and
differentiating in t, the resulting integrals, up to fixed constants
and signs, are

    integral_0^infinity [cos(xi y) or sin(xi y)]
                exp(-t xi^kappa) xi^(kappa-q-1) dxi.

Scale t to one. Put nu=kappa-q, which lies strictly between 1 and 2.
The integral of xi^(nu-1)exp(-xi^kappa) against either oscillatory
factor is bounded for |y|<=1. For |y|>1, split at xi=1/|y|. The first
piece is O(|y|^-nu). Integrate the remaining piece twice by parts.
The two boundary terms have the same bound, and the integral of the
absolute second derivative from 1/|y| to 1 is O(|y|^(2-nu)); after the
factor |y|^-2 it is again O(|y|^-nu). The tail above 1 is exponentially
integrable. This proves the derivative estimate in GPC7.

The translated-test argument GPC2 is unchanged, since q-sigma>-1.
The stable convolution preserves q-Holder constants and the growth
bound is C(|Y|^q+t_D^(q/kappa)). Now the transport is controlled at
ALL scales by

    |Y partial_D E_a|+|Y partial_D O_a|
          <=Cb S^(q-kappa+1)=Cb S^(q-sigma).

Choose b small and then the even-profile multiplier M large as before.
The positive source at D=0 is
2 delta_0(D)Y P_(a^kappa)^kappa o(Y), which is nonnegative by oddness
and monotonicity and converges to 2delta_0(D)|Y|^(q+1).
The D-only regularization, actual-row Ito argument, q'<sigma endpoint
moments, and lower-cutoff error proceed exactly as in BPT/GPC4.

Thus for EVERY stable order the explicit sufficient criterion is

    max(0,sigma-1)<q<min(1,sigma),   A_q>0.             (GPC8)

For sigma<1 it is nonempty by the positive-tail divergence as q rises
to sigma. For predictable scalar multiples of the radial stable row,
the Fourier sign proof in GPC1 applies whenever q>max(0,sigma-1).
Consequently that proper row class has every conditional trace
exponent p>max(1,sigma), with the same buffered time-Frostman and
compact-graph corollaries. The limit p=1 is excluded by the
zero-initial-pair scaling obstruction, and p=sigma for sigma>1 is
still outside the argument. No arbitrary-row critical exponent is
claimed.
