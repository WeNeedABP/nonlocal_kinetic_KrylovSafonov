# Moving future-clock entropy: exact deletion and survival terms

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: written finite-activity identity, independent audit pending.
The infinite-activity limit and any quantitative absorption remain open.

## MFC1. Finite slab identity without a formal clock derivative

Let the selected non-A clock have finite deterministic intensity
`dt nu(dq)`, with `nu_total<infinity`. All endpoint laws may depend
on the actual past state. Fix a terminal time `T` and two bounded
nonnegative terminal weights `A_T,B_T` satisfying

    0<a_0<=A_T<=a_1,  0<=B_T<=C A_T.

Keep the complete clock configuration on `(s,T]` as a label at current
time s, and forget clock atoms once their physical times pass. Allow
an observation kernel depending on the current time and that future
clock; it is the SAME kernel for both weighted populations.

Fix a slab `(s,s+epsilon]`. Write `eta` for its clock configuration
and `omega` for the clock on `(s+epsilon,T]`. Conditional on `eta,omega`,
define the pair of weighted observed measures

    M_eta^-=(m_eta^-,n_eta^-)
       =E[(A_T,B_T)K_(s,eta union omega)(Z_s)|eta,omega],
    M_eta^+=(m_eta^+,n_eta^+)
       =E[(A_T,B_T)K_(s+epsilon,omega)(Z_(s+epsilon))|eta,omega].

The observation at the outgoing endpoint has already deleted eta.
It can be evaluated before forgetting the label. Both pairs keep
the ACTUAL terminal weights, not predictable substitutes.

Let `H(M)=integral m phi(n/m)` for a convex `phi`, with all integrals
finite. For logarithmic entropy one can first use

    phi_delta(r)=(r+delta)log(r+delta)-delta log delta,

which has bounded derivatives on `0<=r<=C` at each fixed `delta>0`.
Let `F(s)` be entropy averaged over the future clock at time s. Then
conditioning and the tower property give the EXACT identity

    F(s+epsilon)-F(s)
       =E_omega E_eta[H(M_eta^+)-H(M_eta^-)]
        -E_omega [E_eta H(M_eta^+)-H(E_eta M_eta^+)].      (MFC1)

The second line is a nonnegative Jensen deficit with a minus sign.
It is the literal entropy loss caused by deleting the now-past clock
label. MFC1 does not need a density, a Markov state reduction, a
Gaussian reference prior, or differentiability of the clock label.

## MFC2. First-order Poisson formula, including no-event survival

At a time where the relevant finite-activity derivatives exist, let
`M_0` be the limiting no-event incoming pair, and let `M_q^-`, `M_q^+`
be the incoming and outgoing q-Palm pairs for an event at current
time. The pair `M_q^-` uses the terminal weight under that q-event
history, pulled back to the incoming state; the endpoint w has
already been integrated using its actual history-dependent law.

For a small slab, the no-event probability is
`1-nu_total epsilon+O(epsilon^2)` and the one-event probability is
`epsilon nu(dq)+O(epsilon^2)`. The outgoing mixture is

    M_0+epsilon integral(M_q^+-M_0)nu(dq)

up to its continuous/no-event evolution. The incoming average of
entropies is

    H(M_0)+epsilon integral[H(M_q^-)-H(M_0)]nu(dq).

Therefore the jump contribution to `F'(s)` is

    integral [DH(M_0)[M_q^+-M_0]
                                  -H(M_q^-)+H(M_0)]nu(dq).       (MFC2)

The `-M_0` and `+H(M_0)` terms are the no-event SURVIVAL contribution.
Dropping them changes the identity. Continuous transport, continuous
observation changes, and any unconditioned channel still contribute
their own exact evolution terms; MFC2 does not replace those terms.

The formal passage from MFC1 to MFC2 is rigorous at fixed entropy
regularization and positive observation width for finite nu whenever
the indicated pair derivatives and one-event limits are dominated.
In rougher settings MFC1 itself is the valid exact statement; MFC2
is a local expansion subject to these explicit differentiability
and integrability hypotheses.

## MFC3. Two equivalent forms, with different meanings

Write

    B_H(U||V)=H(U)-H(V)-DH(V)[U-V]>=0.

MFC2 has the two exactly equivalent forms

    integral [H(M_q^+)-H(M_q^-)
                                  -B_H(M_q^+||M_0)]nu(dq),      (MFC3)

and

    integral [DH(M_0)[M_q^+-M_q^-]
                                  -B_H(M_q^-||M_0)]nu(dq).      (MFC4)

In MFC3 the outgoing Bregman term is the first-order limit of MFC1's
literal deletion/Jensen loss. MFC4 exposes the exact cancellation
with no-event survival and leaves a LINEARIZED actual state/observation
increment evaluated at the no-event ratio.

For `phi(r)=r log r`, the Bregman term is

    B_H(M_q||M_0)
      =integral m_q [r_q log(r_q/r_0)-r_q+r_0].          (MFC5)

The analogous regularized expression uses
`phi_delta(r_q)-phi_delta(r_0)-phi_delta'(r_0)(r_q-r_0)`.
When ratios vanish, the separate unregularized terms may be infinite;
one must keep regularization or prove their integrability before
subtracting them. A finite entropy difference alone does not license
an infinity-minus-infinity decomposition.

## MFC4. Actual marks and observation covariance

At a q event, if `k_q(history,dw)` is the actual endpoint law, then
the outgoing weighted state law uses its actual post-event terminal
expectations `alpha_after(history,w), beta_after(history,w)`. The
incoming q-Palm law uses these SAME postweights, integrated over w,
but evaluated at the pre-event state. No independence of the
terminal recent weight from w is assumed. Thus the linearized state
increment in MFC4 is the genuine postweighted increment, with both
old and recent state tests evaluated at `M_0`.

If the future observation contains a covariance contribution from
the impending q atom, use that contribution in `M_q^-`, and remove
it in `M_q^+`. The covariance deletion is part of the difference
`M_q^+-M_q^-`; it is not an extra unrecorded heat term. A bridge may
calculate this difference, but must use these exact endpoint pairs.

For physical predictable weights and zero extra future covariance,
the pre-event weights and observation agree with the no-event pair,
so `M_q^-=M_0`. Then MFC4's incoming deficit is exactly ZERO. Merely
forgetting past clock labels therefore does not manufacture a strict
diagonal entropy gain in that case. With terminal Doob weights or
positive future covariance, `M_q^-` can differ from `M_0`, and the
deficit must be compared to the actual remaining heat/current costs.

## Next quantitative question

For the Gaussian observation part alone, determine whether a stable
q-integral of `B_H(G_q M||M)` controls a strict positive fraction of
the corresponding heat entropy loss, for the SAME arbitrary varying
denominator m and numerator n, with finite upper-q cutoff and a paid
coarse error. Pointwise q comparison fails: at a smooth pair the
heat entropy loss is first order in q and the Bregman term second
order. Any useful strict gain must exploit the full lower-activity
scale integral and must survive the actual terminal-weight difference.
