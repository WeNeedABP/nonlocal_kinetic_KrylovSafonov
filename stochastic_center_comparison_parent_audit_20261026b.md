# Review of stochastic-center charging and the relaxed terminal obstruction

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate read completely: `stochastic_center_quadratic_cost_and_terminal_gap_20261026b.md`
(SCC), Git `21fec5e4fa03ce357903c781144639098c0a10b1`.
Verdict: **NO_GAP_FOUND in the stated auxiliary results**.

Provenance: the parent `/root` suggested stochastic center motion; the
candidate's author derived its finite-step Jensen/calibration proof.
This reviewer proposed the grid-quantization construction in SCC4.
Thus SCC1--3 are independently reconstructed here, while SCC4 has
shared-calculation verification. The already audited FCS contact/cone
lemmas are the only mathematical input. No full target verdict follows.

## Quadratic center charge

For each velocity v, f(v)-kappa|v-c|^2+kappa|c|^2 is affine in c.
Its supremum is convex. The analogous negative lower envelope has
the same property. Conditional Jensen with mean-zero center increment
therefore gives exactly the two inequalities SCC1.1, with cost
kappa E|D|^2. It does not require differentiable envelopes or a stochastic
chain rule. The increment's conditional mean must be zero after choosing
the current spatial control, as explicitly stated in the source.

The fixed-center cone calibration chooses the next spatial endpoint
before the center increment. Apply Jensen at that selected endpoint,
then iterate its conditional expectation. Approximate extrema can be
selected measurably using finite grids, because the classical underlying
function and compact velocity domain give continuous envelopes. This
proves the joint terminal-value-plus-quadratic-cost objective in SCC2.2
and its lower counterpart. Keeping that joint objective is essential if
the center rule depends on past spatial controls; the source does so.

The common center rule with expected quadratic variation Q then gives
SCC2.4 by replacing the endpoint and initial envelopes with g at a cost
of at most 2epsilon. A bounded martingale center has
E sum|D_j|^2=E|C_N-C_0|^2, so merely increasing the number of center
steps does not increase the charge.

At a joint upper test of U, semiconvexity yields D_cc^2>=-2kappa I;
at a joint lower test of L, semiconcavity yields the opposite bound.
Adding -nu Delta_c to the corresponding cone inequalities therefore
costs exactly 2d kappa nu. These are valid viscosity consequences.
No continuous stochastic-control representation is asserted without
proof; the stated finite-step comparison is already self-contained.

## Terminal comparison genuinely fails for the relaxed control class

For backward dynamics X'=-C+u, the target is a nearest lattice point
to X_0-Delta C_0. Its prescribed constant last-interval velocity has
correction (G-X_0)/Delta+C_0 of size at most rho/2. On the event that
the center moves at most rho/2, projection does nothing, so the chosen
causal control gives X_T=G exactly. Doob's conditional inequality bounds
the complementary event by C_d nu Delta/rho^2, including stopped or
frozen Brownian centers. Two disjoint shifted lattices then carry at
least 1-eta of the respective terminal laws, and their maximal common
mass is at most 2eta. All signs and multidimensional nearest-lattice
constants in SCC4 are correct.

This is a counterexample for arbitrary relaxed bounded spatial controls,
not for the exact feedback produced by one classical kinetic solution.
Locally the inactive projection can saturate the envelope semiconvex
Hessian constraint, so that one sign condition alone would not exclude
it; global center and spacetime compatibility may still matter. A
time-occupation comparison is not ruled out. The new valid quadratic
charge therefore replaces the turning-cost obstacle with a specific
remaining observation problem, and does not prove all-dimensional flatness.
