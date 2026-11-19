# Receipt-time moments and complete characteristic matching

**GTM31 v1, 18 November 2026.** Author: `/root/communication`.
Status: auxiliary theorem, written proof; independent audit requested.
This is a consequence of GLR31 v1, frozen Git blob
`8de2b9001d96e8e82d6328403cdba1079d772ecd`, at
`communication_geometric_clock_lyapunov_retry.md`. It keeps all its
genuine-law, scalar, and own-stopping hypotheses. It strengthens the
conditional modulus transfer, without giving the unrestricted target.

The lag-moment observation was independently communicated by
`/root/alternative` while the same calculation was being developed by
the author. No fresh outside source is used.

## 1. The actual stage distribution

Use GLR31's exact protocol, with `t_0=epsilon^sigma`,
`t_j=2^j t_0`, survivor masses `delta_j`, and accepted masses
`m_j=delta_j-delta_(j+1)`. Its constants give

\[
 \delta_j\le C\theta^j,\qquad 0<\theta<1,\qquad
 \beta=-\log_2\theta>0.                                  \tag{1}
\]

The common output subcoupling at stage `j`, denoted `pi_j`, has mass
`m_j`, identical full characteristic labels, and actual receipt lag

\[
 \Delta_j=|T_1-T_0|\le t_j.                               \tag{2}
\]

These pairings involve disjoint accepted marginal histories. Thus
`pi^(N)=sum_(j<N) pi_j` is one subcoupling of the true final stopped
record laws, not a sum reusing a marginal record at several scales.

For every `q>0`,

\[
 \int|T_1-T_0|^q\,d\pi^{(N)}
 \le t_0^q\sum_{j=0}^{N-1}2^{jq}m_j
 \le C t_0^q\sum_{j=0}^{N-1}(2^q\theta)^j.                \tag{3}
\]

The first inequality uses actual lags, and the second only
`m_j<=delta_j`. Consequently, with `H=t_N` and `ell/2 < H <= ell`
as in GLR31,

\[
 \int|T_1-T_0|^q\,d\pi^{(N)}\le
 \begin{cases}
 C_q\varepsilon^{\sigma q},&0<q<\beta,\\
 C\varepsilon^{\sigma\beta}
       [1+\log(\ell/\varepsilon^\sigma)],&q=\beta,\\
 C_q\varepsilon^{\sigma\beta}\ell^{q-\beta},&q>\beta.
 \end{cases}                                             \tag{4}
\]

The constants for a fixed `q` may depend on its distance from `beta`.
These are upper bounds for the actual accepted time-lag moments. They
are not lower bounds on the optimal lag distribution.

Each marginal's final stopping time itself obeys the same subcritical
moment bound, including the fallback. An accepted time at stage `j`
lies in `[t_j,2t_j]`, and the fallback is `H`; hence

\[
 \mathbb E_i T_i^q
 \le 2^q t_0^q\sum_{j<N}2^{jq}m_j+H^q\delta_N
 \le C_q\varepsilon^{\sigma q},\qquad 0<q<\beta.           \tag{5}
\]

The fallback term is bounded because
`H^q delta_N <= C t_0^q (2^q theta)^N`.

## 2. Infinite-horizon version, with its exact scope

If both given original laws are conservative for all finite physical
times and retain GLR31's global structural bounds, run its same
deterministic geometric stages for every `j>=0`. Its constants do
not depend on the final horizon. The survival probability tends to
zero by (1), so the first accepted receipt `T_i` is finite almost
surely for each margin. It is a stopping time in that margin's own
history with its revealed coins.

The sum

\[
                   \pi^{(\infty)}=\sum_{j=0}^{\infty}\pi_j
 \tag{6}
\]

is a probability coupling of the two true first-acceptance stopped
record laws. Countable additivity is legitimate: the two marginal
acceptance events at different stages are disjoint and their masses
sum to one. It is supported on equal full characteristic labels.
Equations (3) and (5), followed by monotone convergence, give

\[
 \mathbb E_i T_i^q+
        \int|T_1-T_0|^q\,d\pi^{(\infty)}
                   \le C_q\varepsilon^{\sigma q},
                   \qquad 0<q<\beta.                     \tag{7}
\]

Thus arbitrary nearby scalar original laws can be completely matched
by full characteristic label at finite own stopping times with a
uniform positive time moment. Their actual clocks need not be equal.
This is not a finite deterministic-horizon total-variation theorem
for the original kinetic phase transition laws. It does not assert
that both true compensators survive in a common filtration before
the matching, nor that the laws can be run backward from a record.

For a bounded martingale field, optional sampling at the infinite
first-acceptance time is justified by boundedness and almost-sure
finiteness. For an unbounded sharp profile it requires a separate
uniform-integrability argument; such a profile is not covered merely
by calling its original fixed-time process a martingale.

## 3. Conditional modulus transfer without an exponent loss

Suppose `F(t,X_t,V_t)` is a bounded true martingale under each input
law. Assume, independently of GLR31, a uniform material-time estimate
on every paired characteristic used:

\[
 |F(t_1,b+t_1c,c)-F(t_0,b+t_0c,c)|
                         \le L|t_1-t_0|^q.                \tag{8}
\]

For the finite-horizon construction, optional sampling and the
accepted/unmatched decomposition give exactly

\[
 |\mathbb E_1F(0,Z_1)-\mathbb E_0F(0,Z_0)|
 \le L\int|T_1-T_0|^q\,d\pi^{(N)}
                 +2\|F\|_\infty\delta_N.                \tag{9}
\]

For `0<q<beta`, this yields

\[
 |\mathbb E_1F(0,Z_1)-\mathbb E_0F(0,Z_0)|
 \le C_qL\varepsilon^{\sigma q}
       +C\|F\|_\infty(\varepsilon^\sigma/\ell)^\beta.
 \tag{10}
\]

In particular at a fixed available horizon, a separately supplied
material-time `q`-Hölder estimate transfers to same-time kinetic
`sigma q`-Hölder control for nearby starts, with no interpolation
loss when `q<beta`. Formula (4) gives the stated logarithmic endpoint
and the exponent ceiling `sigma beta` when `q>beta`. The global
infinite-horizon version has no unmatched term if (8) holds at all
its actual times.

This sharpens the use of only the worst lag in GLR31 (20), which was
a valid but weaker estimate. It does not change GLR31's audited proof.
For the unrestricted classical target an independent estimate (8)
with a uniform `L` is not known from the stated assumptions. The
usual sharp-profile material-time estimate is derived from its
same-time modulus, so reinserting it here does not close the target.

## 4. What the fine-lag calculation does not prove

There is no conclusion that a substantial fraction of these matches
has lag far below the input natural time `epsilon^sigma`. A bound
`E Delta^q <= C epsilon^(sigma q)` only gives the natural scale,
with a structural constant that need not be less than one. It does
not prove a negative expected logarithm of the normalized lag.

Advancing an earlier receipt to its paired later physical clock
under its own original continuation produces velocity noise of
natural size `Delta^(1/sigma)`. Neither (4) nor (7) supplies a
high-probability contraction of that scale. A recursive attempt to
make the clock differences vanish must prove an actual additional
contraction and preserve each marginal's conditional futures. The
moment calculation alone does not produce an exact common-clock
component or a nonsummable DCO30 overlap series.

## Verification and next action

The finite and infinite sums, stopping-time measurability, matching
mass conservation, and bounded optional sampling are proved above.
An independent review is requested on this fixed version. The next
mathematical test is a real contraction estimate for a synchronized
continuation, or an independent native material-time modulus; the
existing natural-scale bound is insufficient for either conclusion.
