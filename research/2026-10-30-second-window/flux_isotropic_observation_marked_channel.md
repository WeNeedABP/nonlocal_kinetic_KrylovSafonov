# Isotropic finite-variance observation and a matched actual jump channel

Date: 2026-10-30. Author: /root/fractional_flux.
Status: elementary proof, extending the audited one-dimensional FVO kernel.
The fixed-source and zero-spatial-blur obligations remain unresolved.

## IMO1. A radial observation in every dimension

Write

    c_d=Gamma((d+1)/2)/pi^((d+1)/2),
    C_R(y)=c_d R/(R^2+|y|^2)^((d+1)/2),

for the isotropic Cauchy density on R^d. Its Fourier transform is
exp(-R|xi|), with Fourier convention hat f(xi)=int exp(i xi.y)f(y)dy.
Define

    p_R=C_R-R partial_R C_R
       =(d+1)c_d R^3/(R^2+|y|^2)^((d+3)/2).         (IMO1)

This is a strictly positive smooth probability density, and

    hat p_R(xi)=(1+R|xi|)exp(-R|xi|),
    int y p_R(y)dy=0,
    int y tensor y p_R(y)dy=R^2 I_d.                (IMO2)

The mass and Fourier formula follow by differentiating C_R. The finite
second moment follows from the displayed tail exponent d+3. Expanding
the Fourier transform at zero gives
hat p_R=1-R^2|xi|^2/2+o(|xi|^2), hence the covariance in (IMO2).
Alternatively spherical integration gives the same covariance directly.
The first moment vanishes by radial symmetry.

## IMO2. Positive radial generator for the scale parameter

Let

    b_R(w)=int_0^infinity exp(-u)C_(Ru)(w)du.

For w nonzero put

    k_R(w)=c_d |w|^(-d-1)-b_R(w)/R
      =c_d int_0^infinity u exp(-u)
        [|w|^(-d-1)
             -( |w|^2+R^2u^2)^(-(d+1)/2)]du >=0.    (IMO3)

The pointwise positivity is immediate; it is not inferred from a formal
Fourier multiplier. This radial Levy measure has finite second moment:

    int |w|^2 k_R(w)dw=2d R.                        (IMO4)

Here is a direct calculation. Set m=(d+1)/2. Tonelli and radial scaling
reduce the left side to

    c_d |S^(d-1)| R int_0^infinity u^2 exp(-u)du
             times I_d,

where

    I_d=int_0^infinity [1-(r^2/(1+r^2))^m]dr
       =sqrt(pi) Gamma((d+2)/2)/Gamma((d+1)/2).

For the last equality integrate by parts: the boundary terms vanish,
and the integral becomes 2m int r^(2m)/(1+r^2)^(m+1)dr, evaluated by
the beta integral. Since
c_d |S^(d-1)| I_d=d and int u^2 exp(-u)du=2, (IMO4) follows.
The radial symmetry also gives
int w tensor w k_R(w)dw=2R I_d.

Using the Cauchy exponent and the finite probability b_R,

    psi_R(xi)=int [1-cos(xi.w)]k_R(w)dw
      =|xi|-(1/R)[1-1/(1+R|xi|)]
      =R|xi|^2/(1+R|xi|).                           (IMO5)

This subtraction is legitimate because the first cosine integral is
finite and b_R is integrable; it does not subtract infinite masses.
By (IMO4), the symmetric compensated Poisson construction with intensity
k_R(w)dw dR exists from scale zero as an L2 limit of finite mark
truncations on every bounded scale interval. Its independent increments
have exponent int_R^S psi_u du. Therefore

    p_S=p_R*P_(R,S),       0<=R<S,
    Cov(P_(R,S))=(S^2-R^2)I_d.                      (IMO6)

Indeed int_0^R psi_u du=R|xi|-log(1+R|xi|), whose negative exponential
is (IMO2). At scale zero interpret p_0 as the unit point mass.
This is an independent-increment evolution in scale, not a stationary
convolution semigroup in R.

## IMO3. Compatibility with OCE, VOC, and source convolution

Differentiating (IMO1) and comparing its shifted denominators yields

    |grad p_R|<=C_d p_R/R,
    |D^2 p_R|<=C_d p_R/R^2,
    p_R(y+w)/p_R(y)<=C_d(1+|w|/R)^(d+3),             (IMO7)

