# A common-origin curved Cantor fan and the missing stochastic branching step

**Status: CHECKED by a written author calculation and inspected primary source; independent review requested.** These are geometric toy statements. The processes below do not have the increment-even uniformly elliptic jump characteristics in the target. No counterexample to that target, or to its projected-occupation premise for actual admissible processes, is claimed.

## CF1 — Common origin, a full initial velocity density and arbitrarily small curvature do not imply projected occupation

For every `T>0` and `epsilon>0` there is a probability law on smooth paths `(X_t,V_t)`, `0<=t<=T`, in one spatial dimension with all the following properties:

1. `X_0=0` almost surely and `V_0` is uniform on `[0,1]`.
2. `dX_t/dt=V_t` and `|dV_t/dt|<=2 epsilon/3`.
3. Uniformly in time and intervals `I`, `P(V_t in I)<=C |I|^{1/2}` (with the harmless bound by one understood).
4. A single compact set `E subset [0,T] times R` of two-dimensional Lebesgue measure zero contains `(t,X_t)` for every path and every time.

In particular the projected spacetime occupation has its full mass `T` on `E`. Common starting position, full-density initial directions, a uniform velocity slab modulus, and even an arbitrarily small deterministic acceleration bound do not by themselves imply arbitrary-set projected occupation control.

### Construction and proof

Let
\[
C=\left\{\sum_{j=1}^{\infty}a_j4^{-j}:a_j\in\{0,1\}\right\}\subset[0,1/3].
\]
Let `U,W` be independent random variables with independent fair digits in this expansion. Set
\[
V_0=U+2W,\qquad
X_t=t(U+2W)+\epsilon t^2W,\qquad
V_t=U+(2+2\epsilon t)W.
\tag{CF1.1}
\]
The base-four digits of `V_0` are `a_j+2b_j`, which are independent and uniform on `{0,1,2,3}`. Thus `V_0` is uniform on `[0,1]`; ambiguous expansions form a null set. The derivative identities and the acceleration bound are immediate. In particular
\[
|X_t-tV_0|\le\epsilon t^2/3,
\qquad |V_t-V_0|\le2\epsilon t/3.
\]

The Cantor probability `mu_C` obeys `mu_C(I)<=C_0 |I|^{1/2}`. For completeness, choose `k` such that `4^{-(k+1)}<|I|<=4^{-k}`. The level-`k` cylinder intervals have length `4^{-k}/3`, mass `2^{-k}`, and separated left endpoints at distance at least `4^{-k}`. Hence `I` meets at most two such intervals and its mass is at most `2^{1-k}<=4|I|^{1/2}`. Lengths exceeding one are harmless. Conditioning on `W` gives the claimed velocity slab bound at every time.

The set `C times C` is a homothetic copy, by factor `1/3`, of the four-corner Cantor product with base-four digits `{0,3}`. That product has finite one-dimensional spherical measure and is purely unrectifiable. The Besicovitch projection theorem therefore gives
\[
\mathcal L^1(C+aC)=0\quad\hbox{for Lebesgue-almost every }a\in\mathbb R.
\tag{CF1.2}
\]
Here `(u,w) mapsto u+aw` differs from orthogonal projection in direction `(1,a)` only by a nonzero scalar; on bounded slope intervals, the slope-to-angle map and its inverse are Lipschitz. This verifies the change from almost every direction to almost every slope.

Define the compact set
\[
E=\{(t,t[u+(2+\epsilon t)w]):0\le t\le T,\ (u,w)\in C^2\}.
\tag{CF1.3}
\]
For almost every `t>0`, (CF1.2) and the nonzero derivative of `t mapsto 2+epsilon t` imply that its spatial section `E_t=t[C+(2+epsilon t)C]` has length zero. Fubini gives `|E|=0`. Every path (CF1.1) lies in `E` by construction. This proves all four assertions.

### Primary-source verification

