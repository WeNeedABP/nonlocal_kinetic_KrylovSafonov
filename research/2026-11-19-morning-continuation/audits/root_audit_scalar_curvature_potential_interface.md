# Root review of SCP32

Date: 19 November 2026 UTC. Reviewer: `/root`.
Source: `../notes/native_scalar_curvature_potential_interface.md`, Git blob
`3ee458c1cdaf0e5ff6f00bc950e372b8f3d8a509`.
Verdict: **NO_GAP_FOUND in the exact auxiliary and conditional scope.**
This is written mathematical review, not formal verification or a target result.

The reviewer checked the complete note against its stated fixed-center
SVP input and independently recomputed the following steps.

1. For the continuous convex representative of `A_Q v^2-U`, its symmetric
   second difference is exactly the tent-kernel integral of its positive
   distributional second derivative. Positive mollification gives the
   formula without requiring an ordinary second derivative of U.
2. Interchanging the two positive integrals gives J_ell. Direct integration
   gives `|u|^(1-ell)/(ell(ell-1))-1/(ell-1)+|u|/ell`, including the
   logarithmic limiting formula at ell=1. The original source pays the
   order-sigma potential, not automatically the order-kappa potential.
3. The selector square is bounded by the capped quadratic part plus the
   linear positive curvature potential using `min(1,z^2)<=z` for z>=0.
   The finite quadratic cap has the stated factor `1/(2-kappa)`.
4. The conditional occupation conclusion uses one deterministic
   dominating measure, so Tonelli legitimately applies the fixed-center
   estimate. A uniform mass bound for varying curvature measures cannot
   be substituted. The strict inequality kappa-1<beta is retained.
5. Differentiating `2 A_Q integral K-K''*U` at the actual velocity v
   gives precisely the two terms of SCP7. Inserting the material
   derivative at the integration velocity a introduces the second
   `(v-a)K'' U_x` term with its displayed negative sign. The singular
   first term is not controlled by a pointwise occupation of |TU|.
6. In the adapted-front calibration, the active cohort has probability
   r^(sigma-1), the grid has order r^(-sigma) intervals, and each
   expected reset increment is order r. Their product bounds expected
   variation. The fresh stable negative moment gives the divergent
   product r^(sigma-1-beta). Its dt integral ignores isolated reset
   times, as required. The example is not claimed to arise from a
   deterministic native envelope.

The result usefully isolates a signed material-derivative obligation.
It neither proves a native moving-curvature bound nor contradicts the
fixed-center theorem, the original PDE, or the requested Holder estimate.
