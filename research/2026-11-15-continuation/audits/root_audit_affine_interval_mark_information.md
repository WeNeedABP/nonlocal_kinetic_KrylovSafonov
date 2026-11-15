# Root audit of affine interval physical-mark information

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND at the uniform-interval-prior scope**.

Full source reviewed:
`../notes/alternate_affine_physical_mark_channels_have_bounded_interval_information.md`,
Git blob `2011a75477151d8fcb1a5dcc6a5e9a2e72af7667` (AMI v1).
Root proposed testing physical-mark information; the worker derived the
actual-mixture argument and its general conversion. This audit
reconstructs the frozen proof, without claiming independent discovery
of the research direction.

The normalized full stable increment gives a probability channel for
every nonzero eta. A nonconstant affine path has at most one zero, of
zero interval-prior mass. The constant nonzero path is handled separately.
All physical marks, including small and large tails, remain present.

For the endpoint trigonometric inequality, direct integration gives
1-m cos(theta+a), m=sin(a)/a. Its lower bound by c(1-cos theta) is
equivalent to the displayed disk inequality. For |a|<=1, the Taylor
bounds m<=1-a^2/7 and 1-m cos(a)<=2a^2/3 give the ratio at least3/28.
For |a|>=1, |m|<=6/7 gives the ratio at least13/196. Both exceed1/16;
a=0 is immediate. Thus the claimed constant works for all phases,
including arbitrarily large oscillations.

The one-sided interval of length half min(1,|eta|/|H|) lies inside the
unit sampling interval and keeps the vector norm at most3|eta|/2.
Integrating its nonnegative numerator with the endpoint inequality
proves the pointwise actual-mixture domination AMI6. Projection onto
H then bounds the inverse-distance moment by2^q/(1-q), uniformly
even when the projected zero lies outside the interval. Multiplying
this with the domination constant gives exactly AMI2. Taking the
logarithmic integral, or the limit of the moment estimate, gives the
stated Shannon bound. The right side tends to one as p decreases to
one; no fixed multiplicative loss was left outside its exponent.

Conditional Jensen on a physical partition proves the label bound,
with zero cells treated by continuity. Adding an independent fair sign
preserves it exactly. This is a probability-weighted, partition-invariant
quantity, unlike the raw labelled Lp norm ruled out in FAE.

The reference-to-mixture conversion is correct under its explicitly
normalized probability assumptions. For q=p-1, apply Holder under
the joint law pi(dt)P_t(dw) to L_t^q bar_L^(-q). The second factor has
expectation m{bar_L>0}<=1; the first becomes the reference moment of
order1/(1-q). This proves AMI9 with its order loss. A restriction to a
finite holding horizon is not automatically a normalized prior and
would require a separate treatment before using this version.

The geometric-age counterexample also checks out. The reciprocal
mark annuli are disjoint, each matching channel gives its own annulus
a fixed positive mass, and the other channel masses decay geometrically
by the two stable scaling exponents. Their mixture mass on each annulus
is O(1/J). Jensen on that event yields I_p>=c J^(p-1); the binary
relative entropy bound gives the logarithmic Shannon lower bound.
Replacing each atom by a sufficiently narrow interval of fixed relative
width preserves both estimates. Thus the failure for general correlated
age priors is substantive, even for absolutely continuous priors.

AMI proves the stated one-stage channel theorem and no more. It does
not bound a native correlated prefix prior, merge the spatial outputs
of all words, prove arbitrary-set absolute continuity, or close the
target Holder estimate. Those limitations are correctly retained.
