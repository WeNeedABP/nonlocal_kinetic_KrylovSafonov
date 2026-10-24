# Review of the finite-annular kinetic trace example

CANDIDATE_VERSION: `kinetic_trace_obstruction.md`, frozen `879cc55ed088fd140ed5aa1fcb0e2124df1b2dc6`, complete KT1–KT4.

PROVENANCE_AND_VERDICT: Root read and reconstructed the full calculation; proof_route separately reported a complete reconstruction, and the author profile_reviewer records its child's scoped check. The workers had shared project context. NO_GAP_FOUND for the exact finite-annular diagnostic, not for the full stable lower bound.

The no-jump mass is exp(-qt). Conditional on exactly one jump, the map(s,v) to((t-s)v,v) has absolute Jacobian|v|, which is bounded away from zero on the annulus. Its density therefore has precisely the displayed coefficient j(v)/|v|. In the variable x/v, time differentiation cancels the moving terminal edge, leaving the positive trace delta(x)j(v) for both signs of v. Its initial L1 mass tends to zero.

The positive Duhamel series has masses exp(-qt)(qt)^n/n!, sums to a probability solution, and gives a jointly absolutely continuous density for every n>=1. Thus the projected singular part is exactly the no-jump component, while transport of the absolutely continuous remainder carries the displayed singular emission trace. Killing preserves domination of the nonzero-jump components by these densities. A restriction of the forward equation to the projected singular set that discards this transport trace is therefore false even when every velocity test is retained.

The construction omits the full stable lower bound. Its surviving singular occupation vanishes as the total constant annular rate tends to infinity, so it is no counterexample for the full operator. The separate warning that weak absolute-continuity of limits does not imply uniform integrability is supported by the explicit Riemann-sum density example; its mass and shrinking support calculation are correct.
