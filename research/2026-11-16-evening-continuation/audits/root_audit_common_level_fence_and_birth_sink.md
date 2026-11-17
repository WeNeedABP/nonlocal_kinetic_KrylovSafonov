# Root audit: common level fence and its birth sink

Date: 2026-11-17 UTC. Auditor: `/root`.
Source read completely: CLF26 v2,
`../notes/native_common_level_fence_and_full_generator_exit_measure.md`,
Git blob **6f65e33509a6873d008e67857737e565f2413e71**.

## Verdict and role

**NO GAP FOUND in the complete stopping/source reduction. Communication
remains OPEN.** Root requested the common-threshold test after JKS;
the native worker derived the construction and corrected first-exit
precision before this frozen audit. This is a separate reconstruction
of that implementation, not a claim of external certification.

## Checked points

- The common threshold rule records the sign of `U_birth-theta` for
  each postbirth experiment. It kills a jump that overshoots into the
  other component, even if the path never equals theta. Ordinary exit
  from the UNION of the two open components would not do this. A new
  reset starts a new experiment with its own sign record; it does not
  inherit an earlier survival status.

- Conditional Doob controls exit by `U_birth/theta` for color zero
  in the lower component, and by `(1-U_birth)/(1-theta)` for color one
  in the upper component. In a wrong component or at the threshold,
  the corresponding bound is already at least one. Hence the same
  single inequality controls all starts and initial sign errors,
  without allowing the stopping rule to inspect the immutable bit.

- The actual cadlag field is quasi-left-continuous at the classical
  stage: the physical jump compensator has no predictable atoms,
  and the deterministic field is continuous in time and phase.
  Exhausting the open component cannot conceal a predictable jump
  away from a boundary approached from within. Stopped Dynkin with
  the exit STATE therefore includes all continuous boundary exits
  and all jump overshoots. Its weak forward sink has the stated
  negative sign and is at the postjump receiver for a jump exit.
  No density in time for the continuous boundary measure is used.

- The killed transition at age zero is the identity off the fence
  and zero on it. Differentiating the actual recent mild formula
  consequently produces a restricted incoming source. Writing the
  FULL literal source instead requires exactly the additional sink
  `h^(-1) 1_{U=theta} B`. CLF9 retains it. The seed's threshold
  atom is likewise removed explicitly or kept as an initial exit.
  There is no survivor-parent substitution or normalization.

- For each seed and receiver, the ENTIRE exit-time probability
  measure is paid by its initial error. The exponential recent
  convolution has time mass at most one, giving integrated removed
  population `O(delta)` uniformly in h. Its pointwise bound is
  `O(delta/h)`. Weighting a complete exit measure, including its
  age-zero atom, by at most `1/h` gives total sink `O(delta/h)`.
  This proves all three estimates in CLF11 from the actual errors,
  with no instantaneous boundary-rate estimate.

- The same nonnegative fine classifier has no larger loss on a
  submeasure. Coarse bounded-loss risks lose at most the removed
  mass; the original seed costs `O(delta)`, a later coarse time
  `O(delta/h)`. The reverse-characteristic exit contribution has
  PLUS sign and uses the CURRENT envelope loss at the actual exit
  state. The total variation bound and stated amplification schedule
  pay it. These claims do not identify the two fitted posteriors.

## Limitation retained

The original full stable row remains only in the full-generator-plus-
exit equation. The surviving component row deletes the transitions
that would communicate between the components and therefore has no
such lower bound. A one-sided domain would instead discard almost
one entire color. Neither option gives a free minorization theorem.

The root also reread RTC and NTC completely: time-erased coarea handles
static labels, while NTC concerns a current color along its own moving
path. Neither synchronizes an Eulerian moving classifier. CLF correctly
leaves a full-row small-exit communication theorem as the additional
mathematical obligation and does not announce it as established.
