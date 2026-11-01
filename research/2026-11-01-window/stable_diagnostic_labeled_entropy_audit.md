# Independent audit of the stable-additive labeled entropy bound

Date: 2026-11-01.
Reviewer: `/root/stable_diagnostic/audit_entropy`, a separate agent.

CANDIDATE_VERSION: `stable_diagnostic_labeled_entropy.md`, initial
2026-11-01 version inspected in full (SDE1--SDE10).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent mathematical reconstruction
of the supplied proof. No formal verification or external theorem lookup.

SCOPE_CHECKED_AND_NOT_CHECKED: The additive kinetic process and arbitrary
accepted finite-channel births stated in SDE1. Checked the complete
non-A-clock conditioning, arbitrary initial law, covariance and negative
moments, Mecke insertion, entropy domination, and source-escape consequence.
No assertion about state-dependent actual rows or the unrestricted Holder
target is certified.

VERDICT: NO_GAP_FOUND within the stated additive scope.

## Reconstructed quantitative steps

1. Since `q<=q_max<infinity` and `integral(1 wedge q)nu(dq)<infinity`,
   the clock has finite total q on bounded time intervals almost surely.
   Thus its conditional Gaussian sum and kinetic endpoint covariance
   are well defined in L2.

2. For `u>=1/q_0`, the lower clock intensity gives
   `phi(u)>=c u^alpha integral_0^1(1-exp(-z))z^(-1-alpha)dz`.
   The integral is positive and finite because `0<alpha<1`. The
   Laplace integral for each negative moment is consequently finite.
   In particular both separated clock-band masses are positive almost
   surely. For their minimum, `M^(-p)<=Q_1^(-p)+Q_2^(-p)`.

3. Weighted Jensen reduces the 2d covariance to the tensor product
   of a two-by-two Gram matrix. If `A` has rows `(t-rbar_i,1)`, then
   `|det A|>=a/4` and `||A||_op^2<=2(1+T^2)`. Hence
   `lambda_min(A^T A)>=a^2/[32(1+T^2)]`, exactly the SDE6 constant.
   The two bands lie before every `t>=a`; no terminal-age limit is used.

4. Conditional on the full non-A clock, the initial point and finite
   A history are independent latent variables for a Gaussian endpoint
   with the common covariance `S_t`. Comparing the joint laws with the
   same latent variables and a translated Gaussian endpoint gives
   relative entropy `y^T S_t^(-1)y/2`. Marginalization proves SDE7,
   even when the latent initial law has no moments. A common velocity
   observation is a Markov kernel and preserves the upper bound.

5. The fragile insertion step is valid because the endpoint is
   additive. For nonnegative endpoint test `F`, discard `b_r` using
   `b_r<=1/2`, then apply Mecke to
   `sum_r exp(-(t-r)/h)F(endpoint)/h`. The inserted event of mark w
   changes the endpoint by precisely `((t-r)w,w)`. Therefore the
   normalization is `(kappa/2) integral_0^t exp(-(t-r)/h)dr/h`,
   namely `c_t=(kappa/2)(1-exp(-t/h))`. No extra h, rate, or source
   weight is missing. Including pre-a events only enlarges the bound.
   Arbitrary history-dependent acceptance disappears in this upper
   bound and does not require a conditioning-independence claim.

6. The function `x -> x log_+(x/p)` is increasing for x>=0. Thus
   `m>=p`, `n<=c_t q` imply the first inequality of SDE10. The negative
   part of `q log(q/p)` is bounded by `p/e`, so its positive integral
   is at most `KL(Q||P)+1/e`. The additional factor costs only
   `log_+ c_t`. This proves the uniform positive entropy bound after
   time and clock averaging; `m r log_-(r)<=m/e` pays the negative part.

## Source consequence and its exact logical content

The source-escape contradiction can be read entirely on the
unconditioned physical space: forgetting the static clock label
decreases relative entropy. The established labeled upper bound
therefore bounds the physical entropy too. Since the old spacetime
measure is one finite measure, bounded entropy yields uniform
integrability of the recent densities relative to it. Any weak L1
subsequence has the actual narrow source limit, and hence indicator
`1_E` detects its positive source mass. This contradicts `N_h(E)->0`.
This argument uses the actual narrow source limit and source support
listed in SDE5; it does not infer them from SDE3 alone.

As the source note correctly states, a bounded entropy is not by itself
an upper bound on the signed transport current. No unrestricted
diagonal estimate follows from this audit.

## Useful extension, separate from the audited statement

The same proof tolerates additional independent additive residual
noise: include its entire history among the latent variables in
step 4. It also tolerates deterministic time-dependent A rates and
endpoint laws, with uniformly bounded rate and second moment.

More specifically, a deterministic state-independent non-A endpoint
law with density at least `epsilon>0` relative to its Gaussian mark
law can be split into an independent Gaussian subchannel and a
residual subchannel. Retain the Bernoulli split labels with the full
clock. The Gaussian subclock has the same stable lower intensity
multiplied by epsilon, so SDE5--6 apply. Residual increments remain
independent latent additive translations. Finally forget the split
labels by entropy convexity if only the original clock label is desired.

This extension fails for state-dependent residual kernels for exactly
the reason identified in SDE6: their future increments are no longer
independent latent translations of the Gaussian component, and an A
insertion changes their subsequent laws.
