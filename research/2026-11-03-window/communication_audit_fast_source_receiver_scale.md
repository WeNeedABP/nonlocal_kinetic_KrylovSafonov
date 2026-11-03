# Independent audit of the fast-source receiver-scale tradeoff

Date: 2026-11-03. Auditor: /root/communication.
Audited FRT: pairing_fast_source_receiver_scale_tradeoff.md,
blob 5b6b3f21e252c76d986815aa85f7d3db095c2408.
Verdict: NO_GAP_FOUND. This diagnoses direct source composition only;
it deliberately makes no claim about full feedback endpoint overlap.

## FRA1. Exact rate and one-source overlap

FRT was read completely. For nu Gamma_r<=Lambda |w|^(-1-sigma),
taking |w| up to r gives nu<=2Lambda r^-sigma. For the below-half-lower
floor construction this becomes nu r^sigma<=lambda, with the equality
used by NIB. No missing volume or factor of two was found.

The common mass of two scalar uniform intervals of length 2r whose
centers differ by a is their intersection length divided by 2r:

    overlap=(1-a/(2r))_+.

Thus a fixed positive direct overlap at a fixed gap forces a nonshrinking
radius, hence a bounded rate. The all-block success probability is
exactly (1-exp(-nu T/N))^N and is at most (C/N)^N under that receiver
constraint. It cannot have NIB's near-identity likelihood.

FRT's use of the fixed-K velocity clearance is only in GCR's actual
opposite-color fidelity scope. Increasing K supplies no upper bound
on an actual gap and does not create a common receiver.

## FRA2. Current mass and actual martingale increments

The uniform-ball hinge mass r^2/6 and unmarked boundary variation r/2
follow by direct integration of the triangle. For N designated first
sources their EXPECTED/source-current total mass is N r_N^2/6. This
vanishes since sigma<2 and r_N^sigma=lambda T/(Nq). The distinct boundary
condition a>sigma-1 for q=N^a is correctly retained.

Using every actual original tiny-channel event changes the expected count
to T nu, giving total hinge mass lambda T r_N^(2-sigma)/6. The bounded
likelihood transfers this positive functional directly. It is not
legitimate to retain only the current-mass estimate and discard the
boundary; FRT does not do so.

Under Q_N each first-source mark remains uniform and conditionally
centered at its actual first-event time. Its cumulative increment is
therefore a genuine martingale with expected bracket N r_N^2/3.
Doob gives the displayed factor four. For the whole channel, original-P
Doob followed by Q_N<=2P gives the asserted bound without any questionable
projected-filtration claim. Integration in physical time introduces
exactly the stated T^2 factor in the squared direct position bound.

## FRA3. Multiscale and receiver consequence

For an actual even selected jump intensity supported in |w|<=epsilon,

    integral w^2 j_tot(t,w)dw
        <=2Lambda epsilon^(2-sigma)/(2-sigma).

The compensated selected increment sum is square integrable, with this
pathwise predictable-bracket bound. This remains valid for a countable
collection of genuine disjoint thinnings. Doob and a bounded path
likelihood give FRT14 uniformly in the number of scales. The statement
does not count one physical jump repeatedly as separate increments.

For disjoint stages, q_j>=1 and the rate bound imply
r_j^sigma<=C t_j/q_j. Summing
r_j^2<=epsilon^(2-sigma)r_j^sigma gives FRT15. No logarithmic number of
stages is lost.

Finally, any common submeasure of Law(u0+Y0) and Law(u1+Y1) can be split
at the midpoint of u0,u1. One half is paid by the appropriate one-sided
tail of each marginal. Chebyshev yields

    common mass<=4(E|Y0|^2+E|Y1|^2)/|u1-u0|^2.

No cross-law coupling or independence of the Y_i is needed. The resulting
FRT17 bound is correct for these DIRECT source outputs.

## FRA4. Scope relative to the fixed broad-channel construction

The full kinetic process still retains its residual original marks.
Removing the direct small-source increment and evaluating the old
feedback row on a changed path is not justified by FRT14. A small path
perturbation also does not transfer a fixed Borel label; SRS/STS are
explicit warnings. FRT states both limitations correctly.

A separate NONSHRINKING original ball channel can coexist with NIB's
tiny one using disjoint original coins. That is the construction in BRC,
communication_fixed_broad_source_hybrid_component.md,
blob cc600e45c342a75c06c1314c8650d6048aba6cec. It uses a fixed finite
broad rate and does not condition every short block to contain a broad
event. Thus it does not violate FRT1--17. Its remaining problem is spatial
matching and a favorable horizontal-current mechanism, not recovery of
a broad receiver from the tiny channel's vanishing quadratic budget.

Primary frozen dependencies checked in this window: NIB
04b48a7b0b0181166032b649127b8db50910bbad; HGT
038f85d9f5412a958d99e8f9310c53f8ec7eed3c; BVW
66125a0cf98f6a1cb2d527af75f5b072eef5fa71. FRT's clearance invocation
retains GCR's stated original-label/stopping hypotheses.
