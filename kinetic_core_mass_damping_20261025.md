# Actual-path damping of a concentrated velocity core

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked positive auxiliary lemma. It complements the compact
score center in `robust_kinetic_center_20261025.md`. No multiscale core-exit
charge or projected occupation theorem is claimed.

## KCD1 — A uniformly negative collision test at a narrow velocity core

Work in one velocity dimension. Choose an even nonnegative smooth function
`psi` with `psi(0)=1`, `psi<=1`, supported on `[-2,2]`, strictly decreasing
on the positive part of its support, and

\[
 \psi(z)=1-c_\psi z^2\quad\hbox{for }|z|\le1/2,
 \qquad c_\psi>0.
\]

Let `chi=-psi'`; it is an odd compact score with a positive linear derivative
near zero. Scaling its normalization does not change its zeros.

For every even increment kernel in `[lambda,Lambda]`, there are constants
`gamma,c,C>0`, depending only on the displayed parameters and this fixed
profile, such that

\[
 L_k[\psi((\cdot-b)/r)](v)\le-c\lambda r^{-\sigma}
       \quad\hbox{if }|v-b|\le\gamma r,
\]
\[
 |L_k[\psi((\cdot-b)/r)](v)|\le C\Lambda r^{-\sigma}
       \quad\hbox{for every }v.
 \tag{KCD1.1}
\]

The second bound is the centered second-difference estimate, split at `r`.
For the first, scale to `r=1`. On increments `|w|<=1/4`, a small fixed core
lies inside the concave quadratic part, so its centered second difference
is nonpositive. For `|w|>1/4`, the positive part is at most
`2(1-psi(v-b))<=C gamma^2`, with total contribution at most `C Lambda gamma^2`.
On a fixed annulus, for example `4<|w|<5`, both receiving values vanish and
the centered difference is at most a fixed negative constant. Its negative
contribution is at least `c lambda`. Choosing gamma small in terms of
`lambda/Lambda` proves the claim. No base-point continuity of the kernel is
used in this comparison.

Consequently, if a positive spatial posterior places at least `1-epsilon_0`
of its velocity mass in `|v-b|<=gamma r`, with epsilon_0 sufficiently small
in terms of `lambda/Lambda`, then

\[
 \int \phi_\delta(x-y)L_k[\psi((\cdot-b)/r)](v)\,d\mu_t(y,v)
 \le-c_1\lambda r^{-\sigma}m_\delta(t,x).
 \tag{KCD1.2}
\]

The operator inside the integral uses the actual kernel at `(t,y,v)`.
The proof integrates KCD1.1 against that positive posterior; it does not
replace the operator by a coefficient frozen at `x` or `b`.

## KCD2 — Compact-score stationarity removes every center derivative

Let `mu_t` be a positive forward kinetic law, optionally with bounded
nonnegative killing. Use a positive spatial kernel with
`|phi_delta'|<=C_phi phi_delta/delta`. Put

\[
 Z(t,x,b)=\int\psi((v-b)/r)\phi_\delta(x-y)\,d\mu_t(y,v).
\]

Assume a differentiable local center `b=b(t,x)` satisfies the score equation

\[
 Z_b(t,x,b(t,x))=0,
 \tag{KCD2.1}
\]

and the narrow-core condition of KCD1.2. The robust-center implicit-function
construction supplies such local roots whenever its core and denominator
conditions hold. Here the local root and the chain-rule regularity are
explicit hypotheses, not a global root-selection theorem.

Write `cal Z(t,x)=Z(t,x,b(t,x))`. The exact weak kinetic equation, tested
against the compact velocity function and the spatial smoothing kernel,
gives at a stationary score point

\[
 (\partial_t+b\partial_x)\mathcal Z
 =\int\phi_\delta L_k\psi_r(v-b)\,d\mu_t
  -\int(v-b)\psi_r(v-b)\phi_\delta'(x-y)\,d\mu_t
  -\int q\psi_r(v-b)\phi_\delta\,d\mu_t.
 \tag{KCD2.2}
\]

