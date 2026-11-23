# Audit of all-variance entropy on the actual bridge carriers

Date: 22 November 2026 UTC. Reviewer: `/root/contact_envelope`.
Identifier: **NBA35 independent deduction audit**.
Verdict: **NO GAP FOUND in A1--A7 and their stated scope**.

## Frozen source and review provenance

The reviewed candidate is
`../notes/communication_all_variance_bridge_shannon_budget.md`, exact
**37cadb0d85c5a75baa0c101d703c6028cf8c5f70**. The preceding source
**c48833ecb96ce90ea2fdf333b0f9c52cba1f335d** is preserved exactly at
`../notes/communication_nba_predecessor_c48833ec.md`. The only change
clarifies that differentiation in theta at fixed A is legal, whereas
differentiation in A changes the prior. None of A1--A7 changed.

I read the complete candidate and the complete NBI35/NBM35 sources,
respectively **f2bd80ea5438b2838049394bce81cf357374372a** and
**dbc77dfacac5a94c908868955a01f3c39a460946**. I previously reconstructed
NBS35 at **a0620388323922da7b00e60b7ef0ff134a50977c**, with audit
**6aa5fad15fd80b30f615157dbf11cd97666ca32d**. GSV35 is my own
antecedent theorem, so this is an independent reconstruction of the
new bridge-mixture and scale deductions, not an independent-origin
review of that input.

## 1. Actual normalization and receiving variables

The original variance-mark intensity is
`c_beta bar_q(z,a) a^(-1-beta) da`. The normalized duration
`a/bar_q(z,a)` cancels its scalar factor, but the conditional bridge
receiver still has tilt `q(z,y/sqrt(s))/bar_q(z,a)`. Thus the candidate's
A1, including its denominator, is exactly NBM's occupation kernel
after `a=A u` and division by
`zeta_A=c_beta A^(1-beta)/(1-beta)`.

Integration in y returns one for the tilted Gaussian at each a,s.
The normalized kernel therefore has mass one at every original source.
Its base marginal and immutable source bit are not reweighted.
The row is the original frozen source row; no receiver refit or
unobserved-history identification occurs in A1.

## 2. One decoder before every hidden mixture

The decoder `P_sqrt(A) X` is selected before averaging u, s, the
original row, or the independent variance-theta-A observation. The
upper bounded tilt permits replacing its receiver density by a
structural multiple of the corresponding Gaussian mixture. Convolving
with the additional Gaussian adds its variance, giving exactly
`A(us+theta)` in A3. Cross-entropy is nonnegative and bounds the
true posterior entropy even though the private mixture variables
are not observed.

NBS's unequal-scale reverse-hypercontractive inequality applies for
all r/R, not only r<=R. Its factor in A4 is exactly
`1+us+theta`. For each fixed u,s,theta, the substitution
`B=A(1+us+theta)` transforms `A^(-beta)dA/A` into
`(1+us+theta)^beta B^(-beta)dB/B`. This reconstructs the total power
`(1+us+theta)^(1+beta)`. The B integral is exactly twice the original
GSV radius integral because B=r^2 and beta=sigma/2.

The remaining u integral is finite since beta<1, and the factor is
uniform for theta in the declared compact interval. Nonnegative
Fubini proves A2. A fixed randomization of theta can be integrated
before the same cross-entropy calculation, without giving the decoder
access to its value. No statement about a varying original prior is
used in this scale substitution.

## 3. Raw added clocks and both scale endpoints

The entropy is homogeneous of degree one in the unnormalized color
measures. Since `bhat_A=zeta_A muhat_A`, multiplication by zeta_A
and the weight `A^(-2)dA` gives exactly the normalized weight
`A^(-beta)dA/A`, up to the displayed dimensional constant. This
proves A6.

For the original duration a, division by zeta_A is only an algebraic
normalization. Its source kernel carries q rather than q/bar_q and
need not have source mass one. The cross-entropy proof still applies
to that unnormalized measure and uses q<=Lambda_*, proving A7.
The same sourcewise GSV integral pays both small and large A, so no
new original velocity moment is required at the large-A endpoint.
The actual terminal jump and all its bridge receivers remain present.

## Scope and one valid next deduction

The candidate correctly leaves physical transport and spatial
convolution outside its conclusion. It does not use a fixed-prior
de Bruijn identity while changing A. The corrected sentence also
correctly permits differentiation in theta with A fixed. For
example, at each fixed A,

    partial_theta H_(A,theta)=(A/2) Fisher_v(A,theta)

is the ordinary Gaussian heat identity wherever justified by the
usual positive-theta localization. Integrating theta on a fixed
positive interval and then A can yield an averaged Fisher corollary;
this does not invalidate the candidate's narrower entropy statement
and introduces no A derivative. A separate proof is appropriate if
that corollary is used.

No full kinetic current, clock exchange, phase-density estimate, or
resolution of the unrestricted target follows merely from A2/A6/A7.
