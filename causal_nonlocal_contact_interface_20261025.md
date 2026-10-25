# A nonlocal contact bound for the fiber-integrated causal Monge--Ampere product

**Status.** Author-checked conditional interface, not a solution. It uses the
smooth complementarity statement for the causal velocity-concave envelope in
`causal_concave_envelope_20261025.md` (frozen
`a8e05967a60e1445c4d611c3e30fcb98b4a2068f`). Its geometric envelope estimate
and nonsmooth passage remain unproved. The central-tail calculation follows
the independently reviewed CFM mechanism, but its use to bound an entire
velocity gradient image and a fiber-integrated product is derived here.

## CNC1 — Localized obstacle and exact smooth scope

Write `sigma=2s`, let `0<lambda<=Lambda`, and put

\[
 \kappa=\frac18\sqrt{\lambda/\Lambda},\qquad 0<r\le\kappa R.
\]

Let `u>=0` be a smooth bounded obstacle, compactly supported in velocity
inside `B_r`. Suppose, for almost every `(t,x,v)` where needed,

\[
 Tu-\mathcal M^+u\le g(t,x),\qquad g\ge0,
 \tag{CNC1.1}
\]

where

\[
 \mathcal M^+u
 =\frac12\int\{\Lambda(\delta_w^2u)_+
                  -\lambda(\delta_w^2u)_-\}|w|^{-d-\sigma}\,dw.
\]

Any subsolution for one of the target kernels has (CNC1.1). The source is
independent of velocity, an essential feature of this interface.

Let `Gamma` be its least causal velocity-concave majorant on `B_R`, with
zero velocity boundary trace, extended by zero outside `B_R`. For the
calculation below assume that `Gamma` is `C^1` in `(t,x)` and `C^2` in `v`
on the open velocity ball, so that smooth complementarity holds. Define

\[
 H=-D_v^2\Gamma\ge0,\quad Q=(T\Gamma)\det H\ge0,
 \qquad J(t,x)=\int_{B_R}Q(t,x,v)\,dv.
\]

Then for almost every `(t,x)`,

\[
 J(t,x)\le C_{d,\sigma,\lambda,\Lambda}
              R^{d(\sigma-1)}g(t,x)^{d+1}.
 \tag{CNC1.2}
\]

This is a full-fiber integral bound. A geometric estimate using only a
central-fiber integral would be false for envelopes flat throughout the
central velocity region. The small support of the obstacle is what makes
the full integral reduce to the central contacts here.

## CNC2 — A central contact controls the entire nonlocal concavity gap

At a contact `v_0` with `u(t,x,v_0)=Gamma(t,x,v_0)>0`, necessarily
`|v_0|<r<=kappa R`. Suppress `(t,x)` and write

\[
 P_\Gamma=\int(\delta_w^2\Gamma(v_0))_+\,\nu(dw),\qquad
 N_\Gamma=\int(\delta_w^2\Gamma(v_0))_-\,\nu(dw),
 \quad \nu(dw)=|w|^{-d-\sigma}\,dw.
\]

For completeness, concavity and the zero boundary imply

\[
 |D_v\Gamma(v_0)|\le\frac{\Gamma(v_0)}{R-|v_0|}.
\]

Positive second differences are possible only when exactly one receiver is
outside the velocity ball. They are supported in
`(1-kappa)R<|w|<(1+kappa)R` and are at most
`2kappa Gamma(v_0)/(1-kappa)`. Meanwhile the far-tail negative gap is

\[
 N_{\rm far}=\frac{2|\mathbb S^{d-1}|}{\sigma}
       \Gamma(v_0)((1+\kappa)R)^{-\sigma}.
\]

It follows that

\[
 \frac{\Lambda P_\Gamma}{\lambda N_{\rm far}}
 \le \frac{\Lambda}{\lambda}\frac{\kappa}{1-\kappa}
   \left[\left(\frac{1+\kappa}{1-\kappa}\right)^\sigma-1\right]
 \le\frac{4(\Lambda/\lambda)\kappa^2}{(1-\kappa)^3}
 \le\frac{32}{343}<\frac12.
\]

Thus

\[
 \mathcal M^+\Gamma(v_0)
 \le-\frac\lambda4N_\Gamma.
 \tag{CNC2.1}
\]

