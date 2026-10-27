# Recovery audit of the near-local theorem and its primary-source geometry

Date: 2026-10-27. Reviewer: `/root/recover_near_local`, newly assigned after
the root synchronization interruption. The fixed research-window deadline
remains 2026-10-27T02:32:01Z. This reviewer did not author the frozen chain.

Sources read completely: VP `local_kinetic_viscosity_pucci_bridge_20261026b.md`,
Git `04ffb067a9eeee263f6c70ec7e6af0c090d9b868`; NLB
`near_local_weighted_holder_blowup_20261026b.md`, Git
`2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879`; NTC
`near_local_exact_target_corollary_20261026b.md`, Git
`bb2b49a6f8421da2b1f8f40affb84e95fa748009`; and their complete existing
reviews, including `near_local_chain_independent_audit_20261026b.md`, Git
`513f18232b0e67e2e131d1d7666d28a6e4cff5c3`.

**Verdict: no gap found in the recovered proper near-local theorem.**
For every d>=1 and fixed lambda,Lambda, some s_bar<1 exists such that the
EXACT saved estimate holds for s_bar<s<1. No threshold value is computed.
The statement retains arbitrary measurable base dependence, increment
evenness rather than pair symmetry, the original whole-velocity bound,
essential source norms, and the exact requested interior set. The lower
orders remain unresolved.

The primary source was reopened directly:
[Hao--Zhang, arXiv:2609.15534v1](https://arxiv.org/html/2609.15534v1).
Its Theorems2.8/2.10 supply coefficient-uniform diffusion occupation
estimates for progressively measurable elliptic matrices; the relevant
finite exponent is structural. Its Lemmas2.12--2.14 supply link and
near-full-set hitting bounds. Its Lemma4.4 is the geometric level-set
argument, and Theorem4.5 sums that recurrence. Its stated PDE theorem is
for strong solutions. The repository's viscosity argument is additional,
and does not silently change that source theorem's solution class.

I checked the actual starting times in Lemma4.4 against VP6. The initial
critical-density sources have time at least-2. The backward stacks have
time at least-(m+2). The last dyadic expanded scale lies in[1,2), and
every dyadic starting time is greater than-9. Moving the final early
cylinder to[-S-1,-S], S>=m+10, preserves a structural positive time gap,
bounded distance and interior target radius in the final link. Every
probabilistic path used has increasing deterministic physical time.
Consequently removing outer-domain points below-S-1-eta changes none of
the relevant hit/exit events. This is an equality of those events, not
an assertion of uniform geometric clearance from the artificial lower
boundary. Approximation errors are removed before eta decreases.

The inf-convolution quotient is the correct left-group quotient
(y_t-t,y_x-x-t(y_v-v),y_v-v). Fixed left translations preserve T and D_v.
Local full Euclidean semiconcavity yields the a.e. lower inequality and
bounded positive mollification residual. The smooth spectral minimizer
lets the diffusion hitting estimates apply without constructing a rough
feedback limit. Weak Harnack on u-m and M-u contracts oscillation on the
earlier set. The preceding time check is what makes the resulting
Liouville estimate usable at a fixed ancient cap.

The weighted blowup obtains compactness from its half-maximizing pair,
not from an assumed a priori estimate. Its whole-velocity outer tail is
paid separately after division by the selected amplitude. The surviving
local limit belongs to the full matrix Pucci sandwich by the correct
angular-matrix inclusion. Its nonconstant pair survives through the
cap, contradicting the independently justified ancient Liouville result.
The change of variables in NTC has time scale
a=(2-sigma)rho^sigma and spatial scale a rho; it therefore normalizes
the operator exactly while preserving the original domain margins.

I also reconstructed the fixed-order JSR improvement (Git
`9c63ba6f8b53bc2c04584a7c1f2e65d29cfbdc38`). Its Jensen defect is bounded
by the POSITIVE second differences, so semiconcavity makes the mollified
lower-supersolution residual converge locally in L-infinity. This
corrects SNR6's earlier negative scope sentence; it does not establish
two-sided classical approximation of a continuous nonlocal Pucci-class
function. The exact remaining order-continuation interface is recorded
in `fixed_order_viscosity_liouville_openness_20261027.md`.

This review relies on the explicitly named primary theorems; it is not
an independent verification of every argument in that external paper,
nor a formal proof-assistant verification of the repository chain.
