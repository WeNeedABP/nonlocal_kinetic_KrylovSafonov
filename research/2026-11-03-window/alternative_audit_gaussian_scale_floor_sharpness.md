# Independent audit of the squared-jump Gaussian-copy floor

Date: 2026-11-03. Auditor: `/root/alternative_mechanism`.
Verdict: **NO_GAP_FOUND** in GSF1--18, in the stated scalar bounded-jump
phase-density scope. This receipt does not audit a target Holder
counterexample: GSF explicitly constructs none.

## Frozen object and dependencies read

Audited in full:

- `root_sharpness_gaussian_jump_scale_floor.md`, blob
  `ba180e539fc3ef885aecc28648939db3bc17077a`.
- `../../invariant_measure_probe.md`, blob
  `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`, including its actual process
  construction, core argument, microscopic bias, complete two-scale
  stationarity calculation, and IM2 moment selection.
- `alternative_common_start_phase_density_obstruction.md`, blob
  `bea4f5ad4d49885a09fdae9fb51b3c94de65084d`, for the independent common-start
  reset mechanism. GSF's finite-cutoff modification was reconstructed
  separately rather than treated as inherited from this file.
- `alternative_coarse_gaussian_density_lindeberg.md`, blob
  `30ccb3719267ffb6905b01a80228fee0fa2039a1`, for the exact Gaussian
  convention, normalized-row class, and positive-copy floor being tested.

## A1. Finite cell cutoff and two-scale concentration

With fixed `R0>4pi`, the omitted base tail in GSF5 is bounded by
`2 integral_(|w|>R0)|w|^(-1-sigma)dw`, uniformly in the integer frequency.
Thus its symbol is `c_sigma |k|^sigma+O(1)` and remains strictly positive
for every nonzero integer k. This suffices for the finite-list Fourier
bootstrap: all selected shell multipliers are bounded in the tested
frequency, and finitely many Fourier shifts preserve polynomial decay.
The Fejer convolution/core argument also survives unchanged for the
truncated additive base plus a bounded finite-jump perturbation.

The new-shell fixed-frequency bound is still
`q_n(k)<=C k^2 n^(sigma-2)`. At a lifted frequency `k+l n`, division by
`n^sigma` makes the finite-cutoff base symbol tend to
`c_sigma |l|^sigma`, while each fixed old shell vanishes. The new shell
converges to the same multiplier `q(l)` as in IM. Therefore the conditional
microscopic law is the FULL-stable one-shell invariant law. The old
macroscopic marginal remains the invariant law of the old TRUNCATED cell
generator. These distinct roles are handled correctly in GSF.

The empty-list truncated base has Haar invariant law, so the first new
frequency may be chosen large enough to meet IM2's microscopic mean
condition. Subsequent finite first/second-moment conditions are precisely
the same as IM2. With the final N fixed before its frequency selections,
the estimates `H(E_N)<=2/(m^2 N)` and
`pi_N(E_N)>=1-36/(m^2 N)` follow with the stated constants. The positive
micro-bias m is unchanged. No uniform rate in the chosen frequencies is
required or asserted.

## A2. Actual common reset and physical scaling

The increment interval `[2pi,4pi)` lies inside the fixed cell cutoff and
outside every selected shell. Its constant subdensity
`a0(4pi)^(-1-sigma)` projects to a uniform DESTINATION on the velocity
circle, at rate `gamma=2pi a0(4pi)^(-1-sigma)`. Coupling this destination
and all subsequent noises proves the uniform total-variation estimate
from every initial circle law. Splitting off this finite channel does not
require the remainder to be even and does not alter the drift convention
of the unchanged full even row.

The physical scaling `ell=epsilon/R0` transforms the normalized row
exactly into the cell generator multiplied by
`epsilon^(sigma-2)ell^(-sigma)=R0^sigma epsilon^(-2)`.
Consequently the reset error is exponentially small on every fixed
positive time buffer. This uses a fixed smooth initial phase law only
through its velocity marginal; no N-dependent initial concentration or
phase-space stationarity is inserted.

The actual even bounded-jump velocity process is a square-integrable
martingale after subtracting its bounded initial velocity. Its expected
quadratic variation is at most `2Lambda T/(2-sigma)`. Localization and
the martingale isometry give the asserted uniform Doob bound. The common
velocity event therefore yields a common spatial box through the literal
transport identity `X_t=X_0+integral_0^t V_s ds`.

## A3. The prescribed observation diagonal and quantifiers

For each finite N, compact inner regularity gives a set `C_N` inside the
open set `E_N` with the stated mass and a strictly positive circular
distance `d_N` to its complement. No lower bound uniform in N is needed.

The hypothesis `h(epsilon)=o(epsilon^2)` implies both `h(epsilon)->0`
and `sqrt(h(epsilon))/ell->0`. AFTER the N-dependent frequency list and
buffer are fixed, epsilon may therefore be chosen to pay the reset
error, the observed velocity displacement `ell d_N`, and the spatial
Gaussian tail simultaneously. Taking it also smaller than the preceding
epsilon ensures a decreasing sequence. The upper amplitude a_+ controls
all Gaussian tails uniformly over the entire fixed interval
`[a_-,a_+]`; the correlation of the two copied coordinates is irrelevant
to the union bound.

The four errors in GSF15 are exactly the reset error, the actual velocity
maximum event, and the two Gaussian marginal tail events. The additional
`40/(m^2 N)` term is the retained invariant concentration loss. For large N
their sum is at most 1/2. Membership in the periodic observed velocity
set is justified by the INNER buffer, rather than by weak convergence of
measures on arbitrary moving Borel sets.

Counting periods in the fixed velocity interval gives its Lebesgue length
at most a fixed multiple of `H(E_N)`, including the two boundary periods.
Thus the full observed concentration sets lie in one fixed phase box and
have volume tending to zero. The argument is uniform in all the stated
times and amplitudes.

## A4. Consequences and exact non-consequences

Holder's inequality on the same concentration sets gives
`int rho^p >=2^(-p)|F_N|^(1-p)` for every fixed p>1. Integrating over any
fixed positive-length buffered time and amplitude rectangle gives the
claimed divergence. The CGL triangular domain contains such a rectangle
once h_N is sufficiently small. Uniform integrability also fails, so no
fixed superlinear Orlicz density bound can hold on this unrestricted
class at a prescribed observation floor `o(epsilon^2)`.

GSF18 is independently correct: conditional on the initial velocity v,
the entire future velocity path of these position-independent rows has a
law independent of the initial position. The spatial coordinate is then
a translation of that initial position. Multiplying its conditional
spatial density by the initial velocity marginal and integrating gives

    ||Law(X_t)||_infinity <= integral sup_x f0(x,v)dv.

The same bound holds after adding the independent spatial Gaussian
convolution. Therefore these examples explicitly do NOT supply a spatial
occupation obstruction. They demonstrate optimal ORDER of CGL's
squared-jump observation floor for phase-density control. They do not
determine its optimal numerical constant, extend the obstruction to
spatial-only information, or construct a bad bounded classical backward
solution for the exact repository target.

All these scope qualifications are retained in the audited note.
