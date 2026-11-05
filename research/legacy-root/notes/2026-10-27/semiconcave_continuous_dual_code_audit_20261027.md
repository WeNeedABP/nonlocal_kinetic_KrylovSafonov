# Scoped audit of the semiconcave dual prototypes

Date: 2026-10-27.

**CANDIDATE_VERSION:**

- `semiconcave_paired_dual_probe_20261026b.py`, frozen
  `45a0e244a85fef0c3d26d97e3acb2b3fa980cef2`.
- `semiconcave_continuous_dual_probe_20261026b.py`, frozen
  `ccf24fafc785116257517f9601c8357627e14dff`.
- Imported helper `spline_profile_tools_20261026b.py`, inspected at
  `46d27784b1b9600abd5399dc34e4fe41f4b2f8d3`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Direct code and mathematical review
by `/root/entropy_flux/boundary_injection_audit`, with supporting inspection
by its full-history child `exit_timechange_check`. Both complete probe
sources and the profile helper were inspected. The reviewer independently
reconstructed the indexing, constraints, objective and moment formulae.
The child also ran limited read-only moment and branch sanity checks;
these did not certify floating arithmetic or solver results. No solver
run was started by the reviewer. No source edits were made.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Encoding of the finite outer models
justified in `continuous_dual_semiconcave_envelope_20261027.md`, frozen
`92fc84f215ed56ddb7e2d2b3126a144b91ac4ef0`. The supplied profile must have
the stated smoothness and valid global derivative bounds, with
`0<sigma<2`, positive ordered annulus endpoints, and `0<a<=A` for the
derived coefficient box. No interval-arithmetic certificate, global
generator sign, exterior-channel budget, or target theorem was checked.

**VERDICT: NO_GAP_FOUND** in the repaired finite-model encoding, within
the explicitly diagnostic and conditional scope above.

**ISSUES:** An earlier implementation divided the mean formula by
`1-sigma` without a sigma=1 branch. This was reported and repaired by
the parent. Both frozen sources listed above now use the exact logarithmic
branch at sigma=1. The recorded sigma=1.5 computations were unaffected.
The supporting child's first final message mistakenly associated the
old defect with the repaired hash; it subsequently re-read the frozen
expressions, evaluated the sigma=1 branch, and corrected that report.
No unresolved encoding defect was found. Floating computations remain
uncertified, as the scripts' output status explicitly states.

## Variables and signed constraints

For n positive bins the paired model has 14n variables:

    4n individual signed potentials;
    2n grouped supergradients;
    2n endpoint maxima;
    4n binary branch indicators;
    n baseline hypographs;
    n bin objective variables.

The offsets, bounds and integrality slice agree with this layout. The
signed node order is positive means followed by negative means, and
each population is grouped with its reflected sign. Row null caps are
H(x), column null caps are H(-y). The matrix uses exactly H(x-y).
The diagonal entries therefore retain zero-cost common transport.

The grouped supergradient inequalities have the correct orientation.
The additional row

    -Phi_i + p_i m_i <= H2 m_i^2

is valid: it is the global quadratic-support inequality at r=0, where
the grouped potential is zero. The full-interval transform construction
in CDE2 justifies this extra anchor. Omitting individual nodal Lipschitz
difference constraints only enlarges the outer set; it is not a defect.

## Endpoint maxima and exact baseline

For an endpoint let q_l,q_r be the two affine quadratic-support values,
with their valid computed lower bounds ql_l,ql_r, and let
U=max(upper_l,upper_r,0). The constraints are equivalent to

    z=max(q_l,q_r,0).

Indeed z is at least each of these three values. If both binaries are
zero, z<=0. If the left binary is one, the row with
`M_l=U-ql_l` forces z<=q_l; the right case is identical. The sum of
the binaries is at most one. These M constants bound the entire
needed difference U-q on the indicated branch. Negative endpoint
values and ties cause no omission.

The stable means and second moments are

    mu=(b^(-sigma)-c^(-sigma))/sigma,
    mean=[(c^(1-sigma)-b^(1-sigma))/(1-sigma)]/mu,
    variance=[(c^(2-sigma)-b^(2-sigma))/(2-sigma)]/mu-mean^2,

with mean=log(c/b)/mu at sigma=1. The code's scaling of endpoints,
means and masses preserves these identities. Its baseline variable is
bounded above by both zero and

    Phi_i+Psi_i+2 H2 variance_i.

This is exactly the reference integral of the sum of the two quadratic
supports divided by bin mass; the linear terms vanish at the reference
mean. It is not a substitution of an actual unknown-kernel barycenter.

The endpoint weights are nonnegative, sum to one, and reproduce the
reference mean. They are used only for the convex excess maximum in
the paired model. The naive model instead uses the valid chord of each
whole support function, including its larger quadratic baseline. Its
binary positive-part constraints have the correct signs and enforce
the exact positive part even when an entire endpoint interval has
one sign.

## Caps, derivative refinement and maximization direction

From exact diagonal feasibility, Phi+Psi<=0. Together with the null
caps Phi,Psi<=C this gives the paired cap

    2a min(C,0)+(A-a)max(C,0).

The code applies this cap to each bin objective, with a separate
hypograph for its tangent/chord bound. Maximization therefore selects
the minimum of two valid upper bounds. Negative cap values remain
negative; they are not discarded.

The paired script correctly distinguishes its two curvature uses.
The refined one-sided upper bound on g'' is used for semiconcavity.
The bin-maximum interpolation error uses the independent absolute
bound `P.H2`, since the second derivative of
`g(W+r)+g(W-r)-2g(W)` has absolute value at most `2 P.H2`.
Replacing this latter constant by only the refined upper curvature
would not be justified.

The refined derivative calculation has the intended conditional form.
Inside a grid covering the spline support, `P.H2` controls the first-
derivative interpolation error and `P.H3` controls the second-derivative
interpolation error. Outside that region the baseline is exactly
`m log|x|`: its second derivative is nonpositive and its first derivative
is bounded by m/radius. The separately displayed tail derivative bounds
cover the tail correction. This reasoning presupposes that the helper's
global H1,H2,H3 estimates and profile representation are valid; floating
grid evaluation is not a rigorous enclosure of those estimates.

Finally the solver minimizes the negative sum of the bin variables.
Negating its incumbent gives a lower bound on the finite maximization
value; negating its minimization dual bound gives the floating solver's
reported upper bound. The code labels these separately and calls the
output a non-certificate. A timeout incumbent alone supplies no upper
certificate. Because the nodal feasible set is outer, an incumbent is
not necessarily even a lower bound on the true continuous robust value.

The inspection found no need for another computational sweep. The
prototype remains an analytic-interface diagnostic; all published
numerical signs would require verified coefficient, moment, profile,
maximum and solver enclosures before being used in a proof.

Only this separate audit file was created. The probe sources, formal
note, shared status files and profile helper were not edited or pushed
by the reviewer.
