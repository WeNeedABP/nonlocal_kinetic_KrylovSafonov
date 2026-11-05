# Independent recovery audit of conditional cell controls

Date: 2026-10-27. Reviewer: `/root/recover_numeric/audit_conditional_cells`.
The reviewer is separate from the proposing authors and read the complete
three sources below, together with their existing reconstruction reviews.
This review reconstructs their mathematical interfaces; it does not certify
floating arithmetic or supply a global negative generator.

Frozen sources (Git blob hashes):

- `conditional_bin_quantile_transport_20261026b.md`:
  `85c2329e97d1683578fa4c34095ac354dd0ef8f9`.
- `all_dimensional_conditional_cell_transport_20261026b.md`:
  `f0e3a523a0e7a81d03ed7744e8564999a07ce376`.
- `conditional_quantile_orbit_selection_20261026b.md`:
  `ad4f28974b2f9e6671aa6821431772fd0f70977a`.

**Verdict: NO_GAP_FOUND in the stated finite-control scope.**

## Scalar quantiles and exact marginal accounting

At a conditional quantile T with F(T)=uM, the initial and complementary
mass inequalities give the four bounds in CBQ1.2. Minimizing the maximum
of the two lower affine bounds gives the intersection
M=aA mu/[au+A(1-u)]; maximizing the minimum of the upper bounds gives
the other displayed intersection. Both lie in the allowed mass interval.
Their bang-bang densities attain the bounds pointwise. No simultaneous
attainment in u is used in any coupling argument.

For the negative signed bin the increasing reference inverse is
-(r^(-sigma)+sigma t)^(-1/sigma). Consequently reflection reverses
rank: Q_-(u)=-Q_+(1-u). The reversed-rank union interval over [s,t]
has lower endpoint L_i(s)-R_j(1-s) and upper endpoint
R_i(t)-L_j(1-t), as written. It encloses the entire integration cell,
so finite-u sums need no additional quadrature assumption. A numerical
interval maximum and its arithmetic still need independent enclosure.

Every block uses the same actual conditional law for its row and
column, regardless of which admissible rank map is chosen in that
block. Row and column flow sums therefore restore the actual marginal
measures exactly. Different modes in blocks sharing a row cause no
inconsistency. The affine gauge cancels only after the complete
original even finite marginals are assembled; that is precisely the
scope used in the source.

## Partial synchronization

If the chosen diagonal amount is z_i, subtraction is of the SAME
stable submeasure (z_i/mu_i)nu from both coordinates. Its coefficient
c_i is at most theta a. The residual normalized-law ratio is at most
(A-theta a)/[(1-theta)a], since (A-c)/(a-c) increases in c.
Rescaling by (1-theta)a/(a-c_i) proves the fixed shape envelope even
though its upper constant does not bound every unnormalized residual.
The finite mass box remains the original [a mu_i,A mu_i]; its dual
penalty is the fixed capacity theta a mu_i, not the adaptive-capacity
three-choice formula. Independent signed removals need not preserve
each residual's evenness, but their relative first moments and relative
coordinate-truncated first moments remain equal. Adding back the
diagonal measures restores both original even marginals.

## Vector conditional maps

Integrating the actual density over the remaining coordinates puts
each unnormalized one-coordinate conditional density between a V_j
and A V_j. The factor V_j cancels in its density ratio. Thus the
conditional quantile envelope uses A/a at every prefix, rather than
a power of that ratio. The conditional CDF is strictly increasing
and continuous because a>0; its inverse is jointly Borel by its strict
sublevel characterization. Iterated conditioning then proves that the
triangular map pushes the uniform cube to the actual joint conditional
law, without assuming independent physical coordinates.

For stable rectangular cells the conservative Lebesgue shape bounds
and exact stable mass endpoints are correctly kept separate. The
conservative mass box need not be attainable by original kernels;
optimizing over it nevertheless gives a valid upper model. The exact
stable mass box is attainable through constant stable coefficients on
each antipodal cell pair. This attainability does not assert that the
upper-cost matrix realizes the continuum optimal action.

Cube-preserving rank maps retain both actual conditional laws. For
coordinate permutations/reflections their images of integration boxes
are explicit boxes, so the union enclosures are valid. Successive
one-coordinate interpolation gives M sum(h_j^2)/8: positivity of each
interpolation operator preserves previously accumulated upper errors.
Uncovered increments and all exterior channels remain explicit costs.

## Rank orbit selection

The choice between identity and reflection is constant on each orbit
{u,1-u}. Its identity set and complement are reflection invariant,
so the resulting map is a measure-preserving involution. Selecting by
the smaller sum of two upper costs is legitimate because each of the
two complete orbit maps has that upper bound. There is no exchange of
a supremum with a minimum. The finite formula pairs reflected rank
cells before taking the minimum, retaining both conditional marginals.
The odd middle cell is invariant under either map and can be treated
separately. The sign of the costs is retained throughout.

These results strengthen an available family of finite original-kernel
controls in every dimension. They do not establish a globally contracting
cost, pay its exterior terms, or prove the unrestricted Holder target.
