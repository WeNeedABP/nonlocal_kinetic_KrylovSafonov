# Independent audit of the Galilean Besov/crossing diagnostic

Date: 2026-10-30. Reviewer: /root/fixed_cutoff.
Reviewed source: `current_galilean_besov_crossing_counterdiagnostic.md`
(GBC), exact blob `3635c87ad0b594585a959dcb2dd2dc1cfce34938`.
Result: NO_GAP_FOUND in the explicit free-law diagnostic. It is not
an actual full-stable process and does not refute a theorem using
conditional stable production or the positive receiving source.

## GCA1. Cantor laws, support, and the exact bit

The base-16 two-digit Cantor probability has the stated uniform
1/4 interval concentration. Its countable rational translates with
weights 2^(-n) preserve that concentration, have every finite moment
because |q_n|<=n, and have full support because the shifts are dense
and every sufficiently small Cantor neighborhood of zero has positive
mass. Their carrier is a null F-sigma set of dimension 1/4.

For a fixed positive-velocity path (a,v), the crossing-time map
(b,w)->(b-a)/(v-w) has denominator at least two. On each compact
shifted Cantor product it is Lipschitz. The 4^n squares of side
16^(-n) give the product dimension upper bound 1/2, sufficient to
show that the image is time-null. Therefore the tag-one spacetime
carrier is Borel, contains every tag-one path, and is visited for
zero Lebesgue time by every tag-zero path. This is an exact
occupation-readable bit despite full spatial support.

Conditioning on a reference velocity, the crossing time has no atom
because the reference position law has none. Its countable product
carrier is null, while full support of the reference position makes
every open time interval have positive probability. The conditional
cross-rank is consequently continuous, strictly monotone, and singular
BV. A strictly positive path weight preserves equivalence of the
crossing-time laws and hence all three properties.

## GCA2. Clocks and normal currents

The opposite velocities lie in disjoint intervals separated by two,
under any coupling. Every position difference is affine in time with
slope at least two. Changing variables in the normalized Gaussian
kernel gives the pointwise clock bounds 1/2 and 1, uniformly in its
width, with no expectation or concentration estimate required.
The free currents have bounded velocity and finite time mass, so
their row divergences are the ordinary finite endpoint measures.

## GCA3. The strengthened BWT-type norm estimate

The cutoff current differs from the original weighted occupation by
at most C||a||_1 r^(1/4), uniformly in the Galilean slope and every
bounded future weight. A future weight is a bounded function of the
fixed initial path parameters (or may be replaced by its conditional
expectation given those parameters), so it is constant in the time
integration. Integration by parts gives derivative variation
C|Da|/r with the zero-extension endpoint convention. No generator
term is present because V is constant.

The one-dimensional BV-measure argument then gives a density, the
TV translation bound with exponent theta/(1+theta), and the weak-
L^(1+theta) estimate. Both are stronger than the corresponding BWT
conclusions at the same theta and any sigma>0. The added adapted-FV
weight term is bounded by C r^(-1)||a||_infinity E TV(B), exactly as
claimed. Uniformity in future H does not change any of these bounds.

The diagnostic therefore verifies simultaneously the norm outputs,
unconditional positive-power velocity concentration, full spatial
support, finite normal currents, and uniformly bounded opposite-pair
clocks while retaining a singular crossing rank. It explicitly fails
the conditional restarted PTC premise, has no jumps, and has no fresh
full-density source. Those distinctions are essential and are clearly
preserved in the source.
