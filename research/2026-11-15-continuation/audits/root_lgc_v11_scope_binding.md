# Scope binding for the already audited velocity-carrier construction

Date: 2026-11-15 UTC. Reviewer: `/root`, a coauthor of LGC.
This is a narrow version/scope check, not an independent mathematical
audit of the construction.

Compared the complete diff between preserved LGC v1, blob
`3f658826f863d0fd3bb5edf7e52697e017274103`, and current LGC v1.1,
blob `ea1b7936b2d74108e6f540d9ba51bee3b8b55aae`:
`../notes/alternate_velocity_carriers_force_logarithmic_and_power_losses_in_dense_spatial_occupation.md`.
Only version/provenance text and the final SCH scope paragraph change.
Every equation, construction, estimate and hypothesis audited in
`spatial_audit_velocity_carrier_native_power_loss.md`, blob
`648dc4184364c80621abd9c8f92540b7d7311b19`, is unchanged.

The construction's only nonzero spatial frequencies are +N and -N;
the remaining carriers have spatial frequency zero. Taking SCH's
base frequency N and fixed balanced-digit cost one therefore puts
this entire family in SCH. Each physical mark has at most one
cosine, with Fourier total variation kappa<a_0. SCH allows arbitrary
velocity frequencies and arbitrarily many disjoint physical bands,
and its constants do not depend on the base spatial frequency.
These are the exact recovered scope conditions in SCH, blob
`58f34d7791c9500987326f5bbebd7ad78efa8765`, and its scope receipt
`4e98ac6583697589ba3ec3b466466f128e8263b2`.

Accordingly the power loss in this adjoint occupation example occurs
inside a class where the original classical Holder target is proved.
It limits the stronger auxiliary Sobolev estimate; it supplies no
negative evidence against that class's established Holder conclusion.
Dense arbitrary spatial-prefix words remain outside this observation.
