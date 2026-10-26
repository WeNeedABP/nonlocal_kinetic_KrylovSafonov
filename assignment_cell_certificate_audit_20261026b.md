# Independent audit of the one-point product-cell certificate

CANDIDATE_VERSION:

- `assignment_cell_certificate_20261026b.py`: `8944a22fd0869dd4b47fa1d62fc19ce896d42775`.
- `unequal_mass_product_policy_20261026b.json`: `0184fe5ed1bd0e6632dfd7f0af8fd35185ba6a86`.
- `unequal_mass_product_policy_20261026b_certificate_z5p75.json`: `57373ccd1861899668055ec7715e04864f267f00`.
- `unequal_mass_assignment_diagnostics_20261026b.md`: `ce70f94bc2fcabb9c74261bb691067cc877d89f4`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:

The separate agent `/root/clock_hessian` read the complete script and
mathematical diagnostic, reconstructed UBA1--3 from
`unequal_mass_barycentric_assignment_20261026b.md`, inspected the frozen
input and output, and re-ran the full 6,000-rectangle certificate. It did
not originate this coupling, search, or certificate. The rerun used an
unchanged temporary copy of the input to preserve the frozen output.
No author's confidence or prior verdict was used as mathematical evidence.

SCOPE_CHECKED_AND_NOT_CHECKED:

Checked exact rational flow feasibility; interpretation of serialized
endpoints and coefficients; Decimal interval enclosure; the complete
curvature-extremum list; stable conditional moments; adaptive product
rectangle coverage; the one-point negative linearized action; and the
explicit positive exponent conversion. The exploratory optimization
results at other angles/contrasts were not certified by this review.
No global angular sign, all-contrast result, stopping/exit construction,
continuum policy verification, or target Holder theorem is covered.

VERDICT: NO_GAP_FOUND in the one-point certificate and its stated
positive-exponent consequence, with Decimal and Python arithmetic as
trusted numerical components. This is not formal verification.

## Exact flow and marginal reconstruction

For sigma=lambda=1, every positive cell [l,r] has exact mass
1/l-1/r. Reflection gives negative-cell masses. The frozen decimal
endpoints and coefficients were also parsed directly as Decimal and
compared with the script's float-to-string interpretation; every such
value agrees exactly for these files.

For each proposed positive flow, multiplying its exact decimal Fraction
by 10^12 and applying int rounds DOWN, since the flow is positive.
The cap by remaining exact row and column demand keeps both nonnegative.
Every subtraction is rational and subtracts the same amount from the
remaining total row and column masses. The northwest completion therefore
ends with zero demands. Independently summing the frozen output fractions
reproduced every row and column mass exactly, with total mass

    M=1279/32=39.96875.

The synchronous diagonal is omitted from the action because its relative
increment is exactly zero. Each off-diagonal product restriction has the
stated mass and marginals. Splitting product rectangles changes neither
its density factor nor its covered product measure. No unrecorded
unmatched noise remains at contrast one; all unused common noise is
synchronized. The finite annular marginal compensation terms cancel.

## Interval arithmetic and extrema

Each elementary arithmetic operation is rounded at precision 48 and
expanded by a neighboring Decimal on both sides. Taking extrema after
rounded products remains safe with this final one-neighbor expansion.
Division is used only with intervals excluding zero and has the correct
reciprocal endpoint order. Fraction conversion expands the rounded exact
rational quotient. The square operation includes zero when appropriate.
Clipping a computed variance interval to nonnegative values preserves its
true variance because that quantity is nonnegative.

The installed Decimal docstrings state correctly rounded HALF_EVEN
results for exp, ln, and sqrt. Expanding these returned values therefore
provides an enclosure, subject to trusting that implementation. No
floating-point quadrature value enters the certified interval.

For log(1+x^2), the derivative of its second derivative vanishes only at
0 and +-sqrt(3). For exp(-(x-c)^2/8), standardized u=(x-c)/2 gives
second derivative (u^2-1)exp(-u^2/2)/4 and extrema at u=0,+-sqrt(3).
The script includes all these points and both support endpoints, and
multiplies their interval values by the signed coefficients before taking
minima and maxima. Thus coefficient signs are handled correctly.

