# Review of the finite-activity killed Fisher balance

Reviewer: theorem-interface worker, 2026-10-24. Verdict:
**NO_GAP_FOUND for GKFB1--GKFB4 in their stated finite-activity scope.**
Frozen candidate `gaussian_killed_fisher_balance.md` has blob
`76367238f798a02ab06231e9cdd9434257a5cccf`.
The complete note and its GDP first-variation and transport identities
were reconstructed. The reviewer previously reviewed GDP and discussed
the desired exit accounting with the author; this is a separate-worker
shared-discussion review, not a fresh-context independent discovery.

At fixed epsilon the proposed class has a finite uniform jump rate,
with no compensated velocity drift. Before velocity killing both V
and X lie in fixed bounded intervals. Convolution only in x therefore
preserves compact velocity support and commutes with the exact
transport. The Radon--Nikodym construction of the averaged outgoing
kernel preserves the same lower/upper bounds and increment symmetry;
its gain and loss are the actual convolutions of the original killed
equation.

After the fixed positive x convolution, the transport derivative is
a finite measure with norm at most `R ||eta_delta'||_1` times the
mass. Together with the finite collision rate this yields absolute
continuity in time in total variation. The subsequent fixed Gaussian
velocity convolution has positive densities and controlled Gaussian
tails. To make the tail argument explicit, on a finite time horizon
the surviving mass is bounded below by its no-proposal survival mass
when the initial mass is positive. The initial compact position and
velocity bounds give lower and upper Gaussian envelopes, with
constants allowed to depend on the fixed cutoffs. Posterior velocity
means stay in [-R,R]. The GDP first-variation test is uniformly
bounded on that compact prior interval and has controlled Gaussian
derivatives after convolution. These facts justify the indicated
compact-box chain rule and removal of the box; the zero-mass case is
trivial. No spatially rough disintegration is differentiated before
the x convolution.

The transport contribution has the GDP5 sign
`(2/m^2) int p V_post U_x`. For the collision contribution the killed
generator tests d inside I and zero outside I. Adding back the
hypothetical small-jump outside value yields exactly
`C_epsilon-E_epsilon`; the large increments are exactly L_tail.
There is no terminal killing atom in this note, and the stated
identity uses the surviving trace at T consistently.

The small-jump overshoot satisfies |v+w|<=R+1. Since |B|<=R, its
first-variation cost is at most `(2R+1)^2/m^2`. The compensation
formula counts at most one actual exit, so its integrated budget is
uniform in both cutoffs even though the pointwise exit rate need not
be. Nonnegative large-jump gains may be dropped, and the loss rate
is at most `2Lambda/sigma`. The homogeneity identity `int d dmu=D_m`
then proves the stated tail lower bound and GKFB3.3 with the correct
sign of the compression term.

GDP's small-deficit coercivity inserts fiberwise with mass rho(x).
The uniform compact-prior bound on d'' also gives the asserted global
lower bound on the complementary fibers. Neither estimate bounds
the signed spatial compression or supplies a cutoff-uniform rough
chain rule. The note explicitly differs from the CB7 process, which
retains infinite stable activity below its cutoff. No transfer to
that process, no low-variance occupation estimate, and no target
regularity conclusion are established here.