with the same reverse shift bound. Thus every positive convolution with
p_R satisfies OCE's relative derivative and logarithmic shift bounds.
The signed collision remainder is bounded by
C R^(-sigma) mass(nu_h), without an age-cap or entropy factor. The
statement requires only the stable upper bound and increment evenness,
so it also applies to GMS's truncated rows. A common increasing-scale
contribution to any convex perspective entropy is nonpositive by (IMO6).

For the very same observation, VOC applies with noise variance d R^2.
For nu_h<=mu/h, mu(all)=B, its exact current bound is

    int |K-rJ|^2/n <=d B R^2/h.                     (IMO8)

The displayed velocity is still an observation of the original velocity;
one cannot replace the actual current J by y times the observed mass.
At R=h^(1/sigma), the right side is dB h^(2/sigma-1), the collision
remainder is O(1/h), and the common scale derivative is favorable.
No spatial Fisher-information payment is supplied by these facts.

The same density also obeys the uniform convolution bound

    p_R*p_R <=2^(d+4) p_R.                          (IMO9)

To verify it, split the integration into |u|>=|y|/2 and its complement.
On the first set p_R(u)<=2^(d+3)p_R(y); on the second,
|y-u|>=|y|/2 gives the identical bound for p_R(y-u). Integrate the other
factor, whose total mass is one. The deliberately loose constant is
independent of R and y. Any probability Gamma_R supported in |w|<=cR
also satisfies Gamma_R*p_R<=C_(d,c)p_R by (IMO7).

## IMO4. A literal stable-dominated marked channel

Fix 0<sigma<2. The scale identity gives

    sup_(w!=0) p_R(w)|w|^(d+sigma)=A_(d,sigma)R^sigma,

    A_(d,sigma)=(d+1)c_d
      (d+sigma)^((d+sigma)/2)(3-sigma)^((3-sigma)/2)
                         /(d+3)^((d+3)/2).          (IMO10)

For completeness, the maximizing radius satisfies
(|w|/R)^2=(d+sigma)/(3-sigma). Hence, for every

    0<q_R<=lambda A_(d,sigma)^(-1) R^(-sigma),

one has the literal increment-channel domination

    q_R p_R(w)dw<=lambda |w|^(-d-sigma)dw.           (IMO11)

This channel can be selected from actual jumps of the ORIGINAL full-tail
law by independent marking. Its rate is the deterministic constant q_R,
and its increment density is exactly the observation p_R. It is centered
and even, so removing it introduces no annular compensation drift.
The marked channel remains the same after any predictable positive
population weighting: conditional weighted rows retain its common
additive component q_R p_R. No assumption that the other parts of the
old and recent conditional rows agree is needed or made.

For GMS, the full channel (IMO11) is unavailable because large increments
were suppressed. Instead choose a fixed even smooth compact probability
Gamma supported in the unit ball and set
Gamma_R(w)=R^(-d)Gamma(w/R). For R below GMS's fixed jump cutoff,
q_R Gamma_R<=lambda 1_(|w|<=R0)|w|^(-d-sigma) at a structural
q_R=c_(Gamma,d,sigma)lambda R^(-sigma). Then
Gamma_R*p_R<=C_(d,Gamma)p_R by (IMO7), uniformly in R. This compact
channel retains GMS's global moments and is the appropriate version for
the averaged-count source construction. It is not exactly p_R, but is
matched to its scale with a uniform convolution comparison.

## IMO5. The remaining parameter and source issues are real

Everything above holds for each fixed R. Choosing a different R in the
marking changes the marked clock, positive weighted population, birth
source, and its recent cohorts. Consequently differentiating along
R=R(h) is NOT merely the favorable common observation derivative in
(IMO6). All derivatives of those changing latent populations must also
be retained. Likewise the receiving full-rank moment in RSE can shrink
like R^2 on a monokinetic incoming fiber. Fixed-R RSE divergence does not
give a uniform diagonal divergence as R and h both tend to zero.

The full-tail original law need not have global second moments. IMO8
itself is independent of such a moment assumption, but a global spatial
exhaustion or other use of original velocity moments must be paid
separately. The compact GMS version avoids this particular issue while
retaining the parameter/source issue just described.

Thus the extension supplies one isotropic, finite-variance, convolution-
ordered observation with a stable-dominated actual jump channel. It
does not by itself resolve the fixed physical source's conditional-
velocity entropy, the zero-spatial-blur transport current, the immutable
label, or the unrestricted Holder target.

Dependencies: the one-dimensional FVO construction is
age_finite_variance_observation_scale.md; the simultaneous estimates
are OCE flux_observed_collision_entropy_bound.md and VOC
flux_velocity_observation_covariance.md. The radial extension and
actual-channel comparison are proved here.
