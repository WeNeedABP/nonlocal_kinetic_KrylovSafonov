# Finite-chain diagnostic for time-integrated occupation from a full velocity fibre

Date: 2026-10-27. Status: **COMPUTATIONAL DIAGNOSTIC ONLY**. This does not prove
or disprove an estimate for the continuum kinetic equation. The experiments
were run during the fixed 12:12:52–20:12:52 UTC research window.

## BFD1. Question and discretization

The terminal-time obstruction in
`averaged_velocity_terminal_focus_interface_20261027a.md` leaves open
uniform absolute continuity, or a weaker overlap principle, for **joint
time-space occupation** from a fixed initial velocity density. We tested the
finite-chain control analogue

\[
 \sup_{k,\,|B|\simeq m}
 E_{X_0=0,\ V_0\sim {\rm Unif}[-1,1]}
 \sum_n\Delta t\,1_B(t_n,X_n),
 \qquad B\subset[1/4,1]\times[-2,2].
\]

The executable is `fibre_occupation_bellman_probe_20261027a.py`. Velocities
are on a mesh of size \(\Delta v\), with killing on exit from \([-3,3]\).
The initial uniform law is integrated over velocity cells and placed at
their centers. The position mesh is \(\Delta x=\Delta v\Delta t\), making
transport an **exact lattice shear**, without upwind interpolation. At each
step collision precedes transport. The spatial array contains every
surviving path up to time one.

For each positive velocity bin \(m\), the uncontrolled one-sided rate is

\[
 q_m=\frac{\Delta v^{-\sigma}}{\sigma}
 \big[(m-1/2)^{-\sigma}-(m+1/2)^{-\sigma}\big].
\]

The controller chooses one coefficient \(k_m(t,x,v)\in[1/4,2]\) for the
pair \(\pm m\Delta v\). This preserves increment evenness. All remaining
larger jumps kill the chain. The time step satisfies the worst-case
nonnegative-transition CFL condition. Small jumps \(|w|<\Delta v/2\)
are omitted in the main runs. A second diagnostic adds their constant
kernel second moment as a nearest-neighbor rate

\[
 q_{\rm small}=
 \frac{(\Delta v/2)^{2-\sigma}}{(2-\sigma)\Delta v^2}.
\]

Both versions have atomic velocity increments. Neither is an admissible
pointwise-elliptic continuum kernel. No convergence theorem for the
optimized sets or coefficients is claimed.

## BFD2. What is optimized exactly

For a fixed reward mask, backwards dynamic programming chooses the upper
rate if the corresponding centered difference of the transported future
value is positive, and the lower rate otherwise. This is the exact
Bellman maximizer for the specified finite chain, up to floating-point
arithmetic. Nonnegative reward makes the lower rate optimal for the
always-killing far tail.

The resulting policy is propagated forward by the transpose transition
operator. The next reward mask selects the prescribed number of cells
with greatest projected occupation. Thus each half-step is an exact
finite optimization, but their alternation is only **coordinate ascent**.
It need not reach the global optimum over masks and controls. The last
saved mask is always reevaluated with its own optimal policy. Runs marked
below as stopped at the iteration budget need not even be fixed points.

The saved JSON files contain all parameters, final masks as index
intervals, iteration histories, forward/backward agreement, and occupation
curves under the final policy. Their companion NPZ files preserve the
actual arrays. `fibre_occupation_probe_summary_20261027a.json` is the
compact index of all 14 runs. Older JSON files omit `small_jumps`; that
means `omit`. Earlier `policy_bytes` fields describe the old unpacked
Boolean policy storage; the final executable uses bit packing, with the
same Bellman decisions and forward evolution.

## BFD3. Material results

Unless specified, \(\sigma=1\), the start mask is optimized for the constant
lower-rate law, the CFL target is 0.95, and the requested volume is 0.05.
Actual cell volumes are recorded exactly in the JSON files.

| Velocity mesh | Small-jump treatment | Target volume | Final occupation | Constant lower-rate best set | Last mask changes |
|---|---|---|---|---|---|
| 0.5 | omit | 0.050173 | 0.236408 | 0.164996 | 0 |
| 0.25 | omit | 0.049957 | 0.195030 | 0.111030 | 0 |
| 0.125 | omit | 0.050011 | 0.178591 | 0.080140 | 44; budget stop |
| 0.5 | second moment | 0.049587 | 0.221286 | 0.157858 | 0 |
| 0.25 | second moment | 0.050027 | 0.183737 | 0.095491 | 0 |
| 0.125 | second moment | 0.050000 | 0.176983 | 0.074571 | 26; budget stop |
| 0.25 | omit | 0.009948 | 0.090757 | 0.048331 | 0 |
| 0.125 | omit | 0.010002 | 0.068574 | 0.025219 | 0 |
| 0.125 | omit | 0.002000 | 0.021239 | 0.009122 | 0 |

At mesh 0.25, replacing the CFL target by 0.5 gave 0.193959, compared with
0.195030 above; the run stopped with 14 mask changes. Different initial
masks gave 0.166277 (line seed, fixed point) and 0.171311 (random seed,
budget stop). These differences confirm that the outer problem was not
globally optimized. At mesh 0.25 and volume approximately 0.05, order
0.5 gave 0.191622 and order 1.5 gave 0.182919.

Across all recorded policies, backwards value and forwards reward agreed
to within \(2.78\cdot10^{-16}\). Recorded masses and Bellman values were
nonnegative and total mass did not increase. These checks verify the
finite-chain implementation and its adjoint relation; they give no
continuum error bound. The sum of recorded run wall times was about
624 seconds; this is not an elapsed project-window measurement.

The figure `fibre_occupation_initial_diagnostic_20261027a.png`, reproducible
with `fibre_occupation_probe_plot_20261027a.py`, shows the projected laws
and selected masks under refinement. The prominent sets follow the
ballistic fan associated with the initially rounded velocity law. Small
jump truncation and lattice atoms are therefore concrete unresolved
artifacts, even though the second-moment and time-step checks move the
reported values only modestly.

## BFD4. Mathematical conclusion and stopping decision

No continuum counterexample emerged from this probe. The observed values
decrease under velocity refinement, and at the finest tested mesh they
decrease from 0.178591 to 0.068574 to 0.021239 as target volume decreases
from 0.05 to 0.01 to 0.002. These finitely many observations do not prove
uniform integrability; positive occupation at a fixed positive volume
would not contradict it in any case.

The computation is parked. Further mesh refinement alone would not
resolve its main mathematical uncertainty: moving measurable targets
and feedback policies need a continuum stability theorem, while the
outer search supplies only lower bounds for each finite optimization.
The next useful theoretical action remains a genuine time-integrated
fibre-overlap estimate or a continuum construction that retains the
lower jump bound at every scale. The terminal-focus obstruction is not
being extended to time-integrated occupation by this experiment.
