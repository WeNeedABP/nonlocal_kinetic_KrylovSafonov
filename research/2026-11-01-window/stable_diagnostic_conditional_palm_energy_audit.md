# Independent audit of conditional running-reward Palm energy

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Primary source: `stable_diagnostic_conditional_palm_energy.md`,
git blob `51e40daf7a6e8fc19dae7ac57dca9cae701d332b`.
Verdict: NO_GAP_FOUND for CPE1--5 in its explicitly assumed conditional
common-state Markov framework, with a genuinely random remaining row.
The extension to a general adapted sharp limit is not part of this verdict.

## Value, martingale and nonsmooth jump identification

For each retained outer clock and initial history, the terminal total
running reward is between zero and 2C_A ell/h. Its conditional expectation
M_s is a bounded square-integrable martingale, and the Markov value formula
identifies M_s minus its accumulated continuous running reward with u_s(Y_s).
Hence E[M]_t-E[M]_a<=C ell^2/h^2. There is no raw birth-count quadratic
variation in this calculation: u is the expectation of its compensator reward.

At deterministic-time Lebesgue almost every s, cadlag versions give both
Y_s=Y_(s-) and M_s=M_(s-). Conditional Fubini consequently identifies the
predictable value u_s(Y_(s-)) with M_(s-) minus past running reward, modulo
dt dP-null sets. This composition is predictable in the conditional Borel
Markov setting. Compensation on each finite physical jump annulus transfers
the equality to the unscheduled jumps; their upper-rate bounds pay the null
set transfer. Strong Markov conditioning identifies the post-jump value at
these stopping times. Thus the squared increments counted by Gamma_rem
really are squared jumps of M. Countable annular exhaustion is legitimate.

At scheduled outer-clock times, the pre-value is generally Q u_post and the
energy is Var_Q(u_post). This does not pay the square of Q u_post-u_post at
the same pre-state. CPE explicitly recognizes this and uses the separate
UNSCHEDULED remaining row for that purpose. Freezing every non-A jump would
invalidate the argument, as the source states.

## Current Palm prior and exact entropy contraction

The current B insertion leaves W unchanged. In the common-state setting its
future reward is Q_q u_s evaluated through the SAME subsequent transition
kernel and future clock, while the bare incoming value is u_s. The old
terminal multiplier is unchanged and at least one. The past recent weight
may require a finer past label than (X,V,W), but it is identical on both
sides; integrating that past label does not alter the stated difference
rho_s(Q_q u_s-u_s) or the lower bound m0>=rho_s.

For a fixed old component, the psi-perspective Bregman divergence equals
the generalized KL divergence of the two augmented numerators m0+n0+e and
m0+n0. Markov-kernel data processing is therefore exact. Taylor's bound
psi''<=1 gives B<=1/2 integral e^2/m0, and m0>=rho_s followed by Jensen
proves CPE5. Both endpoint recent priors are nonnegative, so no extrapolation
of psi outside its domain occurs. The signed nature of e causes no issue.

## Same-update domination and the finite A correction

If B is dominated by a remaining same-W non-A channel, its integrated
squared increment is immediately dominated by Gamma_rem. If only total
remaining physical-row domination is known, the A marks have a different
W update. The displayed triangle-square estimate correctly pays that
mismatch by twice the actual A increment energy plus 8||u_s||_infinity^2
per A rate. Since that rate is finite, the extra integrated debt is
O(ell^3/h^2), absorbed in O(ell^2/h^2) on a fixed finite horizon.

Thus no same-flag update is silently assumed. A positive unused non-A flag
would give the simpler first case, but the written finite-A correction also
suffices under the stated row domination.

## Strip scale and exact applicability boundary

The nonnegative bare Bregman integrand permits restriction from the full
interval [t-2ell,t] to [t-2ell,t-ell]. Division by ell gives C ell/h^2,
which is at most C/h for ell<=h. The constants depend on the stated reward
and row-domination bounds, not on spatial observation width. An additional
terminal-time integration only supplies the displayed finite interval factor.

This is a bound for the BARE incoming-prior defect before adding the current
atom's Gaussian covariance. The rest-clock observation may be arbitrary
common smoothing, but it must be the same on the two priors. The comparison
of a B posthistory with an unscheduled remaining posthistory uses the
assumed common-state future kernel. General adapted laws require a separate
fresh-marking/history-kernel argument or a complete uniform prelimit passage;
CPE does not establish either merely from deterministic clock intensity.
