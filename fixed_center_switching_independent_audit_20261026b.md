# Independent audit of fixed-center calibration and switching costs

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Verdict: **NO_GAP_FOUND in the stated auxiliary results and diagnostic**.

Frozen source: `fixed_center_calibration_switching_budget_20261026b.md`
(FCS), author `/root/alternative_analysis`, Git blob
`b1ab803d866dcf2cc2b0c1cb2bc28ee73406b814`.
The complete source was read. Supporting CR4/ADF velocity contacts and
cone comparisons were previously read completely. The reviewer authored
SGF and the separate fixed-center minimax covariance diagnostic; the
reviewer did not author FCS's switching calculation or its radial
cone-disturbance example.

At a velocity contact the second-difference upper bound is indeed the
minimum of 2kappa|w|^2 and 2epsilon. Splitting the stable integral at
rho=sqrt(epsilon/kappa) gives the stated
kappa^(sigma/2)epsilon^(1-sigma/2) contribution. The fixed-radius tail
and bounded source remain structural. The optimizer distance and fixed
interior contact neighborhoods are valid for the required small ratio.

For each envelope, the optimizer comparison gives
2sqrt(kappa epsilon)|c-d|+kappa|c-d|^2. Subdivision along the convex
admitted center segment removes the quadratic remainder and proves the
exact Lipschitz constant ell=2sqrt(kappa epsilon). This proof includes
nondifferentiable envelopes.

The multidimensional cone comparison and finite polygonal extraction
give one calibrated path valid at every prefix time for each fixed
center. Concatenation therefore costs at most ell times total center
variation. For a same-time meeting of an upper and lower path, the two
starting replacements plus their terminal envelope difference cost
4epsilon, and the two elapsed-time errors cost 2B_kappa q. The
conditional bounded-turn criterion thus really would yield a structural
C sqrt(epsilon)+C|x-y| estimate at kappa=1. The criterion itself is
explicitly unproved, and the source does not infer it from approximation.

For the displayed two-dimensional cone disturbance, take opposite
errors +rho e_theta and -rho e_theta in the two individual path cones.
Their relative motion is exactly

    R'=-2a e_R+2rho e_theta,
    r'=-2a,  theta'=2rho/r.

The midpoint can remain fixed and both paths remain Lipschitz as they
meet in the limiting time. The sum of center variations to radius
r_min is

    2a integral |theta'|dq=2rho log(r_0/r_min).

Multiplying by ell gives exactly 4epsilon log(r_0/r_min), independently
of kappa. The signs, factor two for the two centers, and cancellation
of kappa all check. Infinite turning of the centers does not contradict
finite length or convergence of the physical paths.

The diagnostic is scoped correctly: it is one admissible path of the
cone relaxation, not a proof that every calibrated strategy must turn
infinitely, not an actual solution construction, and not a counterexample
to derivative-free flatness. No substantive repair was needed.
