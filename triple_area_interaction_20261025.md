# Three-copy kinetic area and projective variables

Written 2026-10-25 during the active six-hour window by the
`compactness_rigidity` worker. These are auxiliary full-kernel calculations,
not a proof of projected occupation or of the target estimate. The
probabilistic assertions are conditional on existing independent kinetic
processes with the explicitly stated compensators. Put `sigma=2s`.

## TAI1 — A transport-invariant area with the actual jump operator

In dimension one let three independent copies satisfy

\[
 dX_i=V_i\,dt,\qquad i=1,2,3,
\]

with pure-jump velocity semimartingales, no continuous martingale part,
zero drift under symmetric truncation, and predictable even jump densities

\[
 \lambda |w|^{-1-\sigma}\leq k_i(t,w)
 \leq\Lambda |w|^{-1-\sigma}.
\]

The coefficients may depend on each copy's whole history. No continuity,
pair symmetry, or agreement of the three current kernels is used. Assume
the copies exist on `[0,T]`, their initial positions and velocities are
bounded, and the bounds hold globally. Localization versions stop before
leaving a region on which these conditions hold. Independent copies have
no simultaneous nonzero velocity jumps almost surely.

Write

\[
 a=X_2-X_1,\quad b=X_3-X_2,\quad \ell=a+b,
 \qquad
 D=b(V_1-V_2)-a(V_2-V_3).
\]

No ordering is needed in this subsection. The exact identity is

\[
 dD=b\,dV_1-\ell\,dV_2+a\,dV_3. \tag{TAI1.1}
\]

Indeed, `a'=V_2-V_1` and `b'=V_3-V_2`, so the two products of velocity
differences in the transport derivative cancel. The position factors
are continuous and of finite variation, hence give no jump product term.
For `sigma>1`, after the integrability checks below, `D` is a martingale.
For `sigma<=1` it is safer to retain the centered-jump-semimartingale
description: absolute first moments of the large jumps need not exist.

At a fixed state set

\[
 (A_1,A_2,A_3)=(b,-\ell,a),\qquad
 S=|a|^\sigma+|b|^\sigma+|\ell|^\sigma.
\]

The effective jump density of `D` is

\[
 k_D(z)=\sum_{A_i\ne0}\frac1{|A_i|}k_i(z/A_i).
\]

It is even and satisfies the exact structural bounds

\[
 \lambda S|z|^{-1-\sigma}\leq k_D(z)
 \leq\Lambda S|z|^{-1-\sigma}. \tag{TAI1.2}
\]

When `S=0`, the effective jump measure is zero. This uses the full actual
jump law; it is not a finite-moment closure.

## TAI2 — Positive area-potential budgets

First suppose `1<sigma<2`. At `D!=0`, direct symmetrization gives

\[
 L_D|D|=\sum_i\int_{\mathbb R}
       (|A_iw|-|D|)_+ k_i(w)\,dw
 \geq \frac{2\lambda}{\sigma(\sigma-1)}
       S|D|^{1-\sigma}. \tag{TAI2.1}
\]

At `D=0,S>0`, the right side is infinite. At `S=0` define it as zero.
Smooth convex approximations to the absolute value have nonnegative
generators. Dynkin's formula after stopping in bounded sets, then Fatou
and uniform integrability of the endpoints, yield

\[
 \frac{2\lambda}{\sigma(\sigma-1)}
 \mathbb E\int_0^T S_t|D_t|^{1-\sigma}\,dt
 \leq \mathbb E|D_T|-\mathbb E|D_0|. \tag{TAI2.2}
\]

This inequality avoids requiring a separate nonsmooth Tanaka equality.

There is an all-`sigma` version. The positive-power barrier proved in
`velocity_slab.md`, VS1, supplies `p<sigma`, `epsilon=sigma-p>0`, and

\[
 \phi_\rho(z)=(\rho^2+z^2)^{p/2},\qquad
 L_D\phi_\rho(D)\geq cS(\rho+|D|)^{-\epsilon}\geq0. \tag{TAI2.3}
\]

The constants depend only on `sigma,lambda,Lambda`. Thus

\[
 c\mathbb E\int_0^T S_t(\rho+|D_t|)^{-\epsilon}\,dt
 \leq\mathbb E\phi_\rho(D_T)-\mathbb E\phi_\rho(D_0),
 \qquad 0<\rho\leq1. \tag{TAI2.4}
\]

Here is the endpoint justification, which is useful because `S` itself
can lack an integrable critical moment. For every `q<sigma`, the usual
small-jump martingale / large-jump split gives a uniform `q` moment of
`sup_{t<=T}|V_i(t)|`. The same holds for `sup|X_i|`, by integration of
the kinetic equation. Expand

\[
 D=X_3V_1-X_2V_1-X_3V_2+X_1V_2+X_2V_3-X_1V_3. \tag{TAI2.5}
\]

Every product has different copy indices. Independence therefore gives

