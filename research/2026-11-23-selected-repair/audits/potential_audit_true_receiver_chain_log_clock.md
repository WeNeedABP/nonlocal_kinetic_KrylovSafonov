# Audit of the true receiver and powered-chain logarithmic clock

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Candidate: RCL37,
`notes/challenge_true_receiver_and_chain_birth_log_clock.md`.
Exact blob: `d7b4e7cc09fbd3a5bd4d2610c5500bb299409a88`.
Verdict: **NO_GAP_FOUND** in its pointwise, same-source/same-receiver
resource inequality and stated full-mark allocation.

I read the complete candidate and its exact VSL v2 and RCD sources.
I authored VSL and supplied the powered-chain setting; the candidate's
combined scalar W_alpha coercivity was derived by its author. That
shared setting is disclosed. My CBA companion derives a different
full-stable critical-profile integral and does not supply the present
pointwise proof.

## Reconstructed algebra and constants

With `v_star=v exp(-s)`, homogeneity of D_m gives exactly

    p B_h D_m(v',v_star)/(v^m B)
        =p exp(-s)D_m(exp(s)theta,1).

The material source is exactly `2d_alpha(theta)` in the same units.
Thus neither normalization loses a source factor or replaces the true
receiver. The monotonicity of d_alpha in alpha follows from
`exp(x)(1-x)<=1`; at alpha=2 its value is exactly
`(sqrt(theta)-1)^2`, including theta=0 by continuity.

Subtracting `(m-1)(x-1)^2` from D_m(x,1) gives
`x[x^(m-1)-(m-1)x+(m-2)]`, which is nonnegative by the tangent
inequality for x^(m-1). This proves L7 for every m>=2. Factoring
`theta-exp(-s)` into its two square-root factors proves L8 with
the correct exp(s) factor for either sign of s.

The quadratic completion in L9 is safe: replacing both coefficients
by their lower common factor leaves coefficients 7/4 and 2. Their
harmonic completion coefficient is 14/15, exceeding the displayed
one half. On 0<=s<=4, the chord lower bound for 1-exp(-s/2)
therefore yields a coefficient greater than 1/64 times s^2.

For ell>=2, the elementary bound
`alpha(1-exp(-ell/alpha))-1>=min(ell,alpha)/8`
follows separately on ell<=alpha and ell>=alpha, using
`1-exp(-1)-1/2>1/8`. The positive exp(-ell) term can be dropped.
This verifies the deep-suppression branch, including alpha=2 and
theta=0. If theta exceeds exp(-s/2), the exact receiver expression
is increasing above its minimizer exp(-s). Evaluation at exp(-s/2)
gives L12. Its leading function `p exp[(1/p-1)s]` decreases in
p on the required band, and its value at p=1/4 exceeds s+2 for
s>=4. Thus that branch pays at least s in the stated units.

These computations prove L4 with room in every displayed constant
and with uniformity in p, alpha, source height, source rarity and mark.

## Allocation and limits

The two paid resources are the actual nonnegative receiver Bregman
and the single VSL retained birth. Their weight `v^m B mu` is exact
before normalization. Nonnegative full-mark integration is legitimate,
and a fractional allocation can preserve a chosen portion for another
argument. The analytic BRH source piece uses neither resource, so the
candidate's simultaneous allocation is consistent.

The controlled quantity is the scaled old-backprojection change
`s=epsilon log(B_h/B)`. It has not been identified with the different
output second difference in RCD's signed row covariance. The candidate
states that remaining comparison explicitly and does not infer any
complete selected current, native-history estimate, or unrestricted
regularity theorem from this scalar inequality alone.
