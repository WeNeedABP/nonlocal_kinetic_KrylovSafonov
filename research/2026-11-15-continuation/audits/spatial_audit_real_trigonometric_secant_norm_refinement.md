# Independent audit: real-trigonometric secant norm refinement

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Status: **CHECKED / NO_GAP_FOUND in the stated norm-only scope.**

This review is independent of the SGN derivation and code authorship.
The note discloses an earlier independent reconstruction of the zero-count
argument by /root/independent_route; the present reviewer checked that
argument directly and also checked the implementation and saved outputs.

## Exact versions

- SGN v1, `../notes/lag_real_trigonometric_secant_grid_norm_and_exact_certificate_refinement.md`:
  `ae093948b34438caf65b9796033b22d4035c1495`.
- Refiner, `../code/lag_real_trigonometric_secant_norm_refinement.py`:
  `2d5a06ad9ebef40a4152141d080f9c02ce18b5f9`.
- Frequency-2 refinement,
  `../results/lag_local_support_root_frequency2_secant_norm_refinement.json`:
  `a6b2a425e256fcfb2ecd3474dd4aa6df5f525db4`.
- Frequency-8/order-3 refinement,
  `../results/lag_piecewise_space_f8_order3_secant_norm_refinement.json`:
  `207de3461f2548771a007830b6cbae95ac3a842d`.
- Saved self-test, `../results/lag_secant_norm_self_test.json`:
  `d8b3247d628aa42b25cd1aeb0d8a7d17d3df6014`.

The refiner's SHA-256 is
`096b2f307c52cd8e19cf5355c7892aa8360443f1c2ad348ecef639e0be5a6002`.
The reused interval/Fourier backend's SHA-256 is
`a42bc3c313717248139e1cfea7b3cecf603de27ac9e481c3e2b2a5eadedba717`.

## Mathematical checks

1. For a real trigonometric polynomial of degree at most n, the
   normalized maximum comparison with
   `sec(n phi) cos(n(theta-phi))`, phi<0, gives strict alternating
   signs at the comparison extrema. In the exceptional extremal
   interval, q(0)=0 and q'(0)=-n tan(n phi)>0, together with q(delta)<0
   and the positive right endpoint, force three distinct interior
   zeros. The other 2n-1 intervals supply distinct additional zeros.
   The resulting 2n+2 zeros contradict degree at most 2n after
   multiplication by exp(i n theta). The comparison is nonzero
   because its amplitude exceeds the polynomial's normalized norm.
   The endpoint cases and n=0 are handled separately. Thus the
   claimed cosine lower bound, reflection, nearest-node argument,
   and `sec(pi n/N)` factor are valid.

2. Applying the real one-dimensional inequality successively to
   each tensor coordinate gives exactly the product of secants.
   Exact conjugate symmetry of every Fourier control is needed and
   is checked. Taking the maximum over all Bernstein control
   polynomials bounds every physical time, since each piece is a
   convex combination of its controls. No temporal sampling claim
   is substituted for that convexity argument.

3. The result is a supremum bound on the complete periodic phase
   domain and therefore also on all receiving velocities for the
   periodic profiles. It does not alter the underlying source
   calculation, the pointwise oscillation lower bound, or the target
   equation. The calibrated tensor factor is approximately
   1.03956612989658, compared with the earlier 64/49 factor.

## Implementation and observed verification

The code was read in full. Targeted reads of the reused backend verify
that `phase(r).re` encloses cos(pi r), with outward dyadic sine/cosine
bounds. Thus the exact factor computed from the positive lower cosine
endpoints is an upper bound for the product of secants. The final
scaled-integer multiplication uses an upward integer ceiling. Taking
the minimum with the previously certified norm preserves an upper
bound. Exact rational division by that norm plus the unchanged source
upper bound gives the claimed normalized oscillation lower bound.

`exact_series` checks all conjugate Fourier pairs and rejects duplicate
indices. Piecewise inputs are checked for complete [0,1] coverage,
exact adjacency, matching values, and matching first physical-time
derivatives. The actual Fourier degrees and all time controls are
counted. The parent certificate must bind the exact input bytes and
the same arithmetic precision, and its recorded grid degrees must
cover those actual degrees. When the parent supplies its control-count
field, that count must agree. The two reviewed parent certificates do
supply the count. The optional omission of that field would rely on
the explicitly assumed audited-parent scope; this wrapper does not
independently reconstruct a missing grid-coverage certificate.

At the observed review time, the following executions succeeded without
modifying frozen artifacts:

- The supplied self-test passed at 96 bits, including the sharp
  translated tensor-cosine enclosure, constant degree, invalid
  Nyquist/negative-degree rejection, and comparison with 64/49.
- Both named saved refinements were recomputed in memory from their
  exact bound input and parent bytes. **Every field returned by
  `refine` matched the corresponding saved field exactly**, including
  integer bounds, rational secant factor, and normalized lower bound.
  Both stored refiner/backend SHA-256 bindings also matched.
- An input-byte hash mismatch, an incorrect full control count, and
  a nonreal exact Fourier control were each rejected.

The reproduced normalized oscillation lower bounds are respectively
`0.912254451859598216954784` and
`0.0399825574116960507314805`. These are finite-profile calibrations,
not continuum counterexamples. The large order-3 source cost is retained.

## Scope and remaining premises

This audit validates SGN's self-contained norm inequality and its exact
norm-only implementation, conditional on the already audited parent
grid maximum and complete source bound. It does **not** re-evaluate
the parent source leaves or grid, nor does the refiner claim to do so.
Their exact bytes remain bound in each refinement. Later refinements,
including the separately named order-5 result, are outside this
version-specific review. No general target resolution follows.
