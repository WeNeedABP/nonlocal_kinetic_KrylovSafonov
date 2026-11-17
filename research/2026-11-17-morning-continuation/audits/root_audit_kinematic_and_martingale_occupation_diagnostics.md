# Review of the two path-closeness diagnostics

Date: 2026-11-17 UTC. Reviewer: `/root`.

Sources read completely:

* KTO27, `notes/joint_current_kinematic_time_occupation_closeness_obstruction.md`,
  blob `09491fafbf9cae7c863b6413176e831b02d0ec7a`.
* MTO27, `notes/audit_pressure_martingale_time_occupation_rounding_diagnostic.md`,
  blob `ef88c5fd88e088445c48ad8ad20eb84eb1c92e64`.

**Verdict: NO_GAP_FOUND in either diagnostic at its expressly weaker
hypotheses. Neither is an admissible even stable-row counterexample.**

For KTO, the periodically extended Cantor staircases are continuous,
within their declared mesh of the identity, and have countable values
off a null set. A countable intersection makes this true for all stages
on one full-measure set of incoming velocities. The time interpolation
has the displayed derivative scales and is flat at each joining time.
It therefore gives an actual kinetic path with the declared initial
velocity, uniformly small acceleration, and zero quadratic variation.
The formula for the current-state Borel field follows from
`V-X/t=t a_n' d`; clipping is inactive on the constructed paths. The
possibly unbounded off-path coefficient before clipping causes no
failure of the asserted bounded Borel field. Stagewise countable pairs
of staircase values give one countable union of smooth spacetime curves,
including the countable union over the sequence of small parameters.

For MTO, each of the two rounding jumps has conditional mean zero and
its deterministic size bound. The dyadic stage sums give both the
stated small path errors and the sum-of-jump-squares bound. In the
entrance construction, random rounding has a Feller transition kernel,
including at lattice boundaries. Joint finite-stage limits preserve
the transition kernels, the closed lattice endpoint supports, and the
martingale identities. The bound by `|V0|+C kappa` supplies the needed
uniform integrability. The dyadic estimates identify the limiting
initial velocity and exclude an additional change at zero. Between any
positive times the path has only finitely many declared stage jumps.
Every fixed positive stage consequently starts from countably many
possible phases, which gives its countable union of affine position
graphs and the asserted common null set.

The ballistic comparator from an absolutely continuous fresh velocity
has the stated density on every strip bounded away from time zero.
The same fixed Borel null set thus distinguishes full time occupations
despite uniform convergence of paths. This establishes failure of that
inference from the listed upper bounds alone.

KTO uses a continuous velocity drift and has no lower jump channel.
MTO removes that drift but uses predictable-time atoms and generally
asymmetric two-point conditional jumps. Its compensator is neither
absolutely continuous in physical time nor an increment-even stable
mark density. Both exclusions are essential and retained. These notes
do not prove failure of a genuine stable-row occupation estimate, of
the NRS/CWG communication obligation, or of the classical target.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
