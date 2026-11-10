# Broad-source clock amplification has an unavoidable likelihood cost

Date: 2026-11-10 UTC. Author: `/root/old_prior_current`.
Abbreviation: **BLC**. Status: exact probability lemma and scoped certificate
test; no claim about the true native risk or the target's validity.

CAC retains the entire native clipped-field ledger by a bounded path
likelihood. This note checks whether a more economical choice of cap or
clock can repair its amplified logarithmic trace. At the level of a
universal first-moment change of law, the answer is no: the exponential
order of CAC's cost is forced by the genuine source's own Poisson tail.
A sharper estimate using the particular native field is not excluded.

## 1. General count lower bound

Work on FCD's fixed physical interval `[0,T]`, with its actual fast-weight
law `P_R`. Its specified genuine marked reset has constant rate

\[
 a_R=a_*R^{-\sigma},\qquad
 \mu_R=a_*TR^{-\sigma},\qquad R\ge1.
 \tag{BLC1}
\]

Consequently its full count `N_T` has the Poisson law of mean `mu_R`.
This is the unstopped common continuation: an original native exit is
kept as its own event and does not freeze this clock. Constant-rate
mark interlacing, or the counting exponential's generating function,
gives this Poisson identity even though the other physical channels
depend on the current state.

Let `Q_R` be any probability law absolutely continuous with respect to
this full path law, and write `L_R=dQ_R/dP_R`. No independence between
`L_R`, the original tag, and the other channels is assumed. If

\[
 Q_R(N_T\ge K_R)\ge p_R>0,\qquad K_R>\mu_R,
 \tag{BLC2}
\]

then

\[
 \begin{split}
 \|L_R\|_{L^\infty(P_R)}
 &\ge {p_R\over P_R(N_T\ge K_R)},\\
 \log\|L_R\|_\infty
 &\ge \log p_R+
       K_R\log {K_R\over e\mu_R}.
 \end{split}
 \tag{BLC3}
\]

The first line is the change-of-law identity applied to this one event.
For the second, the elementary exponential Markov estimate at
`theta=log(K_R/mu_R)>0` gives

\[
 P_R(N_T\ge K_R)
 \le e^{K_R-\mu_R}(\mu_R/K_R)^{K_R}
 \le (e\mu_R/K_R)^{K_R}.
 \tag{BLC4}
\]

Thus the argument does not depend on a particular accelerated
likelihood formula, a choice of stopping count, or preservation of
physical-phase Markovness.

## 2. Diffusive broad-source counts force the CAC exponential order

Suppose `K_R=ceil(b R^2)` for a fixed `b>0`, and `p_R>=p_0>0`.
Then (BLC3) yields

\[
 \log\|L_R\|_\infty
 \ge b(2+\sigma)R^2\log R-C_bR^2.
 \tag{BLC5}
\]

In particular every law that gives a fixed positive probability to
order `R^2` genuine resets has density norm at least
`exp(c R^2 log R)` for large `R`. Under FCD's fully accelerated rate
`a_*R^2`, every `0<b<a_*T` satisfies (BLC2) with probability tending
to one. The same holds for CAC's capped law, since its cap is above
the typical accelerated count and the cap event has vanishing
probability.

CAC's bound `A_R=c_R^{K_R}`, with `c_R=R^(2+sigma)` and
`K_R=ceil(2a_*TR^2)`, has this same exponential order. One may improve
its leading constant by placing the cap at

\[
 \widetilde K_R=\lceil a_*TR^2+R\log R\rceil.
 \tag{BLC6}
\]

The fully accelerated Poisson count exceeds this cap with probability
at most `exp(-c_T log^2 R)` for sufficiently large `R`; the standard
Chernoff formula follows from the same exponential Markov calculation
as (BLC4), using
`(1+delta)log(1+delta)-delta >= delta^2/3` for small positive `delta`.
The resulting stopped likelihood is bounded by
`R^((2+sigma) tilde K_R)`, and hence

\[
 \log\widetilde A_R
  =(a_*T+o(1))(2+\sigma)R^2\log R.
 \tag{BLC7}
\]

Taking `b` upward to `a_*T` in (BLC5) shows that this leading order is
optimal among bounded likelihoods that retain the usual high-probability
accelerated count. This is only a clock-cost statement; no new
diffusion theorem is needed or asserted.

Even a single broad reset has a nontrivial unavoidable cost. If
`Q_R(N_T>=1)>=p_0`, then

\[
 \|L_R\|_\infty
 \ge {p_0\over1-e^{-\mu_R}}
 \ge {p_0\over a_*T}R^\sigma.
 \tag{BLC8}
\]

## 3. What this does and does not say about the native trace

For fixed laws `P,Q`, the least constant `A` such that

\[
 E_Q F\le A E_P F\quad
 \hbox{for every nonnegative measurable path functional }F
 \tag{BLC9}
\]

is exactly `||dQ/dP||_infinity`. The upper implication is immediate;
the converse tests the superlevel sets of the density. Therefore
(BLC5) is a genuine obstruction to reducing CAC's cost by a universal
first-moment comparison. This matters for its unbounded integrated
clipped curvature and variation, for which only their specified native
moments have initially been supplied.

There is also a bounded diagnostic: take
`F_R=1_(N_T>=ceil(bR^2))`. Its native first moment is at most
`exp[-b(2+sigma)R^2 logR+O(R^2)]`, whereas its expectation under the
accelerated law is bounded below. This diagnostic is **not** the
native classical error or curvature. It rules out only an alleged
uniform improvement justified by small first moment alone.

For the particular sharp field, CFL's unaccelerated classifier uses
native error `O(alpha)` and a spatial modulus with exponent
`alpha/(1+sigma)`. Applying only a linear comparison with density
constant `A_R` changes that certificate to `C A_R/z` at the spatial
independent-noise scale `r=exp(-z)`; FCD's dilated source introduces
the further recorded `R^sigma` factor. At any fixed polynomial
flight scale `r=R^(-k)`, the denominator is only `k log R`.
(BLC5), or already (BLC8), shows that no choice of a universally
bounded-likelihood clock comparison can make this particular upper
certificate vanish there.

This is not a lower bound for the true copied risk. It does not rule
out correlation between the actual native field and the reset clock,
a direct new folded identity under the accelerated law, a stronger
same-prior trace from the paid full curvature, or a communication
argument that needs a different observation scale. Such an argument
must use that additional structure explicitly; optimizing the cap
alone cannot provide it.

## Exact sources and retained gate

- FCD, `fixed_clock_dilated_source_and_fast_weight_diffusion.md`,
  frozen `f6bc228d23bce4e0fa99d8f04cefd983bed4ee21`, for the exact
  native constant reset rate and the fixed-clock experiment.
- CAC, `capped_broad_source_acceleration_preserves_full_native_curvature.md`,
  frozen `f851e6d090107fb650ffa65b4e550c12bd28c709`, for the stopped
  likelihood and its complete native field ledger.
- CFL, `clipped_native_curvature_and_direct_linear_spatial_fidelity.md`,
  frozen `78b977763852b4f062973019e640907d09d831bd`, for the linear
  spatial estimator error and its unaccelerated logarithmic trace.
- RCA, `research/legacy-root/notes/2026-10-26/reserved_channel_acceleration_20261026.md`,
  frozen `a856f23463ec594e99d7432eb9ca954016c9c7cf`, already supplied
  the finite-protocol bounded-likelihood mechanism. BLC's additional
  statement is the lower bound for this broad-source clock.

The open obligation remains an actual native trace or occupation
compactness theorem using more than scalar first-moment transfer.
