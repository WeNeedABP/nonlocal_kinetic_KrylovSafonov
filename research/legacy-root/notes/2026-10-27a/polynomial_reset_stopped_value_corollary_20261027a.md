# Stopped-value contraction and the exact effective-rate obligation

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: checked corollary of SBR, with its approximation premise explicit.
Input: `short_ballistic_two_reset_polynomial_overlap_20261027a.md`,
frozen blob `5672a80f4172d8033d11d72914e686061793a2bf`.
The full target remains unresolved.

## PSV1. A common terminal-or-exit payoff gives a direct contraction

Use SBR's one common kernel, finite proposal rate N, and fixed bounded
starting set of radius B. Put `kappa=d+2sigma+2` and use its enlarged
velocity domain

\[
 D_N=B_{L_B}^x\times B_{C'_B(1+N)}^v.
\]

Suppose F is a bounded smooth classical function on the full receiving
velocity strip and a neighborhood of the spatial closure, with
`0<=F<=1` there, and

\[
                 TF=L_KF+h,\qquad |h|\le H                   \tag{PSV1.1}
\]

on the equation cylinder through physical times `[-1,0]` and D_N.
The bound on h here is pointwise, or at least along every actual stopped
occupation used below. The TVA realizing functions supply this bound;
an arbitrary essential-norm source cannot be evaluated on singular path
laws without a separate justification.

Start both processes at physical time zero. Let theta_i be their first
exit from D_N or elapsed time one. Retain the actual exit value, including
every velocity overshoot. The stopped Dynkin identity is

\[
 \mathbb EF(-\theta_i,X^i_{\theta_i},V^i_{\theta_i})
        =F(0,x_i,v_i)-\mathbb E\int_0^{\theta_i}h(Z_s^i)\,ds. \tag{PSV1.2}
\]

SBR's successful coupling event has probability at least
`p_N=c_B(1+N)^(-kappa)` and occurs before either process exits.
After the meeting their paths agree, so their terminal OR exit times,
states and payoffs agree as well. No later survival estimate is needed
for this common-payoff argument. On all other paths the payoff
difference is at most one. Therefore

\[
 F(0,x_1,v_1)-F(0,x_0,v_0)
                  \le1-c_B(1+N)^{-\kappa}+2H.                \tag{PSV1.3}
\]

The same statement holds for two initial probability distributions
supported in the bounded starting set, with the left side replaced
by their average value difference. The coupling preserves each actual
marginal law; no optional-stopping identity is used after conditioning
on its successful event.

This is stronger than first converting SBR to projected overlap and
then applying SAC: it does not spend a growing common-receiver annulus
constant. Its costs are the polynomial success probability and the
velocity radius of order 1+N.

## PSV2. Precise sufficient approximation criterion

If an unresolved zero-exponent sequence admits ONE joint classical
approximation F_n with the above receiving range and equation region,
rate N_n, source H_n, and initial gap at least `1-e_n`, then (PSV1.3)
forces

\[
                  e_n+2H_n\ge c_B(1+N_n)^{-\kappa}.          \tag{PSV2.1}
\]

Consequently the quantitative premise

\[
                (e_n+H_n)(1+N_n)^\kappa\longrightarrow0      \tag{PSV2.2}
\]

would close this route by contradiction. This is an explicit sufficient
condition; TVA/TRC does not presently prove it.

For example, current WCR range control on a fixed spatial/time patch
allows clipping on velocity radius R with endpoint debit `C alpha R^q`
and source `C alpha R^(q-sigma)`, where `0<q<sigma`. IF approximants
could be obtained self-consistently on radius
`R_n>=C(1+N_n)` with those bounds and negligible additional error, then
the stronger simple condition

\[
                    \alpha_n(1+N_n)^{\kappa+q}\to0           \tag{PSV2.3}
\]

would suffice. In particular `N_n=O(alpha_n^{-theta})` would suffice
when `theta<1/(kappa+q)`. The word self-consistently matters: increasing
the desired equation radius can change the realizing kernel and its
proposal rate. One cannot choose a radius after seeing N and assume
the old approximation already solves the enlarged equation problem.

BSL in `backward_sharp_anchor_logarithmic_range_20261027a.md` now
supplies the sharper range debit `C alpha log R` and the source
`C alpha R^(alpha-sigma)` on every fixed BACKWARD interval. Its
profile-dependent backward shift of the common start preserves the
initial O(alpha) deficits and leaves a future TVA margin still below
the weighted maximizing time. Under the same self-consistent enlarged
equation-radius premise `R_n>=C(1+N_n)` and negligible additional
approximation error, the resulting one-block sufficient criterion is

\[
             \alpha_n\log(2+N_n)(1+N_n)^\kappa\to0.           \tag{PSV2.4}
\]

Merely requiring `log N_n=o(1/alpha_n)` is not enough for this argument:
`N_n=exp(alpha_n^{-1/2})` satisfies that condition but makes the left
side of (PSV2.4) diverge. A weaker rate condition would need an additional
amplification or multiscale theorem, not supplied by the one-block
coupling. The currently unquantified approximation step cannot be
replaced by such a rate assumption without proof.
