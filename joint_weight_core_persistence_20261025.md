# Joint kinetic weights give a clock for local-core changes

Written by `/root/backward_coupling`, 2026-10-25. Status: author-checked
positive auxiliary result. No multiscale covering or projected occupation
theorem is claimed. The joint-weight idea was independently developed in
conversation with `/root/fresh_projected_mechanism`, who owns the separate
weighted-score/root continuation. Root was informed before this proof was
written.

## JWP1 — A bounded positive joint weight with relative generator control

Let `d>=1`, `0<sigma<2`, and choose

\[
 \frac d2<m<\frac{d+\sigma}{2}.
\]

For `r,delta>0`, define

\[
 W_{r,\delta}(z,a)
 =c_m\delta^{-d}\left(1+\frac{|z|^2}{\delta^2}
                         +\frac{|a|^2}{r^2}\right)^{-m},
 \tag{JWP1.1}
\]

where c_m makes `integral W(z,0) dz=1`. Only spatial integrability is used:

\[
 \int_{\mathbb R^d}W_{r,\delta}(z,a)\,dz
 =\left(1+|a|^2/r^2\right)^{d/2-m}\le1.
 \tag{JWP1.2}
\]

The weight need not be integrable on the whole `(z,a)` space, and no such
integrability is asserted. Direct differentiation gives

\[
 |\nabla_z W|\le C\delta^{-1}W,\quad
 |\nabla_a W|\le Cr^{-1}W,\quad
 |a|\,|\nabla_zW|\le C(r/\delta)W.
 \tag{JWP1.3}
\]

The last inequality uses
`(|a|/r)(|z|/delta)/(1+|a|^2/r^2+|z|^2/delta^2)<=1/2`.
It is the feature that a product of independent spatial and velocity weights
would lack.

For every even increment coefficient `0<=k(w)<=Lambda`, with no regularity
in its base dependence,

\[
 \left|\frac12\int\delta_w^2 W(z,a)
                      k(w)|w|^{-d-\sigma}\,dw\right|
 \le C\Lambda r^{-\sigma}W(z,a).
 \tag{JWP1.4}
\]

The same bound holds for a symmetrically truncated jump operator. Here and
below constants depend on d,sigma,m and the stated fixed profiles.

**Proof of the relative collision bound.** For `F(v)=(1+|v|^2)^(-m)`,

\[
 \int|\delta_w^2F(v)||w|^{-d-\sigma}dw\le C F(v).
 \tag{JWP1.5}
\]

On bounded v this follows from bounded second derivatives and bounded F.
For `R=|v|>=2`, split at `|w|=R/2`. The inner integral is at most
`C R^(-2m-sigma)`, by the Hessian bound. In the outer integral the subtracted
base values and receiving points with `|v+w|>R/2` contribute at most the
same quantity. The remaining receiving region has `|w|` comparable to R,
and its integral is at most

`C R^(-d-sigma) integral F(y)dy <=C R^(-d-sigma)`.

The last integral is finite because `2m>d`. Both displayed bounds are at
most `C R^(-2m)` because `2m<d+sigma`. Treat the other receiving term by
changing w to -w. This proves JWP1.5.

At fixed z, set `A=1+|z|^2/delta^2>=1`. The velocity profile is a constant
multiple of `(A+|a|^2/r^2)^(-m)`. Scaling its width to `r sqrt(A)` applies
JWP1.5 and gives the sharper bound
`C Lambda r^(-sigma) A^(-sigma/2) W`, which implies JWP1.4. The coefficient
is merely bounded during this scaling; no translation or continuity of
coefficients at different base states is involved.

## JWP2 — Relative variation along an actual kinetic path

Let `mu_t` be the finite positive laws of an actual forward kinetic process,
optionally killed at a bounded hazard `0<=q<=Q`. Its velocity jump kernel is
even and bounded above by the stable kernel. Assume the actual weak equation
for bounded smooth tests with bounded transport derivatives, as supplied by
the constructed cutoff laws. Set

