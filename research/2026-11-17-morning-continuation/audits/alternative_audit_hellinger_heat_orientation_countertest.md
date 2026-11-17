# Independent scope audit of HOC27 version 1

Date: 2026-11-17 UTC. Auditor: `/root/alternative_route`.
Target: `notes/joint_current_hellinger_heat_orientation_countertest.md`.
Frozen target blob: `64ab80bffccc82b75bd37881726c4b0992c20ee4`.
Outcome: **NO_GAP_FOUND in the stated static orientation-countertest scope.**

I read the complete target and reconstructed its Gaussian likelihood,
all-mark pairing, covariance derivative, and comparison signs. This audit
does not certify an evolved positive-age native example or a failure of the
repository's mathematical target; HOC expressly claims neither.

1. With a=Gamma e, e in ker L^T, the two equal-mass Gaussian colors obey
   `log(P_1/P_0)=M e.y-M^2 e^T Gamma e/2`. Thus the two unbounded
   Hellinger first variations are invariant under every physical
   translation y -> y+Lw. This is exact, including large receiving marks.

2. The weighted pairing is legitimate, not merely formal cancellation.
   Each first variation is an exponential in e.y, and its integral against
   the corresponding sender Gaussian is H/2. Translation by Lw leaves
   that integral unchanged. On finite annuli the source pairing is zero.
   The small-mark second differences have weighted integral bounded by
   C|w|^2 H (Gaussian whitening and e^T L=0); the large-mark bound is
   at most C H. Integrating against |w|^(-D-sigma) therefore justifies
   the full paired source. Constant-at-each-sender labels a_i, extended
   to one bounded smooth phase coefficient, introduce no tag-dependent
   law or receiver symmetry assumption.

3. The physical shrinking-copy direction also differentiates only along
   range L and hence has zero affinity derivative. The full original
   even-row current and the local scalar current are both zero at this
   particular fixed prior. No claim about later evolution is needed.

4. Direct Gaussian integration gives
   `H=(1/2)exp(-M^2 e^T Gamma e/8)`. Holding the latent separation fixed
   while varying covariance as Gamma+2tK gives
   `partial_K H=(M^2/4)e^T K e H`. The factors two and four are correct.
   Fixed per-color coefficients imply Q=(D_a-G_a)H, with D_a-G_a>0.
   Thus every proposed inequality of the form HOC6, with a fixed finite
   leverage remainder, fails for large M after division by H>0.

5. The legal MCO comparison is not contradicted. Its positive-channel
   Fisher derivative decomposes into a positive full-K derivative minus
   the derivative in the complementary positive matrix. For this example
   those two terms cancel. Reversing that sign would be exactly the
   forbidden substitution. Uniform compact-core or actual-positive-age
   hypotheses are explicitly absent from HOC and would require a new
   statement with their own constants.

No repair is requested. The test decisively rules out the specified direct
negative full-covariance orientation replacement, while retaining the
possibility of a jointly signed covariance identity with its extra terms.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
