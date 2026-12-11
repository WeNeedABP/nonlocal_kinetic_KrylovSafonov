# Nonlocal kinetic Krylov–Safonov research

**DISPROVED in general · 11 December 2026.** The [original problem](docs/research/TARGET.md)
asks whether every bounded classical solution for a measurable,
increment-even stable kernel satisfies a uniform interior Euclidean
Hölder estimate. At **d = 64, s = 1/20000** and one fixed pair of
ellipticity constants, no positive exponent works.

Read the [nine-page proof](research/2026-12-11-kinetic-continuation/proof/counterexample.pdf)
or [LaTeX source](research/2026-12-11-kinetic-continuation/proof/counterexample.tex).
The [checkpoint](checkpoint.md) preserves the verbatim target, scope
and clock. The [December index](research/2026-12-11-kinetic-continuation/SOURCE_INDEX.md)
and [full summary](SUMMARY.md) give source hashes and prior work.

## How the counterexample works

Two nearby initial positions carry different labels. At many scales
pairs of symmetric velocity pulses steer both a position forecast
and velocity close to shifted lattices. One recent jump can disturb
many scales. Sections 4–5 show that a finite list of its possible
increments and ages suffices to recover the correct label with error
decaying faster than the extra jump rate grows.

Section 6 chooses one smooth excess multiplier per stage and compares
one classical backward solution on both auxiliary paths. The stable
background includes the full velocity exterior. The resulting solutions
lie in [0,1], have zero source and differ by at least 1/2 at equal
interior times and velocities while the spatial distance tends to zero.
The same sequence rules out every uniform modulus for this tuple.

## Verification and scope

The [resolution audit](research/2026-12-11-kinetic-continuation/audits/root_resolution.md)
links two reviews of the [three-part proof](research/2026-12-11-kinetic-continuation/audit_packet.md)
and two of the [standalone version](research/2026-12-11-kinetic-continuation/audit_packet_standalone.md).
All are written AI reviews. No gap was found. External peer review and
formal verification have not been performed. The next useful check is
an independent reconstruction of the jump accounting in §§4–5 and
the stopped comparison in §6. No target proof obligation remains.

## Restricted positive results and earlier routes

- For **2s ≤ c_d λ/Λ** the estimate does hold in every dimension.
  [KOC39](research/2026-12-11-kinetic-continuation/notes/kinetic_occupation_compactness.md),
  [PPD39](research/2026-12-11-kinetic-continuation/notes/positive_pair_duhamel_linear_sector.md)
  and [BFO39](research/2026-12-11-kinetic-continuation/notes/broad_flight_original_holder.md)
  combine spatial compactness with overlap. The absorption requires
  small order relative to contrast. See also the [earlier ledger](docs/research/RESULTS.md).
- [NRT39](research/2026-12-11-kinetic-continuation/notes/natural_scale_finite_receiver_transfer.md)
  controls finite stable receiving shifts on the November variational
  route. The independent time-dependent covariance cost remains open
  there. Earlier microscopic obstructions lacked the prescribed starting
  configuration. Neither route is used in the disproof.

The [November status](docs/research/CURRENT_STATE.md), dated catalogs and
[earlier checkpoints](research/2026-12-11-kinetic-continuation/provenance/milestone_1.json)
describe historical stages. The positive range outside the proved
sectors and the minimum dimension for failure remain separate questions.
