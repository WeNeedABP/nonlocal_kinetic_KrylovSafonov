# Independent audit of HSL37: the actual joint-hinge selector

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_joint_hinge_actual_slo_law.md`,
exact Git blob `7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`.
Verdict: **NO_GAP_FOUND in the stated fixed-stage, finite-annulus,
positive-age actual-law construction**. No uniform-stage current or
singular observation-face law is asserted.

I read the complete candidate, the complete HPE/HCC hinge definitions,
and previously independently audited FSL37. I re-read the complete
SLO35 source in this research window. The new point requiring audit
is the nonlinear hinge decision, not the unchanged physical compactness
or bounded-annular Markov identification alone.

## Decision uniqueness and regularization

The derivative of the integrated squared-hinge objective is
2(B_1-B_0). On negative theta, the set c_0>0 is active in the first
slot and contributes slope 2M_0; on positive theta the second set
contributes 2M_1. Integrating the absolutely continuous derivative
gives H6, including intervals crossing zero. Since c_i<=1, the
unwanted slot is zero at each endpoint, while the other positive
feature population gives the strict endpoint sign. The minimizer
is therefore unique and interior on the actual positive band.

At a zero-feature trial prior, a whole minimizer interval can indeed
occur. Adding zeta rho theta^2 makes the scalar objective strictly
convex for every output and every trial prior. Its derivative has
the correct endpoint signs, and its minimizer remains in [-1,1].
The added output term is fixed under variation of the original mu,
so the raw first variation remains the original hinge loss evaluated
at that new decision. Its uniform bounds are four and sixteen for
the backprojection and paired raw objective, respectively.

At fixed zeta, the realized positive-age kernel and current fields
give local uniform convergence of the scalar objective, uniformly
in theta on its compact interval. Uniqueness implies convergence of
the minimizer. The Gaussian backprojection tail and bounded loss
then give averaged joint local continuity. SLO consequently applies
to this new raw objective with the unchanged feasible controls.

## Removal on the actual positive band

The auxiliary squared cutoff features have nonnegative full generators
on EVERY feasible law, with their exact future-buffer derivative and
all receivers retained. Their separate entrance mass floors therefore
hold on the regularized actual laws independently of the objective.
The current-time field versus old mesh marginal loses at most the
fixed-stage time modulus, proving H11 after the mesh is sufficiently
small. No uniform stage modulus or globally positive trial denominator
is assumed.

The objective-independent physical tightness passes these separate
mass floors to the limit. For any convergent positive-band parameter
sequence with zeta_n tending to zero, the limiting unregularized
scalar objective has the UNIQUE minimizer just proved. Uniform
convergence in theta therefore gives minimizer convergence even
without a curvature constant uniform in observer or output. Source
backprojection tails and bounded observer dominated convergence
give convergence of the raw averaged objective.

The compact family of actual time/marginal parameters supplied by
tightness remains inside the positive-feature band. Sequential
compactness upgrades this convergence to the local uniform form
needed for the source/mark occupation passage, exactly as checked
in the independent FSL audit.

## Raw value gap and genuine law

The maximum-value difference is bounded by Q times the L1 mark
difference of the two raw objectives. Exact regularized optimality,
that compact uniform convergence and the bounded source-tail error
make the nonnegative RAW value gap vanish. Both original full source
constraints pass to the control occupation limit. Strict-reference
mixing and the occupation-null reference replacement are unchanged.

SLO's fixed-row bounded-annular forward uniqueness identifies the
limit with an ordinary conservative Poisson-thinning Markov law.
The observer is averaged before the selector and is independent of
that one common law. The auxiliary output term disappears completely;
no normalized filtered physical process or older optimizer is used.

The conclusion is restricted to the declared finite stage, annulus,
slack, feature level and positive observation band. It does not pay
the actual removed copy or assert nonlinear uniqueness. No correction
to the frozen candidate is requested.
