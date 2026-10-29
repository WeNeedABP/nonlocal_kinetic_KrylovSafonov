# Independent audit of the finite-interlacing crossing trace

Date: 2026-10-28. Auditor: /root/general_closure.
Reviewed: conditional_rank_finite_interlacing_crossing_trace.md,
FIC1--4, before the subsequent author's minor wording corrections.
Verdict: no mathematical gap found in the stated construction-dependent
AC theorem and its localized bound. It does not pass AC to the limit.

1. Revealing the additive path B is legitimate precisely because the
   underlying finite Poisson driver and initial state are independent
   of B. The original accepted intensity remains predictable in the
   enlarged filtration, although its predictable state now uses a
   known external path. Revealing an independent target path g is
   legitimate for the same reason. This is not conditioning an arbitrary
   weak actual law on its future noise.

2. Conditional on those revealed paths, the candidate mark formula
   uses only the predictable pre-jump state (X_s,V_(s-)) and a deterministic
   AC function of candidate t. X is continuous and an accepted jump
   almost surely does not coincide with any jump of B. On t>=s+epsilon
   the denominator is harmless. Therefore a fixed null time set has
   a null mark image. Analytic images are universally measurable, and
   completion of the predictable compensator measure suffices for the
   displayed zero integral. Dropping the future no-next-jump event is
   a valid enlargement, not a change of compensator.

3. Finitely many accepted jumps give a genuine last accepted jump
   before every positive crossing after the first accepted jump.
   Crossings at accepted jump times lying in a fixed null time set
   are separately excluded by its dt-density compensator. The initial
   branch is paid by the conditional AC law of X_0 given V_0. Thus the
   conclusion applies to every measurably selected crossing, including
   selections with arbitrary bounded future weights.

4. The localized density computation is correct. If f_s(t) is the
   candidate mark, differentiation gives

       f_s'(t)=[g'(t)-v_candidate(t)]/(t-s).

   On the retained candidate set its absolute value is at most
   2L/epsilon. The area formula bounds the mark image of a time set
   by the integral of this derivative over that time set. Multiplying
   by the mark density bound M and integrating s over length T yields
   2MLT/epsilon. The initial image gives 2C_0L. Exceptional times at
   which an AC target derivative is undefined are already harmless
   by FIC1's null-set theorem; alternatively state the localized set
   using the a.e. target derivative.

5. A transverse root at which the limiting velocities are continuous
   is stable under J1 velocity convergence and uniform position
   convergence. Continuity at the root gives an interval where the
   relative velocity has one strict sign; nearby J1 paths retain that
   sign. The endpoint signs then give a unique nearby root. A first
   hit of zero by a continuous adapted relative-position process is
   predictable, so an actual dt-diffuse velocity compensator excludes
   jumps at that first hit. This does not establish the same property
   for an arbitrary future-selected crossing without its own argument.

6. The density bound diverges with the finite cutoff and inverse last
   jump age. Weak convergence or pure-jump BV therefore does not pay
   uniform integrability. The source correctly retains this as the
   exact missing limiting estimate. No actual binary-tag contradiction
   follows merely from fixed-cutoff crossing-trace AC.

Minor wording suggestion sent to the author: describe the raw additive
baseline as independent, rather than necessarily arbitrarily small in
amplitude. The usual lambda-stable baseline may have fixed amplitude;
only the state-dependent accepted marks are bounded away from zero.
