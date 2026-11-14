# Independent audit of reference-age covariance moments

Date: 2026-11-14 UTC. Reviewer: /root/independent_route.
Verdict: **PASS in the stated buffered native-posterior scope.**

Audited source:

- notes/reference_age_moments_sharpen_joint_posterior_covariance.md,
  RAG v1, exact blob **a44f21bc091c7c1cf38c119327ad5a663374325e**.

I read the complete saved note against KLP-C and YRS, whose exact
versions I previously audited. No mathematical correction is requested.

## 1. Full stable-age integral

For |y|<=1 and R=max(a^(1/sigma),|y|), the ages b>=R^sigma give
p_b(y) comparable to b^(-d/sigma). The weighted integral up to one
is therefore the displayed integral of b^((gamma-d)/sigma)db/b.
The b>=1 portion is bounded above and below by positive constants
uniformly on this y region. For a<=b<=|y|^sigma, when present,
p_b(y) is at most Cb|y|^(-d-sigma), so the weighted contribution is
at most C|y|^(gamma-d). These terms give all three regimes in RAG2.
The retained b>=1 portion is essential at R near one and when gamma>d.

For |y|>=1, restricting to b>=|y|^sigma gives a lower bound
c|y|^(-d) with m_b=1. The reverse bound follows from G<=K.
This verifies the full large-age and large-increment part as well.

The minimum in the logarithmic case is correctly at the smallest
allowed r: the derivative of r^d[1+log(1/r)] is
r^(d-1)[d(1+log(1/r))-1]>=0 for d>=1. Constants absorb the fixed
factor 1/sigma between log(1/a^(1/sigma)) and log(1/a). Thus RAG4
is uniform in the complete y variable, not only a compact set.

## 2. Conditional age law and source chronology

Once Y and the remaining actual latent variables are fixed, all the
IRA factors except p_b(Y)db/b are independent of the reference age.
The denominator is precisely K_a(Y). Consequently RAG5 and its
positive-mixture corollary are exact. The immutable color and the
original squared-loss weight at F are permissible mixtures here.
The note explicitly avoids conditioning on an age-dependent old
cohort event before using this age law.

YRS's genuine source gap supplies a common fine strip on which EVERY
cohort is old for EVERY b. Hence KLP-C's component covariance may
be integrated there and then RAG6 applied without an unaccounted
selection of reference ages. Positive Gaussian mixing and color or
squared-loss mixing preserve the component matrix lower bounds by
total covariance. The finite second moments needed for this operation
are supplied by the pinned KLP-C estimate with the original k and g.

## 3. Exponents and exact scope

For the W entry gamma=2, the regimes d=1, d=2, and d>=3 give
respectively tau^(1/sigma), tau^(2/sigma)log(e/tau), and
tau^(2/sigma). For the V entry gamma=2/(sigma+1), multiplication
by tau^(2/(sigma+1)) gives exactly all four rows of the stated table.
At d=1,sigma=1 the logarithm is retained; for d>=2 one always has
gamma<d. The fixed factor A changes only structural constants.

The full block bound includes every mixed linear direction, so
using (c,e)=(c,-c) gives the sum of the W and V lower scales for
Y. The unnormalized squared-loss assertion follows for every center
by minimizing first at the conditional mean; no division by a small
risk is necessary.

The final limitations are correct and necessary. A second moment can
be enlarged by a small fraction of larger ages, so this argument does
not upgrade the slab exponent or inverse pair-energy scale. Likewise
joint linear covariance does not imply a lower conditional variance
after W or the hidden X is fixed. No local-in-X ellipticity or sign
for the RFM spatial flux follows from RAG7 alone.

This audit verifies the auxiliary improvement of the exact posterior
age moments and covariance. It does not verify a closing current
estimate or a resolution of the authoritative target.
