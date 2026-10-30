# Independent audit of the blurred occupation dimension floor

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Status: **NO_GAP_FOUND**.

Source read in full: `scalar_blurred_occupation_dimension_floor.md`,
frozen blob `4ff02c55490fdd5249181753947f3d4834c1003f` (NBD).
I previously independently audited its NGB input, blob
`4c9f15064d9f5327c4c54b5ef6d42d48163d9508`, and additionally fetched
and read the full inherited ATF source, blob
`83261773228dd5619a720576bc5ec6c7261f8c29`, for the provenance
comparison. PTC was read in full during the NGB audit.

## ABD1. Dyadic mass and conditional local dimension

For the stopped occupation, NGB supplies at least one q>1 with

    int f_r^q <=C r^(-a(q-1)),   a=2d/(1+sigma).

On a cube of side r, the Gaussian kernel between any two points of
that cube is at least c_d r^(-d). Integrating its q-th power over
the cube gives the asserted lower bound in terms of nu_t(Q)^q.
Summing disjoint cubes yields the time-integrated dyadic mass bound
with exponent (d-a)(q-1). Enlarged threefold cubes consist of a
bounded number of neighboring cubes and have bounded overlap;
convexity therefore preserves this estimate with a fixed factor.

For the bad set nu_t(B(x,r_n))>r_n^s, the cube bound gives

    mu(E_n)<=C r_n^((D-s)(q-1)),  D=d-a.

The exponent is strictly positive for each s<D. Borel--Cantelli
applies to the finite measure dt nu_t without requiring any
independence. It supplies eventual dyadic local bounds at almost
every occupied point, and monotonicity gives all sufficiently small
radii. Countable intersection in s followed by Fubini gives a
full-measure set of times independent of any subsequently selected
Hausdorff-null spatial set.

The countable uniform-constant decomposition is necessary and valid.
Restricting nu_t to one such good set gives a Frostman bound even
for balls centered outside that set, by recentering at an
intersecting good point and doubling the radius. Covers then show
that each restriction annihilates H^s-null sets. This proves the
stated strict dimension floor, not a uniform Frostman constant for
the full time slice and not an endpoint H^D assertion.

## ABD2. Time dimension and localization

The good sets can be chosen jointly measurable using the probability
kernel nu_t and rational radii. On each one, the same spatial
constant and radius threshold apply at every occupied point.
For a spacetime ball of radius r, the time interval has length at
most 2r and each spatial section lies in a radius-r ball. At each
time an intersecting good point gives the scalar bound C r^s;
no measurable selection of that point is required. Integrating
therefore gives C r^(s+1), proving the spacetime floor 1+D by
countable exhaustion.

Velocity exits retain their actual overshoot in the complete PWI
current. A conservative cadlag path is bounded on every fixed
compact interval, including when it has finitely many arbitrary
receiving resets. Thus the increasing velocity-bound stops exhaust
the occupation before the terminal endpoint. Countably many stops
and initial-time margins preserve the common full-measure time set.
Their constants may grow; the dimension exponent does not.

## ABD3. Scope and inheritance

The exponent D=d(sigma-1)/(sigma+1) is independent of ellipticity
contrast because any fixed positive q-1 suffices for the dyadic
summation; the constants and the available q still depend on that
contrast. The statement is nontrivial only for sigma>1. It improves
the inherited ATF/PTC small structural exponent only where its
numerical value is larger. It does not replace their different
terminal-projection or moving-slab conclusions.

Since D<d, singular carriers and disjoint colored carriers of larger
dimension remain possible. No density, covariance nondegeneracy,
graph modulus, same-clock overlap or unrestricted Holder estimate
has been inferred. The explicit observation-scale loss in NGB
remains present throughout the proof.
