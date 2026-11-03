# Independent audit of hyperplane passage and full relative-phase moments

Date: 2026-11-03. Auditor: `/root/copy_current`.
Candidate: `trace_hyperplane_passage_full_phase_moments.md`, blob
`14b2059b1ad5e5da5ec044fb3288e264528079a4`.
Verdict: **NO_GAP_FOUND**, conditional on the separately audited FPM
first-passage theorem at the exact blob cited by the candidate.

The scalar projection of the full even row has the asserted stable
density. The change from radial full-vector truncation to scalar
truncation is absolutely integrable on {|w|>1,|e dot w|<=1}; it is odd
under w->-w and hence contributes zero drift. This verifies the exact
projected FPM interface for every sigma in (0,2).

The FPM adaptive interval length is known at its starting stopping time.
The conditional full-vector maximal estimate therefore gives the stated
beta moment for each full interval increment, even on the final interval
when the upper bound continues beyond the spatial hit. Summing these
increments is legitimate because beta<1. FPM's geometric bound on the
projected radii pays their sum. If the trial intervals accumulate, the
spatial hyperplane hit is predictable by continuity of D; the full
velocity has no jump at this predictable time because its compensator
has a dt density. No final orthogonal velocity increment is omitted.

The complete position moment uses exactly

    E(tau H)^(beta/(1+sigma))
      <=(E tau^(beta/sigma))^(sigma/(1+sigma))
         (E H^beta)^(1/(1+sigma)),

so it neither assumes a finite mean passage time nor loses a power of
the initial kinetic radius. Both factors have the required initial
radius beta moment, and their exponents sum to one.

At a hyperplane hit the one weighted normal component vanishes, while
the unweighted transverse position and the complete velocity are paid
by the full-phase moment. Lyapunov's inequality therefore gives the
M-independent constant exp(C alpha) in HPM6. The finite-horizon escape
estimate follows by Holder and the passage-time tail, with its M^alpha
factor retained. The original martingale is used only before T; a stable
extension used to estimate the hit does not extend that martingale.

HPM8 is correctly conditional on original realizability, a pure-direction
common-velocity initial pair, and the stated global weighted gauge.
The note explicitly retains DSC's weight-dependent contact/receiver
normalization and does not infer simultaneous meeting in dimension
greater than one. Those remaining hypotheses are not certified by this
audit and no target-level conclusion is drawn.
