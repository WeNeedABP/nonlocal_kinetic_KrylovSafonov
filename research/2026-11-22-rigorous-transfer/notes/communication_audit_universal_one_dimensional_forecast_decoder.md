# Independent audit of the universal one-dimensional forecast-decoder floor

Date: 22 November 2026. Reviewer: `/root/original_communication`.
Candidate: UFD35-common,
`challenge_all_common_forecast_decoders_one_dimensional.md`, exact
`85634ed7b9690c8805bb935abae125333233007e`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope**.

I read and reconstructed the full argument. The two translated initial
positions give the exact offset translation from the outset, so FMT35's
preliminary probability-one-half event is unnecessary. Synchronous
rounding preserves that translation up to the first unmatched selected
jump because the two offset-corrected forecasts have identical fractional
parts.

The positive stable channel [W,2W] is finite. On the event that it has
exactly one jump in the chosen union of complete interior mesh cells,
rotation of its conditional uniform time within its own cell preserves
the entire marked channel law. That event is itself invariant under the
rotation. Conditioning on the entire remainder and all rounding uniforms
does not change this statement. Consequently each resulting stable
driver has the correct original marginal and remains independent of its
own rounding uniforms. The compensation convention is explicitly retained
in the common remainder. No co-adapted coupling is claimed.

On the no-wrap event the earlier and later selected jumps have the exact
time difference d/w. The phase differences vanish after the second jump
and persist at zero until the next pre-reset state. This last pre-reset
point is essential: the following externally labelled reset would in
general separate the phases again. The meeting cell lies strictly inside
the reset list, and the shared remainder has no jump exactly at that
deterministic endpoint almost surely. The stated probability bound
kappa exp(-kappa)/8 follows from the cell-union length at least 1/4 and
no-wrap probability at least 1/2.

The added common decoder uniforms are independent of the full coupled
comparison experiment. Each common-decoder path equals its comparison
path until its first wrong offset. If neither has erred before the
meeting, their pre-reset state, index and decoder coin are equal, so
their chosen offsets are equal. One must therefore be wrong. This
establishes the coupling event inclusion for arbitrary Borel randomized
full-phase decoders, without a continuity, periodicity or joint-generator
assumption.

The quadratic reset variance remains at most r^2/4 for every chosen
offset, including failure branches. Orthogonality and Doob give the
displayed variance bounds without requiring a second moment of the
stable driver. The fixed positive error floor only needs r tending to
zero and a sufficiently fine mesh; the optional r=Delta^a, a>1/2, pays
the additional variance limit at every 0<sigma<2.

The physical-stop caveat is correct: an actual source exit before the
meeting must be paid, and no positive stopped meeting probability is
asserted for free. The result concerns ever selecting the wrong one of
two externally specified literal lattice offsets. It proves neither full
terminal-law mixing nor a theorem for all barycentric/contact kernels.
No repair is requested.
