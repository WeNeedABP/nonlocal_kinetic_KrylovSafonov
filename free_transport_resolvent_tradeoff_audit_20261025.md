# Whole review of the free-transport averaging tradeoff

Reviewer: `/root/uniform_switching`, 2026-10-25.
Verdict: **NO_GAP_FOUND** for FRT1--FRT4 in
`free_transport_resolvent_tradeoff_20261025.md`, frozen
`becd622de28f7403caa4d1942c2932259a1303d2`.
This is an auxiliary corrector obstruction, not a counterexample to AT,
projected occupation, or the target.

The reviewer did not author this probe, but authored its APC coherence
functional dependency. All four sections were reconstructed. The original
frozen version was `5aeef9b943f944c504f4301ce3fd1e85d9eb67e1`.
The reviewer requested a parenthesis correction in FRT2.2 and the explicit
FRT4 distinction between its delta-dependent small-jump term and its
remaining O(||a||1) large-jump contribution. The latter need not tend to
zero after division by a bounded transport norm. The author made both
clarifications; the repaired source and hash were checked.

The free-transport semigroup commutes with convolution in position. Shifting
the integration variable in F_a(S_h f) gives exactly
-a(0)E-int a' E, and the stated BV norm controls it. For the exponential
weight it is F_a-E, with absolute value at most one. Thus the corrector's
transport claim is valid independently of its collision behavior.

At the smoothed monokinetic state, the first variation of B/m upon adding
velocity w is 2psi(w/r)-1. The radius derivative is zero because the
monokinetic coherence equals one at every radius. A source jump followed
by free flight is received at y+tau w, so changing variables gives the
exact FRT2.2 with the receiving density in the radius. The outgoing
unit-mass term cancels the constant part of the incoming variation. For
fixed delta the plateau removes a neighborhood of w=0 uniformly in y,tau;
the remaining stable integral is finite. Thus its finite-cutoff
first-variation limit is unambiguous in the asserted scope. The original
enhanced source is comparable to delta^(-theta sigma), by its core lower
bound and the integrable rescaled density power.

For small w, nonzero loss implies rho_delta(y+tau w)>=c|w|^(-1/theta).
The upper density bound gives |w|>=c delta^theta, and the polynomial tail
gives exactly the radius R_delta(w) in FRT3.2. The receiving constraint is
an interval of tau-length at most 2R_delta(w)/|w|. Its tau^(-beta) integral
is bounded by the stated length power because 0<=beta<1. The w-integral
is dominated by its lower endpoint since A>1/(2theta). Adding its delta
exponents gives (1-theta)(1-beta)-theta sigma, as claimed.

For the matching lower power, the source core has fixed positive mass;
w of order K delta^theta and tau up to c delta^(1-theta) keep the
receiving point within a fixed spatial core. First choose K to put the
receiving velocity outside the bump, then c small enough for that spatial
condition. Their stable and temporal masses give exactly delta^e. The
large-jump contribution remains uniformly bounded. Every ratio and
threshold in FRT3 follows, including the smaller divergent power when
beta>1/(1+sigma) at maximal theta. Such a singular integrable weight has
infinite variation at zero, so the bounded transport argument cannot be
reused without a new cancellation.

Finally, ||a||infinity<=a(0)+TV(a) for a nonnegative integrable BV weight.
This controls the delta-dependent small-jump term per unit of the
elementary transport bound, while the separate large-jump term is retained.
The repaired FRT4 limits its conclusion to this absolute-bound absorption
attempt. It does not exclude signed correctors or time-integrated
cancellations, and does not assert failure of AT.
