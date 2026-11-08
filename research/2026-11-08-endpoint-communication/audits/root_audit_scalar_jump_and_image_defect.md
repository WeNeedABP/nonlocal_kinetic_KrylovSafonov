# Independent audit: scalar source-compatible jump and image-defect gate

Date: 2026-11-08. Reviewer: /root.

**Result: NO_GAP_FOUND in the stated auxiliary obstruction and conditional overlap criterion.** This review does not establish the quantitative native defect bound or any dimension of the exact target.

## Exact reviewed versions

- notes/scalar_ordered_fan_source_compatible_jump.md, Git blob 6e9ca1a9dc27392d243974101444270f4430c4d1 (SCJ).
- notes/scalar_endpoint_singular_defect_overlap.md, Git blob 57aa440931b7dfd90fb781d14db6bafd4f4e0951 (SDO).

Both complete candidates were read. The actual SOF and SOP source notes were also read, including the removal of the common extension, the independent sampled parameter and the occupation-law identification. SCJ is reconstructed directly below; no external endpoint regularity theorem is invoked.

## 1. Global source and tail checks for SCJ

For 1<beta<sigma<2, the proposed even convex potential can be chosen with 0<phi''<=1 and the stated subquadratic growth. Integrating its decaying second derivative over a translated interval bounds first derivative increments by C|w|^(beta-1) when |w|>=1. A second integration gives delta_w^2 phi <=C min(|w|^2,|w|^beta), uniformly in the base velocity. Both stable integrals are finite. The linear velocity term has zero principal-value generator and absolutely integrable large-mark contribution because sigma>1.

Young's inequality gives |v chi_delta'(x)| <= C(1+chi_delta(x)+phi(v)); the constant is invariant under the spatial translation delta. A sufficiently large fixed K makes H_n dominate that positive expression. A fixed gamma then dominates the transport and collision terms independent of n. The remaining term is exactly -n sech^2(nx)v^2. Thus the original upper-source inequality holds at every off-contact point, while the lower-source bound fails as stated.

The genuine global minimum argument is valid. After minimizing in v, F_n(x)=chi_delta(x)-tanh^2(nx)/2. Its minimum approaches 1/2 at x=-delta. A limit at x=0 has a strictly larger liminf, and every other minimizer limit must minimize chi_delta, hence is -delta. The minimizing velocity converges to -1. Its full receiving seed has quadratic behavior near the minimizer and beta-order growth in the tail, both with uniform constants.

## 2. Actual dynamics and the endpoint atom

The proximal stationarity equation has derivative in v equal to 1+e^(-gamma t)phi''>0, so the winner is unique and smooth for each finite n. Its c derivative lies between 1/2 and 1 on t>=0, and its x derivative is nonnegative. The winner lies between a_n(x) and c by strict monotonicity of phi', even outside the quadratic part; therefore the global size bound in SCJ9 is valid.

The chosen Brownian tube keeps every center of interest inside [-3,3], where the exact selected ODE is SCJ12. Its nominal left trajectory touches zero at tau=1/2. The small delta choice controls the entire derivative of that trajectory, and the epsilon choice ensures the right limiting branch has velocity at least kappa_* throughout the horizon. The threshold ratio tends to infinity at zero time; outside [tau/2,3tau/2] it exceeds its nominal minimum by at least delta/(4T). The perturbation of the ratio is at most epsilon. Hence all minimizing times stay in the displayed interior interval, and the random threshold remains strictly inside the sampled offset neighborhood.

Below threshold, the hypothetical left path is uniformly separated from zero; a bootstrap away from zero proves uniform convergence of the exact ODE without needing an n-uniform global spatial Lipschitz constant. Above threshold, tanh>=-1 first forces the exact path to be positive at a threshold-minimizing time. Once separated on the positive side, the uniformly positive right velocity prevents its return, so tanh tends uniformly to +1 there. The accumulated excess over the left path is at least twice the integral of kappa after 3tau/2. Taking rational one-sided parameter limits gives exactly SCJ20 for every retained ordered fan.

The Brownian tube has strictly positive probability because its deterministic center path is continuous and starts at zero. The path-dependent threshold is used only after conditioning to describe the family. It is never supplied to an adapted selector. Uniform size/action moments and the pointwise center-Hessian bound follow from SCJ9 and Gaussian supremum moments. None supplies uniform integrability of the derivatives with respect to the initial offset; SCJ20 instead exhibits their concentration.

## 3. Scope of the obstruction

SCJ is globally finite and has bounded full velocity curvature and a bounded upper original source, unlike the older infinite-wall example. It still fails the paired native information: at x=0,v=1 its source is -e^(-gamma t)n+O(1). Two upper bounds plus the exact same-row color sum and a bounded barrier source give a lower bound on each native source on fixed compacts. SCJ also does not claim the exact bounded normalized field plus prescribed native barrier form. Its one-profile obstruction is therefore useful but is not an admissible target counterexample.

## 4. The monotone image defect is exactly the singular variation

For a finite nondecreasing map, the derivative measure has total mass f(b-)-f(a+). Its ordinary derivative integrates to that mass minus the singular part. The measure m_f defined by weighting parameter Lebesgue measure with the ordinary derivative is dominated by image Lebesgue measure: for each open image interval, its preimage is an interval and the integral of the derivative is no larger than the corresponding total increment. Open-set decomposition and regularity give the full Borel inequality. Endpoint level sets contribute zero derivative mass. Thus the total image deficit is exactly the singular Stieltjes mass, including jumps and singular-continuous variation.

Also m_f is absolutely continuous with respect to the unweighted pushforward. This is an absolute-continuity statement, not a uniform domination by that pushforward. Accordingly the numerical lower bound in SDO5 or SDO8 is for the constructed common absolutely-continuous measure; without additional density bounds it is not a numerical lower bound on the total-variation overlap of the two probability laws. Positivity of that measure suffices for the native contradiction, because it implies that the laws are not mutually singular and hence have a nonzero common submeasure.

The inequality min(r_0,r_1)>=r_0+r_1-1 proves the deterministic defect threshold. Jointly measurable difference quotients and Radon--Nikodym densities justify the random fiberwise construction. Strict positivity almost everywhere of the actual initial offset densities gives equivalence with unweighted parameter laws. Projection preserves absolute continuity. The argument does not alter the actual adapted laws.

SOF samples offsets on [-2R,2R] and controls marked values at the interior parameters +/-R. SDO correctly uses that larger sampling interval, so the common target is between the one-sided endpoint traces even if a marked parameter is a jump. The same retained law identity, source localization and full receiving passage are explicitly required; no independently frozen stopped endpoints are substituted for the ordered family.

## Native obligation left open

Prove, for the same paired native fans, that their expected time-integrated singular image masses on the simultaneous bracket event are smaller than the event's probability times the target interval length and time length. The existing order, receiver seed, finite action and center response estimates do not imply this. A useful next test must exploit paired source information or directly bound restricted image deficits on the common interval.
