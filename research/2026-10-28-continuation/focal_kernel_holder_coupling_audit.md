# Independent audit of the free-focal coefficient Holder theorem

Date: 2026-10-28. Auditor: `/root/coupling`.
Audited source: `focal_kernel_exact_holder.md`, blob
`b76783d4bd6fa256cbd3e6757b4735d948f180ff`.
Verdict: **NO_GAP_FOUND** for the stated proper-class theorem, with its
explicit original-classical reduction dependencies retained.

The auditor read FPH and XIH in full and reconstructed the projective
change directly. The auditor authored NDF, so this is an independent
audit of FPH's class and limit interface, not an independent NDF audit.

1. Under the displayed Galilean/kinetic substitution the focal argument
   is exactly a constant plus r^(1+sigma) times the new focal coordinate,
   with parameter (tau-t0)/r^sigma. Time reversal together with the
   velocity sign change needed for X'=V gives focal parameter -tau.
   Increment evenness and the stable bounds survive these operations.
2. Extending and repairing in (t,focal-coordinate,w), keeping equation
   exceptional sets paid by the finite-stage phase density, preserves
   the coefficient class. The small-increment replacement and removal
   of the fixed J channel remain independent of any separate current
   velocity. The marked raw diagonal therefore has the required class
   while converging to the designated LSP exact-label law.
3. With a=(tau-t)/(tau-t0), W=aV+X/(tau-t0), Y=X/a, the terms
   a'V and X'/(tau-t0) cancel exactly. Thus dW=a dV with no extra
   drift, including at jumps, and dY/dt=a^(-2)W. The deterministic
   clock derivative is a^(-2). Jump scaling contributes a^(-d), and
   clock substitution contributes a^2, giving exactly a^(2-d) in the
   kernel and a^(2+sigma) in its stable bounds.
4. The centered truncation adjustment is zero because its integrand is
   odd on a finite centered annulus against an even kernel. The
   deterministic scalar transformation creates neither a continuous
   martingale part nor an unrecorded velocity drift.
5. The original finite-interlacing additive baseline transforms into a
   deterministic-time additive process. Its cutoff becomes a(t)delta,
   and every finite acceptance depends only on time, W and its increment.
   Thus the needed common Markov velocity family is literal, rather than
   inferred from a formal limiting generator. The transformed removed
   channel a^(2-d)J(z/a) is time-dependent but still state-independent;
   this poses no issue because J was already split and removed in the
   original raw construction.
6. On a safe time interval a is positive and bounded away from zero,
   uniformly along the chosen finite- or infinite-parameter subsequence.
   NDF then supplies a uniform integrable Fourier majorant for each tag,
   conditional on arbitrary correlated initial Y,W. Continuous position
   path convergence and deterministic a convergence pass the majorant
   to the exact limiting spatial marginals. No limiting Markov property,
   velocity density, or phase density is asserted.
7. LSP segregation and actual tagged full spatial support contradict
   the resulting continuous densities at a good time inside this interval.
   No conclusion about a forward marginal at the focal time itself is
   used. Qualitative compactness excludes every parameter subsequence
   and returns the claimed structural estimate.

As an optional strengthening of the safe-interval bookkeeping, on a
fixed sufficiently long horizon one can choose from two separated
restart intervals so that |tau-t0| is bounded below by a fixed positive
constant and a stays in [1/2,2] throughout a shorter following interval.
This makes the transformed structural constants visibly uniform in the
focal parameter. FPH's qualitative argument already needs only one safe
interval for its selected subsequence, so this is not a missing premise.

The theorem requires the exact coefficient form kappa(t,x+(tau-t)v,w),
with scalar common tau and no independent velocity argument. It does
not settle the unrestricted target or matrix-valued/nonlinear focal maps.