\[
 \mathbb E\sup_{t\leq T}|D_t|^q
 \leq C_q\sum_{i\ne j}
  \mathbb E\sup|X_i|^q\;\mathbb E\sup|V_j|^q<\infty. \tag{TAI2.6}
\]

Choose `q` strictly between `p` and `sigma`. This provides the endpoint
uniform integrability in (TAI2.4), even for a common localization stopping
time: the stopped terms are dominated by the unstopped suprema in
(TAI2.6). The generator is nonnegative, so Fatou suffices for its integral;
an unjustified global integrable bound on `S` is unnecessary. For
(TAI2.2) take `1<q<sigma`. The same argument applies with a bounded
stopping time in place of `T`.

These estimates charge near-collinearity, weighted by the spatial size
of the triple. They do not give a span-independent nonconcentration
estimate for its spatial projection.

## TAI3 — Exact normalized equations on an ordered episode

Now stop on an interval where `X_1<X_2<X_3`; in particular `ell>0`.
Define

\[
 \theta=\frac{X_2-X_1}{\ell}\in(0,1),\qquad
 C=\frac D\ell=(1-\theta)V_1-V_2+\theta V_3,
 \qquad U=\frac{V_3-V_1}{\ell}.
\]

The exact equations are

\[
 \begin{split}
 d\ell&=U\ell\,dt,\\
 dC&=(1-\theta)dV_1-dV_2+\theta dV_3-UC\,dt,\\
 dU&=\ell^{-1}(dV_3-dV_1)-U^2dt,\\
 d\theta&=-\frac C\ell\,dt.
 \end{split} \tag{TAI3.1}
\]

The last identity follows from
`a'=V_2-V_1=theta(V_3-V_1)-C`. In particular the normalized middle position
is driven by an integrated noisy deviation from the affine line joining
the outer particles.

The effective jump kernel of `C` has amplitude

\[
 (1-\theta)^\sigma+1+\theta^\sigma\in[1,3],
\]

so it is uniformly elliptic independently of the spatial span. The
middle-copy jumps have coefficient `-1`; they do not change `ell` or
`U` directly. Outer-copy jumps affect both `C` and `U`, and this
correlation must be retained in joint tests.

Expansion (`U>0`) damps `C`; compression (`U<0`) amplifies it. However,
removing the expansion drift exactly loses the spatial normalization.
For any powers for which the expression is defined,

\[
 T[\ell^a|C|^\beta]=(a-\beta)U\ell^a|C|^\beta. \tag{TAI3.2}
\]

Cancellation for all `U` requires `a=beta`, returning `|D|^beta`.
In particular,

\[
 T[\ell|C|^\beta]=(1-\beta)U\ell|C|^\beta.
\]

For `beta=1` and `sigma>1`, (TAI2.1) becomes, up to structural factors,
the positive production `ell |C|^{1-sigma}`. It still vanishes with the
span. More generally a smooth first integral depending only on `(ell,C)`
must solve `ell F_ell-C F_C=0`, and hence is locally a function of `D`.
No span-independent positive budget follows merely by algebraic
normalization.

Away from `C=0`, the transport part of
`log|C|-log(1/ell)=log|D|` also cancels. The quantity `1/ell` is only a
geometric proxy for density; it cannot be replaced by an actual projected
density without a separate theorem. Moreover the jump operator of a
logarithm does not inherit the convex positivity in (TAI2.1).

## TAI4 — Rank switches and the remaining stopping problem

At an isolated transverse meeting of two neighboring positions, reorder
the labels. The alternating area `D` changes sign, while `|D|`, the
outer span, and `|C|` remain continuous. The derivative of the outer
span jumps upward by the relative velocity of the meeting pair. These
statements are exact for such a meeting with no simultaneous velocity
jump; they are not an assertion that all rank switches form a finite
set or that a global trace formula is automatic.

The useful unresolved local question is an exit-or-expansion estimate.
At spatial scale `ell ~ r^(1+sigma)`, kinetic time `r^sigma`, and
relative velocity scale `r`, the uniform noise in `C` should either
move `theta` out of `(0,1)` or force appreciable expansion of `ell`.
A crossing at velocity gap of order `r` carries a velocity-weighted
crossing charge of order `r`. Establishing a quantitative version with
the actual adapted outer paths, and summing it without losing the
density weight, is not done here.

Even the naive favorable scaling would give only
`r^sigma/r=r^(sigma-1)` from a bounded total crossing charge. For
`sigma>1` this is a fractional projected energy gain, not uniform
integrability on arbitrary measurable spacetime sets. For `sigma<=1`
that particular scaling gives no vanishing modulus. A plain terminal
near-affine-line estimate is also insufficient: `terminal_affine_barrier.md`
already supplies one after conditioning on two independent outer copies.

## Status and dependencies

TAI1--TAI3 are author-checked exact identities and conditional potential
estimates. The only imported positive barrier is VS1 in
`velocity_slab.md` (blob `3f65b913c359299715b94c7002dc9d2f8d9a5619`).
TAI4 records a precise open continuation, not a proved exit theorem.
No new assumption has been added to the target, and no target resolution
is claimed.
