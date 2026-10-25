# Exact odd score for a joint weighted velocity core

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary construction. It combines the joint weight
in `joint_weight_core_persistence_20261025.md` with the odd-score gain. The
root is local; branch changes and the measure of core-failure collars remain
unpaid. No projected occupation conclusion is asserted.

## JOC1 — The compatible test and its score

Let `d/2<p<(d+sigma)/2`, and write

\[
 W(z,U)=\delta^{-d}
    (1+|z|^2/\delta^2+|U|^2/r^2)^{-p},
 \qquad H(z,U)=\psi(U/r)W(z,U),
\]

where psi is a fixed smooth radial compact bump, `0<=psi<=1`, supported in
`B_2`, and `psi(z)=1-c_psi|z|^2` near zero. Define the **whole-product score**

\[
 \Xi(z,U)=-r^2\nabla_U H(z,U).
 \tag{JOC1.1}
\]

For a positive forward law mu, put

\[
 M(t,x,b)=\int W(x-y,v-b)d\mu_t(y,v),
 \quad Z(t,x,b)=\int H(x-y,v-b)d\mu_t(y,v),
\]
\[
 F(t,x,b)=\int\Xi(x-y,v-b)d\mu_t(y,v).
\]

Then the exact identity is

\[
 F=r^2\nabla_b Z.
 \tag{JOC1.2}
\]

Thus the equation `F=0` makes Z stationary in its center, including the
center dependence of W. Using only `int chi_r(v-b)W dmu=0` would not give
this identity.

For each fixed spatial offset z, H is even and Xi is odd in U. Set
`A=1+|z|^2/delta^2>=1` and `W_0=delta^(-d)A^(-p)`. Near U=0,

\[
 {D_U\Xi(z,U)\over W(z,U)}
   =2(c_\psi+p/A)I+O(|U|^2/r^2),
 \tag{JOC1.3}
\]

uniformly in A. Also, globally,

\[
 |\Xi|\le CrW,\quad |D_U\Xi|\le CW,\quad
 |\nabla_z\Xi|\le CrW/\delta,
 \tag{JOC1.4}
\]

and, on `|U|<=gamma r`, the first and third bounds improve to
`C gamma rW` and `C gamma rW/delta`. These follow by differentiating the
displayed rational profile; on the compact velocity support the ratio
`W/W_0` is bounded above and below uniformly in A.

## JOC2 — Uniform full-jump bounds, with no base-coefficient comparison

For every admissible even increment kernel,

\[
 |L_U\Xi(z,U)|\le C\Lambda r^{1-\sigma}W(z,U),
\]
\[
 |L_U\Xi(z,U)|\le
 C\Lambda\gamma r^{1-\sigma}W(z,U)
       \quad\hbox{if }|U|\le\gamma r.
 \tag{JOC2.1}
\]

To verify these uniformly in z, first work on `|U|<=4r`. All derivatives
of the compact score of order k are bounded by `C W_0 r^(1-k)`.
Splitting the centered jump integral at r gives `C Lambda W_0 r^(1-sigma)`.
The centered score difference at U=0 vanishes identically by oddness.
The translation-of-test argument of OST1, with the coefficient held at the
actual base, improves this to `C Lambda |U|W_0 r^(-sigma)` near zero.
Here W is comparable to W_0.

For `|U|>4r`, the score itself vanishes and only jumps into `B_(2r)` contribute.
The absolute integral is bounded by

\[
 C\Lambda W_0 r^{d+1}|U|^{-d-\sigma}.
\]

Divide by `r^(1-sigma)W(z,U)`. With `s=|U|/r>4`, the ratio is at most
`C s^(-d-sigma)(1+s^2/A)^p<=C s^(2p-d-sigma)`, which is bounded because
`2p<d+sigma`. This proves JOC2.1. Symmetric increment truncation preserves
the same absolute bounds.

Similarly,

\[
 |L_UH(z,U)|\le C\Lambda r^{-\sigma}W(z,U).
 \tag{JOC2.2}
\]

For sufficiently small gamma, depending on ellipticity and the fixed bump,

\[
 L_UH(z,U)\le-c\lambda r^{-\sigma}W(z,U)
       \quad\hbox{if }|U|\le\gamma r.
 \tag{JOC2.3}
\]

Indeed, H is uniformly concave in a fixed small velocity ball about zero,
with Hessian of order `-W_0/r^2`. Its positive centered difference outside
that ball is bounded by `C gamma^2 W_0`, whereas a fixed annulus of
increments of size `4r` to `5r` lands outside the bump and contributes a
fixed negative multiple of `lambda r^(-sigma)W_0`. This is the KCD argument
with constants uniform in A. No derivative of k is used.

## JOC3 — Local weighted-core roots and small material drift

Use the W-posterior `W(x-y,v-b)dmu/M`. Suppose it places at least
`1-epsilon_0` of its mass in `|v-b|<=gamma r`. For gamma and epsilon_0
sufficiently small, JOC1.3--1.4 imply

\[
 D:=\int D_U\Xi(x-y,v-b)d\mu_t(y,v)\succeq c M I,
 \qquad \|D^{-1}\|\le C/M.
 \tag{JOC3.1}
\]

