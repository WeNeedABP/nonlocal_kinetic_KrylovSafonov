# Independent audit of geometric-clock lag moments

**CANDIDATE_VERSION:** GTM31 v1,
`research/2026-11-18-late-continuation/notes/communication_geometric_clock_lag_moments.md`,
Git blob `a9c07831a18d79e9a32f6da072f7a46202b77465`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Written reconstruction by the separate
`/root/alternative` worker on 18 November 2026. The reviewer had independently
noticed the finite lag-moment refinement and read the complete frozen
addendum. The review also uses the reviewer's preceding full reconstruction
of GLR31 v1, blob `8de2b9001d96e8e82d6328403cdba1079d772ecd`. No numerical,
formal, or external expert verification is claimed.

**SCOPE_CHECKED_AND_NOT_CHECKED:** All three finite-horizon lag-moment
regimes, each marginal's stopping-time moment, the infinite-horizon
characteristic-record coupling under the stated global-law hypotheses, and
the bounded-field conditional modulus transfer. No same-clock matching,
negative logarithmic lag, unbounded-profile optional-sampling theorem, or
original-target conclusion is inferred.

**VERDICT: NO_GAP_FOUND.**

## Most fragile step reconstructed

The stage protocol is fixed independently of its final horizon: its compact
radius, acceptance fraction and Lyapunov coefficients are structural. Thus
the stage-`j` accepted subcoupling `pi_j` is the same object whether the
protocol will subsequently stop at stage `N>j` or continue indefinitely.
Its marginal acceptance events are disjoint across stages, and its mass is
exactly `m_j=delta_j-delta_(j+1)`.

Since GLR31 gives `delta_j<=C theta^j`, the probability of never accepting
is zero. Countable addition of the `pi_j` is consequently a probability
coupling with the actual first-acceptance stopped laws as marginals. No
weak limit of total-variation meets, no retrospective acceptance decision,
and no extension from one accepted unequal-time pair is used.

Each accepted time in stage `j` is at most `2t_j`, while its paired lag is
at most `t_j`. Therefore, for `q<beta=-log_2 theta`,

\[
 \sum_{j\ge0}m_j t_j^q
 \le C t_0^q\sum_{j\ge0}(2^q\theta)^j<\infty.
\]

This proves both the infinite accepted-lag moment and the marginal
first-acceptance moment, up to the stated factor `2^q`. Their stopping times
are measurable in the own enlarged filtrations. Bounded optional sampling
at these almost-surely finite times is therefore legitimate.

## Remaining calculations and hypotheses

- For finite `N`, the same geometric sum is bounded uniformly when
  `q<beta`, equals `N` when `q=beta`, and is bounded by a constant times
  `(H/t_0)^(q-beta)` when `q>beta`. Since `t_0=epsilon^sigma` and
  `ell/2<H<=ell`, these are exactly the three formulas in (4).
- The fallback contribution to each marginal stopping-time moment is
  `H^q delta_N<=C t_0^q (2^q theta)^N`, so it is included and controlled
  in the subcritical estimate. It is not dropped as a rare event.
- The finite-stage pairings use each accepted marginal history once.
  Every pair retains its full physical characteristic label, while its
  actual times may differ. The addendum never asserts common-filtration
  preservation of both original compensators.
- For a bounded martingale field, the accepted contribution is bounded by
  `L int Delta^q d pi`; the two unmatched contributions are at most
  `2 ||F||_infinity delta_N`. This gives (9)--(10). At fixed final horizon,
  `q<beta` makes the remainder of higher order than `epsilon^(sigma q)`,
  proving the claimed transfer without exponent loss.
- The infinite-horizon version requires genuinely global conservative
  laws with the same structural bounds at every finite time. It does not
  silently extend the original bounded-domain equation. For unbounded
  sharp profiles, uniform integrability remains a separate obligation,
  exactly as the source states.

## Issues and next obligation

No material issue was found. The improvement is the distributional use of
the real receipt lags, rather than charging every accepted pair its worst
possible final lag. The structural moment constant need not be less than
one. Hence neither a contraction below the natural input time nor a negative
expected logarithm of its normalized lag follows.

The target-relevant missing ingredient remains an independent material-time
modulus or a genuine further clock-contraction mechanism with correctly
preserved marginal continuations. Reusing the sharp profile's own spatial
modulus as the input time modulus would remain circular.
