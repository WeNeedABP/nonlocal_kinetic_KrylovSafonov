# Independent audit of the actual Gaussian-reset posterior balance

Date: 2026-10-27. Reviewer: `/root/fresh_noise`.
Verdict: **NO_GAP_FOUND** in the exact algebraic identity and its stated scope.

Frozen source:

- `actual_gaussian_reset_posterior_balance_20261027a.md`, blob
  `e48e34b03faec30c4023f6fcdde7e6d3950a34ed` (GRB).

The whole source was read together with FGR's actual reset construction.
The reviewer authored the standard unrevealed future-copy balance (SFC)
and the finite-channel removal note TCR. The reset square-completion and
both observer conventions were independently reconstructed here.

## GRA1. The receiving measures and common coefficient

A genuine reset samples its receiving velocity from gamma independently
of the pre-reset history, while preserving position and I. Its fresh
uncolored and colored one-time laws are therefore exactly the corresponding
spatial marginals tensored with gamma. The forward source/sink is q times
receiving minus original, with the same rate q in both equations.

The spatial label I=chi(t,X_t) implies that conditional averaging of K
given the full current state has the same value in both tagged equations
on their supports. This justifies the common one-time coefficient needed
for the passive current. It does not assert a common Markov semigroup or
erase the original control's dependence on history.

## GRA2. Both directed observer balances have the displayed sign

For the full-phase reflected standard copy, SFC gives
(partial_t-partial_h)E=T_(K-A nu) before adding the reset source. For the
future-position observer X+hV+C_h, physical transport X'=V and the hidden
h derivative both contribute V to the observation, so they cancel in that
same directed difference. The stable-copy derivative is A h^sigma L_x;
the physical vertical baseline A nu shifts the observation by h w and
has exactly the same stable generator. The residual is consequently
K-A nu with the stated sign.

No unweighted velocity moment should be inserted by splitting these
cancelling derivatives. The identity is justified first for the combined
direction at the kernel/test-function level. On h in a positive compact
interval its remaining stable-generator and posterior increments are
bounded by the stable-copy derivative estimates. Truncation and passage
to the limit then give the weak directed identity. The actual law and
copy vary continuously at deterministic times and positive horizons in
the relevant smoothed L1 topology, so the rectangle edge traces are the
displayed energies. This is the same cancellation used in SFC and avoids
a spurious first-moment requirement when sigma<=1.

## GRA3. Exact reset square-completion

The first variation of the quadratic perspective at the OLD posterior m
against the reset source is

    q [int (2m qhat_I-m^2 phat)-int p m^2].

Since qhat_I=phat mhat, completing the square in the first integral gives
int phat mhat^2-int phat(mhat-m)^2. Both laws have mass one and colored
mean pi, so the common centering pi^2 cancels. Thus the exact reset term
is q(Ehat-E-Dhat), with Dhat nonnegative and with no missing factor two.

The immutable label itself has no live color increment or source. This
is why the balance has only the physical passive current and the actual
reset source term. Replacing the old-posterior reset variation by the
energy difference Ehat-E would omit precisely Dhat.

## GRA4. Four edges and the fine trace

Integrating partial_t-partial_h over the rectangle produces the two
physical-time edges plus E(t,h0)-E(t,H) on the horizon edges, exactly as
written. All signs were checked directly.

At almost every physical time, I is determined by X_t. The full-phase
observation tends to (X_t,V_t), and the future-position observation tends
to X_t in probability as h tends to zero. Approximate the bounded Borel
label by bounded continuous estimators of the corresponding current state
to obtain Bayes risk tending to zero. The same argument applies to the
fresh receiving prior. Thus both fine traces are Var(I), without any
asserted rate. Boundedness of the label pays dominated convergence over
physical time; exceptional individual times are not promoted to all times.

## GRA5. What remains unpaid

The evolved current uses the actual evolved prior and its own old
posterior. FPG/GFP concern the fresh product prior and its own posterior.
The source does not interchange them. Revealing reset age is a new
observation and adds a nonnegative quadratic-perspective gap, whose
evolution must also be retained. Accordingly this exact balance supports
a future renewal argument but proves no uniform smallness of the later
mixed current, no zero age-reveal charge, and no target-closing overlap.
