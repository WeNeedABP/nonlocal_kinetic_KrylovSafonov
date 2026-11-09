# Audit: posterior entropy and source receiving refit

Date: 2026-11-09 UTC. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/ordinary_posterior_entropy_and_birth_refit.md`, Git blob `7e75527099130cefe69ec7695c68548b51a0f2f1`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written reconstruction. `/root/receiving_trace` wrote the note and `/root` checked every displayed argument against the reviewed OPRT version. No formal verifier or external expert was used.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

## Scope and fragile steps

The direction of the Bregman divergence is correct: incoming B_s is its first argument and later B_t its second. Since E[B_s-B_t | G_t]=0, the derivative term at B_t cancels, yielding E D_Psi(B_s,B_t)=E Psi(B_s)-E Psi(B_t). The deterministic partition identity therefore telescopes. Positivity and the càdlàg jump-capture argument used in OPRT allow a finite collection of jump Bregman remainders to pass to the limit, and then all physical jumps by Fatou. This does not presuppose a forward semimartingale decomposition of the posterior.

For binary entropy, the regularized Hessians 1/(a+epsilon)+1/(1-a+epsilon) increase as epsilon decreases. The integral Taylor-remainder representation of D_Psi, valid in either orientation a<c or a>c, proves monotone convergence of the nonnegative divergences to Bernoulli KL. The convex functions themselves converge uniformly on [0,1]. Thus both the boundary infinities and the entropy-budget sign are justified. The right side is H_T-H_0, not its negative.

If r(T)=E B_T(1-B_T)<=D, then E min(B_T,1-B_T)<=2D. Concavity and symmetry of binary entropy give H_T<=h(E min(B_T,1-B_T))<=C D log(e/D) for small D. Since H_0>=0, this bounds the available increase. Enlarging the constant handles the remaining bounded range. The D=0 case is understood by continuity.

At a genuine source birth, the conditional mean of the incoming posterior under the receiving state is exactly beta. The three-point Bregman identity then splits incoming-to-trace cost into the true channel information loss and KL(beta||b^tr), with the same receiving measure in the second term. Nonnegative regularization justifies endpoints. The full actual jump budget pays disjoint channels by domination; no infinite source clock multiplies an old entropy baseline.

Finally, the subsequent observation statement is conditional Jensen for the jointly convex Bernoulli KL under ONE receiving prior nu=mu G. Both posterior means there use nu. The source explicitly retains the different-prior refit when comparing to the ordinary copied posterior under mu. No unchecked substitution of that posterior is made.

## Exclusions and exact dependency

The theorem gives physical posterior entropy dissipation, canonical receiving support restrictions, and a same-receiving-prior observation contraction. It gives neither a full copied covariance estimate nor the target regularity theorem. All common-family, version and compensation premises come from OPRT version 2, blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`, reviewed in `root_audit_ordinary_posterior_receiving_trace.md`, blob `f8ebd377492dce6dd5eddc03628be838bda30ab3`.
