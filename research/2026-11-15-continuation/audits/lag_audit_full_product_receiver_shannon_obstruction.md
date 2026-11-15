# Audit of full product receivers in the Shannon source obstruction

Date: 2026-11-15 UTC. Auditor: /root/lag_flux.
Source: PCR version 1,
../notes/alternate_full_product_receivers_preserve_shannon_source_obstruction.md,
Git blob 87f1f8d1b71b475b67a9a442b06e19e7bf25acb3.
Verdict: **NO_GAP_FOUND in the common-receiver extension, finite spatial
separation, and frozen full-product realization**.
This does not certify an actual old-source low-work family.

The auditor coauthored the MSN premise. This is an independent check
of PCR's new convolution, perturbation, and product interfaces, not
an independent second discovery or audit of MSN's main construction.
The review is written mathematical checking, not formal verification.

## 1. Both full convolution tails are paid

For the lower critical comparison, restrict rho to any fixed ball
carrying at least half its probability mass. The translated lower
critical bound is then uniformly comparable with (1+|x|)^(-d).

For the upper bound, the split at |x-z|=|x|/2 is correct. On its
outer part the critical kernel is at most C|x|^(-d). On its inner
part rho(z)<=C|x|^(-d-gamma), while the integral of the critical
kernel on the ball is O(log(2+|x|)). Since gamma>0, that logarithm
is paid by the stated constant. Thus the infinite mass of K is
not inadvertently treated as a probability mass.

The face convolution uses two probability densities. Splitting
at |z|=|x|/2 gives the sum of the beta and gamma tails, hence
the exponent min(beta,gamma)>0. Boundedness at the origin and
a positive lower bound on the unit ball follow from the bounded,
strictly positive reference density and a compact receiver mass.
All constants may depend on the fixed rho; no concentration
limit for that receiver is used.

These are exactly the hypotheses used in MSN's finite-grid proof.
The application does not require K_tilde,p_tilde themselves to
be a new stable semigroup. They are the actual convolutions of
the original kernels and the actual fixed receiving density.

## 2. Finite color separation preserves the strict source sign

Shifting the opposite-color CENTER by h, after fixing the finite
strict counterexample, is legitimate. PCR5 gives global critical
ratios uniformly for h in a small compact ball. Thus the posterior
color fractions stay uniformly away from zero and one. The source
logarithm is bounded against its full probability face.

The source's own color-zero atom is not moved, so its kernel
ratio against both total and color-zero potential remains bounded
by the inverse source mass. All shifted face densities have one
integrable polynomial majorant after fixing the finite centers
and the compact h range. This proves the claimed full-space
continuity by dominated convergence and keeps the strict sign
for a sufficiently small nonzero displacement.

Avoiding finitely many old centers gives disjoint CENTER color
supports. It does not imply disjoint observed supports after rho
is applied; the note keeps that distinction explicit.

The distant bit-reversed copy preserves equal color masses and
equal positive source masses. The same posterior-ratio bounds
and inverse-source-mass domination prove full-tail derivative
convergence as the copies separate. The finite translation can
also avoid all center coincidences. No removed receiving tail
is needed for either step.

## 3. The product realization is literal at the frozen time

For fixed tau>0, the normalized density
g(v)r_0(v)/c_g is a probability density with a polynomial upper
tail. Scaling by tau preserves such a bound with constants
depending on the fixed tau. Convolution with the fixed Gaussian
also preserves a positive polynomial tail exponent, by splitting
the Gaussian displacement at half the receiving distance.
Degenerate Gaussian covariance is harmless because the Student
product already has a full density.

For M_i(dx,dv)=alpha_i(dx)r_0(v)dv, direct positive Fubini gives

    int g(v) E phi(x+tau v+Z) dM_i
       =c_g int phi d(rho*alpha_i).

The same equation holds for the product source. Therefore PCR10
has the correct normalizer, full endpoint-ground tilt, and the
same receiver for every color and center. Homogeneity multiplies
the source derivative by the positive c_g; its sign is unchanged.

Because the CENTER supports are disjoint, I is exactly readable
from the frozen spatial X. The full receiver and Gaussian remain
present in the measured S=X+tau V+Z. This is an actual frozen
product experiment and does not silently identify X with S.

## 4. Positive-age compensation and the remaining scope

The receiver is held fixed when reference age varies. Thus
partial_a(K_a*rho)=-(p_a*rho)/a is the original reference
derivative, with no derivative of rho omitted.

The observed full-tail priors and sources have logarithmic
moments because gamma>0 and their center measures are finite.
NCD's shift estimate therefore gives finite centered
discrimination. The bounded colored-potential ratios give the
needed Shannon comparison. The same source derivative
domination is uniform on a positive compact reference-age
interval, proving persistence of the strict sign and the
finite compensated-source conclusion.

The extension supplies no original first-birth chronology,
same future near-bit field, or small physical work on a fixed
old-source interval. It is correctly presented as a frozen
starting-time product calibration, even if that population
can subsequently be evolved under a constant admissible row.
Those missing native conditions cannot be inferred from this
audit or from static spatial readability.

