# Independent audit of ESD28 v1

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/root_relative_euler_stable_derivative_moments.md.
Exact candidate blob: 711677a18aa78f1069084084b028de2901456a93.
Verdict: **NO_GAP_FOUND for the unshifted Euler-weighted derivative lemma.**

The estimate does not give the moment of an unshifted Euler gradient
under a shifted receiving law and does not sign CAC28's covariance term.

## 1. Euler normalization and zero masses

Write r=1/(1-p), f=(u0 u1)^p. The complete derivative is
beta_i=f[(1-2p)+p/u_i]. Hence
sum u_i beta_i=f and
sum u_i beta_i^r
 =sum u_(1-i)^(p/(1-p))[(1-2p)u_i+p]^r<=2.
This proves ESD1 after multiplying by P and integrating. It retains
the nonsingular derivative part and has no reciprocal color-mass loss.

For m>0 and two nonzero color measures the stable observation is
strictly positive, and e=E/m lies in (0,4^(-p)]. If a color is absent,
E=0; the surviving color's derivative is zero and the absent color
has zero latent measure. The formula has the declared zero-risk
limiting meaning. When m=0 every pairing is zero; expressions
containing log(2m/E) are not evaluated as ordinary numbers.

## 2. The weighted-tail argument

Holder with exponents r and 1/p gives
E[X 1_{H>t}]<=2^(1-p) P(H>t)^p
 <=2 A^p exp(-cp t^a).
The other bound is E X=e, so the minimum in ESD4 is valid without
any independence between X and H.

For an explicit safe cutoff, take cp T^a equal to a sufficiently
large fixed multiple of log(2A/e). Then the tail integral is bounded
by C p^(-1/a) exp(-cp T^a/2), using the incomplete-gamma estimate.
The multiplier can be chosen so that this is at most
C e p^(-1/a). The part before T is eT. Since A,c,a are fixed and
log(2/e)>=log 2, these two terms give
C e[1+p^(-1)log(2/e)]^(1/a), uniformly for 0<p<=1/2.
Thus the logarithmic risk dependence and the factor p^(-1) inside
the bracket are correctly normalized.

This step uses the positive critical moment, not merely entropy.
For stretched-exponential H with exponent below one, that distinction
is material.

## 3. Gaussian mixture and inverse-clock powers

The fixed second oblique family supplies covariance
C>=c min(S1,S2) I in unit kinetic coordinates. The two separated
clock intervals are those used in MOM28; the first independent
family adds positive covariance and cannot weaken this bound.

For a positive sigma/2-stable clock S with Laplace exponent
c_l t^(sigma/2), the Mellin integral gives
E S^(-q)=Gamma(2q/sigma)/[(sigma/2)Gamma(q)] c_l^(-2q/sigma).
Taking q equal to half the moment order and applying Stirling gives
the L^q covariance inverse-square-root bound
C q^(1/sigma-1/2).
The minimum of two clocks costs only a fixed sum of inverse moments.
These estimates are uniform as the first leg vanishes.

For fixed derivative order k, Gaussian differentiation in unit
bounded directions is controlled by
C_k ||C^(-1/2)||^k(1+|G|^k).
The Gaussian G is independent of C. Its L^q polynomial moment costs
q^(k/2), while the inverse covariance contributes
q^(k/sigma-k/2). Their product is q^(k/sigma), proving ESD6.
Optimizing Markov over moment order gives exponent sigma/k in ESD7.
No constant uniform in growing k is claimed.

## 4. The actual unshifted joint experiment

Normalize the original disjoint color/latent populations by m and
sample the same mixture covariance and its Gaussian noise. The output
law is precisely P_i/m, so X=beta_I(Y) satisfies the Euler mean and
critical moment from section 1. The derivative of the mixture is
bounded by the mixture of the absolute Gaussian derivative; positivity
of beta_i permits this domination.

Applying the tail lemma with a=sigma/k and multiplying by m kappa_h^k
gives ESD8, including its exact log(2m/E) and exponent k/sigma.
The k=0 pairing is exactly E. For a deterministic Gaussian the
inverse-clock factor is absent, so the envelope exponent is 2/k
and the logarithmic power is k/2.

Physical injection directions acquire the displayed kappa_h per
derivative under kinetic scaling. Any other direction needs the
explicit normalized-direction bound stated in the candidate.

## 5. Audit conclusion and limits

ESD1--8 check under the declared fixed-order, fixed-second-leg
assumptions. No original phase density, moment or support assumption
was inserted. The same joint latent experiment is essential: replacing
K_h(y-Z) by K_h(y-Z-Lw) changes the output measure under which the
Euler critical moment was proved. The candidate correctly leaves
that shifted-law estimate and the signed physical current open.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
