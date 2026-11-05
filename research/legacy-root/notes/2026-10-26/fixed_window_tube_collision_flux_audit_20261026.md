# Parent audit: maintained-tube collision identity

Date: 2026-10-26. Reviewer: `/root`.
CANDIDATE_VERSION: `fixed_window_tube_collision_flux_20261026.md`,
Git blob `9056aa8ca1416010604e42584c3b1e363c6579f9`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Parent review of the complete written
TCF1--4 argument. The parent shares the research context and suggested
related crossing probes; this is not a fresh-context or formal review.
The author is the separate `/root/clock_variance` worker.

SCOPE_CHECKED_AND_NOT_CHECKED: Exact d=1 oriented-tube identity, its
stopped survival-weighted integration, actual source-energy replacements,
and removal of coarse receiving increments. The microscopic tube flux
bound remains unproved. This review does not establish the full target.

VERDICT: NO_GAP_FOUND within the stated conditional scope.

MOST_FRAGILE_STEP_RECONSTRUCTED: With physical time S=s0-r and X_i'=-V_i,
Leibniz differentiation gives

    B'=-V1 f(S,X1,u)+V0 f(S,X0,u)-int_X0^X1 partial_t f dx.

Substitution partial_t f=L_K f+h-u partial_x f yields exactly

    B'=(u-V1)f(S,X1,u)-(u-V0)f(S,X0,u)-int_X0^X1(L_K f+h)dx.

The formula holds with either orientation of the interval. The positions
are absolutely continuous even when the velocities jump, so B has no jump
term. Integrating against a xi and stopping gives the terminal term plus
the integral of (a'-a h_obs)xi B. Their absolute value is bounded by
l(||a||infinity+TV(a)+q||a||L1). The source contributes at most
eta l||a||L1. Compact support makes the initial term vanish.

For receiving replacements, H(u)<=C K(S,X_i,V_i,u) on the separated
fixed velocity boxes. Squaring and integrating the receiving difference
is therefore bounded by C Gamma_K f at the ACTUAL source. Time/path
Cauchy--Schwarz yields the square-root energy error in TCF3.1. Replacing
the high source value by 1-g1 and the low source by g0 leaves a leading
term integral H(u)(u-V1)du>=u_minus-R>0. This uses source velocity
bounds before the stop; terminal velocity overshoots have zero time measure.

On the good maintained event the entire fixed gate survives. The survival
factor is at least exp(-q H_*), so no conditional independence is needed.
The terminal boundary is harmless even for a velocity-exit jump because
positions are continuous and remain within distance l.

SOURCE_AND_HYPOTHESIS_CHECKS: TCF assumes a fixed admitted compact region,
receiving support strictly above all pre-stop source velocities, normalized
0<=f<=1, and actual-law gap and energy inputs. It does not replace the
equation by free transport. For classical functions the receiving generator
is absolutely defined through the centered second difference on the compact
interior, with bounded tails. Thus the pathwise integrations used here are
legitimate. Essential-norm/approximating-process admissibility is treated
separately in SCI, not re-proved by this identity.

Finally, |L_K^{|w|>=epsilon}f|<=C epsilon^(-sigma) and the tube length
is at most l. Hence the coarse flux is bounded by C l epsilon^(-sigma).
Taking epsilon=l^theta with 0<theta<1/sigma makes it vanish. Nothing in
this calculation bounds the remaining collision flux at interior tube
positions; endpoint energy alone has not been shown to do so.