\[
 M(t,x,b)=\int W_{r,\delta}(x-y,v-b)\,d\mu_t(y,v).
 \tag{JWP2.1}
\]

The weight is strictly positive, so M is positive while the law has positive
mass. Let `(X_t,V_t)` be an actual receiving path, and let `b_t` be an adapted
absolutely continuous center along it. On an interval suppose

\[
 |V_t-b_t|\le A_0r,\qquad
 |\dot b_t|\le B_0r^{1-\sigma}.
 \tag{JWP2.2}
\]

The measure mu_t is the deterministic actual law; it is evaluated at random
parameters `(X_t,b_t)`. The exact common-time chain rule gives

\[
 \begin{aligned}
 \frac d{dt}M(t,X_t,b_t)
 =\int\big[&(V_t-v)\cdot\nabla_z W
        -\dot b_t\cdot\nabla_aW\\
       &+L_{k(t,y,v)}W-q(t,y,v)W\big]d\mu_t(y,v).
 \end{aligned}
 \tag{JWP2.3}
\]

Therefore

\[
 \left|\frac d{dt}\log M(t,X_t,b_t)\right|
 \le C\left[\Lambda r^{-\sigma}
            +(1+A_0)r/\delta+B_0r^{-\sigma}+Q\right].
 \tag{JWP2.4}
\]

No first or second velocity moment is required. In particular, at
`delta=L r^(1+sigma)` and `r<=r_0`, this is at most

\[
 C_*r^{-\sigma},\qquad
 C_*=C[\Lambda+(1+A_0)/L+B_0+Qr_0^\sigma].
 \tag{JWP2.5}
\]

For rigor in a merely weak time setting, use the weak-equation versions of
M and its parameter derivatives. On compact parameter sets, the test, its
transport derivative and collision term are bounded, and the same is true
for any fixed number of parameter derivatives. Thus M is locally absolutely
continuous in time with values in C1 of the parameters. At almost every time
its derivative is continuous in `(x,b)`, with one common exceptional set of
times. This supplies the chain rule on the actual path. It does not evaluate
a generic spacetime-a.e. derivative on a singular path. Alternatively this
regularity can be imposed explicitly when an actual-law construction has
not yet been checked against these bounded tests.

## JWP3 — A compact velocity-core fraction has a genuine time scale

Choose a smooth radial bump `0<=psi<=1`, supported in `B_2`, with
`psi(a)=1-c_psi|a|^2` on a fixed neighborhood of zero and decreasing radially.
Let

\[
 Z(t,x,b)=\int\psi((v-b)/r)W_{r,\delta}(x-y,v-b)\,d\mu_t(y,v),
 \qquad R=Z/M\in[0,1].
 \tag{JWP3.1}
\]

The compact-product test `G(z,a)=psi(a/r)W(z,a)` satisfies

\[
 |L_kG(z,a)|\le C\Lambda r^{-\sigma}W(z,a),
 \quad |\nabla_aG|\le Cr^{-1}W,
 \quad |a|\,|\nabla_zG|\le C(r/\delta)W.
 \tag{JWP3.2}
\]

To verify the first bound, scale r to one and write
`W=C(A+|a|^2)^(-m)`. For `|a|<=4`, local second derivatives of G and its
global supremum are bounded by `C A^(-m)`, which is comparable to W at the
base. For `|a|>4`, G vanishes at the base and only receivers in `B_2` matter;
the generator is at most `C Lambda A^(-m)|a|^(-d-sigma)`. Dividing by
`(A+|a|^2)^(-m)` is uniformly bounded because A>=1 and `2m<d+sigma`.
This proves the claim, including the distant velocity receivers.

Apply JWP2.3 to G, then differentiate the ratio. Under JWP2.2 and the physical
scale relation,

\[
 \left|\frac d{dt}R(t,X_t,b_t)\right|\le C_*'r^{-\sigma},
 \tag{JWP3.3}
\]