The matrix is symmetric because Xi is a gradient. Its core contribution is
uniformly positive and its outside contribution has operator norm at most
`C epsilon_0 M`.

There is also a local existence statement. If the near-total weighted core
is initially centered at `b_0`, then `|F(b_0)|<=C(gamma+epsilon_0)rM(b_0)`.
The bound `|grad_b log W|<=C/r` makes W-posteriors comparable when
`|b-b_0|<=rho r`. If `rho=C_0(gamma+epsilon_0)` is small, the original core
remains inside a fixed small score ball throughout that center ball, and
JOC3.1 holds there with M comparable to M(b_0). Thus F has strictly negative
Jacobian in b and points inward on the boundary after choosing C_0 large.
Equivalently, the strictly concave function Z has an interior maximum in
that ball. The root is unique there and satisfies

\[
 |b-b_0|\le C(gamma+epsilon_0)r.
 \tag{JOC3.2}
\]

This is local uniqueness, not uniqueness among all distant velocity clusters.
Under the usual local base regularity of the smoothed weak equation, the
implicit root is differentiable or admits the AC chain rule.

At a root, differentiate F in x and along `partial_t+b dot grad_x`.
The exact numerator for the latter is the collision integral of Xi minus
the transport integral `int U dot grad_z Xi dmu`, and minus bounded killing
`int q Xi dmu` when present. JOC1--2 give

\[
 |\nabla_x b|\le C(\gamma+\epsilon_0)r/\delta,
\]
\[
 |(\partial_t+b\cdot\nabla_x)b|
 \le C\left[
 (\gamma^2+\epsilon_0){r^2\over\delta}
 +\Lambda(\gamma+\epsilon_0)r^{1-\sigma}
 +Q(\gamma+\epsilon_0)r\right].
 \tag{JOC3.3}
\]

The transport estimate uses two small factors in the narrow core and compact
velocity support outside it. The odd-score collision cancellation is still
present despite the joint spatial/velocity weight.

## JOC4 — Actual damping and positive-duration core-fraction transitions

On a local root branch set `cal Z(t,x)=Z(t,x,b(t,x))` and likewise
`cal M(t,x)=M(t,x,b(t,x))`. Weighted core dominance and JOC2 imply

\[
 \int L_UH(x-y,v-b)d\mu_t\le-c_1\lambda r^{-\sigma}\mathcal M.
\]

All derivatives of b drop out of the equation for cal Z because
`grad_bZ=0` exactly. Moreover

\[
 |\nabla_x\mathcal Z|\le C\mathcal Z/\delta,
 \qquad
 \left|\int U\cdot\nabla_zH\,d\mu_t\right|
       \le Cr\mathcal Z/\delta.
\]

Hence, for `delta>=Lr^(1+sigma)` with L large enough, along any actual path
that stays in the weighted core/root region and has `|V-b(t,X)|<=Ar`,

\[
 {d\over dt}\log\mathcal Z(t,X_t)\le-\kappa r^{-\sigma}.
 \tag{JOC4.1}
\]

Bounded nonnegative killing helps. First-large-jump killing also helps the
upper collision bound: its retained generator minus killing equals the
full generator on H minus the nonnegative removed receiving gain.

The JWP weight identities give, for a fixed center,
`|L_UW|<=Cr^(-sigma)W` and
`|U dot grad_zW|<=CrW/delta`. Also
`|grad_bM|<=CM/r`, `|grad_xM|<=CM/delta`.
Using JOC3.3 on the actual path therefore gives

\[
 \left|{d\over dt}\log\mathcal M(t,X_t)\right|
       \le C r^{-\sigma},
 \qquad
 \left|{d\over dt}{\mathcal Z\over\mathcal M}(t,X_t)\right|
       \le C r^{-\sigma}.
 \tag{JOC4.2}
\]

The second estimate also uses JOC2.2 for the absolute derivative of cal Z.
Constants are uniform in small cutoffs and require no velocity moments.

Consequently, a transition of the actual weighted fraction from at least
`1-epsilon_1` to at most `1-epsilon_2`, with
`0<epsilon_1<epsilon_2` both within the root/core regime, requires at least

\[
 c(\epsilon_2-\epsilon_1)r^\sigma
 \tag{JOC4.3}
\]

of physical time, provided the local branch and O(r) velocity neighborhood
persist during the transition. Threshold collars cannot be instantaneous
under those stated conditions. JOC3.3 and JOC4.1 also give the same
supercritical inward-tracking density loss as OST3 for this weighted core.

## JOC5 — Material remaining qualifications

The weighted denominator can have several well-separated local cores at the
same base point. The construction follows one locally unique root branch;
reselecting a center after each velocity jump would invalidate the original
AEB common-center counting. A usable multiscale argument must retain and
pay those branch changes.

A posterior fraction collar is a weighted local velocity-diversity event.
Neither JOC4.3 nor the bounded total mass of the weight proves that all such
collars have a summable occupation cost. The existing two-copy interaction
uses a different, purely spatial smoothing weight, so a transfer to this
joint weighted collar must be proved, not assumed. These are the remaining
interfaces, together with actual anchor-chain multiplicity. Independent
whole-source review is pending.
