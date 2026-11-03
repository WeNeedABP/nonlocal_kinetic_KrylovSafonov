# Independent reconstruction of geometric log-overshoot coupling

Date: 3 November 2026. Auditor: `/root/communication`.
Source: `counter_log_overshoot_geometric_coupling.md` (LOG), frozen
blob `4b93ff0dbfb766990d28cbdd9ac4a773b9bf067c`.
Verdict: **NO_GAP_FOUND in the finite-cutoff Borel-chain theorem and
its cutoff-uniform geometric coupling estimate.**

The inhomogeneous assertion is read as one arbitrary COMMON sequence
of layer kernels for the two initial states, with the uniform bounds
proved in the source. Permanent coalescence would not be asserted
for two different future kernel sequences. No kinetic endpoint
minorization or untruncated rough-law construction is audited here.

## 1. Literal chain and hitting time

For each positive epsilon the dominating proposal rate is finite.
The Borel acceptance recursion gives a measurable path with finitely
many proposals on every finite auxiliary-time interval. Future
proposal increments are independent, giving the needed restart
property directly. The overshoot kernel is Borel: the first hitting
proposal index is a countable measurable selection from these
recursions, and hitting is almost sure by the following bound.

The independent baseline density ell_0 on [1,2] is contained in the
actual density at every state. Each such jump reduces the distance
by at least one. For a starting distance at most L, the required
baseline arrival time is bounded by that of ceil(L)+1 arrivals.
Its expectation is at most (L+2)/ell_0. This proves LOG3 without
any infinite-activity existence or continuity-in-state premise.

## 2. Overshoot exponential moment

An overshoot larger than u requires its exiting jump to exceed u.
Compensating the number of such proposals/accepted jumps up to the
TRUE hitting time, with deterministic truncation first, gives
P(D>u)<=C_dom exp(-sigma u) E T_b/sigma for u>=1.
The exiting jump is included by the predictable pre-hitting
indicator. Monotone convergence is valid for these nonnegative
counts. Integrating the tail against eta exp(eta u), eta=sigma/2,
gives exactly LOG5's b_L, including its factor exp(-(sigma-eta)).
The constant is affine in L and independent of epsilon, state and
level origin.

## 3. Feedback-safe landing minorization

For L>=4, the proposed constant density d_L on [1,L+3] lies below
the original lower tail bound at every state. It can be split into
an independent baseline Poisson process. The remaining density is
nonnegative and dominated by the stated remainder proposal process.

The expected proposed total size below 1/4 by time t_* is at most
1/8, so it is at most 1/4 with probability at least one half. The
absence of all remainder large proposals has probability at least
exp(-R_large t_*), independent of the small proposals and of the
baseline process. On this good event the pre-baseline distance
stays between 3/4 and L, so no earlier crossing occurs.

For any such pre-distance h, the map from a baseline mark h+y to
overshoot y has Jacobian one and maps every y in [1,2] into the
allowed mark interval. The first baseline time has survival factor
exp(-ell_L s); its mark density times arrival rate is d_L. The good
event is defined from the PROPOSALS up to t_*, so conditioning on it
does not select the independent baseline mark through later
state-dependent acceptances. Integrating the first baseline time
over [0,t_*] gives the exact lower bound in LOG7. Suppressing
additional proposals after the actual crossing only weakens this
lower bound. All constants are uniform for epsilon<=1/4.

## 4. Layer chain and pair drift

The deterministic transition e->e-L when e>=L correctly accounts
for a layer already crossed. Otherwise the required distance is
L-e in (0,L]. On C=[0,L-1] it lies in [1,L], so both the moment
bound and common minorization apply. Outside C, the interval
(L-1,L) is paid by b_L<=exp(eta(L-1))/8, while e>=L uses
exp(-eta L)<=1/4. This proves LOG11.

For the sum S=V(e_1)+V(e_2), if only one coordinate is outside C
its V is at least 8b_L. The next expected sum is therefore at
most V_out/4+b_L<=3V_out/8<=S/2. If both are outside the stronger
factor 1/4 applies. This argument is independent of the chosen
coupling and of the layer index.

The stopped process 2^(n wedge T_C)S_(n wedge T_C) is consequently
a nonnegative supermartingale. Its lower bound by 2^(n+1) on
{T_C>n} gives the stated tail estimate. That tail makes T_C finite
almost surely, and Fatou applied to the stopped supermartingale
gives E2^T_C<=S_initial/2. No stationarity of the layer chain is
required for either conclusion.

## 5. Failed cycles and permanent coupling

Inside C times C, split both one-step distributions by the same
subprobability e_0 nu_0. An independent common Bernoulli success
coin and common draw from nu_0 make the coordinates equal. After
that, the common kernel sequence allows identical future draws,
so equality is permanent. Borel residual kernels admit measurable
draws on the standard Borel overshoot space.

Conditional on a failed coin, dropping the nonnegative removed
common moment gives E S_next<=2b_L/(1-e_0). Including the failed
step, the next-return cost satisfies E2^D<=M_L by the preceding
return bound. For the specified a in (0,1), conditional Jensen
gives E kappa^D<=M_L^a. The choice of a ensures
(1-e_0)M_L^a<1. Conditioning at each successive return therefore
gives the geometric sum LOG17 even when the return durations are
dependent and the kernels vary with the layer. The final successful
step contributes the stated factor kappa. Any accidental earlier
equality only improves the coalescence time bound.

The initial return factor (S_initial/2)^a, the successful-step
factor e_0 kappa, and the geometric denominator 1-Q reconstruct
the displayed constant. Markov's inequality gives LOG2. The total
variation convention sup_A|mu(A)-nu(A)| is consistent with the
coupling probability, with no additional factor two.

## 6. Exact scope

All small-mark uses are integrable first moments with exponent
alpha<1. The source's intended fixed-function, fixed-domain
cutoff debit C epsilon^(1-alpha) is therefore consistent with
these estimates; its PDE application must still verify its own
derivative and forcing hypotheses. The theorem itself needs no
cutoff convergence of a rough process. It concerns decreasing
logarithmic overshoots and does not create a full kinetic phase
or same-clock occupation minorization.