where `C_*'` has the same allowed dependence as C_* and also depends on psi.
Consequently, a transition of R from level `a` to level `b`, `a!=b`, requires
at least

\[
 |b-a|r^\sigma/C_*'
 \tag{JWP3.4}
\]

units of actual time, provided the path and center bounds persist through
that transition. For a first crossing between two fixed levels, the entire
intervening range is traversed continuously. Thus a core failure defined by
two separated ratio thresholds cannot be charged to an instantaneous event
under these hypotheses.

The ratio controls the weighted posterior
`W dmu/M`. For example, if this posterior puts at least `1-epsilon` in
`|v-b|<=gamma r`, then `R>=1-C gamma^2-epsilon`. Conversely, for fixed gamma
inside the strictly decreasing part, there is `c_gamma>0` such that

\[
 \frac1M\int_{|v-b|\ge\gamma r}W\,d\mu
 \le\frac{1-R}{c_\gamma}.
 \tag{JWP3.5}
\]

This weighted core is not declared equivalent to a core for the unweighted
spatial posterior. In fact `M<=m_delta` for the spatial kernel `W(z,0)`, and
there is no reverse comparison without an additional velocity assumption.

## JWP4 — Compatible negative damping, with its stationarity hypothesis

The same compact-product test has a negative full-class collision bound in
a sufficiently narrow core:

\[
 L_kG(z,a)\le-c\lambda r^{-\sigma}W(z,a)
 \quad\text{for }|a|\le\gamma r,
 \tag{JWP4.1}
\]

with gamma small in terms of the structural constants and psi. To prove it,
scale r=1. The product is uniformly concave near zero, relative to `A^(-m)`,
so small centered increments have nonpositive second difference. For larger
increments its positive part is at most
`2[G(z,0)-G(z,a)]<=C gamma^2 A^(-m)`. On a fixed annulus outside the support
of psi both receiving values vanish, giving a fixed negative contribution
`-c lambda A^(-m)`. Small gamma makes this dominate the positive part.
Since W is comparable to `A^(-m)` in the core, JWP4.1 follows.

Together with JWP3.2, a nearly total W-posterior core gives
`integral L_kG dmu <=-c_1 lambda r^(-sigma)M`. If a center is stationary for
this *exact* compact-product mass,

\[
 \nabla_b Z(t,x,b)=0,
 \tag{JWP4.2}
\]

the center-motion term in the chain rule vanishes. Along a path satisfying
`|V-b|<=A_0r`, its remaining transport term is bounded by
`C(1+A_0)(r/delta)Z`, because G is compact in velocity. Killing has favorable
sign. For L sufficiently large, therefore,

\[
 \frac d{dt}\log Z(t,X_t,b_t)\le-c_2\lambda r^{-\sigma}
 \tag{JWP4.3}
\]

while the core, stationary branch and path neighborhood persist. For killing
at the first large jump, compare its actual operator
`L_(retained)G-qG` with `L_full G`: their difference is the negative incoming
tail `-integral_(discarded) G(v+w)K(dw)`. Thus the same upper damping bound
holds without counting the tail loss twice. Stationarity
for `integral chi_r(v-b)W dmu` is not automatically JWP4.2: differentiating Z
also differentiates W. That extra term must be handled by the separate
weighted-root argument, rather than silently removed here.

## Scope and remaining interfaces

JWP1–3 provide a moment-free clock for changes of a velocity-local posterior
core, including tails and bounded killing. They do not supply the adapted
center speed hypothesis by themselves. JWP4 records the compatible damping
under exact stationarity. A weighted-score construction may supply center
motion and replace exact stationarity with a paid error, but that calculation
is separate.

Further missing steps are an actual ordered emission recursion, a bound for
its core-failure multiplicity across scales, and transfer from these local
joint weights to arbitrary projected receiving sets. The lower bound is
used in JWP4, while JWP1–3 require only the upper stable bound and increment
evenness. No projected uniform integrability or Holder estimate is asserted.
