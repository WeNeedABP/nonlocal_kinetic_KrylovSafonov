# One observation with finite variance, bounded log scores, and favorable scale

Date: 2026-10-30. Author: `/root/age_entropy`.
Status: written elementary proof; independent audit requested.

The Cauchy observation in OCE has the required log scores and an increasing-
scale entropy sign, but infinite variance. The following explicit rational
kernel has all three useful properties simultaneously. It therefore makes
VOC and OCE applicable to the SAME observation, without a velocity moment
premise. The original source and zero-spatial-blur obligations remain.

## 1. The one-dimensional kernel and its moments

For `R>0` put

    p_R(y)=2 R^3/[pi(R^2+y^2)^2].                    (FVO1)

It is a positive smooth probability density, symmetric with mean zero,
and

    int y^2 p_R(y)dy=R^2,
    hat p_R(xi)=(1+R|xi|)exp(-R|xi|).                (FVO2)

For a direct Fourier verification, let
`c_R(y)=R/[pi(R^2+y^2)]`, whose elementary Fourier integral is
`exp(-R|xi|)`. Differentiation gives `p_R=c_R-R partial_R c_R`, which
proves both its displayed formula and Fourier transform. Its mass is
one by the same identity. The second moment follows directly from
`int y^2/(R^2+y^2)^2 dy=pi/(2R)`.

This is the centered Student-type rational density of tail order four;
no external infinite-divisibility theorem is needed below.

## 2. A positive generator for increasing the scale

Define the positive Cauchy resolvent density

    b_R(w)=int_0^infinity exp(-u)c_(Ru)(w)du,
    hat b_R(xi)=1/(1+R|xi|).

For `w!=0`, set

    k_R(w)=1/(pi w^2)-b_R(w)/R
       = (1/pi)int_0^infinity u exp(-u)
                     [1/w^2-1/(w^2+R^2u^2)]du >=0. (FVO3)

The positivity is pointwise and follows from the displayed integral;
it is not inferred merely from a Fourier multiplier. Tonelli gives

    int w^2 k_R(w)dw
      = (R^2/pi)int_0^infinity u^3exp(-u)
                                  int_R dw/(w^2+R^2u^2)du
      =R int_0^infinity u^2exp(-u)du=2R.              (FVO4)

Thus `k_R(w)dw` is a genuine symmetric Levy measure with finite second
moment. Its characteristic exponent is

    psi_R(xi)=int [1-cos(xi w)]k_R(w)dw
      =|xi|-(1/R)[1-1/(1+R|xi|)]
      =R xi^2/(1+R|xi|).                             (FVO5)

The first term is the Cauchy exponent, and the subtracted finite
probability kernel is integrable; (FVO3)--(FVO4) justify this difference
without subtracting two infinite total masses.

For `0<R<S`, the function

    exp[-int_R^S psi_u(xi)du]

is the characteristic function of a symmetric independent-increment
noise built from the time-dependent positive Levy measures `k_u(w)dw du`.
Indeed `int_R^S int(1 wedge w^2)k_u(w)dw du<infinity` by (FVO4).
The construction is valid also from scale zero, since the same integral
is bounded by `S^2`. The compensated symmetric jump construction, first
with finite mark cutoffs and then by its L2 limit, supplies that noise
directly.

Now

    int_0^R psi_u(xi)du=R|xi|-log(1+R|xi|).

Its exponential is exactly `hat p_R`. Consequently there is a probability
kernel `P_(R,S)` such that

    p_S=p_R*P_(R,S),
    Var(P_(R,S))=S^2-R^2.                            (FVO6)

This is an evolution with independent increments in the scale parameter;
it need not be a stationary convolution semigroup in `R`.

## 3. Every dimension, score bounds, and entropy monotonicity

For `y in R^d` use the product density

    p_R^(d)(y)=product_(j=1)^d p_R(y_j).              (FVO7)

Its covariance is `R^2 I`, its total second moment is `d R^2`, and the
increasing-scale convolution property follows by independent products
of (FVO6). The auxiliary scale generator is a sum of coordinate Levy
generators; it need not have the same angular kernel as the original PDE.

Direct differentiation and the elementary bound for shifted quadratic
denominators give

    |grad p_R^(d)|<=C_d R^(-1)p_R^(d),
    |D^2 p_R^(d)|<=C_d R^(-2)p_R^(d),

    p_R^(d)(y+w)/p_R^(d)(y)
                   <=C_d(1+|w|/R)^(4d),             (FVO8)

