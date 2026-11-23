# Independent audit: one-sided power barriers and forecast spreading

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

**CANDIDATE_VERSION:** `notes/contact_one_sided_power_barriers_and_forecast_spreading.md`, exact `e6e7d7e7ba2016e4ef3cd54a944e960fb71bff12`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent reconstruction of every displayed argument. The reviewer authored the earlier disjoint-annulus CTS theorem, but did not contribute to this one-sided-power proof. The author supplied the idea before the complete source was read. No formal verification is claimed.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked P1--P13 for all 0<sigma<2, including the rough source-even row scope, smoothing, optional stopping with subcritical growth, both one-sided critical tails, and the paused-clock forecast calculation. No density, phase meeting, occupation overlap, or target Hölder conclusion is audited or implied.

**VERDICT: NO_GAP_FOUND** in the stated auxiliary scope.

## 1. Uniform positive power source

Fix sigma and restrict p to [sigma/2,sigma), later requiring p sufficiently close to sigma. At x=1 the paired second difference of f_p=x_+^p has a negative-part stable integral bounded uniformly in p. For |y| small this follows from the uniform second derivative bound near x=1. A middle annulus has finite weight and uniformly bounded values. At sufficiently large |y| the second difference is positive uniformly over p>=sigma/2, because y^p eventually exceeds the fixed source term 2.

The positive tail integral is bounded below by c/(sigma-p)-C. Weighting that part by lambda and the bounded negative part by Lambda gives a positive lower bound c/(sigma-p) once epsilon=sigma-p is below a structural ceiling. Scaling x>0 replaces k(y) by k(xy), which preserves evenness and the same comparison constants. The factor is x^(p-sigma).

For x<0 the source and the negative-direction receiver vanish. The positive integral scales to

    |x|^(p-sigma) integral_1^infinity (z-1)^p z^(-1-sigma) dz,

whose beta-function factor has the same positive pole 1/(sigma-p). Thus the lower bound works on BOTH sides of the origin. The absolute paired integral has the matching upper bound C|x|^(-epsilon)/epsilon for x nonzero. The unsmoothed origin has a positive infinite integral, which is locally integrable in x because epsilon<1.

For the convolution, every translated f_p is evaluated against the same frozen source row k. The absolute paired bound just obtained makes Fubini legitimate. Integrating |x-y|^(-epsilon) against the smooth compactly supported rho is uniformly bounded for epsilon below the chosen ceiling. The lower bound uses |x-y|<=1+|x|. This reconstructs both inequalities in P2. Convolution gives a smooth function with bounded second derivative; outside a compact its second derivative behaves like x^(p-2), and p<2. The support convention rho on [0,1] correctly makes Phi_p vanish exactly on x<=0.

The projected d-dimensional operator is also correct: integrating the stable kernel over perpendicular variables produces a one-dimensional kernel comparable to |y|^(-1-sigma). Simultaneously reversing the longitudinal and perpendicular variables proves its evenness.

## 2. Full receivers and one-sided critical moments

For each fixed p<sigma, choose p' strictly between p and sigma. SRT's stopped maximal p' moment makes the localized terminal Phi_p tests uniformly integrable. Their generators are bounded by C/epsilon, so finite E tau gives dominated convergence for the source integral. Stopped Dynkin therefore passes to the actual unbounded receiving state, including a true exit overshoot.

After multiplying P4 by epsilon, the source integrand (1+|Z_s|)^(-epsilon) tends to one and is bounded by one on the finite expected occupation measure. The initial term times epsilon tends to zero. Since Phi_p<=x_+^p, P5 follows. A finite positive sigma moment would bound all those lower moments by 1+E(Z_tau)_+^sigma, contradicting the positive liminf after multiplication by epsilon. Changing the projection sign gives the negative-side statement. This does not require regular variation or a limiting rough symbol.

## 3. Forecast cancellation and maximal estimate

For Z=X+(T-t)V, the product rule has no quadratic covariation term with the continuous finite-variation clock t. The two finite-variation terms aV du and -aV du cancel exactly. Thus dZ=(T-t)dV, including every actual jump and exit receiver.

Scaling each predictable mark by T-t multiplies its stable intensity by (T-t)^sigma and preserves source evenness and row comparison. At T-t=0 the forecast jump intensity is zero. The large/small forecast-mark split has expected clock H=E integral (T-t)^sigma du. Its tail estimate and integration reproduce P9 for every p0<sigma. No second moment of the full velocity or forecast has been used.

## 4. Terminal half-space implication

The one-sided test Phi_p(-e.Z) has a nonnegative generator throughout operational time. Dropping the paused portion of the clock therefore preserves a lower bound. On a completed path, the change of variables dt=a du gives the exact physical integral T^(sigma+1)/(sigma+1).

If premature-stop probability is below 1/4, the uniform subcritical maximal bound supplies a structural R for which completion and sup|e.Z|<=R have probability at least 1/2. Keeping only this event yields the strictly positive payoff bound in P12. The initial payoff is nonnegative and therefore need not be subtracted.

With fixed epsilon, p'=sigma-epsilon/2 is strictly between p and sigma. Outside the union of premature stopping and the negative terminal half-space, the terminal argument -e.Z_U is nonpositive and Phi_p is exactly zero. Hölder's inequality with exponent p'/p>1, valid even when p<1, gives P13. The maximal p' moment is structural because epsilon is fixed from the coefficient tuple. This proves the positive half-space/failure bound.

The proof preserves CTS's important completion distinction. It does not strengthen the regularity of a one-dimensional path-meeting time, and it does not give spatial or phase overlap.

**ISSUES / REQUIRED REPAIRS:** None found.
