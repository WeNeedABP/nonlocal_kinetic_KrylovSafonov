# Root audit of two covariance-stability calibrations

Date: 18 November 2026. Reviewer: `/root`.

**CANDIDATE_VERSIONS:** DSB31 v1, `notes/alternative_divergence_free_singular_beams.md`, blob `b28af22df7099b0ba911d68647f1c0531763a72f`; SEB31 v1, `notes/alternative_smooth_entrance_small_drift_beams.md`, blob `5e99d8a33921f9b585fc29dd3ae88589c745a365`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** root reconstruction of both complete elementary constructions. The root suggested the cofactor stress-test underlying DSB31; the other agent developed the explicit bounded-velocity, quadrature and smooth-entrance versions. This is not a blind independent review and not formal verification.

**SCOPE_CHECKED_AND_NOT_CHECKED:** positivity, exact moment-current divergence, weak limits, entrance law, pathwise bounds and singularity of the displayed auxiliary occupations. Neither candidate is a centered stable-comparable jump law. Neither is a target counterexample or an objection to the valid inherited singular-support theorem.

**VERDICT: NO_GAP_FOUND in either stated method calibration.**

DSB31 is checked by differentiating a compact test along each line x=k/n+vt. Every velocity-weighted transport current has zero interior divergence. For each finite velocity quadrature and each compact rectangle there are finitely many lines; distinct-velocity intersections carry zero line occupation. The conditional velocity is therefore a Dirac mass almost everywhere for the prelimit occupation. Uniform spatial Riemann sums followed by velocity quadrature give the claimed diffuse weak limit and its nonzero covariance. The total variation of boundary currents stays bounded under compact restriction because velocities and total weights are bounded. The prelimit entrance is a spatial grid, and its jump source is zero.

For SEB31 I checked all cubic endpoint conditions: a(1)=1, a'(1)=0, b(1)=0, b'(1)=1, with both functions and first derivatives zero at zero. Thus the smooth initial law is unchanged, while the state at time one belongs to a finite position-velocity grid. The acceleration is bounded by C epsilon, since both rounding errors have magnitude at most epsilon/2. Late paths lie on finitely many free lines, giving singular spacetime occupation and a unique conditional velocity away from their null intersections. The full path remains C epsilon from the original free path. For each bounded C^1 velocity test, the ordinary chain rule gives exactly the claimed divergence source psi'(V)F; its total variation is O(epsilon)||psi'||_infinity. The real final boundary is not replaced by a smooth one.

The two examples invalidate deductions from covariance of a weak limit, small absolute moment-source norms and even diffuse entrance plus near-ballistic closeness. SEB31's nonzero predictable acceleration and absent lower stable jump source are explicit violations of the original characteristic hypotheses. Any positive continuation must use the actual centered jump structure or another hypothesis excluded by these examples.
