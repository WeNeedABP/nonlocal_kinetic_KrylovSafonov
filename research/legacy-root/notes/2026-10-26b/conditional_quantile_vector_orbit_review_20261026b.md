# Reconstruction review of vector cells and rank orbits

Reviewer: `/root/entropy_flux`, 2026-10-27.

Sources read in full:

- `all_dimensional_conditional_cell_transport_20261026b.md`, Git
  `f0e3a523a0e7a81d03ed7744e8564999a07ce376`.
- `conditional_quantile_orbit_selection_20261026b.md`, Git
  `ad4f28974b2f9e6671aa6821431772fd0f70977a`.

**NO_GAP_FOUND within their stated auxiliary scope.** I proposed the
vector-coordinate extension; this review checks the child's complete
derivation and does not claim independent provenance for that proposal.
The child proposed the separate orbit improvement.

For DQC, the successive unnormalized conditional densities lie between
`a_i V_j` and `A_i V_j`, so their normalized inverse-CDF envelopes use
the single ratio `A_i/a_i`, independently of the previously sampled
prefix. The triangular map is Borel and pushes uniform cube measure
to the actual conditional law by iterated conditioning. No density
differentiability or coordinate independence is needed.

The exact stable mass endpoints and the Lebesgue shape endpoints are
correctly separated. The conservative Lebesgue mass box is only an
outer approximation. The sharper stable mass box is fully attainable
by paired piecewise constant stable coefficients, without asserting
that its finite cost model equals the continuum minimax.

Every chosen cube-measure-preserving rank map retains both actual
conditional laws. Summing the finite flow recovers every original
marginal; independent signed extraction removes the same measure from
both coordinates, preserving relative compensation. Finite-u box
unions and the successive one-coordinate interpolation estimate provide
the stated geometric enclosures. Uncovered increments and all exterior
channels remain explicit obligations.

For CQO, reflection-invariant selection splits `[0,1]` into invariant
orbits and chooses either identity or reflection on each. The resulting
map is an involution preserving Lebesgue measure. Pairing finite
integration cells with their reflected cells therefore permits exactly
the minimum of the two paired sums. An odd central cell maps to itself
under either choice. The resulting matrix is no larger than either
global-orientation matrix and retains every actual conditional marginal.

The numerical orbit implementation makes the paired choice before
averaging, then takes its minimum with the already valid global and
rectangle matrices. Current values are floating diagnostics only. None
of these control-interface results supplies a global contracting cost
or a regularity theorem at a previously unresolved order.
