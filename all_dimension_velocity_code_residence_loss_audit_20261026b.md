# Independent audit of all-dimensional moving velocity-code residence loss

Date: 2026-10-26. Reviewer: `/root/clock_hessian/general_prior_passive`.
Reviewed whole file: `all_dimension_velocity_code_residence_loss_20261026b.md`, frozen Git blob `7baf22d7158df9da5c6045bce46e3b1a77d750a6`.
Verdict: **NO_GAP_FOUND** in VCR1–4. The proof is an actual-law compensator estimate with a first-exit conclusion, not a theorem about final decoding or arbitrary correlated phase storage.

The vector maximal estimate follows by splitting at jump radius R/2. The large-jump compensator is at most `C T R^(-sigma)` and the small compensated martingale has expected quadratic-variation trace at most `C T R^(2-sigma)`. Applying the L2 Doob inequality to its Euclidean norm gives the stated result. Increment evenness removes each centered finite-annulus drift. The proof needs no first moment of the unbounded large-jump tail and retains every microscopic jump.

For the ball B, disjointness of the two deterministic velocity codes gives the exact common-volume inequality `|B minus E_0(r)|+|B minus E_1(r)|>=|B|` at every age. At a prevelocity in B, any destination in B has jump size at most 2R. Thus the constant-density destination subchannel with density `lambda(2R)^(-d-sigma)` is genuinely dominated by the original kernel. Marking original jumps by its predictable density ratio is legitimate and preserves the original process; this formulation avoids constructing any new residual law or accidentally discarding the finite asymmetric compensation.

The Borel first-exit wording is sufficient with the usual completed right-continuous filtration. The set `{(r,omega): V_r(omega) notin E_i(r)}` is progressive, because V is adapted and cadlag and the code is jointly Borel. Its debut zeta is a stopping time. The first bad time need not be attained for arbitrary Borel sets, but this causes no count error: any retained jump before or at zeta would itself be a bad time, so the inclusively stopped retained count is at most the eventual read-failure indicator. The multiplier `1_(r<=zeta)` is predictable. Its single boundary contributes no mass to an absolutely continuous physical-time compensator. Moreover `{zeta<r}` implies the existence of a bad time before r, so its probability is bounded by the total failure probability. Immediate failure at the beginning of the read is also covered.

Consequently the stopped count gives exactly the displayed integral lower bound. At each time, writing `b_i=|D_i|` and `p=p_0+p_1`,

    sum_i b_i(3/4-p_i)
       >=(3/4)|B|-|B|(p_0+p_1)
       =|B|(3/4-p).

This remains true when one of the individual lower factors is negative. The rearrangement `p>=a_R t(3/4-p)` gives `p>=(3/4)a_R t/(1+a_R t)`. Since `a_R t` is a fixed structural multiple of `t/(tau+t)`, the desired scale-invariant lower bound and its small-error duration consequence follow. Confinement is correctly measured on the entire write-plus-read interval; it is not restarted at an uncontrolled coded velocity law.

The final scope is correctly separated. Arbitrary deterministic temporal movement of disjoint velocity codes is allowed. Position-dependent assigned sets would be evaluated at different source positions and would destroy the common complement-volume identity. Leaving a code and later recovering it is also allowed by the full dynamics and is not excluded by a first-exit bound. The result therefore closes a static/time-moving branch-residence architecture, not the remaining full-state information problem.
