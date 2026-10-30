# Audit of the terminal Doob entropy telescope

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `clock_terminal_doob_entropy_telescope.md`, Git blob
`964b6c819c192f297abdef3a1b6b4aca9429a656`.
Verdict: **NO GAP FOUND in the all-bridge entropy telescope, weak drift
representation and DBP flag-specific relative-current improvement.**
The terminal Doob family is not identified with earlier physical cohorts;
the terminal-edge conversion, ICE term and spatial trace remain open.

## 1. One actual Doob martingale supplies the bridge entropy increments

Conditional on the full common clock, its total time and disjoint open
bridge intervals are fixed. The progressive filtration retains the
original incoming history and reveals each current flag before the
bridge. UMR's Markov bridge realization and endpoint-disintegrated
attachment identify the conditional expectation of the original terminal
payoff inside a bridge with exactly its endpoint posterior. Its left
value is the endpoint mean after the flag, and its right limit before
extra original-data revelation is the endpoint conditional payoff.
Additional original information at that edge can create another Doob
increment; it is correctly retained.

EWB's nonnormalized inverse-covariance energy equals twice the difference
between the endpoint expectation of x log x and its value at the incoming
mean. Every other information revelation also has a nonnegative expected
increment for this convex function. For any FINITE ordered collection
of disjoint intervals, inserting intervening sigma fields therefore
bounds their summed bridge increments by the terminal minus initial
expected convex value. No immediate successor among all clock atoms is
needed. Monotone convergence of nonnegative energies proves DTE6 for
all countably many intervals.

Conditional initial information can only raise the initial expected
convex value. Averaging over the complete clock likewise lowers the
remaining conditional entropy compared with unconditional entropy.
This proves DTE7, including its 2/euler bound for 0<=F<=1. It is a
single chronological information budget; no uniform per-atom constant
has been summed over the infinite clock.

## 2. The state equation has no unaccounted range-supported source

The Galilean state Z=(Xhat-tau M,M) is the continuous martingale with
quadratic covariance `L_tau C L_tau^T du` supplied by OBC. Its cross
variation with the bounded Doob martingale is absolutely continuous
with respect to du by Kunita--Watanabe. This remains true if the Doob
martingale has jumps or a singular continuous quadratic variation:
a du-null set has zero state bracket and hence zero cross variation.

Inside each open interval, EWB's weak Dirichlet-form calculation
supplies the stated extra current. These intervals cover du-almost
every time, and the cross variation has no missing range part. Thus
one may use the EWB form currents as the global weak drift current;
no pointwise pathwise gradient representation is needed. At additional
revelations the state is continuous and already measurable before the
revelation, so the conditional mean-zero Doob increment creates no
weighted-state source. The product formula yields DTE9 with the
correct diffusion and current signs.

The degenerate phase covariance causes no inversion problem: the
energy is taken in the underlying uniformly elliptic velocity matrix,
with the known Galilean factor L_tau attached to the current. Keeping
history as a parameter or using the matrix perspective gives the
claimed mixture bound. On the clock-cutoff law, expected total
operational time is finite. Cauchy--Schwarz against weighted occupation,
whose mass is at most that total time, and DTE7 make the summed current
integrable. Without that cutoff the note only claims conditional or
localized integrability, correctly avoiding an unjustified global first
moment of the stable clock.

In original operational coordinates, the inverse Galilean change
restores transport through d tau. It does not create the physical
cohort birth or death terms: the terminal Doob weights are martingales.

## 3. Two weights and the exact relative perspective energy

Homogeneous entropy scales linearly with the mass multiplier. This gives
the separate F/h and G current bounds in DTE11. The cap n<=m/h then
pays the old-current term in the elementary relative-current square
bound, proving DTE12. Common Gaussian observation decreases the
squared-current perspective by conditional Jensen. Young's inequality
therefore gives DTE13 whenever the required positive Fisher term is
actually present. No Fisher sign has been changed.

For the sharper statement, differentiate
`integral p (P_s b_B)log((P_s b_B)/(P_s b_A))` using the same symmetric
form in both variables. The cross terms combine exactly into
`-.5 integral p (P_s b_B)|grad log((P_s b_B)/(P_s b_A))|_tau²`.
The lower bound b_A>=1 and positive regularization of b_B justify
all form chain rules; the integrated limit follows from the bounded
endpoint entropy and the gradient square identities. The bridge
rescaling is the same covariance-invariant scaling as EWB. Thus DTE15
is twice the expected perspective increment.

The perspective B log(B/A) is jointly convex. The same finite-subset
chronology argument therefore bounds its total conditional-history
relative energy by twice H_path. Its initial expected value is at least
N log(N/M), including after clock conditioning and averaging. The cap
B<=A/h gives H_path<=N log(M/(hN)). All these are nonnormalized
population identities; no rare-acceptance normalization is inserted.

For general old weights, forgetting history creates the additional
posterior term displayed in DTE18. The algebra is exact, and the note
correctly does not infer a projected relative-energy bound from the
conditional one alone.

## 4. The DBP independence eliminates precisely that posterior term

DBP attaches independent flags to the ENTIRE original marked path,
without changing its dynamics. Conditional on the full q-clock,
W_(t_*) is a function only of the finitely many relevant flags, whereas
the original physical path and attached auxiliary paths are independent
of those flags. The auxiliary attachment kernel depends only on the
original path, endpoint and clock. At an open interval the current flag
has already been revealed, and every remaining relevant future flag is
still independent of the current endpoint and auxiliary bridge.

Hence the old terminal weight A=2-W_(t_*) has an endpoint conditional
mean constant in that endpoint. Its semigroup gradient and within-bridge
current vanish. Equivalently, conditional on the q-clock, its weighted
state law is one constant multiple of the unweighted state law for all
operational times. Flag revelations may change its latent Doob value,
but create no state source and have already been paid in the convex
perspective accounting. Thus BOTH the old drift and the bracketed
posterior term of DTE18 vanish in this particular construction.

The mixture perspective now gives DTE20. The finite A base-channel
rate bounds E Z_h(t_*) uniformly, while E A<=2. The elementary bound
on N log(2/(hN)) gives O(1+log(1/h)), including N=0 by continuity.
This proves the stated improved logarithmic pairing cost after any
common positive Gaussian observation.

The independence would fail if W counted endpoint-dependent acceptances
or if physical dynamics used the added flags, and the note expressly
excludes those cases. Finally the fixed-terminal Doob projection at an
earlier physical time includes future births and discounts. It is not
the current physical Z_h(s). The distinction in DTE6 is indispensable;
this audit does not supply the missing terminal-edge conversion.
