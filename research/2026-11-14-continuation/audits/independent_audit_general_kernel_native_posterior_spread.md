# Independent audit of general-kernel native posterior spread

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Verdict: **PASS at the stated positive-blur scope**.

Exact source reviewed:
`notes/native_posterior_spread_for_general_smooth_observation_kernels.md`,
GOP v1, blob `d2ac04479c87eab3bee2e7810f39a3f1053903a0`.

The author proposed the scale-dependent refinement after FGP. The
auditor was asked to stress its mechanisms during development and now
reconstructs the complete saved version. FGP's separate saved audit,
`6fc44cb08da87a014bfa76db65feee64e286b217`, is an exact dependency.

## Checks

The split at `rho=h^(1/sigma)` is an exact generator decomposition.
The annular first moment of the actual finite channel equals
`b_1^g-b_rho^g`, because the underlying q is increment even. The
small generator must therefore contain only `b_rho^g`. GOP keeps
this drift correctly and does not double-count it.

The complementary channel has rate at most `C rho^(-sigma)=C/h`.
For marks up to one this is the bounded local ground ratio times
the stable tail; marks beyond one use the full convolution bound
already proved in FGP. Its integrated hazard is bounded over the
chosen final window of length h. Thus the killed-small multipliers
are bounded above and below uniformly in h; no claim for a longer
fixed window with this rate is made.

Completing the even small law by an independent symmetric compound
Poisson process of marks larger than rho gives a full stable row.
The no-added-jump probability over an age at most h is bounded
below. Original evenness also makes its annular compensator drift
zero. This validates the truncated PTC comparison. For the natural
small law the likelihood quadratic compensator is
`O(rho^(2-sigma))`, so its finite-window moment cost is bounded by
`exp(C rho^2)`. The resulting uncolored exponent is independent of
h, and no native alpha error is subjected to Holder.

After normalizing physical marks by rho, every small mark has size
at most one. The assumed positive-kernel relative first and second
derivative bounds pay all corresponding finite shifts. The cutoff
calculation splits at R and gives exactly `h^(-1)R^(-sigma)`;
the original even principal term is quadratic, while the ground-ratio
error has the additional `rho|z|` factor. There is no normalized
large tail in this step. Positive integrability and the logarithmic
gradient bound also imply that k is globally bounded, so the bounded
tests and conditional Dynkin passage are legitimate.

For the receiving measure, an outward segment of length rho remains
outside the excluded ball of radius rho. The distance power changes
by at most a fixed factor, the ground by a fixed local factor, and
the observation argument by a bounded displacement. Thus the same
line-density argument gives the relative epsilon-slab bound. It
uses neither a positive post-jump age nor regularity of q.

The young/old cohort optimization is unchanged from FGP and has the
stated exponent. The complete law is recovered by the positive
last-event formula with the exact `J_rho` channel and killed-small
continuation. All cohorts have a common relative posterior bound,
so positive mixing preserves it. No non-stopping last-event time is
used as an ordinary stopping time.

The original-law endpoint-ground transfer is precisely the bounded
FGP ground potential identity. The original unweighted case follows
by taking g equal to one; all finite-channel and line arguments still
apply. The examples in GOP satisfy the stated relative derivative
hypothesis. The Gaussian and compactly supported kernels are correctly
excluded from this particular argument.

## Scope retained

The theorem supplies pointwise posterior slabs, fractional pair
energy and normalized bounded dispersion at the displayed natural
velocity scale. It applies to the exact actual law and buffered
native source fibers. Covariance assertions retain their separate
finite-moment hypothesis. No field value is moved to a spatial
receiver, no blur is removed, and no target or signed-prefix closure
is claimed by this audit.
