# An all-order cross-entropy ledger for the original color and reference continuation

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary identity and vanishing error estimate; independent
audit requested. Abbreviation: CEP. It isolates an entropy-weighted signed
coefficient correlation. It does not bound that correlation from above and
does not resolve the unrestricted Holder target.

## CEP1. Exact original-law setup

Use the original whole-space MRP law, not a law obtained by replacing its row.
The retained initial label is `I in {0,1}`, with probabilities one half. The
common clipped profile satisfies

\[
 0\le c\le1,\qquad c(t,Z_t)=c_0+N_t+B_t,
 \qquad E\operatorname{TV}(B)+\sup_{0\le t\le1}E|c_t-I|
                                                        \le C\alpha,
                                                               \tag{CEP1}
\]

where B is continuous predictable finite variation and N is a true square
integrable martingale. The actual predictable even row has
`lambda <= k_t(w) <= Lambda`, relative to `nu(dw)=|w|^{-d-sigma}dw`.
All jumps of c are its actual receiving profile increments. In addition,

\[
 E\int_0^1\!\int |\Delta_wc|^2 k_t(w)\nu(dw)dt\le C\alpha.
                                                               \tag{CEP2}
\]

Conditioning on either label preserves these bounds up to a factor two.
The parameter sigma lies anywhere in `(0,2)`.

Set `f=c(1,.)`, choose a fixed isotropic additive reference a in the same
ellipticity interval, and let `u(t)=P^a_(t,1)f`. Both c and f have the global
kinetic alpha modulus from MRP. Thus `0<=u<=1`, the actual terminal value is
`u(1,Z_1)=f(Z_1)=c_1`, and on the original law

\[
 du(t,Z_t)=G_tdt+dM^u_t,
 \qquad G_t=(L_{k_t}-L_a)u(t,Z_{t-}).                  \tag{CEP3}
\]

PSC and EMR give full-horizon integrability of G, and
`E integral Gamma_k u <= C/alpha` for every fixed alpha. The martingale
`M^u` has no continuous martingale part: on every compact preterminal
interval u is smooth, X has finite variation, and V has no continuous
martingale covariance. The terminal passage retains this conclusion.

ERC gives the absolute mixed receiving estimate

\[
 E\int_0^1\!\int|\Delta_wc\,\Delta_wu|k_t(w)\nu(dw)dt
       \le C\kappa_\alpha,
 \qquad \kappa_\alpha=(\alpha\log(e/\alpha))^{(2-\sigma)/4}.
                                                               \tag{CEP4}
\]

This is the only small mixed-response input used below. No additive-law
occupation or energy is substituted for an original-law quantity.

## CEP2. The regularized cross-entropy and its exact jump decomposition

For `0<delta<1/4` put

\[
 p_\delta(u)={u+\delta\over1+2\delta},\qquad
 q_\delta(u)={1-u+\delta\over1+2\delta},
\]

and define

\[
 \Phi_\delta(c,u)
      =-c\log p_\delta(u)-(1-c)\log q_\delta(u).
                                                               \tag{CEP5}
\]

It is affine in c and convex in u. Its derivatives needed here are

\[
\begin{split}
 \Phi_c(u)&=\log{1-u+\delta\over u+\delta},\\
 \Phi_u(c,u)&={1-c\over1-u+\delta}-{c\over u+\delta},\\
 \Phi_{uu}(c,u)&={1-c\over(1-u+\delta)^2}
                         +{c\over(u+\delta)^2},
 \qquad\Phi_{cc}=0.
\end{split}                                                    \tag{CEP6}
\]

In particular, `|Phi_c|<=C log(e/delta)`, `|Phi_u|<=1/delta`, and
`|Phi_c(u')-Phi_c(u)|<=2|u'-u|/delta`.

At any actual receiving jump write `c'=c+Delta c` and `u'=u+Delta u`.
The full two-variable jump remainder is EXACTLY

