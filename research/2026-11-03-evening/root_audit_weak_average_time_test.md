# Independent audit of the weak velocity-average upper-bound test

Date: 2026-11-04. Auditor: `/root`.

**Verdict:** WAI's identities, full-tail bounds, and stated limitations are correct. They isolate unpaid terms; they do not establish an upper bound for the faithful proxy's fixed-amplitude crossings.

Complete source read:

`counter_weak_average_time_derivative_test.md`, final Git blob
`0f2c79bdc9c7b69d0d3a92c39ac95963a585e73e`.

The earlier version `2a9897210e1b33d4bab3f0ada3f0e39c9b210f05` was read first. The final revision only makes explicit that the product `psi k` is zero off the velocity cutoff's support. The AHB1--3 source was separately read at
`../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
`1f03dfed40ed048469ae409ca9921d6bc36be82c`.

Integrating the actual classical equation against the fixed compact smooth velocity weight gives the exact flux identity. Its sign under the ancient reflection convention is correct. Bounded amplitude of the averaged flux does not bound its spatial variation, so that term cannot be removed from a temporal-variation estimate.

At each finite mark cutoff, the adjoint changes of variables produce the second difference of `psi(v)k(v,w)`, not `k(v,w)` times the second difference of psi. The zero extension of that product ensures that no coefficient outside the equation's source-velocity region is used. When k is independent of v, the fixed-test adjoint bound follows from the near `|w|^2||psi''||_1` estimate and the complete far stable mass. For arbitrary source-velocity dependence, the product difference has no corresponding integrable near-zero bound from mere boundedness of k.

AHB's two-anchor range estimate gives an `O(alpha)` compact clipping error. At true far receiving velocities its logarithmic/power growth is uniformly integrable for `alpha<=sigma/4`. Thus the far part of the weak collision average is paid on fixed compact source sets, without extending exterior data by zero or assuming exterior continuity.

The scalar-activity cosine calibration correctly makes the instantaneous averaged collision action diverge while the field amplitude vanishes. Its forcing would be unbounded if kept stationary, so it is only an operator calibration. The separate RVB source supplies the actual bounded-forcing ordinary-BV example and does not furnish a fixed-threshold counterexample.

The smooth clipping formula includes the exact nonlocal Taylor remainder with the right sign. Its quadratic estimate follows from bounded `Phi''`; the far square increments are integrable in the stated sharp-alpha range. The original actual Tanaka budget does not pay a newly introduced Lebesgue velocity average of that remainder.

Finally, AHB1.4's full raw-curvature bound is on the TSC law's actual phase occupation. WAI13 asks for a Lebesgue `dt dx psi(v)dv` integral. Full support, time-erased spatial domination, and receiving-value fidelity do not identify those measures or control a receiving source's small-mark curvature. The surviving source-velocity-correlated action and spatial flux derivative are therefore genuine unclosed terms. No impossibility of a better, profile-sensitive estimate is inferred.
