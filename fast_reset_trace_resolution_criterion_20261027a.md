# A precise qualitative fast-reset trace criterion for the unrestricted target

Date: 2026-10-27. Author: `/root`.
Status: complete conditional assembly of the audited LSP, FGR, FRF and FMCa
results. The trace premise below is OPEN. No unrestricted Holder theorem
or admissible counterexample is asserted.

Sources read in full for this assembly:
`limiting_spatial_label_partition_20261027a.md`,
`finite_gaussian_reset_equivalence_20261027a.md`,
`fast_reset_actual_random_flight_coupling_20261027a.md`, and
`fast_reset_martingale_cancellation_20261027a.md`.
Their separate reconstruction files are retained. The exact target is
`launch_message.txt`, with its unchanged marker copy in `checkpoint.md`.

## FRTC1. The law to which the premise applies

Fix one parameter tuple in the exact target and put sigma=2s. If that
estimate fails, LSP constructs an ACTUAL conservative predictable kinetic
law P, with X'=V, no continuous velocity martingale, zero symmetric-
truncation drift, and an increment-even original velocity jump compensator
between positive structural stable bounds. It also constructs a nontrivial
immutable initial binary tag I and one Borel chi(t,x) satisfying

    I=chi(t,X_t), dt tensor P-almost everywhere.

The two initial tag masses are positive, the initial positions lie in one
compact set, and the initial velocity law has a fixed positive moment.
These are part of LSP's compact full-annulus launch, not assumptions about
an arbitrary phase density or a Markov projection. Restrict to a fixed
finite horizon [0,T] and choose any positive observation interval [t0,T].

For EACH finite q>=1, use exactly FGR's equivalent change of law to add
receiving-velocity resets with deterministic compensator

    q gamma_q(u)du dt,     gamma_q=N(0,q Id).

Call this law Q_q. Its original predictable stable component remains in
place, and its joint initial tagged law is unchanged. The same chi remains
exact under Q_q. The resets are actual events, not fictitious convolution
of an evolved velocity prior. The total auxiliary generator is not claimed
to belong to the original increment-even target class.

Let U be uniform on [t0,T] and G a standard spatial Gaussian, both independent
of the path and of each other. Define the Gaussian-observed binary risk

    R_q(r)=E_(Q_q) Var(I | U,X_U+rG),       r>0.

This is an observation functional, not a claim that the ACTUAL unsmoothed
position has a density. Physical time U is observed exactly.

## FRTC2. The open premise needs no structural rate or uniform exponent

The following qualitative statement for the particular LSP law would be
sufficient to exclude it:

    There exist kappa in (0,1) and q_n increasing to infinity such that
                   R_(q_n)(q_n^(-kappa)) ->0.            (TRACE)

Both kappa and the sequence may depend on this one law P and its chi.
No convergence rate is required. There is NO need here for a bound
uniform over every admissible process, every Borel partition, or every
fixed parameter tuple. Proving (TRACE) for every possible LSP failure law
would nevertheless prove the structural target estimate, by contradiction.

Equivalently, it suffices to produce Borel predictors g_n(t,y) with values
in [0,1] and

    E_(Q_qn)|I-g_n(U,X_U+q_n^(-kappa)G)|^2 ->0.          (PRED)

The implication (PRED)->(TRACE) is the defining minimizing property of
conditional expectation. Conversely, the conditional mean of I given the
observation is such a predictor on the standard Borel observation space,
and its squared error is exactly R_q. The predictors may depend on n and
the law; they need not be chi evaluated at a noisy point.

## FRTC3. Proof that (TRACE) resolves the fixed-tuple failure

The original even stable UPPER bound, the deterministic marked reset
compensator, compact initial positions and the nontrivial fixed tag law
are exactly the inputs of FRF. Its free reference random flight has, at
positive physical times, tagged position laws converging in total variation
to the two initial position laws convolved with N(0,2t Id). Their common
mass on a fixed ball has a strictly positive lower bound c_*>0. The
no-reset atom and the initial velocity flight are paid explicitly in FRF5.

FMCa strengthens the actual/free coupling so that for EVERY fixed
0<kappa<1 the Gaussian-observed risk difference tends to zero at
r=q^(-kappa). For sigma<=1, use FRF's beta<sigma and let beta approach
sigma. For sigma>1, use the compensated reset-martingale identity and
choose 1<p<sigma with 1+1/sigma-1/p>kappa. The first-moment Gaussian
translation bound, rather than an invalid p-power translation bound,
then gives the required vanishing error. In both cases the constants
may depend on kappa and the initial law, which are fixed in this step.

Consequently, for each such kappa,

    liminf_(q->infinity) R_q(q^(-kappa)) >=c_*>0.        (MIX)

The same conclusion holds on every sequence q_n increasing to infinity.
Thus (TRACE) contradicts (MIX). LSP had followed from failure at one fixed
parameter tuple, so exclusion of all its possible failure laws proves the
existence of the structural alpha and C requested at that tuple. Applying
the criterion for every tuple proves the full exact target. This is a
sufficient criterion, not an equivalence asserted for arbitrary predictable
kinetic laws or arbitrary Borel partitions.

## FRTC4. Why currently established facts do not prove (TRACE)

For each fixed q, exact visibility implies R_q(r)->0 as r->0. Indeed
approximate the bounded Borel chi in L2 of that fixed finite projected
occupation measure by bounded continuous predictors and then let r->0.
The constants and approximants may depend on q. This proves a different
order of limits from (TRACE).

The base law's logarithmic noisy trace, equivalence Q_q~P at each finite
q, positive almost-every-time spatial Frostman exponents, and arbitrary
fast strong coupling to a Gaussian reference do not by themselves commute
these limits. FET and DFP give separately audited measure/path constructions
showing the precise limitations. They omit the original stable and genuine
reset characteristics and hence are NOT counterexamples to (TRACE) with
its full law-specific hypotheses.

The next executable mathematical action is therefore to build predictors
(PRED), or prove a small-error trace estimate directly, using those actual
characteristics. All source/reset/mixed-current terms must remain on the
same evolved law. The covariance-determinant tail approach in PWI and the
macroscopic mixed-copy current in FMC are separate sufficient routes.
Failure to prove (TRACE) does not establish that the target is false.