Global receiver domination `u<=Gamma`, including the zero extensions, and
equality at the contact imply `M^+u<=M^+Gamma`. Smooth contact also gives
`Tu=T Gamma`. Therefore

\[
 g(t,x)\ge T\Gamma(t,x,v_0)+\frac\lambda4N_\Gamma(t,x,v_0).
 \tag{CNC2.2}
\]

There is no hidden pointwise choice of the source here. For almost every
fixed `(t,x)`, (CNC1.1) holds for almost every `v`. Its left side is continuous
in `v` for the stipulated smooth compact-velocity obstacle, so it holds for
every velocity of that fiber. All subsequent assertions are made only on
these full-measure spacetime fibers.

## CNC3 — From one contact gap to the whole central gradient image

Let `p_0=D_v Gamma(v_0)` and define the convex supporting-plane gap

\[
 W(y)=\Gamma(v_0)+p_0\cdot(y-v_0)-\Gamma(y)\ge0
 \qquad (y\in B_R).
\]

On the ball `|w|<4kappa R`, both receivers are in `B_R`, because
`|v_0|+4kappa R<=5kappa R<R`. Hence

\[
 \int_{|w|<4\kappa R}W(v_0+w)|w|^{-d-\sigma}\,dw
 \le\tfrac12N_\Gamma.
 \tag{CNC3.1}
\]

Put `a=kappa R`. Removing the weight on this ball yields
`integral W <= C a^{d+sigma} N_Gamma`. For any `y` in `B_{3a}(v_0)`,
the ball `B_a(y)` lies in `B_{4a}(v_0)`. Convexity and Jensen's inequality
therefore give

\[
 \sup_{B_{3a}(v_0)}W\le C a^\sigma N_\Gamma.
\]

For `y` in `B_{2a}(v_0)`, comparison with the points `y+/-a e` in each
unit direction and `W>=0` then gives

\[
 |D W(y)|\le C a^{\sigma-1}N_\Gamma.
\]

Since `B_r` lies in `B_{2a}(v_0)`, (CNC2.2) implies

\[
 D_v\Gamma(B_r)\subset
 B_{C a^{\sigma-1}g(t,x)}(p_0).
 \tag{CNC3.2}
\]

The usual convex gradient-area identity, here also obtained directly by the
area formula on the positive-Jacobian set, gives

\[
 \int_{B_r}\det(-D_v^2\Gamma)\,dv
 \le C a^{d(\sigma-1)}g(t,x)^d.
 \tag{CNC3.3}
\]

To see why the area formula has no multiplicity loss, if two points of a
convex differentiable function share the same gradient, the function is
affine on their segment. At a point with positive definite Hessian this is
impossible. Thus every gradient attained on the positive-determinant set has
only one preimage; the zero-determinant part contributes no integral. The
same conclusion is the standard Aleksandrov gradient-image definition of
Monge--Ampere mass.

## CNC4 — Fiber integration, and the exact missing geometric theorem

Off the obstacle contact set, smooth complementarity gives `Q=0`. At a
contact with `Gamma=u=0`, nonnegativity and differentiability give
`T Gamma=0` in the interior. Hence `Q` can be positive only at a positive
contact, which belongs to `B_r` by the velocity support of the obstacle.

If a fiber has no positive contact, `J=0`. Otherwise choose one positive
contact to obtain (CNC3.3). At every positive contact, (CNC2.2) gives
`T Gamma<=g`; combining this with vanishing off contact gives

\[
 J=\int_{B_r}Q\le g\int_{B_r}\det H
 \le C R^{d(\sigma-1)}g^{d+1},
\]

which proves (CNC1.2).

This calculation avoids a false pointwise Hessian estimate from a nonlocal
gap and does not replace local affine-face curvature by a nonlocal quantity
that fails to vanish off contact. It instead uses one nonlocal contact to
bound the complete relevant velocity gradient image on its spacetime fiber.

The still-unproved route would require a geometric estimate controlling the
height of a causal velocity-concave envelope by an appropriate norm of
`J(t,x)=integral_v (T Gamma)det(-Gamma_vv)`, together with a rigorous
nonsmooth formulation of the product/complementarity and an approximation
argument preserving this fiber estimate. CCE4 excludes subcritical powers;
the critical logarithmic probe being developed separately also needs to be
considered. No such geometric theorem or nonsmooth passage is claimed here.
