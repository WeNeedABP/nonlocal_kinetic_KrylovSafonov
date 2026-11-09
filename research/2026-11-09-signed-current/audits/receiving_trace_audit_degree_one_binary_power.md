# Independent audit of the degree-one binary power current

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Source: `../notes/degree_one_binary_power_current_and_physical_baseline.md`,
Git blob `0ebe305b97559dbe0e760eb4f7559abbaa78b752` (BPC).
Verdict: **NO_GAP_FOUND in BPC1--19 in their stated scopes**.
The critical physical baseline remains unpaid, as the source states.

The perspective is concave and homogeneous of degree one. Its tangent
losses are nonnegative because their endpoint values dominate the
nonnegative endpoint entropies. For fixed epsilon they have bounded
derivatives. Applying the tangent supporting-plane inequality to the
accepted coefficient vector n gives the incoming revelation gap in
BPC5, with its stated sign and without any receiving density ratio.
The acceptance posterior changes by `U(eta_1-eta_0)/a`, and its
variance ratio lies in the fixed interval displayed in the source.
The ratio remains in that interval after adding epsilon. These facts
prove the uniform Cp gap bound BPC6, including as p tends to zero.

For small marks, copied relative first and second scores imply
`|D u|<=CU/r`, `|D^2u|<=CU/r^2`. Direct differentiation of
`(U+epsilon)^p` gives the source's uniform bounds
`U^2|phi''|+U^3|phi'''|<=Cp phi`. The weighted sum
`sum_i P_i|i-u|=2PU` is essential: it cancels the apparent endpoint
singularities in the derivatives of the tangent losses. It gives
BPC10 exactly. The source-point P_i can be compared with their
segment values on a mark of length at most r using the relative
scores; adding epsilon does not spoil the entropy comparison.
This proves BPC11. Radial integration and the incoming revelation
bound on all larger marks give BPC12 with no omitted receiving tail.

On the genuine-copy diagonal the reference action changes each
colored coefficient to its conditional physical value minus A_0.
Those coefficients remain in the stated STRICTLY positive interval.
Thus the incoming gap applies to the complete current, rather than
to an artificial residual that may vanish. The degree-one perspective
cancels common output transport. Positive-floor regularization makes
its kinetic chain rule legal; the bounded dominated limit as epsilon
decreases to zero gives a distributional upper inequality. The source
does not assert convergence of an otherwise unbounded negative tail.

The canonical physical entropy A_p is monotone under the same common
Markov law, and Jensen gives `A_p<=D^p` for unit mass. The fine-face
estimator argument is valid after clipping the terminal posterior:
tangent losses on that compact posterior interval are bounded, and
the clipping excess is at most `C delta^p`. Approximation by continuous
bounded estimators and stochastic continuity give the diagonal LIMSUP
claim. The left limit of A_p differs only at its countable monotone
jump set. Subtracting it from the copied entropy gives precisely the
positive information measure AND the distinct term
`Cp A_p(L-tau)dtau/tau` in BPC18. The latter is not paid merely by
its small total amplitude or by the variation of A_p.

Finally, the two-point live-field Taylor calculation is exact to
second order. Its ratio is `(eta_1-eta_0)^2/(4a)`; the common second
derivative of phi cancels. This verifies why a factor p in the binary
incoming revelation bound cannot be transplanted to a small continuous
Jensen gap without an additional actual-law argument.

This degree-one entropy is insensitive to concentration of the common
total density when the two colors agree, so the absolute-density
obstruction DCO does not apply to it. BPC nevertheless retains its own
critical baseline gate. No native zero-face closure or unrestricted
regularity theorem follows from the audited inequality alone.

