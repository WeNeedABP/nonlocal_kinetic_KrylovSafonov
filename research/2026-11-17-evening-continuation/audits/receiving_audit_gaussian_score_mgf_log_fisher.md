# Independent audit of LMF28 v1

Date: 2026-11-18 UTC. Reviewer: `/root/receiving_exit`.
Candidate: `notes/material_gaussian_score_mgf_logarithmic_fisher.md`,
blob `36e5a1ec5d4304dfe30944af96d68133f232db53`.
Verdict: **NO_GAP_FOUND in the no-floor Gaussian theorem and its
explicitly conditional Osgood use.** No kinetic current is certified.

## Score exponential moment

The score identity under the normalized finite prior is
grad log Q(Y)=-Gamma^(-1/2)E[N|Y]. Conditional Jensen for the
convex positive-semidefinite quadratic exponential gives the Gaussian
quadratic MGF. The normalized matrix has nonnegative eigenvalues
summing to one. The product inequality
product(1-r_j/2)>=1-sum r_j/2=1/2 yields the stated sqrt(2)
constant, with the omitted prior mass m<=1 only improving it.
No moment or density of the latent measure is needed.

## Powered domination and relative-color score

Multiplying R<=rho^(1-p)Q^p by the p-scaled exponential and applying
Holder gives exactly LMF3. Jensen under R/E then gives the coefficient
4 kappa_K E and the bracket p^-1 log(1/E)+(log 2)/2.
The reference is only used at the current covariance and is not
differentiated. The legally written relative-entropy reformulation
also follows: p D(R/E || Q)<=-log E-(1-p)D(R/E ||rho).

Applying the single-color estimate twice, followed by
|g1-g0|_K^2<=2|g0|_K^2+2|g1|_K^2, gives the factor 16.
The two references may differ. Scaling colored masses by M and
the fixed-reference risk by M^p gives exactly the logarithm
log(M^p/E)/p; no normalized prior factor was lost.

## Degree-one binary power and exact heat derivative

With P=Q0+Q1 and rho=P/M, the domination
R/M<=rho^(1-p)(Qi/M)^p is valid for both colors because the other
posterior color probability is at most one. Differentiating
phi(u)=[u(1-u)]^p gives

    -phi''=p U^(p-2)[(1-p)+(4p-2)U].

For 0<p<=1 and 0<U<=1/4 this bracket lies between zero and one.
The covariance path Gamma+2sK has heat generator K:D^2, so the
common-heat chain rule and grad u=U grad log(Q1/Q0) produce LMF9
with no missing factor two. Multiplication by the leading p
cancels the 1/p score bound and yields exactly LMF10.

The exponential score estimate supplies the necessary fixed-floor
integrability for output cutoffs and finite-prior approximation.
The source does not identify a nonsmooth min-risk switching measure
with the relative-color Fisher, and correctly keeps that limitation.

## Native use and covariance normalization

For bounded disjoint squared features the actual combined colored
mass is at most one. Using that mass in a pointwise covariance
estimate is valid; differentiating it in a physical current would
require its separate source and is not done in LMF10.

The Osgood calculation LMF11--12 is correct as a conditional
inequality. The final paragraph explicitly retains the actual
backward covariance cost and the factor
kappa^sigma proportional to 1/(c_k r). Thus it does not infer a
vanishing final exponent from a raw 1/k Fisher coefficient.

All references to zero colored mass use the limiting zero-risk
convention; no positive lower prior or added observation floor is
introduced. The authoritative target remains unresolved.
