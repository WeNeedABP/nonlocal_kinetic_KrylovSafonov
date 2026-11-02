# Independent audit of the physical two-clock observation balance

Date: 2026-11-02. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_independent_observation_clock_balance.md`,
Git blob `cd677b49640faf63ee46107688b8fd38a0f9a83e`.
Verdict: **NO_GAP_FOUND in IOC1--5** with matching physical/auxiliary
kernel and averaged-past-label assumptions as stated.

The actual physical pair is independent of the resampled clock.
Thus Mecke changes only the observation and GHC applies without a
physical Palm-prior replacement. The continuous age rotation adds
Q_G to the actual physical current, giving P_St; deleting an auxiliary
point at age zero contributes +L_v, and adding one at the terminal
contributes -L_tilt. Both signs agree with the direct common-channel
entropy loss definition. Their sum gives the exact current correction
and cancels in the physical-current representation.

The physical state/receiving-source decomposition uses predictable
state weights and the receiving endpoint for each weight increment.
The corrected C_rem explicitly includes the finite A predictable
state operator as well as REST. Thus no A state term is omitted and
its receiving source is not counted twice.

For a common actual B row, ordinary generator entropy production is
-J_Q, with J_Q=L_Q+B_Q by the definition of the convex Bregman
remainder. Averaging actual past labels is essential for this full
generator statement. A retained static scheduled clock instead
produces the entropy jump -L_Q; the note correctly does not identify
those nonlinear entropy functionals. Equality of J_v with the
auxiliary L_v+B_v further requires actual Gaussian law, temperature
and intensity to match, not merely a shared q symbol.

Under that exact matching, substitution yields IOC5. Rewriting the
Student current using GHC returns precisely -J_v in IOC6. Hiding the
auxiliary label before entropy yields a different J boundary instead
of L, as HFC proves, and its Bregmans cannot be added to IOC5.

Finally, conditional on a separate actual future clock, a terminal
Doob prior is still independent of the resampled auxiliary clock.
The exact GHC statement therefore persists, while the actual-clock
turnover requires the separate RDC argument. The current observation
is legitimate initial side information for FCE on the future interval;
the note correctly leaves the large past spatial entropy outside
that fresh-clock contraction.