and the same reverse ratio. For example in one dimension
`|partial_y log p_R|=4|y|/(R^2+y^2)<=2/R`; the second derivative
and product cross derivatives have the stated scale. Also
`R^2+y^2<=2(R^2+(y+w)^2)(1+w^2/R^2)`, which proves the shift bound.

Every positive convolution with this kernel inherits the relative
derivative and shift bounds. Hence for any two nonzero priors, after
the common velocity observation, their log ratio obeys exactly OCE's
estimates

    |grad_v log r|<=C/R,       |D_v^2 log r|<=C/R^2,
    |D_w log r|<=C|w|^2/R^2                 (|w|<=R),
    |D_w log r|<=C log(2+|w|/R)             (|w|>R).  (FVO9)

The constants are independent of the prior, age cap, and coefficient
complexity. The smooth truncated logarithm in OCE has the same bounds.

For any convex perspective entropy, common observation decreases entropy
by the conditional Jensen inequality. Since (FVO6) is a further common
convolution, the entropy at FIXED latent priors is nonincreasing in `R`.
This holds as a distributional monotonicity statement when a pointwise
derivative is not available. If `R=R(h)` increases with age, the part of
the age derivative coming solely from the observation scale is therefore
nonpositive. The actual cohort's age derivative remains a separate term.

## 4. Simultaneous VOC and OCE bounds

Take the exact positive population and normalized recent cohort with
`nu_h<=mu/h`, mass `mu(all)=B`, and uniformly bounded cohort mass `L`.
Retain the velocity observation `Y=V+Z_R` with density (FVO7), together
with any common observation of base variables or retained history.
The VOC covariance identity applies with `E|Z_R|^2=dR^2` and gives

    D_(h,R):=int |K-rJ|^2/n <=d B R^2/h.             (FVO10)

No original velocity moment is needed for this statement. All fluxes
are interpreted through the posterior covariance as in VOC, avoiding
an undefined subtraction of global first moments.

The OCE signed collision decomposition uses only the score/shift bounds
and positivity of the common-row Bregman remainder. Thus (FVO9) proves
for the SAME observation, even with different old/recent conditional rows,

    Collision_(h,R)<=C R^(-sigma)L.                  (FVO11)

The proof also works for GMS's common bounded mark support by extending
both rows by zero outside it; their difference still has the same stable
upper bound. A common-row equality is not asserted.

With the monotone natural velocity scale `R(h)=h^(1/sigma)`, all three
properties coexist:

    D_(h,R(h))<=d B h^(2/sigma-1),
    Collision_(h,R(h))<=C L/h,
    common scale contribution<=0.                   (FVO12)

The covariance coefficient tends to zero at every `0<sigma<2`.
The collision upper bound has at most logarithmic age integral.
For the weighted RAD transport term and any `eta>0`,

    h |Transport_h|
       <=(eta h/2) Fisher_x,h
                            +(dB/(2eta))h^(2/sigma), (FVO13)

up to the fixed smooth-truncation derivative factor. This is an exact
Young payment, not a claim that spatial Fisher information is available.

## 5. What remains unpaid

The source-to-observed-phase density ratio generally grows as `R` tends
to zero. A compact increment birth source can be bounded using (FVO8),
but that scale-dependent bound cannot be replaced by RAD's fixed BASE
self-source constant. The signed source relative-entropy difference
isolated by OBE must still be controlled on its actual posterior law.

Likewise (FVO13) needs a genuine payment of spatial Fisher information.
Adding common spatial heat noise gives that payment only while retaining
the corresponding spatial blur. No interchange of the fixed-age
zero-blur limit and the small-age limit is justified by (FVO12).

Thus the earlier incompatibility between Cauchy scale monotonicity and
finite-variance VOC is removed by one explicit observation family. The
birth source and unblurred transport-gradient obligations remain the
actual bottleneck. No unrestricted Holder estimate or label exclusion
is claimed.

Dependencies: VOC `flux_velocity_observation_covariance.md`; OCE
`flux_observed_collision_entropy_bound.md`; RAD/RTE for the physical and
age equations. The kernel, positive scale generator, all-dimensional
product, and compatibility statements are proved here.
