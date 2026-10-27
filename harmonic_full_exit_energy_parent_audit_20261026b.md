# Review of full exiting-jump energy for the harmonic replacement

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate read completely: `harmonic_replacement_full_exit_energy_20261026b.md`
(HEX), final Git `bbce4383bb16d8cd9ccf62f13e4bf9282ae48949`.
Verdict: **NO_GAP_FOUND in the scoped auxiliary extension**.

Provenance: the candidate author identified the exit-value extension while
auditing SHR. This reviewer independently checked the jump and observation
arguments and requested one literal correction: the exponential-moment
range is 0<=theta<4, rather than theta<4. Negative theta is not covered
(the claimed inequality could fail with A=0 and positive initial error).
The final candidate includes that correction.

## Full alive-source squared jumps

For a live source, an interior jump ends at a live phase, whose original
Markov potential is h at that phase. An exiting velocity jump ends at an
absorbing record, whose terminal observable is exactly the original
solution value f at the actual exit time and postphase. Although the
record stores more information, this PARTICULAR observable does not
depend on its prestate or mark. Thus its postvalue is the single receiving
extension hbar defined in HEX, and the predictable prevalue is h at the
live source.

PFG's prevalue compensation and postvalue strong Markov identification
apply at finite physical annuli. Their nonnegative exhaustion identifies
the sum of squared jumps from ALL original alive-source velocity jumps,
including the killing jump. Its predictable compensator A_full is
dominated pathwise by the full predictable martingale bracket. Nonjump
exits and any other variation have only been omitted with their
nonnegative sign; no continuity at the absorbing-state seam is assumed.

The conditional expected future bracket is the terminal conditional
variance, bounded by M_tau(1-M_tau)<=min(1/4,F_tau). This proves HEX2
and hence the factorial and exponential moments with the same constants
as PEM. At random births one conditions first and then averages, as in
SHR. Finite-channel likelihood transfer applies to this original energy
as a path functional, including under changed laws; it does not turn h
into a changed-law martingale.

## The common exterior observation

The stopping region is a common deterministic geometric core. At fixed
live position x and physical time, whether a velocity u exits depends
only on the prospective postphase. Therefore hbar(r,x,u) is a single
common function for both labels. This would require a different state
description for arbitrary history-dependent stopping flags; HEX correctly
excludes those flags.

A bounded compactly supported receiving density H is dominated by the
original lower stable kernel with one q>0 because source velocities are
bounded. The square triangle inequality bounds the H-observation error
by the current error plus q^(-1) times the FULL energy, including receivers
outside the velocity core. Observing only (r,x,U) explicitly discards the
old prestate and mark, but retains everything needed to evaluate hbar.
Its two branch laws are exactly mu_i(dr,dx)H(du). Their optimal posterior
therefore depends only on (r,x), and SHR's Bayes-variance computation gives
the same factor-four overlap upper bound. The full absorbing records
themselves are not incorrectly asserted to have common conditional laws.

No dead path is restarted and no original equation for hbar outside the
core is used. The stronger full energy is valid because the terminal
observable is the actual solution value, rather than the canonical
posterior of the information-preserving exit record. A positive lower
bound for the same time-position overlap remains absent.
