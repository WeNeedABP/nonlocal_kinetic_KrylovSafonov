# Fresh audit of full-domain extension of bounded monotone data

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Frozen source: `counterexample_probe_monotone_extension.md`, blob
`0d2f854e744e43189b65de0c450f30972e6515b7`.
Conclusion: **NO_GAP_FOUND in MEX1--2.**
The full-velocity arbitrary-carrier conclusion follows from the separately
audited actual-law theorem MGE. No range-preserving projection extension
or geometry of a general singular carrier is included in this audit.

## MAE1. Finite feasibility and compactness

For bounded prescribed pairs (x,a), the outer identity graph is compatible
because its cross product is at least |y|^2-(B+C)|y|-BC, which is positive
at and beyond the stated radius 2(B+C+1). A union of a chain of monotone
relations is monotone, so the algebraic maximal extension exists.

For a proposed new base x, the correct inequalities are
u.(x-y_i)>=v_i.(x-y_i). If nonnegative Farkas coefficients have
sum alpha_i(x-y_i)=0 and positive sum S, the stated weighted double sum
equals exactly sum alpha_i v_i.(x-y_i). Pairwise monotonicity makes it
nonpositive, ruling out finite infeasibility with the required sign.
The zero-S case is trivial.

At every x, the outer pairs x+/-r e_i lie in the preassigned identity
graph when r>|x|+R0. Their inequalities give precisely
x_i-r<=u_i<=x_i+r. Every finite subfamily including these guards is
feasible. The finite-intersection property for closed halfspaces inside
this compact cube therefore supplies a solution to ALL constraints.
Maximality puts that pair into the relation. This is the essential
full-domain argument; finite feasibility alone would not suffice.

## MAE2. The Borel finite selector

A limit of graph pairs is monotonically related to the whole relation,
so maximality makes the graph closed. Each fiber is the intersection of
its defining closed halfspaces, hence closed convex and nonempty. The
same outer guards bound all fiber values uniformly on each bounded
base set. Consequently the minimum squared norm and the distance from
any fixed rational vector to the fiber are lower semicontinuous: along
a sequence of bases, minimizing values have locally bounded convergent
subsequences, and graph closedness gives the needed liminf inequality.

Both quantities are Borel. The first rational vector simultaneously
within 1/n of the fiber and with squared norm below the minimum plus
1/n exists by rational density and is a Borel selection. Its cluster
points lie in the fiber and minimize norm. Strict convexity of squared
norm on the convex fiber makes that minimizer unique, so the rational
selections converge pointwise to a Borel selector. Overwriting it on
the original Borel domain by the original Borel data preserves Borel
measurability and monotonicity because all retained pairs lie in the
same relation.

## MAE3. Actual-law implication and measurability in time

Truncating both x and b(x) makes a=b+Lx, or a=-b+Lx for the opposite
sign, bounded monotone data. The preceding extension and subtraction
of Lx give exactly the full-domain one-sided inequality needed by MGE.
Countably many bounded pieces cover the original finite graph. Thus
its terminal probability is zero in every velocity dimension.

The construction is performed after freezing each deterministic time.
No assertion that an arbitrary family of maximal extensions or Borel
selectors is jointly measurable in time is used. Tonelli is applied
only to the ORIGINAL jointly Borel graph event after its frozen-time
probability has been shown to vanish. The countable-piece extension
and the declared limitation for projection-valued ranges are correct.
