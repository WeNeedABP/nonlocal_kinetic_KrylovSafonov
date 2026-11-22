# Independent audit of the capped future passive covariance

Date: 22 November 2026. Reviewer: `/root/original_communication`.
Identifier: **CFC35 audit**.

## Frozen source and scope

Reviewed the complete `challenge_capped_future_covariance_superpolynomial_passive_face.md`, exact Git blob **9b4d41fb047eb8281481c3d0de39505b6f4ad87a**, against the already fully reconstructed RFC35 source **524d3a50674e1c80bc045485cf6184657991ed2b** and its independent review **1e01d38a0dbc72c775dad1bc0f573cc31b89bdc7**. Verdict: **NO_GAP_FOUND in the stated passive, conservative scope**. No native field-current or true-killing estimate is inferred.

## Reconstruction

1. The covariance cap is attached to each variance mark's own time, `min(a,A(T-s)^(1/beta))`, with fixed terminal parameter T. Differentiation in the lower time t therefore removes only boundary marks. There is no derivative of surviving marks. The future Poisson covariance addition operator is exactly C4.

2. The physical constant stable floor keeps its full variance marks. RFC concavity dominates the full covariance-addition generator. Positive semidefinite monotonicity of the entropy then dominates the capped generator, since the capped rank-one matrix is bounded above by the full one. The resulting surplus has the favorable sign.

3. Two separated time intervals, both a fixed fraction away from T, have cap thresholds bounded below by a positive constant times tau^(1/beta). Keeping only smaller variance marks gives independent truncated stable scalar sums. The kinetic quadratic-form argument retains the same rank and bounds the current-direction inverse covariance by the minimum of those sums. After intrinsic scaling, each truncated law has a Laplace exponent bounded below by c z^beta for large z; its negative moments of every order are finite. This proves C7 with constants depending on fixed A. The covariance remains a monotone Poisson functional, so the opposite-monotonicity association step of RFC applies without alteration.

4. Rescaling time by tau and variance by tau^(1/beta) cancels the intensity scaling exactly. The normalized total capped variance has jumps at most A and a finite first Poisson integral. Thus its moment-generating function is finite for every fixed positive argument, by the displayed bounded-jump exponential estimate. The bounded free-coordinate jump map on a fixed terminal interval gives C10.

5. Conditional Gaussian separation gives C11 before covariance averaging. The inequality exp(-x) <= C_m x^(-m), together with C10, gives every power tau^(m/beta), with constants permitted to depend on the fixed support gap and p. Coarse covariance is almost surely finite and positive definite, so some compact set of positive definite matrices has positive probability. This justifies the stated fixed-stage coarse positivity.

6. On a closed terminal band the RFC regularization and weak-chain order remains available; the newly verified positive and negative moments cover its required covariance bounds. The passive differential inequality and the superpolynomial fine face exclude conservative separation for every finite clock exponent. They do not bound the singular Euler derivative of true removal or replace a completed field-color current by the passive one. Both limitations are stated explicitly in the source.

No source repair was requested. This audit concerns only CFC's stated corollary and preserves the full native target as unresolved.
