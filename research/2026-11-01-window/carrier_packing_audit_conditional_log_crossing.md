# Independent audit of the conditional logarithmic crossing cost

Date: 2026-11-02. Auditor: `/root/carrier_packing`.
Source: `lower_activity_conditional_log_crossing_potential.md`,
blob `12edc9974356ea9edf7e7d185ea01090dc97e31e`.
Result: **NO_GAP_FOUND** in CLP1--5.

The CPC estimate is uniform in the full incoming history and initial
state, and its iterative conditional proof applies after a stopping
source without a Markov assumption. Its natural spatial scale is
u^(1+1/sigma). Layer cake therefore gives a logarithmic, rather than
a power, loss for the negative logarithm right after the source.
That loss is integrable in ordinary time. The global upper row pays
the remaining positive sub-stable moments in the stated source cost.

The Gaussian-shifted and centered-stable logarithmic convolutions
are bounded below by log(|Y|+r)-C. Retaining that sharper bound at
the initial state, rather than replacing it by log|D|, is essential
when the source itself is a nonzero-speed crossing. For D!=0 the
spatial convolution width can be taken sufficiently small; for D=0
and Y!=0 the lower bound is uniform in that width. Both one-sided
odd interface traces obey the same estimate. The countable
regularization and localization scheme stated in CLP3 consequently
gives a legal conditional estimate with its exact source cost.

The outgoing crossing argument includes the initial right or left
visit according to its future side. Conditional Fatou as q decreases
to zero pays its unit weight. The optional near-origin proof uses
only the already established conditional initial/error/terminal
bounds. Finally conditional non-atomicity at every positive elapsed
time pays the ordinary annular compensation excluding jumps at the
fixed spatial level; together with polarity this removes tangencies.
No conditioning of a future crossing event inside a compensator is
used. The bound is correctly excluded at the joint-origin source,
and it does not identify the ordinary graph representative on the
crossing measure.
