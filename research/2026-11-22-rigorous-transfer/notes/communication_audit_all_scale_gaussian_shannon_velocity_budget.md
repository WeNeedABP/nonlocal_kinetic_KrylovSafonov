# Independent audit of GSV35: all-scale Gaussian Shannon velocity budget

Date: 22 November 2026. Reviewer: `/root/original_communication`.

Reviewed complete source:
`contact_all_scale_gaussian_shannon_velocity_budget.md`, exact Git blob
**bafd2578d265ddf4b6f76d3f7e2b7a497c53d15e**.

**Verdict: NO_GAP_FOUND in the stated same-base, actual-prior theorem.**
The all-scale Shannon and Shannon Fisher bounds are genuine improvements
over the Brier-only bound. No kinetic horizontal or target closure follows
without the additional obligations retained in the source.

## 1. Reverse Gaussian comparison

The Ornstein--Uhlenbeck normalization and logarithmic Sobolev constant
are consistent. Differentiating the entropy of T_t h gives its negative
Fisher information. The gradient commutation and conditional
Cauchy--Schwarz estimate integrate exp(-2t) to 1/2, yielding

    Ent(g^2) <= 2 int |grad g|^2.

For p'=2(p-1)<0, differentiating the logarithmic L^p norm gives exactly
S8. Applying logarithmic Sobolev to g_s^(p/2) reverses the inequality
after multiplication by p'. Its contribution is at least (p-1) times
the displayed gradient integral and cancels the other term. Hence the
norm expression increases until p reaches zero.

At OU time (log 2)/2 the correlation is 1/sqrt(2). Substituting
g(z)=f(v+sqrt(2)r z) gives precisely P_r f(v+r z), and the p=0 limit
proves

    P_r[-log P_r f](v) <= -2 log P_(sqrt(2)r) f(v).

The use of f<=1 in passing from the square-root mean to the ordinary
mean has the correct direction. Positive regularization and then
monotone passage through possible zeros preserve the inequality.

## 2. Sourcewise dyadic logarithm charge

The Gaussian scale comparison g_(2r)>=2^(-d)g_r is pointwise. The
finite fractional receiving action implies P_r f(v)->1 by the stated
kernel bound; an isolated source point value by itself would not imply
that limit, and the source explicitly supplies the stronger premise.

For a_j<1/2, the last preceding index k with a_k>=1/2 exists. Every
index k<l<=j has deficit at least 1/2. The doubling inequality bounds
-log a_j by log 2+(j-k)d log 2, so charging it to exactly those
intervening deficits is valid. No monotonicity in the Gaussian scale is
assumed. The case a_j>=1/2 is handled directly. Multiplication by
2^(-sigma j), Tonelli, and the convergent geometric tail give S11.

Integrating the dyadic phase r_0 in [1,2) covers every positive scale
exactly. The subsequent Gaussian scale identity is the literal
nonnegative Fubini identity with kernel c|w|^(-d-sigma). Thus the
logarithm is controlled sourcewise before averaging; a rare posterior
ambiguity event has not been replaced by its average probability.

## 3. Actual posterior Shannon entropy

At a source with immutable bit I, the exact classifier satisfies
X_I(source)=1. The decoder P_r X is admissible at the actual Gaussian
output. Conditional entropy is bounded above by its crossentropy, even
for an arbitrary singular retained base and without normalizing the
color masses. Applying the preceding log comparison to X_I and then
integrating the sourcewise scale estimate proves S4. All exchanges
involve nonnegative quantities, and the complete receiving action is
kept at the same base. No PDE is assigned to the decoder.

## 4. Shannon Fisher and arbitrary finite priors

For Gaussian covariance r^2 Id, the variance-time generator is
(1/2)Delta. The entropy derivative in variance time is one half of

    int u |grad p|^2/[p(1-p)].

Multiplication by d(r^2)/dr=2r proves the factor in S16. The difference
of the two colored Fisher informations and the pooled Fisher is
nonnegative and at most the sum of the colored Gaussian score bounds,
which is dM/r^2. This supplies the required local positive-scale
integrability.

Shannon uncertainty increases with r. The finite weighted entropy
integral therefore implies r^(-sigma)H_r->0 at zero by comparison with
the integral over [r,2r]. The mass bound gives the infinity endpoint.
Integration by parts proves S17 with coefficient sigma.

For general finite velocity priors, restricting original velocities to
larger balls preserves the exact same classifier and decreases its
receiving action. Gaussian output densities and their derivatives
converge at each positive scale, fiberwise over a common base marginal.
The nonnegative Fisher integrand is continuous at mixed positive
outputs, while pure outputs have the stated zero convention. Fatou
therefore gives the claimed general bound, without a moment assumption.

## 5. Scope and a retained non-contraction warning

The theorem applies directly to the exact saturated classifier on the
actual native occupations, and also to BBC's direct height classifier
once its full first-increment estimate is used. Its scope is velocity
observation while retaining the base exactly.

In particular, adding spatial Gaussian convolution does not in general
decrease label-relative velocity Fisher information. A label determined
by exact position has zero conditional velocity Fisher before spatial
blurring, whereas after blurring the velocity can reveal the hidden
position and create a nonzero posterior gradient. Consequently a
decomposition of a full kinetic covariance into a velocity Gaussian
plus further spatial noise cannot by itself transfer S5 to that full
observer. The source correctly retains this spatial observation issue,
the horizontal kinetic current, and all-scale true-removal terms.
