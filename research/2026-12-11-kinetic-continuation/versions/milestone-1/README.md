# Nonlocal kinetic Krylov–Safonov research

**Open in general. December 2026 continuation.** The [exact target](docs/research/TARGET.md)
asks for a uniform interior Euclidean Hölder estimate for bounded classical
kinetic solutions with arbitrary measurable, increment-even stable velocity
kernels. See [checkpoint](checkpoint.md) for the original text and active
clock, [summary](SUMMARY.md) for versions and [December proofs and reviews](research/2026-12-11-kinetic-continuation/SOURCE_INDEX.md).

## New small-order theorem

Put `σ = 2s` and `θ = λ/Λ`. For **every dimension** and **σ ≤ c_d θ**,
the stated estimate holds for the full kernel class. This improves the
earlier quadratic range in dimensions at least two. The exponent in this
proof is existential. The [earlier result ledger](docs/research/RESULTS.md)
retains quantitative exponents, the full class sufficiently near order two,
small contrast, and separate structured cases.

- [KOC39](research/2026-12-11-kinetic-continuation/notes/kinetic_occupation_compactness.md) bounds
  the joint mass at kinetic scales and proves spatial compactness by
  averaging the free-transport frequencies.
- [PPD39](research/2026-12-11-kinetic-continuation/notes/positive_pair_duhamel_linear_sector.md)
  applies the positive test to two independent copies before Fourier
  restriction. This removes the logarithm in KOC39's first version.
- [BFO39](research/2026-12-11-kinetic-continuation/notes/broad_flight_original_holder.md)
  uses one broad jump and short subsequent flights to show all spatial
  limits have positive density almost everywhere. A classical blowup
  with vanishing jump energy would force two of them to be disjoint.

## Remaining problem

The scale sum in PPD39 needs small σ/θ. On the [November optimization
route](research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md), [NRT39](research/2026-12-11-kinetic-continuation/notes/natural_scale_finite_receiver_transfer.md)
now controls the full stable receiving term on arbitrary finite priors,
including shifted responses. The coefficient is finite at the natural
scale for k≥1/p. The independent moving covariance and true material
or killing costs must still be controlled on the same history.
The November microscopic obstructions lack the original macroscopic
birth and supply no classical counterexample.

## Complete candidate under review

The [frozen audit packet](research/2026-12-11-kinetic-continuation/audit_packet.md) combines two
multiscale jump laws, a rate-weighted decoder and the smooth common-row
transfer. It proposes a counterexample in dimension 64 at s=1/20000
and one fixed large contrast. Check the simultaneous losses across
all scales, the finite list of possible disturbances, and the full
classical realization. The candidate is awaiting whole-proof review.
