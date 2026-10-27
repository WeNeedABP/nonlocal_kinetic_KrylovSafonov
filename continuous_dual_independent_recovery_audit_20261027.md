# Independent recovery audit of the continuous annulus dual

Date: 2026-10-27. Reviewer: `/root/recover_numeric/audit_conditional_cells`.
Frozen formal source: `continuous_dual_semiconcave_envelope_20261027.md`,
Git blob `92fc84f215ed56ddb7e2d2b3126a144b91ac4ef0`.
The complete formal source and the existing scoped code review
`semiconcave_continuous_dual_code_audit_20261027.md`, Git blob
`7c0d8f97bc77e3ebcc7a87b7c2c18fabffbfda62`, were read.

**Verdict: NO_GAP_FOUND in CDE1--6's stated finite-annulus reduction.**
This is a separate mathematical reconstruction, not a new code audit,
solver run, arithmetic certificate, or global generator proof.

## Continuous duality and the null normalization

Each nonnull signed marginal has mass at most 2A nu(E). Choosing
M>4A nu(E) therefore forces every padded plan to put strictly positive
mass at (0,0): its mass there is at least M minus the sum of the two
nonnull masses. Restriction to nonnull pairs yields the desired partial
transport, and every partial plan can be padded. The latter extension
has nonnegative null-null mass by the same strict bound.

For a finite discretization, complementary slackness at (0,0) forces
phi(0)+psi(0)=H(0)=0. An opposite additive gauge sets both terms to
zero. Moving both coordinates by at most h changes the bounded total
transport cost by at most 2MLh, both for pushforward and conditional
lift. Thus the continuous and finite primal values converge.

The extension of a finite optimal dual pair needs a brief explicit
interpretation: perform the first transform over its finite column
grid and the second over the full interval I. Each grid potential can
only increase. The transformed pair remains feasible at the grid
nodes, so finite optimality forces its grid objective to remain equal
to the optimum. Both extended potentials then have the uniform
Lipschitz, semiconcavity and null-normalization bounds proved in CDE2.
Uniform subsequential convergence and convergence of the finite
marginals recover a feasible continuous dual pair at the continuous
primal value. This supplies the stated elementary duality argument;
it does not presuppose continuous dual attainment.

## Simultaneous transform regularity

For the first transform, null-row feasibility makes every term at
x=0 nonnegative; the null competitor makes the infimum zero. Its
null-column competitor gives phi1(x)<=H(x). The second transform
therefore also takes value zero at its null point. For every original
y in S, the inequality defining phi1 holds at every x in I, so the
second transform is at least the original psi at y. Both objectives
increase or remain unchanged on the original marginal supports.

Each transformed function is L-Lipschitz because it is a finite-valued
infimum of functions sharing that Lipschitz bound. After subtracting
the indicated quadratic, every function under its infimum is concave;
an infimum of concave functions is concave. Hence both transforms are
H2-semiconcave. The use of the entire interval in the second transform
preserves full-interval feasibility. Saturation of the first transform
follows by the two opposite inequalities stated in CDE2; no simultaneous
fixed-point theorem is missing.

The regular feasible class is uniformly bounded by null normalization
and Lipschitz continuity. It is closed under uniform convergence,
including its semiconcavity and feasibility constraints. Compactness
and continuity of the support objective justify attainment in CDE4.

## Paired signs and finite outer bounds

Maximizing the density coefficients against a fixed dual pair chooses
the upper coefficient where a GROUPED signed potential is positive.
This is exactly the original even-kernel support function. Interchanging
the two suprema is legitimate and does not exchange an infimum with a
supremum. Pointwise diagonal feasibility gives Phi+Psi<=0, so at most
one grouped potential can be positive and CDE5 follows exactly. The
continuous primal already contains common diagonal mass; adding a
separate fixed-capacity penalty here would change the problem.

The grouped potentials are 2L-Lipschitz and 2H2-semiconcave. Their
quadratic global supports at the interior reference means admit slopes
of absolute value at most 2L. Every continuous feasible pair thus maps
into the stated nodal/slopes set. The converse is neither needed nor
claimed. This direction is the essential reason its maximized objective
is an OUTER upper bound on the continuous robust value.

The stable chord weights are nonnegative, sum to the cell mass, and
reproduce its first moment. The quadratic supports are convex, so both
their support-function compositions and their nonnegative maximum have
valid upper chords. The integral of Phi+Psi is bounded by both zero
and the exact quadratic integral T_C. Therefore its baseline contribution
is at most a min(T_C,0), with the correct inequality direction even
when T_C is negative. The linear term disappears only for a complete
reference-mean bin, not within the nonlinear support function.

For the null cap, when Delta<0 both grouped potentials are negative
and at most Delta, yielding 2a Delta. When Delta>=0 their sum is
nonpositive and their positive maximum is at most Delta, yielding
(A-a)Delta. Taking the minimum of this integral cap and the separate
quadratic/chord integral upper bound is valid without asserting convexity
of a capped pointwise quadratic.

The binary maximum constraints are exact on the displayed endpoint
box. Continuous hypographs suffice for the two minima because their
coefficients are positive in the maximization objective. The bound
s_C>=-2B mu_C does not remove the exact minimum, since each quadratic
support is at least -B on the integration cell. Thus a certified global
upper bound of the finite maximization would bound the continuous
annulus value. An incumbent supplies no such bound and need not even
be a lower bound on the true continuous value.

The mathematical reduction preserves its precise limitations: all
numerical constants, moments, function maxima and optimization bounds
need enclosures; exterior channels, a global profile and its sign remain
outside the statement. No unrestricted Holder conclusion follows.
