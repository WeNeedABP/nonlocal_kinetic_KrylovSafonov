# Independent audit of AXP28 v1

Date: 2026-11-17 UTC. Auditor: `/root/product_current`.
Source: `notes/material_sublinear_homogeneous_axis_slope_obstruction.md`,
blob `d2b63c38f929294a022c6f6bd3346d2e36fe522f`.

**Verdict: NO_GAP_FOUND in the stated elementary lemma and fixed-padding
diagnostic.** No restriction on nonhomogeneous reference constructions or
degree-one entropies follows from this result.

A finite nonnegative concave function on the entire nonnegative cone is
coordinatewise nondecreasing: a negative one-coordinate secant slope
would force negative values at a sufficiently distant point by concavity.
If the homogeneous function is nonzero, this monotonicity and scaling
make its diagonal value positive. Consequently
`F(t,1)>=F(t,t)=t^p F(1,1)` for `0<t<=1`, and the same holds with the
coordinates interchanged. Dividing by t proves the infinite inward
slope when p<1. The zero boundary value and concavity also establish
existence of the extended one-sided derivative. The example
`min(x,y)^p` is concave because the outer power is increasing and
concave, so the stated exponent is sharp.

For the explicit baseline-subtracted padding, direct differentiation
of `[A(x+y)^2+xy]^(p/2)-A^(p/2)(x+y)^p` at x=0 cancels its two
terms proportional to `p A^(p/2)` and leaves exactly
`(p/2) A^(p/2-1) y^(p-1)`. The expansion is smooth near every
nonzero axis point. Differentiating `C x y^(p-1)` twice in y gives
the positive leading entry `C(p-1)(p-2)x y^(p-3)` for 0<p<1.
Its first y derivative is negative there. Either observation independently
contradicts the asserted global concavity, as the source states.

The whole-cone nonnegativity and concavity hypotheses are essential;
the proof does not silently extend a statement posed only on a bounded
simplex. The source explicitly requires the whole cone and correctly
keeps its conclusion within that scope.
