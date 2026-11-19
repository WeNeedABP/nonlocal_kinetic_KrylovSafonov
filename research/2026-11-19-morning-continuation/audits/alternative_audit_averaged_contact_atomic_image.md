# Independent audit of the averaged-contact atomic-image calibration

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.
Target: CMA32, `notes/receiving_averaged_contact_atomic_image_calibration.md`.
Frozen target blob: `b853a87db15dc59d73026461741965133d0e380d`.
Result: **NO_GAP_FOUND** in the scoped auxiliary calibration.

The complete target was read. SCM32 was previously derived and checked
in full; its frozen source is `b4c68977385d1d6a635f03053c869feba41cf9d7`.
This audit checks the newly displayed construction directly and does
not independently certify all historical sources listed as provenance.

## 1. Fields, contacts, and all compatible offsets

The small-support even convolution of the triangular wave retains
its minimum at 0 and maximum at a. Near these points convolution is
of a convex absolute value or its negative, respectively; symmetry
places its minimum or maximum at the symmetry point. Away from their
small neighborhoods the original positive gap persists. The two
fields are therefore smooth, nonnegative, bounded, complementary,
and have the claimed exact zero unaveraged births.

Their uniform Lipschitz bound gives the global majorant
`C_a min(|w|,1)` for absolute second velocity differences. Its full
stable integral is finite precisely in the stated range `sigma<1`.
Transport is also uniformly bounded on the stated original source
box. Both source signs, and all exterior velocity values, are kept.

At a hard-cone well, expansion of the compatible positive quadratic
shows that its linear cross term is smaller than the cone slope on
a sufficiently small open center ball, uniformly in the fixed time
interval. This gives a strict local minimum at the well. Outside a
fixed neighborhood, positive quadratic distance gives a uniform
gap, excluding every remote periodic well as well. Uniform convergence
of the objectives and uniform compactness of their minimizing sets
then imply CMA6 for every minimizer policy.

The compatible translations form a compact family for a fixed compact
averaging support and time interval. They stay in the smaller center
ball once the averaging radius is fixed sufficiently small. Thus the
uniform original-contact collapse holds simultaneously for every
averaging offset. These are contacts of the translated center at their
actual original coordinates; no unlicensed inverse translation occurs.

## 2. Actual laws and the limiting occupation

The smoothed envelope is globally bounded and has uniformly bounded
phase derivatives, at the fixed smoothing radius and metric. Hence
the displayed regularized row differs from its midpoint by at most
`C min(|w|^(2-kappa),1)`. The complete unweighted square action is
finite when `4-2 kappa>sigma`, and the stated interval for kappa is
nonempty for every `sigma<1`.

The uniform upper and lower row bounds together with this deterministic
action bound justify the finite-time marked likelihood and its reverse.
The actual path laws are equivalent to the additive midpoint law;
the same even compensation convention leaves no unaccounted drift.
The additive integrated stable law has an integrable full-phase Fourier
transform at every positive time: the homogeneous exponent
`integral_0^t |eta+(t-s)xi|^sigma ds` is strictly positive away from
the origin. This proves the stated phase marginal absolute continuity
for this constructed class only. The uniform entropy bound also
persists to any retained path-law weak limit relative to the same
fixed additive reference.

The row-uniform maximal velocity estimate followed by the identity
`X'=V` gives a fixed positive probability of remaining inside each
center ball throughout a sufficiently short interval. The deterministic
initial flight is included. All corresponding original contacts remain
inside the original source box, so the same-law source certificate
applies on that event. Its averaged entrance is at most the squared
smoothing radius, while the unaveraged entrance is zero.

The restricted contact occupations have time densities bounded below
by one half, on the specified positive-time interval, and their spatial
supports converge uniformly to distinct original wells. Weak-star
compactness of their bounded time densities therefore yields the
atomic limits claimed in CMA11. Passing to such a limit does not
assert that the original contact map was atomic for a fixed smooth n.

## 3. Scope retained

The construction invalidates the proposed implication from full phase
center density and full-dimensional center averaging to absolute
continuity of the original contact image, even with bounded two-sided
source, full curvature, complementary fields, and zero unaveraged birth.
It does not furnish the native `alpha^(-1)` complementary height with
structural normalized source. Multiplying by that factor multiplies the
source and curvature bounds as well. The fields are uniformly Lipschitz
and provide no counterexample to the repository's target theorem.
