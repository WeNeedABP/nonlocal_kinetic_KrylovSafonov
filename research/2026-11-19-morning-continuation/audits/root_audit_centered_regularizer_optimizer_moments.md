# Root audit: centered regularizers and actual raw moments

Date: 19 November 2026 UTC. Reviewer: `/root`.

Read RRM32 in full at blob
`6c0ef92df3af1975757bd1196617c513974a4245`,
`notes/receiving_centered_regularizer_raw_optimizer_moments.md`, with
the complete RMO32 and HTF32 arguments.

**Verdict: NO_GAP_FOUND in the stated scope.**

The derivative of the real normalized power cost is exactly
`(Q/delta)P E[Y|y]`. A differentiable convex penalty minimized at
`delta/2` has derivative of the same sign as `u-1/2`; the interior
optimality equation thus gives the favorable compensated-moment sign
`lambda E Y<=0`. The one-sided variational inequalities at the expanded
lower and upper boundaries give the same sign. The argument never
divides by the real density at a zero-density output and requires no
uniform bound on the external-to-real density ratio.

This is precisely the sign required in RMO's pointwise compensated
power inequality. Integration in the normalized observation retains the
unconditional raw moment input, so every fixed derivative power below
two and every fixed real-loss power below two transfers unchanged.
The binomial integer and small c/D requirements are retained.

Subtracting the penalty's minimum from the minimizing inequality bounds
the real risk by the real centered-decision risk pointwise. This also
preserves CMM's first-variation source estimate. Neither statement
requires the penalty to be small.

The note correctly separates this favorable moment sign from the total
functional's material, time, age and endpoint terms. Only the total
regularized decision problem has its immediate nonnegative endpoint
regret. Any use of its real part must retain the explicit penalty
endpoint. No combined current closure or L2 endpoint bound is inferred.
