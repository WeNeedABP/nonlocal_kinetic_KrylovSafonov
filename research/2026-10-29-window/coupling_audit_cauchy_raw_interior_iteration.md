# Independent audit: the Cauchy raw logarithm and interior iteration

Date: 2026-10-30. Auditor: `/root/coupling`.
Result: **NO_GAP_FOUND in CRH3--5**. The exact classical coordinate
and receiving-cutoff interfaces are assigned to the separate binary
audit.

Audited complete source: `trace_cauchy_raw_reciprocal_interior_holder.md`,
Git blob `6625bcf793e63f5a8983f6f703e3dc962cf0ff08`.
The exact RMT and SCH sources were read in full in the immediately
preceding audits, at hashes
`1b87ba6ae74a1c561ddf2237eab22ac663c9e264` and
`58f34d7791c9500987326f5bbebd7ad78efa8765` respectively.

## 1. The comparison has the claimed logarithmic bound

At sigma=1 the reciprocal Jacobian factor is exactly one, so the
small-mark row difference is supported on the raw mismatch strips.
Their Cauchy masses are uniformly bounded, independently of the
shell scale, and their mark sizes are comparable to M_j^(-1).
The locally Holder receiving increment is bounded by
min(2A,H|z|^gamma). Thus its absolute comparison integral is bounded
by the geometric sum in CRH3.2. In particular no principal-value
cancellation is being used to assert convergence of that comparison.

For the part M_j<(H/A)^(1/gamma), the number of retained shells is
bounded by C_gamma[1+log(1+H/A)]. The lower cutoff M_j>=c/delta can
only reduce this count, up to a fixed endpoint constant. The remaining
geometric tail is bounded by C_gamma A. This is uniform in the
first lattice scale kappa. Marks outside the local Holder interval
cost C A/delta because both full Cauchy rows are bounded. These
estimates prove CRH3.1, including its scope for every individual
classical receiving function.

The source correctly distinguishes this absolutely defined logarithmic
comparison from either principal order-one operator on a merely
C^gamma function. Those principal operators are only used at their
given classical values.

## 2. The local SCH loss is polynomial with the stated exponent

Within a box gap delta, kinetic cylinders of radius c delta have
time and velocity widths c delta and spatial width (c delta)^2.
Their Galilean drifts are O(delta), since their velocity centers lie
in a fixed compact cone. A fixed sufficiently small c puts the full
cylinders inside the intermediate box.

Pairs at Euclidean distance at most c' delta^2 fit in an interior
output cylinder with an appropriate time placement. The kinetic
normalization has Euclidean operator norm at most C delta^(-2), so
SCH's gamma seminorm costs at most C delta^(-2gamma). Pairs farther
apart cost at most 2A/(c' delta^2)^gamma directly. As gamma<1, the
coarser bound C delta^(-2) used in CRH4.1 is valid. The source
normalization supplies a factor c delta, which can harmlessly be
discarded for this upper bound.

At the intermediate bases a velocity interval of radius c delta is
contained in the larger box. CRH3 can therefore use H(R), and its
outer mark term adds one power delta^(-1). This gives CRH4.2. The
normalization by F is legitimate because a log(1+x/a) is increasing
in a>0; for a=A/F<=1 it is bounded by log(1+x).

## 3. The nested-box absorption is complete

The elementary inequality log(1+x)<=eta x+log(1/eta), for
0<eta<=1, follows by maximizing its left side minus eta x.
Taking eta proportional to delta^3 gives the fixed contraction
theta H(R). The remaining delta^(-3)(1+|log delta|) is bounded by
C_theta delta^(-4). Thus CRH5.1 holds with constants independent
of the individual solution's classical seminorm.

The specified box gaps are 2^(-l-2), so their fourth-power losses
grow as a fixed constant times 2^(4l). With theta=2^(-6), the
iteration series converges. The residual theta^m H(r_m) tends to
zero because the function is classical on a neighborhood of the
outer compact box, hence H(r_m)<=H(2)<infinity for that individual
function. No uniform a priori value of H(2) is assumed.

After restoring F, finite covering and the smooth reciprocal map on
the fixed positive cone give the claimed compact-interior bound.
This check does not remove the original final-time margin: after
the swap that is a spatial boundary margin. It does not establish
a corresponding result for sigma>1 or the unrestricted target.