The inspected primary source is Terence Tao, *A quantitative version of the Besicovitch projection theorem via multiscale analysis*, arXiv:0706.2646v2, 15 May 2008, [PDF](https://arxiv.org/pdf/0706.2646). Theorem 1.6 (printed page 2) gives the zero-Favard-length conclusion for finite-length purely unrectifiable sets. Example 1.8 (printed page 3) verifies those hypotheses for the product with digits `{0,3}`. Proposition 1.16 (printed pages 6–7) also supplies the two-null-projection criterion. These precise statements and their surrounding definitions were inspected. Only this projection fact is imported; the path construction and estimates above are the present calculation.

### Spatial dimensions two and three

For any `d>=2`, adjoin independent uniform variables `Z_2,...,Z_d` and put
\[
X_t^{(d)}=(X_t,tZ_2,\ldots,tZ_d),\qquad
V_t^{(d)}=(V_t,Z_2,\ldots,Z_d).
\]
The initial velocity is uniform on `[0,1]^d`, every path starts at the origin, and the acceleration bound is unchanged. The compact receiving set with sections `E_t times [0,t]^{d-1}` has zero measure in **spacetime dimension `d+1`** and carries the full projected occupation. Thus simply restricting the spatial dimension to two or three does not remove this geometric obstruction. This is a curved-path construction, not an application of a spatial-dimension-`d` straight-line Kakeya theorem.

### Exact failure of admissibility

The velocity paths have nonzero continuous finite-variation drift `2 epsilon W`; they have no jumps at all. In particular there is neither the target's zero velocity drift nor its positive jump lower bound. A nonconstant continuous finite-variation path cannot be a local martingale. This is therefore not an admissible zero-drift stable-like construction. The conclusion is only that a branching argument must use the actual stochastic jump characteristics, rather than derive arbitrary-set control from tangent directions, tube proximity, or a curvature estimate alone.

## CF2 — One independent random reset regularizes this particular curved fan

This elementary calculation identifies a genuine source of branching regularization but keeps its restricted independence assumptions explicit. Fix `t>0`. Draw two independent copies `(U_i,W_i)` of the Cantor pair, set `v_i=U_i+2W_i`, and independently draw `tau` uniformly in `(0,t)`. Follow the first parabolic segment until `tau`, then reset the velocity and start an independent second segment with its own elapsed-time clock. Its terminal position is
\[
Y_t=\tau v_1+\epsilon\tau^2W_1
 +(t-\tau)v_2+\epsilon(t-\tau)^2W_2.
\tag{CF2.1}
\]
The law of `Y_t` is absolutely continuous. More quantitatively, for every measurable set `A subset R` of finite length `m`,
\[
\mathbb P(Y_t\in A)
 \le\min\left\{1,C\left(\frac{m}{\epsilon t^2}\right)^{1/3}\right\},
\tag{CF2.2}
\]
where `C` is absolute.

To prove this, condition on the two Cantor pairs. The right side of (CF2.1), as a function of `tau`, is a quadratic polynomial with leading coefficient
\[
q=\epsilon(W_1+W_2)>0
\]
almost surely. A quadratic `q(r-r_0)^2+c` pushes Lebesgue measure on the full real line to a measure with density `1/[sqrt(q) sqrt(y-c)]` on `y>c`. Restricting `r` to `(0,t)` only decreases that measure. Rearrangement of the decreasing density gives
\[
\mathbb P(Y_t\in A\mid U_i,W_i)
 \le\min\{1,2\sqrt{m/q}/t\}.
\]
Also `P(W_1+W_2<delta)<=P(W_1<delta)P(W_2<delta)<=16 delta` for `0<delta<=1`, by the cylinder estimate used above and independence. Splitting on this event gives
\[
\mathbb P(Y_t\in A)
 \le16\delta+\frac2t\sqrt{\frac{m}{\epsilon\delta}}.
\]
Choose `delta=(m/(epsilon t^2))^{1/3}` when this is below one; otherwise use the probability bound one. This proves (CF2.2), including absolute continuity.

The hypothesis that the reset time is independent of both entire segment laws is essential to the calculation. For an admissible state-dependent jump kernel, the future evolution depends on the post-jump state and need not retain this conditional polynomial dependence on the insertion time. No comparison between that actual future and (CF2.1) is proved here. A finite Poisson reset mechanism also retains a positive no-reset component; CF2 alone does not remove all concentration from such a mixture.

## Remaining precise obligation

An actual branching route must convert a fresh elliptic jump at a random time and with a continuously distributed mark into quantitative spatial spreading **after the subsequent arbitrary measurable state-dependent dynamics**. The law-of-path insertion identity in `label_insertion.md` supplies an admissible comparison experiment, but does not yet supply this spreading. CF1 rules out replacing that missing statement by a pathwise closeness-to-free-flight assertion. CF2 proves it only for the explicitly independent two-segment protocol. Neither statement settles the target in any spatial dimension.

## CF3 — Zero drift and a symmetric atomic jump still do not supply elliptic branching

**Status: author-checked extension, separate from the frozen CF1–CF2 audit.** The continuous drift in CF1 can be removed if one allows a deterministic jump time and atomic marks. This is another geometric diagnostic, not an admissible kernel.

Fix `0<t_0<T`, retain `U,W,V_0` from CF1, and draw an independent fair sign `S`. Define
\[
V_t=V_0+\epsilon S W\,\mathbf1_{\{t\ge t_0\}},
\qquad
X_t=tV_0+\epsilon S W(t-t_0)_+.
\tag{CF3.1}
\]
Use the filtration that knows `(U,W)` at time zero and reveals `S` at `t_0`. Then `V_t` is a bounded martingale with exactly one jump. Its conditional jump law is symmetric, its jump has size at most `epsilon/3`, its continuous drift is zero, and `dX_t/dt=V_t` away from the single jump time. The initial velocity is uniform on `[0,1]` and all trajectories start at the origin. Conditioning on `(S,W)` still gives the uniform half-power velocity slab bound.

For `t>t_0`,
\[
X_t/t\in C+\bigl[2+S\epsilon(1-t_0/t)\bigr]C.
\]
For either sign the slope has nonzero derivative on `(t_0,T]`. By the same inspected projection theorem, each spatial section is null for almost every such time. The compact union of both sign families on `[t_0,T]` therefore has zero spacetime measure and carries the whole occupation over that interval. Adding independent free coordinates gives the same conclusion in every spatial dimension.

This example shows that the martingale property and symmetric jumps, without quantitative fresh-mark ellipticity and an absolutely continuous time compensator, do not repair the purely geometric inference. Its compensator has a time atom at `t_0`, and its conditional marks have only the two values `+-epsilon W`; both violate the target's jump measure. It neither approximates the target uniformly nor gives a counterexample under positive stable-like ellipticity. If this lone jump time is instead independently randomized with a density, conditioning on `(U,W,S)` makes the terminal position a nonconstant affine function of that time whenever `W>0`, restoring absolute continuity on the event that the jump occurs before observation. Subsequent arbitrary state-dependent evolution is again the missing issue.
