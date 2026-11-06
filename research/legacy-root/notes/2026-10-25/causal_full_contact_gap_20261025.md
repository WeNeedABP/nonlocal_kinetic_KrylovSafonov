# The full obstacle gap retained at causal contacts

**Status.** Author-checked auxiliary identity and consequences. The exact
target remains unresolved. This strengthens the CNC/CLM source interface
by retaining information those notes discarded. It is especially relevant
after the narrow-tent projected-normal-budget obstruction: neither a
curvature-only budget nor a bound on contact transport alone retains all
of the original equation.

## CFG1 — Exact contact source inequality

Use the smooth compact obstacle `u>=0`, its causal velocity-concave envelope
`Gamma` on `B_R`, and the zero velocity extensions from CLM. Assume

\[
 Tu-\mathcal M^+u\le g(t,x),\qquad g\ge0,
\]

with the full target extremal operator of order `sigma=2s`. Put
`kappa=(1/8)sqrt(lambda/Lambda)`. At a genuine contact

\[
 u(t,x,v_0)=\Gamma(t,x,v_0)>0,\qquad |v_0|\le\kappa R,
\]

define the full receiving defect

\[
 D(y)=\Gamma(t,x,y)-u(t,x,y)\ge0,
 \qquad
 \mathcal E_D(v_0)=\int_{\mathbb R^d}
 D(v_0+w)|w|^{-d-\sigma}\,dw,
\]

and the negative second-difference gap `N_Gamma(v_0)` as in CNC2. Then

\[
 \boxed{\quad
 g(t,x)\ge Tu(t,x,v_0)
            +\frac\lambda4 N_\Gamma(v_0)
            +\lambda\mathcal E_D(v_0),
 \qquad Tu(t,x,v_0)\ge0.
 \quad}
 \tag{CFG1.1}
\]

This uses the well-defined transport derivative of the smooth obstacle,
not an arbitrary trace of the possibly nonsmooth envelope's derivative.
At the almost-everywhere Legendre contacts in CLM, it equals the canonical
quantity `A=F_t-F_p dot F_x`.

**Proof.** Concavity and smooth contact force the unique supergradient
`D_v Gamma(v_0)=D_vu(v_0)`. The obstacle bounds the envelope from below
and its tangent plane bounds it from above. Consequently `D(v_0+w)` is
nonnegative and `O(|w|^2)` locally, so its integral is finite for `sigma<2`.
The same comparison makes `N_Gamma` finite at the contact.

Since `D(v_0)=0`,

\[
 \delta_w^2\Gamma(v_0)-\delta_w^2u(v_0)
   =D(v_0+w)+D(v_0-w)\ge0.
\]

The scalar function `r -> Lambda r_+-lambda r_-` has every slope at
least `lambda`. Therefore

\[
 \mathcal M^+\Gamma(v_0)-\mathcal M^+u(v_0)
 \ge\frac\lambda2\int
       [D(v_0+w)+D(v_0-w)]\,\nu(dw)
 =\lambda\mathcal E_D(v_0).
\]

The central-tail calculation CNC2 gives
`M^+Gamma(v_0)<=-(lambda/4)N_Gamma(v_0)`. Combining these proves the
first inequality in (CFG1.1).

For the second, causal monotonicity and contact yield, for small positive
`delta`,

\[
 u(t-\delta,x-\delta v_0,v_0)
 \le\Gamma(t-\delta,x-\delta v_0,v_0)
 \le\Gamma(t,x,v_0)=u(t,x,v_0).
\]

Divide by `delta` and let it decrease to zero. This proves `Tu>=0`
without requiring differentiability of `Gamma` in `(t,x)`.

As in CNC/CLM, the source assertion is interpreted for almost every fixed
spacetime fiber, then for every velocity on that fiber by continuity of
the smooth obstacle's extremal operator. No pointwise representative of
an essential source is silently selected.

## CFG2 — A physical-fiber consequence

For any receiving set `E` contained in `B_R`, the contact and receiver
velocities have distance at most `(1+kappa)R`. Thus

\[
 \int_E(\Gamma-u)(t,x,y)\,dy
 \le C R^{d+\sigma}g(t,x)/\lambda.
 \tag{CFG2.1}
\]

If the contact height is `m=Gamma(t,x,v_0)`, concavity and nonnegativity
also imply

\[
 \Gamma(t,x,y)\ge m/4\qquad (|y|\le\kappa R).
 \tag{CFG2.2}
\]

Indeed write `y=v_0/4+3z/4`, with
`|z|<=(4kappa+kappa)R/3<R`. Therefore, by Markov's inequality,

\[
 |\{y\in B_{\kappa R}:u(t,x,y)<m/8\}|
 \le C R^{d+\sigma}\frac{g(t,x)}{\lambda m}.
 \tag{CFG2.3}
\]

If `g R^sigma` is small relative to the contact height, the original
obstacle is high on most of a fixed central velocity ball at the actual
contact spacetime point. This is stronger than merely controlling the
concavity of the envelope.

## CFG3 — Why this extra term is necessary, and what is still missing

For a very narrow positive velocity bump under a much broader concave
envelope, contact transport can be small while `Gamma-u` is large just
outside the narrow bump. Its weighted receiving integral can then grow
like the inverse bump width to the power `sigma`. Dropping this term can
mistakenly make such a profile appear inexpensive.

Conversely, broad affine parts of a tent can have large incoming transport
while carrying zero ordinary velocity-curvature determinant. The full
contact source retains that transport term as well. Thus neither the
canonical normal-image budget alone nor a contact-drift-only bound is the
full source premise.

No geometric height estimate from the complete three-term right side of
(CFG1.1) is established here. In particular, (CFG2.3) gives physical-fiber
information at contact spacetime points; it does not automatically provide
a positive-measure spacetime neighborhood, an inverse contact-map estimate,
or occupation nonconcentration. Any new causal-contact ABP argument must
use these remaining transition or propagation properties explicitly.
