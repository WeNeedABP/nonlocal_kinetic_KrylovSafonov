# Audit of the global homogeneous-profile degree floor

Date: 3 November 2026. Auditor: `/root/trace_geometry`.

Audited candidate: `copy_homogeneous_profile_positive_degree_floor.md`,
blob `bce0c588fe2736e07aa10a94633621902342516f`.

Verdict: **NO_GAP_FOUND in HPD2, HPD5 and HPD6**, with the centered
oscillation lemma HPD3--4 treated as the separately assigned interface
audited by `/root/entropy_gate`. I read the entire candidate, reconstructed
the angular reduction and compactness, and checked the primary parabolic
theorem directly. This receipt does not claim a solution of the original
kinetic regularity problem.

## 1. Primary theorem and its actual application

I opened Chang-Lara--Davila,
[*Regularity for solutions of non local parabolic equations*,
arXiv:1109.3247v2](https://arxiv.org/pdf/1109.3247), dated 16 May 2012.
Theorem 5.1 on printed pages 26--27 gives interior space/time Holder
control for the two extremal inequalities. Its right side contains a
local supremum norm, the supremum weighted-tail norm, and the forcing
bound. Definition 2.4 supplies left continuity in weighted L1; Section
2.3 supplies the `(2-sigma)` kernel convention. No row continuity or
translation invariance is required by Theorem 5.1.

For `a<=v<=b`, division by positive v embeds the resulting velocity
operators in the fixed class with bounds `lambda/b` and `Lambda/a`.
For `-b<=v<=-a`, the coordinate `tau=-x` gives the same positive time
orientation. Enlarging the source's ellipticity parameter, and absorbing
its convention for the centered second increment, contains either fixed
class. At fixed sigma this changes only constants. The usual interior
equivalence of two-sided first-order viscosity tests and parabolic
one-sided tests permits this use on cylinders strictly away from v=0.

The normalized homogeneous profiles have uniform growth exponent
`bar_gamma<sigma` and uniform bounds for x in compact intervals. Their
weighted L1 tails are therefore bounded uniformly. Ordinary continuity
and dominated convergence give the required weighted-L1 time continuity
for each profile; no uniform modulus of that tail continuity is used.
Thus HPD2 really does control the angular endpoints `x=0, v!=0`.

## 2. Angular equation and the compactness interface

Write `k=1+sigma`. On x>0 the homogeneous form is

    U(x,v)=x^(gamma/k) F(v/x^(1/k)).

At x=1 its kinetic derivative is

    v partial_x U=(gamma z F-z^2 F')/k.

The velocity operator rescales with the same homogeneous power as this
derivative. Hence the exact profile inequalities are

    M^-F+(z^2/k)F' <= (gamma/k)z F
                     <=M^+F+(z^2/k)F'.

Simultaneously reflecting x and v preserves `v partial_x` and the even
velocity class, so the identical formula holds for the negative
half-plane profile `F_-(z)=U(-1,-z)`. There is no sign reversal missing
from HPD9.

A local touching test for F lifts to
`x^(gamma/k) phi(v/x^(1/k))`; it touches U on the corresponding angular
neighborhood, and the x=1 nonlocal receiving values coincide with those
of the profile test. Strictification in x does not change the first-order
derivative at contact. This establishes the profile inequalities without
assuming that F is differentiable.

The only points of the compact max-gauge sphere with v=0 are `(1,0)`
and `(-1,0)`. Near either, the sphere lies on the corresponding x=+/-1
face, so the centered modulus from HPD4 is exactly what is needed.
HPD2 covers every other point. A finite cover then gives uniform
equicontinuity on the entire sphere.

After uniform convergence on the sphere and gamma decreasing to zero,
homogeneity gives locally uniform convergence on the punctured plane.
The limit is continuous there, degree zero, has supremum absolute value
one, and retains both weak signs. At nonzero contact points, small-mark
tests and large-mark tails pass through the extremal inequalities.
When x=0, the sole receiving mark hitting the origin has zero Lebesgue
measure; a common bounded majorant near that mark permits dominated
convergence even when nearby contacts have x nonzero. At infinity the
common `bar_gamma<sigma` bound supplies an integrable majorant. No
compactness of a chosen measurable row is asserted or needed.

## 3. Degree-zero rigidity

The degree-zero limit has a genuine global maximum because its angular
sphere is compact. At a maximum a constant upper test has zero kinetic
derivative, and every centered increment of the patched profile is
nonpositive. The positive lower row then forces equality on the receiving
fiber outside every sufficiently small patch. Sending the patch radius
to zero and using continuity gives the whole nonzero fiber.

If that fiber has x nonzero, homogeneity fills the corresponding entire
open half-plane. Continuity at `(0,1)` and `(0,-1)` gives the maximal
value on both velocity axes. If the original maximizing fiber has x=0,
the axes are already filled directly.

Both angular profiles therefore tend to the same maximum at both ends
of the real line. A nonconstant one has a strict global minimum at a
finite angular point. Its constant lower test has zero drift, while the
lower extremal is strictly positive because the profile has strictly
larger receiving values on a set of positive measure. This contradicts
the lower inequality at degree zero. Both profiles are constant.

The surviving weak signs force that constant to be zero, contrary to
the retained supremum-absolute-value normalization. This proves the
positive-degree exclusion once the separate HPD3--4 interface is paid.

## 4. Scope retained

The argument requires exact global stationary kinetic homogeneity,
continuity on the entire punctured scalar phase plane, fixed full stable
ellipticity, and sign change. It excludes vanishing positive degrees in
that class. It neither imposes homogeneity on a general sharp failure
profile nor proves general angular compactness in higher dimensions.
No equation at the kinetic origin, arbitrary Borel receiving trace,
or unresolved communication identity is inferred.

## 5. Centered interface independently paid

After this reconstruction, `/root/entropy_gate` completed its independent
audit of HPD3--4, including the one-scale patched maximum, the nested
tail iteration, and the favorable quadratic-drift rescaling. Its receipt
is `entropy_audit_homogeneous_positive_degree_floor.md`, blob
`2b2fc935cb1a7d72705aae8b744bc655ffd80ea4`, with verdict
**NO_GAP_FOUND** at the same candidate blob. Thus the only interface
delegated in the present receipt has a separate completed audit. The
two receipts together cover the entire stated auxiliary theorem.

## 6. Provenance correction acknowledged

The candidate's mathematical HPD1--6 are unchanged in the later blob
`181e5251f4d9ec5830596c950295f8a30ade25ca`. Its new provenance appendix
correctly acknowledges the stronger inherited classical stationary
theorems ST (`../../stationary_holder.md`,
`6284deb73f74ef832b40ac7e9d3773ce692776c7`) and planar PSH
(`../2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`,
`ca515cb48068f2035f7e33d02cae35c98bcd2384`). I read both in full after
the initial HPD audit. Their fixed-set crossing/coarea argument already
supplies the stated classical stationary Holder scope. HPD is a direct
patched-viscosity homogeneous-profile argument; this receipt does not
advertise it as a new general stationary exclusion or transfer ST to
the unrestricted time-dependent target.
