# Instantaneous stable-weight control at the weighted pair maximum

Date: 2026-10-27. Author: `/root`.
Status: short auxiliary consequence, author checked; review requested.
Input: WCE in `weighted_characteristic_pair_envelope_20261027a.md`,
substantive corrected blob `c0c859ddf264be2b9fe48f83773e48a128f152c9`.
This is not a full-target resolution.

## IWD1. A same-time weighted L1 estimate

Use the nonnegative pair-velocity deficit G_alpha from WCE. It satisfies

\[
 \partial_tG_\alpha-\mathcal M^-_*G_\alpha\ge-C_T\alpha,
 \qquad G_\alpha(\widehat t,\widehat V)=0,
\]

and has integrable stable tails on every bounded time strip. Write N=2d,
and use the generator convention \((1/2)\int\delta_h^2 g\,J(h)dh\).
Then

\[
 \int_{\mathbb R^N}G_\alpha(\widehat t,\widehat V+h)
                  |h|^{-N-\sigma}\,dh\le C\alpha.
 \tag{IWD1.1}
\]

Indeed the constant zero is a lower test at the global zero. For a
fixed patch radius r replace G by zero on B_r(hat V), retaining G
outside. All its centered increments are nonnegative. The lower
extremal therefore uses precisely its lower ellipticity coefficient:

\[
 \mathcal M^-_*G_r(\widehat t,\widehat V)
 =\lambda_*\int_{|h|>r}G_\alpha(\widehat t,\widehat V+h)
                          |h|^{-N-\sigma}\,dh.
\]

The lower viscosity inequality bounds this by C_T alpha. Monotone
convergence as r decreases to zero proves (IWD1.1). There is no unknown
near-diagonal contribution or cancellation in this nonnegative integral.

If the zero occurs at the ancient cap, the same lower inequality holds
there by the standard explicit test displacement: make the contact
strict in a backward compact neighborhood and use
\(\phi_\epsilon=\phi-\epsilon/(-t)\) before the cap. The nearby contacts
lie at negative times. The additional derivative is
\(-\epsilon/t^2\), whose removal improves the lower inequality.
Continuity and the bounded-time stable tail control pass the fixed-radius
patched integral. Equivalently one may first prove this capped extension
for all smooth lower tests and then use phi=0. No future equation is used.

Consequently every measurable receiving set E in an annulus
\(r\le|V-\widehat V|\le R\) obeys

\[
 \int_EG_\alpha(\widehat t,V)\,dV\le C\alpha R^{N+\sigma},
\]

with the corresponding normalized mean bound when |E|>0. This is an
instantaneous statement, distinct from WCE's earlier-time weak-Harnack
estimate. Its cost for remote or very small receiving sets is explicit.

## IWD2. Separation into the two spatial envelopes

WCE's confinement is a sum of a function of x,v and a function of y,w,
plus t squared. Thus, at each fixed common time,

\[
 G_\alpha(t,v,w)=1+\alpha t^2-H_\alpha(t,v)+L_\alpha(t,w),
\]

where H is the spatial supremum of the first copy with its characteristic
and velocity penalties subtracted, and L is the spatial infimum of the
second copy with its penalties added. At the zero time and velocity pair,
global nonnegativity implies

\[
 D_H(v)=H_\alpha(\widehat t,\widehat v)-H_\alpha(\widehat t,v)\ge0,
 \quad
 D_L(w)=L_\alpha(\widehat t,w)-L_\alpha(\widehat t,\widehat w)\ge0,
\]

and G(hat t,v,w)=D_H(v)+D_L(w). Integrating the isotropic joint stable
measure in the other d coordinates gives

\[
 \int D_H(\widehat v+h)|h|^{-d-\sigma}\,dh
 +\int D_L(\widehat w+h)|h|^{-d-\sigma}\,dh
                              \le C\alpha.
 \tag{IWD2.1}
\]

Tonelli is legitimate because the integrands are nonnegative. The
projection constant is finite and structural. This controls the two
SPATIAL envelopes in velocity. Their spatial optimizers may differ
from one velocity to another; (IWD2.1) is not purity of one fixed
physical fibre and does not remove the spatial-winner obligation.