\[
\begin{split}
 &\Phi_\delta(c',u')-\Phi_\delta(c,u)
       -\Phi_c(u)\Delta c-\Phi_u(c,u)\Delta u\\
 &\quad=\mathcal B_\delta^u(c;u,u')
          +\Delta c\,[\Phi_c(u')-\Phi_c(u)],\\
 &\mathcal B_\delta^u(c;u,u')
       :=\Phi_\delta(c,u')-\Phi_\delta(c,u)
                        -\Phi_u(c,u)(u'-u)\ge0.
\end{split}                                                    \tag{CEP7}
\]

The c in the nonnegative Bregman term is the actual PRE-jump color. The
second term retains the actual POST-jump u'. Neither term changes a
receiving row to a row based at its receiver.

Define the actual nonnegative reference heat

\[
 \mathcal H_\delta^u
  =E\int_0^1\!\int
       \mathcal B_\delta^u(c_{t-};u_{t-},u_{t-}+\Delta_wu)
                       k_t(w)\nu(dw)dt\ge0.          \tag{CEP8}
\]

For fixed alpha and delta it is finite, since
`B_delta^u <= C delta^{-2}|Delta u|^2` and the original-law u energy is
finite. The cross remainder has the sharper bound

\[
 \left|E\int_0^1\!\int
       \Delta_wc[\Phi_c(u+\Delta_wu)-\Phi_c(u)]k_t(w)\nu(dw)dt\right|
                    \le {C\kappa_\alpha\over\delta}. \tag{CEP9}
\]

The right side comes from absolute receiving work, not a signed
cancellation or a transferred occupation estimate.

## CEP3. The full-horizon identity, including the continuous source

The semimartingale chain rule and CEP7 give

\[
\begin{split}
 E\Phi_\delta(c_1,c_1)-E\Phi_\delta(c_0,u_0)
   &=E\int_0^1\Phi_u(c_{t-},u_{t-})G_tdt
       +E\int_0^1\Phi_c(u_{t-})dB_t\\
   &\quad+\mathcal H_\delta^u
       +E\int_0^1\!\int
            \Delta_wc[\Phi_c(u+\Delta_wu)-\Phi_c(u)]k_t(w)\nu(dw)dt.
\end{split}                                                    \tag{CEP10}
\]

There is no omitted continuous second-order term. The `cc` derivative is
zero, the u martingale has no continuous component, and therefore its
continuous covariation with the possible continuous component of N is
zero. The finite-variation source B is continuous, so it contributes the
displayed Stieltjes integral and no jump product.

For admissibility, first apply the formula on compact preterminal
intervals and stop the square-integrable martingales if needed. For fixed
delta all derivatives on `[0,1]^2` are bounded. CEP3 pays the drift limit,
CEP1 pays the source limit, CEP9 pays the cross-jump limit, and the finite
u energy pays CEP8. Boundedness and the true terminal trace pay the
boundary limit. Thus CEP10 is a full-horizon identity; it does not assume
the identity at the endpoint before proving the integrability required
to pass there.

The source and initial replacement errors satisfy

\[
 \left|E\int_0^1\Phi_c(u)dB\right|
       +|E\Phi_\delta(c_0,u_0)-E\Phi_\delta(I,u_0)|
                         \le C\alpha\log(e/\delta). \tag{CEP11}
\]

For `H(r)=-r log r-(1-r)log(1-r)`,

\[
 0\le\Phi_\delta(r,r)\le H(r)+\log(1+2\delta).
                                                               \tag{CEP12}
\]

Conditional on I=0 the terminal mean of c is `O(alpha)`; conditional on
I=1 the terminal mean of `1-c` is `O(alpha)`. Concavity and symmetry of H
therefore give

\[
 E\Phi_\delta(c_1,c_1)
                   \le C\alpha\log(e/\alpha)+2\delta.\tag{CEP13}
\]

This uses the two conditional means. Concavity applied only to the
balanced unconditional mean, which can be one half, would not prove it.

Combining CEP9--13 yields the precise paid-error ledger

\[
 \boxed{\quad
 \left|-E\int_0^1\Phi_u(c,u)G_tdt
            -E\Phi_\delta(I,u_0)-\mathcal H_\delta^u\right|
 \le C\left\{\alpha\log(e/\alpha)
        +\alpha\log(e/\delta)+\delta
        +{\kappa_\alpha\over\delta}\right\}.
 \quad}                                                        \tag{CEP14}
\]

Choose `delta=sqrt(kappa_alpha)`. For each fixed `0<sigma<2`,

\[
 -E\int_0^1\Phi_u(c,u)(L_k-L_a)u\,dt
       =E\Phi_\delta(I,u_0)+\mathcal H_\delta^u
           +O\big((\alpha\log(e/\alpha))^{(2-\sigma)/8}\big).
                                                               \tag{CEP15}
\]

This vanishing mixed/source error is valid at every order in the target.

## CEP4. The initial term is the genuine additive overlap gap

Let Q_i be the additive endpoint law started with the ORIGINAL initial
phase distribution conditional on I=i. Suppose the two Q_i have a common
subprobability component of mass `m_*>0`, as supplied by the fixed-horizon
additive kinetic overlap on compact initial phase sets. Then

\[
 Q_0f+Q_1(1-f)\ge m_*.
\]

Since `-log q_delta(u)>=p_delta(u)>=u/(1+2delta)` and the analogous
opposite inequality holds for `-log p_delta(u)`,

\[
 E\Phi_\delta(I,u_0)
       \ge {Q_0f+Q_1(1-f)\over2(1+2\delta)}
       \ge {m_*\over2(1+2\delta)}.                  \tag{CEP16}
\]

Consequently the normalized sharp-failure package forces the
entropy-weighted signed coefficient correlation on the left of CEP15
to remain positive, and in fact to pay the nonnegative heat CEP8 as
well as this initial gap.

There is no upper bound for that correlation in this note. Replacing it
by absolute full-row action would lose the receiving cancellations and
can encounter infinite small-mark action. Dropping the heat from the
identity as if it had the opposite sign would be an error. The positive
term is retained explicitly.

## CEP5. Why the elementary quadratic potential alone is tautological

For orientation, set `r=u-c`. Its terminal value is zero. The exact
square identity gives

\[
\begin{split}
 -2E\int_0^1rG_tdt
   &=Er_0^2+E[M^u]_1+E[N]_1
       -2E[c,u]_1-2E\int_0^1r\,dB.
\end{split}                                                    \tag{CEP17}
\]

Here `E[N]_1=O(alpha)`: the identity for c squared, the initial and
terminal wrong-color errors, and the `O(alpha)` source variation prove
this, even if N has a continuous part. ERC pays the mixed bracket, and
`E[M^u]_1=E integral Gamma_k u`. Combining CEP17 with the identity for
`u(1-u)` cancels that u energy and returns the initial wrong-reference-
color boundary. It supplies no new contradiction. CEP15 is recorded
with the same limitation: it gives a more informative positive
receiving entropy ledger, not an automatic payment of its remaining
coefficient correlation.

Sources: MRP `sharp_profile_relaxed_martingale_realization_20261027a.md`
(frozen `24bf43568433987c8b6f000bae1ca60d227d8b25`), especially its exact
clipped-color source and original-law budgets; ERC
`defect_entropy_reference_covariation.md` (frozen
`3c65c685dbe01af88bb7e1f2a88f34154569e7af`); EMR
`defect_entropy_moving_cutoff_residual.md` (frozen
`badd6e46f0e7380cf14d952d7efcbc87311aee0f`); PSC's additive derivative and
terminal admissibility interface; PGC's exact two-law comparison. All
pair-potential calculations and error balances above are derived here.
