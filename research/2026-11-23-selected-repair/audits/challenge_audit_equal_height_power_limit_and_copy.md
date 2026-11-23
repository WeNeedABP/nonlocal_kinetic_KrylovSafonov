# Audit of the equal-height power limit and literal copy

Date: 23 November 2026 UTC. Reviewer: `/root/proof_frontier`.
Source: `../notes/potential_equal_height_power_limit_and_reverse_entropy_copy.md`,
exact **016b1fecf835f8ea8c9fcdfa6e4f24676074ccab** (PRL37).
Verdict: **NO_GAP_FOUND in the fixed-prior, fixed-covariance scope**.

The complete source was read and its local blob verified. I authored
PCD37 and FPG37 and therefore disclose that contribution to the scalar
antecedents. This review checks the new all-branch asymptotic and the
full capped-copy limit. IPF and its exact matching audit were read in
full earlier in this run; IPJ was also read completely.

## 1. Euler expansion and scalar branch limit

For compact input supports and positive color masses, log posterior
ratios grow at most linearly in whitened output coordinates, with
constants uniform on a compact positive covariance band. Their fixed
moments against each source Gaussian are finite. This proves the
compact-source expansion of A_p and B_(p,i), including the factor
u^(c-r) that is explicitly removed before R3.

Substitute receiving ratios `1+p x_+/ell` and `1+p x_-/ell` into
the actual PCD expression. The base expansion contributes
`delta^2 a+(2r/ell)(x_++x_-)`. The sending tangent cancels its
2r term and leaves `-b(x_++x_-)`. The original source reserve
leaves exactly `eta(b+2r/ell)|x_++x_-|`. The two colored powers
contribute b_+exp(x_+)+b_-exp(x_-). This reproduces the complete
limiting expression in section 3 with no lost factor of ell.

The exact convex dual justifies localization of the minimizing
ratios. Its maximizer stays above 2r by a fixed positive amount:
below both derivatives at ratio one the dual is increasing, while
its upper allowed endpoint and those two derivatives all have
limits strictly above 2r. On the resulting compact multiplier
interval, inversion gives R8 uniformly. Since U>1 is fixed, the
upper receiver cap is inactive for this limit. The source correctly
excludes equality for a simultaneous u-to-one limit.

At fixed sum x_++x_-=2m, the exponential receiving sum minimizes
to 2g exp(m). Its remaining scalar convex minimization has dual
maximizer clip(g,[(b-lambda)_+,b+lambda]). Substitution verifies
all three formulas in R7, including the signs on the mean-changing
branches. The scalar identity with D(s||g) then proves R9 exactly.

## 2. Actual posterior normalization and reverse entropy

Fubini gives int b_i dmu_i=int P=M for each color. This is a
real constraint on the reciprocal backprojections and does not
bound them pointwise. Normalizing P and a_i gives R11 with the
displayed mass logarithm and negative sum of reverse KL terms.
The covariance-independent U_c remains separate.

For the full copy, the equal-height expansion is uniform on
Gamma+2bLL^T, 0<=b<=B. Differentiating its Taylor remainder is
legitimate: log posterior factors have Gaussian-integrable
polynomial bounds, as do their covariance derivatives. The
remainder difference is consequently O(p^2 min(s wedge B,1)),
after adjusting the fixed B-dependent constant. This is integrable
at zero against s^(-1-beta), since beta<1, and at infinity because
the literal cap bounds the variance increment. A pointwise O(p^2)
value bound alone would indeed have been insufficient.

The covariance convention Gamma_b=Gamma+2bLL^T gives directional
heat generator L L^T:D^2 with no extra one-half. Differentiation
of the two reverse entropies gives exactly the two positive squares
in R14. Fubini over 0<=b<=s wedge B produces the tail mass
(C_beta/beta)b^(-beta), verifying R15. The cap atom is already
included; no separate adaptation or cap-tail term is to be added.

## 3. Scope of the resulting interface

The physical expansion is uniform on each fixed finite annulus.
It is not uniformly dominated over all receiving marks: reciprocal
Euler backprojections can have exponential growth, and the true
finite-p cap changes the large-mark minimizer. The source retains
this obstacle and does not write an infinite difference of frozen
positive currents.

The copy limit, in contrast, has its own full small-variance and
cap-tail domination and is justified. Neither limit is uniform
for the proposed Gamma of order p, or for separately selected
native histories. The complete nonlocal receiving/copy comparison
remains open with those qualifications. No correction is requested.
