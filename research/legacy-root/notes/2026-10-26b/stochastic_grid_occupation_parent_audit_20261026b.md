# Review of repeated-grid occupation separation for relaxed spatial controls

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate read completely: `stochastic_center_grid_occupation_obstruction_20261026b.md`
(SCO), Git `bd71979fbe3f4c263d6cc54125d92e0f049792fa`.
Verdict: **NO_GAP_FOUND in the stated relaxed-control counterexample**.

Provenance: this reviewer proposed the repeated-grid carrier mechanism;
the candidate author independently derived and checked its causal
construction, bounds, and precise scope. This is shared-calculation
verification, not an independent-origin proof. No original kinetic
solution or exact envelope-feedback counterexample is claimed.

The nearest-lattice-point error with ell=rho delta/(2sqrt(d)) is at most
rho delta/4. If the center changes by at most rho/2 during the interval,
the projected control stays strictly inside its permitted rho-ball.
The center therefore cancels exactly in X'=-C+u, leaving the constant
velocity from the interval's initial point to its already selected grid
target. The control only uses the stored initial record and the current
center, so it is causal and progressively measurable. Its integral gives
an explicit path; no rough feedback existence theorem is invoked.

For a Brownian center stopped and frozen at its boundary, each displacement
after t_j is bounded by the supremum of the unrestricted fresh Brownian
increment up to delta. Conditional Gaussian reflection estimates are
therefore uniform in its past and whether freezing occurs. The union
bound gives C_d N exp(-c_d rho^2 N/(nu T)), which tends to zero for
fixed rho,nu,T. Merely summing a quadratic maximal bound would not give
this conclusion; the candidate correctly uses the exponential tail.

On simultaneous success, every interval after the first has both endpoints
in its branch's fixed lattice. Its entire spacetime segment lies in the
deterministic countable union written in SCO3. A shifted lattice produces
a translated carrier. Their first-coordinate intersection requires
k+theta n=1/2 for integers k,n, with n nonzero, so it occurs only at
countably many deterministic time fractions. Every occupation integrated
against physical dt assigns zero mass to those intersections, even if
its spatial sections are singular or dense.

Each occupation puts at most |J|epsilon_N outside its own carrier.
Splitting any common submeasure over one carrier and its complement
therefore gives at most 2|J|epsilon_N total common mass. The fixed
window J=[T/2,T] excludes the first unquantized segment and has positive
length independently of N. The same argument for an independent
absolutely continuous observation clock gives common probability mass
at most 2epsilon_N; its time is never revealed to the controller.

The common bounded center and bounded controls keep paths in any spatial
domain with the stated initial margin. Along rho tending to zero, a
finite sufficiently large N(rho) retains the same separation. Thus a
generic positive terminal or time-visible occupation overlap theorem for
ALL bounded adapted spatial controls is false. Original kinetic paths
have no such added spatial control, and exact envelopes impose additional
common-function and center-gradient compatibility. Those stronger
structures, and the research target, are untouched by this counterexample.
