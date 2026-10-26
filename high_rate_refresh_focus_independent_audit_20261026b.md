# Independent audit: terminal focusing despite high-rate velocity refresh

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Verdict: **NO_GAP_FOUND in the stated terminal-law obstruction**.

Frozen candidate: `high_rate_refresh_terminal_focus_20261026b.md` (HTF),
author `/root/alternative_analysis`, Git blob
`0ed57b27403af63455be08a163328490898c2213`.
The complete candidate was read, including the final choice of bounded
symmetric reset density and the nondegenerate Gaussian qualification.
The complete GSF source was read at
`1e212dc58dc9425eef19c04ab04c1bd068d9f6f1`, and complete PAT was also
read. The reviewer did not author this focusing construction, its
invariant-bias input, or the uniform circle mixing argument.

## Circle mixing and the fixed initial state

The finite positive-increment channel c_* 1_[2pi,4pi](w)dw is dominated
by the original stable lower bound at every circle source. Modulo 2pi,
its endpoint is exactly Haar independently of the source, at the
constant rate q_*. Removing that finite channel leaves a nonnegative
jump kernel; its lack of evenness is immaterial to this internal
decomposition, and its compensation convention is retained. The
constant microscopic additive part plus finite proposals constructs
the residual process.

Two copies can share the first Haar endpoint and thereafter share all
remaining drivers. Thus their circle states agree after the first
refresh. Coupling one copy from the invariant measure yields exactly
the uniform exp(-q_*s) total-variation bound, for every incoming law
and uniformly in J. This is what legitimately replaces the old
coefficient-dependent invariant initial distribution by the fixed
physical start (0,0).

The GSF input gives fixed invariant mass above b/2 and exponentially
small Haar mass above b/4. Its fixed geometric ratio and structural
constants do not depend on J. The mixing time S_0 is therefore fixed
independently of J and gamma.

## The final pulse and retained killing

For X'=V, the literal variable M=X+(T-t)V has exactly cancelling
continuous transport. Scaling its velocity jump w to (T-t)w/a gives
the circle clock ((T-t)/a)^sigma. The chosen period satisfies

    integral_(T-h)^T ((T-t)/a)^sigma dt
                         =h^(1+sigma)/((1+sigma)a^sigma)=S_0.

For every finite gamma,J there is a positive constant-small-jump
radius. Hence the actual original infinite-activity process exists by
the explicit additive-small-jump/finite-proposal construction; no
original jumps are discarded. The no-ADDED-refresh event on the final
interval is independent of the original driving proposals and earlier
history. Conditional on it, the incoming circle law is arbitrary and
the uniform mixing estimate applies. Its probability loss is at most
1-exp(-gamma h), as used in HTF2.2.

The global original small-jump martingale retains zero truncated drift
under every state/time-dependent even original kernel. On the event
of no large original jump and small cumulative martingale supremum,
its increment on any interval between refreshes is bounded by twice
that supremum. Every reset returns the velocity to [-R/4,R/4], so
the velocity stays in [-R/2,R/2] on the stated good event, regardless
of the number of resets. The resulting exit bound C T R^(-sigma) is
uniform in gamma,J. Before a velocity exit, |X|<=RT; a velocity jump
does not move position. Constructing globally and then subtracting
the exit event therefore gives exactly the live stopped-law estimate.

Mixing, no-refresh, and exit losses are each at most kappa/8 for the
chosen parameters, leaving at least kappa/2 on the focus set. Because
H is a bounded density and source/receiving velocities are compact,
one fixed original qH subchannel exists before death. Every finite
gamma thus has the cited genuine likelihood construction. No such
global subchannel at unbounded source velocity is needed or asserted.

## Period measure and rescaled reference comparison

Covering [-1/4,1/4] by at most length/(2pi a)+2 complete periods gives

    |E_(gamma,J)|<=(length+4pi a)exp(-cJ)
                                         <=C exp(-cJ),  a<=1.

There is no leftover O(a) boundary error: each partial period is covered
by the full rare set of its complete period. This detail is necessary
when J and gamma both grow.

After scaling by sqrt(gamma), choose J_gamma so that
sqrt(gamma)exp(-cJ_gamma) tends to zero. The rescaled sets then have
vanishing Lebesgue measure and live mass at least kappa/2. Every fixed
nondegenerate Gaussian density, and every uniformly integrable family
of reference densities, gives them vanishing mass. The resulting
variation-distance lower bound is therefore correct. Symmetric H
makes the uncentered sqrt(gamma) scale the usual centered reset scale;
no nonzero-mean drift is being used to obtain a trivial discrepancy.

The two wording clarifications just mentioned were suggested during
review and are included in the frozen candidate. They do not change
the focus or killing calculation.

## Exact scope

HTF disproves a coefficient-uniform terminal comparison with a fixed
uniformly integrable spatial reference, even under arbitrarily fast
whole-velocity refresh and a fixed point start. It does not contradict
PEM: no near-extremal solution or low-error posterior is attached to
these laws. The final focusing interval shrinks, so no fixed-window
occupation concentration is established. Nor does it refute a common
minorizing measure for two laws with the SAME coefficient; the uniform
circle mixing is itself compatible with such a common part. These
limitations are stated correctly, and no target counterexample is
claimed.
