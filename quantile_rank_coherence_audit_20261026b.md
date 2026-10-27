# Independent audit of exact reciprocal-quantile control

Date: 2026-10-26. Reviewer: `/root/assignment_coupling`.
Result: **NO_GAP_FOUND after one explicit regularity clarification.**
Frozen source: `quantile_rank_coherence_control_20261026b.md`,
Git blob `94ab255c0179425cde83bb8d95b3142ce1d83699`.
The initial version `ca502d52e8f78e66ea35158137f41ce497b74961`
was revised during review solely to state the local C2 hypothesis at
the receiving point used by its small-mark integrability argument.

## Exact admissible class, including both rank endpoints

For k(x)=kappa(x)x^(-1-sigma), x>0, its positive tail F is locally
bi-Lipschitz on every compact subinterval of (0,infinity). It is
strictly decreasing onto (0,infinity), with F(infinity)=0 and F(0+)
=infinity. Its inverse x(q) is therefore locally absolutely continuous
and x'=-1/k(x) almost everywhere. Consequently

    y=x^(-sigma),  y'=sigma/kappa(x),  y(0+)=0.

Integrating the slope bounds from zero proves
sigma q/A <= y(q) <= sigma q/a. Thus B=y/(sigma q) belongs to
[1/A,1/a], and differentiation in tau=log q gives
B'=1/kappa(x(exp tau))-B. This needs no continuity of kappa.

Conversely, for a locally absolutely continuous B on the full real
tau line satisfying the stated bounds and ODE, y(q)=sigma q B(log q)
has derivative sigma c(log q) in [sigma/A,sigma/a] almost everywhere.
It tends to zero at q=0 and infinity at q=infinity. Thus x=y^(-1/sigma)
decreases from infinity to zero and is locally bi-Lipschitz. Inverting
again gives a tail F with density k=-F', and

    k(x(q))=x(q)^(-1-sigma)/c(log q).

Hence its coefficient lies in [a,A] almost everywhere. The change of
variables preserves null sets on compact positive intervals, so this
constructs a measurable even kernel with exactly the required bounds
up to immaterial null-set choices. Its tail is F, not F plus an
uncontrolled integration constant, because F(infinity)=0.

Every state in the closed interval is permitted at a finite starting
rank: extending B constantly backward with c=B is admissible. A finite
terminal state has the analogous constant forward extension. These
extensions enforce the correct q=0 and q=infinity limits. They do not
assert that omitted tail COSTS vanish. The source separately requires
upper bounds on those costs.

Variation of constants gives the exact reachable interval
e^(-Delta)B+(1-e^(-Delta))[1/A,1/a]. Every point is attained by a
constant control, and the two kernel coordinates have independent
controls. An entire rank trajectory is constrained by this ODE; its
values cannot be chosen independently at successive ranks.

## Functional and integrability

Since x_i(q)=(sigma q)^(-1/sigma)B_i(log q)^(-1/sigma), substitution
into the exact QSR min-of-two-centered-differences cost proves QRC2.1
in both directions. The measure identity is dq=exp(tau)dtau; no
normalizing factor is missing. The finite-dimensional state describes
an adversarial kernel in rank, not a new physical process.

At q=infinity, a uniform C2 bound near the fixed receiving point W
gives |C|<=C q^(-2/sigma), integrable because sigma<2. At q=0, the
growth bound gives |C|<=C(1+q^(-beta/sigma)), integrable for beta<sigma.
For logarithmic growth use 1+|log q| instead. These dominating bounds
are uniform over all admissible reciprocal-quantile trajectories.

The original wording concerning costs smooth off the kinetic origin
needed W to avoid any singular slice point. The author confirmed the
intended smooth receiving slice and inserted the local C2 condition.
Without it, g(w)=|w|^beta at W=0, beta<sigma, would not have a finite
small-mark action. No issue remains in the frozen clarified version.

## Dynamic-program upper direction and stage constants

For I=[L,U] inside [ell,u]=[1/A,1/a], the forward reachable interval
at elapsed s is

    F_s(I)=[ell+e^(-s)(L-ell), u+e^(-s)(U-u)].

These intervals expand with s. In particular the endpoint interval J
already contains I and all intermediate reachable intervals, so the
source's convex-hull enclosure is valid. Allowing every destination
cell intersecting J includes every exact trajectory. Choosing source
and destination states anew within their cells can only enlarge the
admissible discrete class. Induction in the backwards recursion proves
the asserted upper bound. No matching continuous trajectory need exist
for every discrete sequence, and none is claimed.

The monotone map B -> B^(-1/sigma), followed by the decreasing radial
range [r_lo,r_hi], gives the stated coordinate-mark rectangles. On
their convex hull, each centered difference argument has magnitude at
most 2 A^(1/sigma)r_hi. Its derivative with respect to its argument is
g'(W+z)-g'(W-z), whose magnitude is at most

    min(2H1, 2H2|z|) <= min(2H1,4H2 A^(1/sigma)r_hi)=L_n.

Both signed-sum alternatives, and therefore their minimum, are
L_n-Lipschitz in the l1 coordinate-mark distance. This proves the
midpoint-plus-width enclosure QRC3.2. Multiplication by the positive
exact stage mass q_(n+1)-q_n is valid even for a negative enclosure.

The source correctly distinguishes a mathematical upper-bound scheme
from a floating-point certificate. No numerical sign, error enclosure,
or convergence rate is established by this audit. In particular,
refining only the time partition at fixed state-cell width need not
remove the cell-relaxation slack.

A concrete tighter, still upper-bounding, endpoint-conditioned stage
construction is recorded separately in
`quantile_rank_endpoint_enclosure_20261026b.md`.