The interval-membership filter uses floats only for inclusion decisions.
It cannot discard a truly interior critical point: monotonicity of the
float conversion implies float(l)<=float(root)<=float(r), and the
critical root's enclosing interval has endpoints on its two sides.
Near-boundary rounding may include an extra point, which only widens
the curvature enclosure. Heap priorities likewise only choose refinement
order; they do not enter the mathematical bounds.

## Most fragile step reconstructed: product Taylor enclosure

For each refined rectangle, the script computes conditional barycenters
c_a,c_b and variances v_a,v_b for the density proportional to |w|^-2.
The positive-cell first moment is log(r/l)/m and its second moment is
(r-l)/m; reflection changes only the barycenter sign.

With independent U_a,U_b, set Z=z+U_a-U_b. Then
E Z=z+c_a-c_b and Var Z=v_a+v_b. If h^-<=g''<=h^+ on the full
receiving interval, Taylor's integral remainder gives

    g(E Z)-g(z)+(h^-/2)Var Z
       <=E[g(Z)-g(z)]
       <=g(E Z)-g(z)+(h^+/2)Var Z.

The interval operations enclose all terms, including negative curvature
and uncertain variance endpoints. Multiplying by the exact positive
rectangle mass and summing preserves the enclosure. Every bisection is
an exact rational partition of its parent rectangle. Stopping at the
6,000-box cap does not invalidate the final interval; it only prevents
claiming the requested width .01, which the diagnostic explicitly says
was not achieved.

## Independent reproduction

Command:

    python assignment_cell_certificate_20261026b.py <unchanged temporary input copy> --z 5.75 --tolerance .01 --max-boxes 6000

The rerun completed in 53.7423671860015 seconds. Every output field
except source pathname and elapsed time, including every repaired
rational flow and every full-precision interval endpoint, matched the
frozen certificate exactly. The saved record is
`assignment_cell_certificate_audit_reproduction_20261026b.json`.
The reconstructed generator interval is

    [-0.302201298496596025832156582382535407945616850831,
     -0.244377442421878226494572584176896745403339768779].

Thus its upper endpoint is strictly negative without relying on an
estimated quadrature error or on the optimization solver's margin.

## Positive exponent and convention

For F_alpha(Y,W)=Y^alpha exp(alpha g(W/sqrt(Y))) at Y=1,W=z,
direct differentiation gives normalized forward transport
z-z^2 g'(z)/2. The finite channel contributes
integral (exp(alpha Delta g)-1)/alpha dPi. This matches the script's
linearized expression in the limit alpha->0.

The exact serialized coefficient sum is 1126.1947860354736154. The
receiving support |w|,|w'|<=64 implies |Delta g|<2264; direct
80-digit evaluation of the stronger bound gives less than 2262.182.
For alpha=10^-10, exp(alpha*2264)<2. Taylor's integral remainder and
M<40 therefore give the normalized error bound

    alpha*40*2264^2=0.0205027840.

Adding this to the certified upper endpoint gives

    -0.223874658421878226494572584176896745403339768779 < -0.2238.

Thus the positive-exponent claim is valid at this same point. Replacing
W by -W in the cost changes the backward transport convention to the
forward convention, while the relative jump marks are reflected as
stated. The cost has degree 2alpha under (Y,W)->(r^2Y,rW).
Continuity of this fixed finite action indeed gives an unspecified open
angular neighborhood. Its size is neither computed nor claimed uniform.

## Issues and remaining obligations

No material issue was found in the frozen certified scope. The only
trust qualification is the stated numerical implementation and elementary
function library. The review does not promote the separate sampled
positive profiles to global certificates. The next proof obligation is
an actual angular covering, with interpolation/tail and residual-kernel
bounds, followed by the global positive-exponent and PDE interfaces.
