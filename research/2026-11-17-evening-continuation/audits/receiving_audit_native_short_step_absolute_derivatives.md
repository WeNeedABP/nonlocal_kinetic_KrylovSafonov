# Independent audit: native short-step absolute derivative budgets

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Identifier: **NDS28-AUDIT**, version 1.

Audited source:

- notes/material_native_short_step_absolute_derivative_budgets.md
- NDS28 version 2
- exact Git blob aa000806bb00d8f7be73fe735afcc5955486c05d

Verdict: **NO_GAP_FOUND** at its fixed-law derivative, classical
material equation, and absolute-budget scope. It still does not
supply SAC's strict favorable curvature drift or a fixed
macroscopic-window obstruction.

## 1. Same-law representation

The source uses exactly NAC28 v2's one additive Cauchy baseline
and one finite dominating annular candidate process. Conditioning
on the baseline path, candidate times and candidate marks leaves
only the independent acceptance uniforms. Summing the sequential
pattern probabilities therefore gives NDS3 exactly.

For a fixed pattern, the physical position is affine in the
initial x and v. Its derivatives are 1 and s, and its second
derivatives vanish. This remains true even though the pattern
probability depends on the initial point: that dependence is
retained in the factors b(X_s)/b_max or 1-b(X_s)/b_max.

No conditioning changes the actual law or its original bit.
No positive acceptance probability is divided by another one.

## 2. Uniform derivatives

Direct differentiation of each probability product gives at most
C(1+N+N^2) terms through order two. Each v derivative brings one
factor at most tau. The terminal g obeys the same rule.
Summing all 2^N patterns yields precisely the stated bound

    C tau^b 2^N(1+N+N^2).

The finite dominating Poisson law has all the required exponential
moments uniformly for tau<=h_*. Thus dominated differentiation
proves all spatial and velocity derivatives in NDS1, with constants
independent of the short horizon h. Continuity follows by the
same representation and domination. The baseline path itself is
not differentiated, so no Cauchy first moment is needed.

## 3. Full stable curvature and bracket

The bounded range and velocity Hessian bound give

    |delta_w^2 F|<=min(C tau^2 w^2,4).

Integrating on the COMPLETE Cauchy mark line and splitting at
|w|=1/tau gives A_F<=C tau. No finite-annulus approximation is
inserted into this estimate.

Likewise |Delta_w F|<=min(C tau |w|,1) gives the full squared
jump increment bound C tau. The actual q is bounded, so both
bounds remain valid for its complete generator/bracket.

## 4. Backward equation legality

Version 2 now explicitly uses a smooth compact PHASE cutoff of
the terminal g before invoking the C0 Feller semigroup equation.
This is the correct localization because g(x) itself is constant
on a half-line and a velocity-only cutoff would not belong to C0
of the full phase space.

The finite annular perturbation b(x)L_E is bounded on C0. Its
Poisson/Duhamel representation agrees with the actual construction.
The compactly cut off terminal functions therefore satisfy the
ordinary weak backward equation.

Bounded convergence passes that equation to the bounded terminal
field against compact phase tests: the full stable adjoint of a
compact smooth test is integrable, and its transport term is
compactly supported. NDS1 and the paired integrable bound make
L_q F continuous locally. The weak time derivative is consequently
continuous locally and supplies the classical local time derivative.

The material combination T F=-L_q F is bounded by C tau.
There is no need to integrate the separately unbounded quantity
v F_x under a law with an infinite Cauchy first moment.

## 5. Information consequence

Integrating the deterministic bounds over 0<=t<=h gives the
same O(h^2) absolute curvature and absolute material transport
budgets claimed in NDS10. These belong to the exact NAC law and
Doob field, so NAC's nonlinear observed entropy loss >=c h is
retained.

The example therefore also excludes a uniform linear, or
epsilon^beta with beta>1/2, short-step payment based solely on
those additional absolute budgets. It does not furnish
(T+L_q)u>=c A_u: its own field is a martingale. The distinction
between small integrated absolute work and a favorable pointwise
curvature reserve is correctly retained.

No further repair is requested.