The last term is present only with killing rate `q>=0`. It has favorable
sign and is not normalized away. Every term involving `b_t` or `b_x` from
differentiating the velocity profile is multiplied by `Z_b` and vanishes.

For the distinct first-large-jump killing in AEK, the collision-plus-killing
operator is `L_(<=R_*)-q`, rather than `L_full-q`. Its action on this
nonnegative profile is **at most** `L_full psi_r`, since the difference is
`-integral_(|w|>R_*) psi_r(v+w-b) K(dw)<=0`. Therefore the same upper damping
estimate follows by comparison with KCD1; it does not count the large-jump
loss twice. The displayed exact identity KCD2.2 uses `L_k` for the actually
retained jump operator and `q` for its actual potential killing term.

The velocity profile has compact support, so the transport test is bounded
even for laws without a first velocity moment. Its transport error obeys

\[
 \left|\int(v-b)\psi_r(v-b)\phi_\delta'\,d\mu_t\right|
 \le {2C_\phi r\over\delta}\mathcal Z,
 \qquad
 |\partial_x\mathcal Z|\le {C_\phi\over\delta}\mathcal Z.
 \tag{KCD2.3}
\]

The spatial derivative bound uses score stationarity again. Since
`0<=cal Z<=m_delta`, if

\[
 \delta\ge L r^{1+\sigma}
\]

with `L` sufficiently large in terms of `lambda,C_phi`, KCD1.2 and KCD2.2 give

\[
 (\partial_t+b\partial_x)\mathcal Z
 \le-c_2\lambda r^{-\sigma}m_\delta
 \le-c_2\lambda r^{-\sigma}\mathcal Z.
 \tag{KCD2.4}
\]

Thus while a nearly total narrow posterior core persists, its compact-score
mass cannot be maintained by the exact full jump dynamics at this physical
smoothing scale.

## KCD3 — The same damping holds on actual receiving paths

Let an actual kinetic path stay in the local root region and satisfy
`|V_t-b(t,X_t)|<=A r`, for a fixed `A`. Along that path,

\[
 {d\over dt}\mathcal Z(t,X_t)
 =(\partial_t+b\partial_x)\mathcal Z
  +(V_t-b)\partial_x\mathcal Z.
\]

Increase `L` by a factor depending on `A`. The extra term in absolute value
is at most `A C_phi r cal Z/delta`, so it can be absorbed in KCD2.4:

\[
 {d\over dt}\log\mathcal Z(t,X_t)
 \le-c_3\lambda r^{-\sigma}.
 \tag{KCD3.1}
\]

The posterior core ensures `cal Z>0`. Integrating between any two times
before root/core/velocity-neighborhood exit gives the actual density-mass drop

\[
 \mathcal Z(t_1,X_{t_1})\le
 e^{-c_3\lambda(t_1-t_0)/r^\sigma}
 \mathcal Z(t_0,X_{t_0}).
 \tag{KCD3.2}
\]

This includes an AEB post-jump receiving segment with `A` large enough, as
long as the same local robust root and core condition persist. No prescribed
free-flight replacement, kernel stability, or outgoing-label independence is
used. The statement works for all `0<sigma<2`; no velocity moments are needed
for the compact tests themselves.

## KCD4 — What remains unpaid

KCD3 stops if the narrow posterior core disappears, a local score branch
cannot be continued, or the path leaves its O(r) velocity neighborhood.
Those stopping events cannot be assigned zero cost. Likewise, exponential
decay at one scale cannot be summed as total negative variation of logdensity:
later compression and changing smoothing scales remain material.

The lemma gives a direct core-mass damping mechanism, stronger than merely
bounding the speed of a robust center. It does not say that actual paths
spend most of their time in a narrow core at the kinetic scale, nor that the
complement has a summable true-path variance cost. Those are exactly the
remaining interfaces to the projected occupation problem.
