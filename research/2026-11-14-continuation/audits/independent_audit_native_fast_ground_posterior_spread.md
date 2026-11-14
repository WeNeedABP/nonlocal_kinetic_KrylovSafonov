# Independent audit of native fast-ground posterior spread

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Verdict: **PASS at the stated positive-blur native scope**.

Exact source:
`notes/native_fast_ground_preserves_posterior_velocity_spread.md`,
FGP v1, blob `3902f9d13064fc96e82a8d493ba1ed3606bb388b`.

The auditor contributed intermediate calculations during development,
as disclosed in FGP9. This is a separate reconstruction of the complete
saved proof and its interfaces, not a claim of independent idea origin.

## 1. The exact small natural law

The ground ratio is bounded above and below on physical marks of size
at most one, and differs from one by `O(|w|)`. The natural drift in
FGP2 is exactly the finite compensator change associated with that
ratio. Removing the ratio by jump Girsanov therefore leaves the even
small-jump law with zero symmetric-truncation drift. It would be wrong
to retain an additional drift estimate after this cancellation.

All finite likelihood moments follow from the quadratic bound on
`beta^r-1-r(beta-1)` and the finite integral of `|w|^2 nu(dw)` over
small marks. The inverse likelihood has the same property because
the ratio stays in a fixed positive compact interval. Localization
therefore gives true finite-horizon changes of measure.

The truncated PTC completion is valid. Add an independent symmetric
compound Poisson process with the full lower stable row on `|w|>1`.
The sum has a full adapted even stable-comparable row, even though its
small coefficient can retain the latent original small process. On
the independent no-added-jump event, the two terminal velocities
coincide. This yields the asserted multiplicative comparison of slab
probabilities. Conditional PTC and likelihood Holder then give one
structural positive uncolored exponent. No native fidelity error is
passed through that Holder inequality.

## 2. Full tails and normalized cutoffs

The large natural rate is uniformly bounded because both factors in
`g*l` have the same integrable tail order `d+sigma`. The two-set split
in FGP8 covers all velocities. Together with the paired small action,
it also proves the bounded original ground potential `L_q g/g`.

For FGP13, use physical marks `w=rho z`. At normalized marks below R,
the even part has the product-kernel second difference bounded by
`C R^(-2)|z|^2 k`; the ratio error has first-difference bound
`C rho R^(-1)|z|^2 k`. Their radial integrals are at most
`C R^(-sigma)k`, since `rho R<=1`. Between R and one the finite
rate and bounded shifts pay the estimate. Beyond one, the actual
small-natural ratio is still bounded and the full stable incoming
kernel convolution is bounded by k, uniformly in the bounded scalar
ballistic coefficient, including when it vanishes. All physical marks
still present in the small law are retained in these majorants.

The initial cutoff product is zero. Conditional Dynkin plus the uncut
kernel Gronwall estimate therefore gives the weighted bad-increment
bound of FGP14. No first velocity moment is used.

## 3. The receiving density and arbitrarily young cohorts

For each fixed perpendicular velocity coordinate, the receiving
support `|u-v|>1` is the complement of an interval. From each supported
line point, moving in the direction away from the projection of v
keeps an entire segment of length rho in that support. Along this
segment the ground ratio, the distance power, and the stable likelihood
each vary by a fixed factor. This proves the line-density maximum
bound by `C/rho` times its line integral. Integration over a slab and
the perpendicular coordinate proves FGP17. The rough actual q is
only a bounded positive tilt and causes no regularity assumption.

For a young cohort, terminal membership in an epsilon-rho slab and
velocity displacement less than Rrho imply that the receiver belongs
to the enlarged slab. The conditional kernel upper estimate can be
applied separately for each receiver; the weighted increment cutoff
pays the complement. The common kernel lower estimate supplies the
denominator. Thus FGP18 is an actual receiving-law estimate, not a
bound for a substituted receiver.

Old cohorts use only their last `u_* h` interval. Balancing
`epsilon^beta u_*^(-beta/sigma)` against
`u_*^(1/(1+sigma))` gives exactly

    eta=beta sigma/[sigma+beta(1+sigma)].

The extra old-cohort error `u_*` is smaller than the displayed young
error, and the PTC radius condition holds. The same constant therefore
covers all ages, including ages tending to zero.

## 4. Last-event chronology and endpoint-ground transfer

The last-event formula `P=S+int P J S` is in the correct order:
the full actual law is retained before the last large event, its
literal receiving channel is J, and only the subsequent small law is
killed at the bounded large-event hazard. This is an equality of
positive measures for the finite-rate interlacing. It does not treat
the last-event time as a stopping time. The killing multiplier is
between `exp(-K)` and one on the retained interval, so it preserves
the relative posterior comparisons by a structural constant.

The ground-transform normalization in FGP22 is correct. Starting the
natural law from `g mu/a_0` and multiplying by `a_0` cancels its initial
ground factor. The resulting original endpoint-ground path measure
differs only by `exp(int V_g)`, bounded above and below on the fixed
horizon. Positive mixing of actual source and immutable-label fibers
born before the required buffer is legitimate. This transfer preserves
the existing linear native error power.

## 5. Consequences and boundaries

The posterior slab bound is pointwise in the output. Its fractional
pair energy, bounded dispersion, and output-power-weighted forms
therefore follow exactly as in SPV. A finite covariance still needs
a moment hypothesis; the source correctly makes no blanket second-
moment claim in dimension one at `sigma<=1/2`.

The observation blur and its natural scale remain present. Neither
an instantaneous source value nor a field evaluated at the spatially
blurred output is identified with a native actual value. Arbitrary
future selection, unbounded hazard killing, and unbounded terminal
tilts remain outside the result. No target resolution or closing
signed-prefix estimate is inferred by this audit.
