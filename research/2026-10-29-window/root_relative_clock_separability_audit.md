# Independent audit of the relative-clock row obstruction

Date: 2026-10-29. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the exact and uniform-annular scopes.**

Complete source read:
`coupling_relative_clock_separability_obstruction.md`,
`7db7d33f4ad9f860cf9528b02bb66c88964d13fd` (RSL).
RCG's exact principal inverse and the SEC/ASH shell conventions
were reconstructed again for the signs and scales used here.

For independent actual processes, simultaneous nonzero jumps have
zero compensator. Their relative velocity therefore has the sum of
the two own-state rows, with the second mark reflected. The reciprocal
principal transformation multiplies this sum by r^(1+2sigma) and
changes w to -z/r^2. Inverting it gives exactly
W^(1+2sigma) a(s,t,1/W,-w/W^2). The hidden center variables remain
unless the explicit pointwise closure premise is imposed.

On an open product of boxes, the mixed derivatives of an own-state
sum vanish. Pulling the difference function back to difference and
center coordinates therefore makes every Hessian entry of that
function vanish. Connectedness gives the stated affine function;
Fubini gives opposite affine slopes of the two summands.
This distributional argument permits merely locally integrable rows.
Its four-corner version is exact without derivatives.

At a middle cycle m_j=M_j/2. A nearby W_j can make the central phase
an integer multiple of 2pi, with distance O(1/M_j) from any fixed
interior W_*. Taking h_j=pi W_j^2/m_j changes the neighboring phases
by +-pi+O(1/M_j). Both neighboring cosines are therefore
-1+O(1/M_j^2), while the central cosine is one.

On the full fixed inner profile subannulus, the shifted profile
arguments differ by O(1/M_j). The neighboring shell supports do not
enter for large j, because the fixed gap exceeds two. Smoothness of
the fixed profile and prefactor gives the displayed
4 epsilon W_j^(1+2sigma) rho plus an O(1/M_j) error. The baseline
rectangular difference is only O(1/M_j^2). Hence the strict positive
defect is uniform on that whole mark subannulus.

The own-state sum has zero rectangular difference, so the four
absolute errors sum to at least the target defect. Integrating over
the subannulus, whose stable mass is comparable to M_j^sigma, gives
the claimed maximum-corner lower bound. Normalization by the focal
cycle length leaves an order-one absolute mark-error lower bound.
It is not a lower bound for the response of an arbitrary signed test.

For essential rather than pointwise bounds, allow the chosen phase,
step and state lifts to vary in a small open parameter region where
the strict defect persists. Each corner map has full rank onto the
underlying pair state variables. Fubini avoids any prescribed
product-null exceptional set at all four corners. This validates
the essential-state/mark version without selecting exceptional
representatives.

The conclusion concerns this particular pointwise closed reciprocal
target and uniform absolute annular approximation. Conditional
averaging over hidden centers, nonclosed relative dynamics and
test-specific cancellation remain outside it. A difference of two
fixed-line hit times is still not their meeting time. No classical
counterexample or unrestricted Holder conclusion follows.

