# Independent audit of OFD32: logarithmic-score posterior differences

Date: 2026-11-19 UTC. Auditor: `/root/receiving`.
Audited source: [root_logarithmic_score_coefficient_difference.md](../notes/root_logarithmic_score_coefficient_difference.md).
Frozen source blob: `8a571023c07cec6fc9f53baef5310b5e0d315c8e`.
Verdict: **NO_GAP_FOUND** in the stated same-prior, same-feature estimates and telescopes.

I read the complete frozen version, including the added bounded first-derivative hypothesis, explicit half-amplitude identity, and gradient concavity calculation. I separately audited HLS32, which verifies these noise hypotheses for the structural hard-cap observer and its half-amplitude law.

## 1. Exact two-output inequality

The identity

P'(b'-b) = integral (beta-b)(k'-k) dmu

uses only the zero conditional mean under the unshifted channel. Cauchy–Schwarz with weight k' gives exactly OFD5. On the output set P' <= P, its left side is the desired endpoint minimum.

On the complementary set, reversing the two outputs and translating the output integration variable uses the opposite shift and the posterior at the other endpoint. In each case, enlarging the output set yields the same original independent-noise law and the same total posterior variance J. There is no intermediate output density ratio or shifted prior hidden in this step.

The identity for R_e as 2 cosh(log k' - log k) - 2 is algebraically exact.

## 2. Noise truncation and the two distinct moduli

Integrating the logarithmic score along a segment of normalized length at most one bounds the log density ratio by C |e| log(4+|Z|). The cosh bound then gives a polynomial-in-noise envelope times |e|^2. Keeping A(X,Z) <= 4B^2 and E A = J, the exponential noise moment pays the tail after a cutoff of size C[1+log(A_0/J)]. This proves the finite-displacement modulus J[log(A/J)]^m.

For the gradient, conditional differentiation gives the exact centered-score identity. Conditional Jensen in the tensor Hilbert space bounds its squared Hilbert–Schmidt norm by the conditional expectation of ||beta-b||^2 times the squared noise score. Integrating yields OFD8. The same physical-noise cutoff now costs the square of log log(A/J), because the score itself grows logarithmically rather than polynomially.

At J = 0 the nonnegative conditional squared error vanishes almost surely, so both conclusions hold with the stated zero convention. Bounded k and its first derivatives make the convolution and its first derivative legitimate for every probability prior, including singular and atomic ones. C1 positivity is sufficient for division; no higher regularity is needed by this proof.

The p-weighted variants correctly retain the multiplicative output-density supremum to the power p-1.

## 3. Same-feature age telescope

The half-amplitude identity makes j(h) the variance lost in a second independent half observation, with the first half-observed prior and posterior feature. Jensen for the distinct horizon-amplitude factor gives V_a(h) >= V_(a/2)(Lh).

Consequently j(h) <= V_(a/2)(h) - V_(a/2)(Lh). Integration in dh/h leaves exactly the two endpoint strips. Each potential lies between zero and B^2. If the strips overlap, the direct length bound is smaller than B^2 log L. This proves OFD10 without an unproved continuous age monotonicity.

For Omega(j) = j[log(A/j)]^m, both monotonicity and concavity follow when log(A/B^2) >= m+1. Jensen on logarithmic age then proves OFD11, with the separate short-interval case retained.

For the gradient modulus, put l = log(A/j) and g(l) = (1+log l)^2. Its first derivative in j is g-g', positive for l >= 2. Its second derivative has sign g''-g' = -2 log(l)/l^2 - 2(1+log l)/l < 0. This verifies the explicit OFD12 telescope.

## 4. Application scope

The normalized displacement and derivative frame are precisely those of ordinary kinetic scaling. The p-weighted density factor grows at the displayed age power and cannot be omitted in a varying-age native limit.

These estimates apply to one bounded feature, including a bounded Hilbert-valued feature with finite total feature norm. They do not convert the infinitely many physical mark-dependent coefficient labels into such a feature, and they do not differentiate the feature through physical time. In particular, the signed covariance current and literal native source and exit terms remain separate obligations.
