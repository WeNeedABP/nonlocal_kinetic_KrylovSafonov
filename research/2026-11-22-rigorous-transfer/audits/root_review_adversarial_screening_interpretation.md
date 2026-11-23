# Independent interpretation review of the full-time numerical screen

Date: 22 November 2026. Reviewer: /root.
Source: ../notes/challenge_full_time_adversarial_screening.md, exact Git blob
12545f8aff1c1e86b347fb4b8c09a4009d3972da.
Manifest: ../results/challenge_adversarial_run_manifest.json, exact
6b5cd8c40a6d997e4a761ea239286535fb2dd58e.
Outcome: **NO_GAP_FOUND in the explicitly numerical interpretation;
not a certified continuum or global-optimization result.**

I read the complete numerical note, the manifest's model/provenance
declarations, the main discrete generator/adjoint/objective/gradient code,
and the complete continuous-position wrapper and C++ uniformisation code.
The numerical checks were executed by the author; this review does not
claim an independent rerun of every optimization or formal floating-point
verification.

The source coefficient multiplies the receiving-increment operator in
the field evolution, and the adjoint places that coefficient inside the
receiving operator. The gradient uses the source field before the Euler
substep and the pulled-back covector after it. The free-initial-field
objective is the positive mass of that exact discrete covector, as
claimed. The box-constrained ascent and its directional gap do not
certify a global maximum.

The paired representation correctly treats the antipodal cell as one
receiving cell; its proposed +/- versions have the same endpoint.
The collision domination rate bounds each actual row. In uniformisation,
both paths share proposal times, marks and acceptance uniforms, but each
acceptance uses its own source state. The physical time order is reversed
when evaluating the saved forward initial-value solution. Exact transport
between proposals removes the upwind spatial diffusion and time splitting,
while leaving the finite velocity generator untouched.

Each paired bounded-field difference lies in [-1,1], giving the displayed
99 percent Hoeffding radius sqrt(2 log(200)/n). This radius excludes
velocity quadrature and continuum error. The source-dependent,
noncommuting time-block Fourier benchmark is material: a constant-row
test alone would not verify the row orientation or time ordering.

The note correctly calls all table entries achieved finite-grid or
frozen-field Monte Carlo values, retains the nonmonotone refinement
differences, and does not infer a Holder exponent. Its periodic exterior
transport agrees with v on the target source velocity box, but the grid
itself remains atomic and is not an admissible continuum solution.
The disclosed old runtime-source-hash error is a provenance correction,
not suppressed data; the executed version and replay are preserved.

The observation that the tested optimizer's initial classifier is nearly
a vertical step is supported as a diagnostic only. No rearrangement,
optimality, continuum convergence, or fixed-parameter counterexample is
deduced. The next mathematical decision remains independent of this
finite numerical search.
