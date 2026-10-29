# Scoped audit of conditional nonatoms in the all-order line construction

Date: 2026-10-29. Reviewer: /root/binary_current.
Verdict: **NO_GAP_FOUND in ASH7's conditional nonatom argument.**
This note does not independently audit ASH2--6's carrier construction.

The complete statement and ASH7--8 of
`trace_all_orders_singular_line_hitting.md`,
`4c695d135f9940f65d825d140fac0874a66daa90`, were read. The full PTC source
was reread:
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.

Fix a retained original stopping-time birth tau in the stated inner box.
On the event E_tau of reaching H before cone exit, the elapsed hit time
lies in [ell,H/v_-], with ell>0, and the original velocity is bounded
above by v_+ before the hit. For u>=ell/2 and 0<r<ell/2, if that hit
age belongs to [u,u+r], then tau+u is at or before the hit and

    0<=H-X_(tau+u)
       =int_(tau+u)^(theta_tau) V_s ds <=v_+r.

This inclusion is deterministic on the indicated event. It does not
condition the martingale law on future cone survival.

PTC's original-law scalar-projection estimate remains valid conditional
on the complete birth past. The proof first restarts the actual
martingale identities by optional sampling and then uses their uniform
stable bounds; strong Markov uniqueness is unnecessary. For the position
projection at elapsed u the operational clock is u^(1+sigma)/(1+sigma),
so on the fixed range u in [ell/2,H/v_-] its lower bound is positive.
PTC therefore bounds the conditional probability of the displayed
position interval by C r^beta, uniformly in the retained birth past.
This is exactly ASH7.1, at every order 0<sigma<2.

There is a small measure-theoretic point worth making explicit. Take
the inequalities first on a COUNTABLE family of rational intervals
[u,u+r] inside the fixed age range. One conditional-measure version
then obeys all those bounds outside one null set. Every possible age
point can be enclosed in rational intervals of lengths tending to
zero. Hence that conditional hit subprobability has NO atoms, including
atoms whose locations might depend on the birth past. Merely checking
each deterministic point separately would not have established this
conditional assertion; the rational-interval argument does.

If ASH6's common absolute-time carrier is granted, conditioning further
only on the recorded birth clock tau=s retains support on A_H-s for
the elapsed-age measure. Mixtures over the other birth variables preserve
nonatomicity at that fixed s. Forgetting s can destroy singularity of
these translates, as ASH8 correctly states.

Finally, for a law started strictly below H, a deterministic first-hit
time t>0 implies X_t=H because position is continuous. PTC gives this
event probability zero, so the full first-hit law has no finite positive
atoms even outside the selected cone component. The predictable-hit
no-velocity-jump argument is the same one checked in the SHT composition
audit and uses the original dt compensator. None of these statements
asserts trace absolute continuity, an independent-pair crossing result,
or a classical Holder counterexample.
