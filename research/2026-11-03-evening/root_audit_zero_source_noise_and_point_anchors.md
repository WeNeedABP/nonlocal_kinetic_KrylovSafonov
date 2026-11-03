# Independent scope checks: zero-source noise and focal point anchors

Date: 3 November 2026. Auditor: /root.
Disposition: NO_GAP_FOUND for the two explicitly scoped auxiliary results.
These are independent reconstructions, not formal verification. Neither
result is a counterexample to the exact classical-solution target.

## ZCN: exact zero-source profile and finite-band disagreement

Source: counter_zero_source_color_noise_calibration.md,
Git blob 15e6f81b6b0b5dbfa8aa97955250926c12120c98.

The common row is a constant stable baseline plus a smooth-in-position
bounded finite-band perturbation. Its Poisson proposal construction is
valid. For every fixed epsilon the perturbation is bounded on each
bounded-derivative C^m class; its constants can depend on epsilon. The
additive kinetic evolution preserves those classes on finite time
intervals, with only bounded powers of time in its derivative formulas.
The time-ordered Duhamel simplex factors give convergence with each fixed
phase derivative. Time differentiation is local in velocity, as correctly
stated. Thus f(t)=P_t F is an actual bounded classical h=0 solution.

The transport signs agree: P has generator L-v.D_x, so f_t+v.D_x f=Lf;
f(T-s,X_s,V_s) is a martingale when X'=-V. Starting with zero velocity,
the upper stable maximal bound at threshold R/T gives probability at
most C T^(1+sigma) R^(-sigma). Outside that event the position stays in
its constant initial-color core. The two fidelity errors and the complete
profile jump energies are therefore bounded as claimed. Bounded
martingale isometry is sufficient; no altered future profile is used.

Before the actual core exit the two finite-band marginal brackets have
rates lambda I_(epsilon,a) and Lambda I_(epsilon,a). Positivity of the
predictable two-martingale covariance matrix gives cross rate at most
sqrt(lambda Lambda) I_(epsilon,a), irrespective of the coupling of other
marks. Hence the difference of THESE band martingales has the asserted
positive bracket lower bound. This is not a lower bound obtained by
discarding negative covariance of a full untruncated velocity difference.
The occupation-time lower bound and epsilon<a/2 make it order T.

The geometry is deliberately outside the target normalization: T tends
to the initial boundary with fixed separated cores. After kinetic
rescaling their separation diverges. The conclusion only rules out a
structural linear payment of this band mismatch by color energy under
the stated weaker local premises, even when h is exactly zero.

## FTA: genuine point-source disintegration

Source: comm_focal_terminal_two_anchor_variant.md,
Git blob e06423689cfd62957a611f9708dca55c7cb13c87.
Inputs: the separately audited RLO and FTS versions cited in that source.

The common good deterministic Q is selected before conditioning on the
initial source. Projecting a state-row martingale law onto its canonical
path filtration preserves its martingale identities. A countable dense
smooth test family, rational time pairs and countably many bounded past
cylinder tests then give one full-measure set of initial values where
all disintegrated identities hold. The generator is uniformly bounded
in the bounded C2 norm, while the compensated test paths are cadlag;
these facts extend the tests and times. Conservativity, the terminal
carrier and absence of a Q jump each pass as probability-one path events.
No Markov selection or strong Markov theorem has been assumed.

For each fixed a in (0,2pi), the intersection of E0, E1-a and (0,2pi-a)
has full measure in that nonempty interval. The conditional point laws
therefore exist at y and y+a under the SAME khat. The focal transform
with initial V=0 gives exactly X0=y and y+a and the same physical row,
independent of the choice of a. FTS's already checked terminal argument
still applies. Translating both spatial paths by -y gives the advertised
unit-separated pair when a=1 and translates both row and null carriers
together.

This excludes a universal fixed-time spatial-overlap statement for ALL
compatible full-stable laws even from deterministic separated anchors.
It does not equip those laws with one shared classical solution whose
tag remains nearly binary, nor with the ancient sharp normalization.
It therefore does not invalidate a communication theorem that genuinely
uses that additional common-profile structure.
