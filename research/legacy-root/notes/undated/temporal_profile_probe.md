# Temporal focusing profiles: a confining maximum barrier

**Status: CHECKED written author proof for TP1–TP4; independent review requested.** This file excludes bounded nonconstant backward-focusing profiles that are exactly self-similar, or periodic in logarithmic scale, in the explicit classical domain below. It does not establish or refute the target estimate.

## TP1 — Exact backward-focusing profile equation

Put `sigma=2s`, `a=(1+sigma)/sigma` and `b=1/sigma`. A bounded profile `U(X,V)` produces the backward-focusing family
\[
u(t,x,v)=U((-t)^{-a}x,(-t)^{-b}v),\qquad t<0.
\]
At `X=(-t)^{-a}x`, `V=(-t)^{-b}v`, direct differentiation gives
\[
(\partial_t+v\cdot\nabla_x)u
=(-t)^{-1}\left[(aX+V)\cdot\nabla_XU+bV\cdot\nabla_VU\right].
\]
The velocity extremal operators scale by the same factor `(-t)^(-1)`. Thus the homogeneous extremal sandwich is exactly
\[
\mathcal M^-U\le B\cdot DU\le\mathcal M^+U,
\qquad B(X,V)=(aX+V,bV).
\tag{TP1}
\]
No separability of `U` is assumed. Throughout the following calculation, `U` is bounded and continuous on all of `R^(2d)`, is locally `C^1` in `X` and `C^2` in `V`, and its displayed derivatives are continuous on compact sets. This is a restricted profile class, not a reinterpretation of the full target's classical domain.

## TP2 — Every bounded upper-profile subsolution attains its global maximum

Suppose only the upper inequality `B dot DU<=M+U` in (TP1). Choose
\[
0<p<\min\{1,\sigma\},\quad
Y=X+V,\quad
q=1+|Y|^2+|V|^2,\quad \Phi=q^{p/2}.
\]
Since `a-b=1`, the drift diagonalizes: `BY=aY`, `BV=bV`. Consequently
\[
B\Phi=pq^{p/2-1}(a|Y|^2+b|V|^2)
\ge bp\Phi-bp.
\tag{TP2.1}
\]
Here `q^(p/2-1)<=1` was used. Moreover
\[
\sup_{X,V}|\mathcal M^+\Phi(X,V)|\le C(d,\sigma,\Lambda,p)<\infty.
\tag{TP2.2}
\]
Indeed the function `z mapsto (1+|z|^2)^(p/2)` has globally bounded Hessian and is globally `p`-Holder. A velocity increment sends `(Y,V)` to `(Y+w,V+w)`, so its absolute centered difference is bounded by `C min(|w|^2,|w|^p)`. Integration against `|w|^(-d-sigma)` is finite because `sigma<2` and `p<sigma`. This proves (TP2.2), including absolute convergence for the unbounded test function `Phi`.

For `eta>0`, the proper function `Phi` makes `U-eta Phi` attain a global maximum at `z_eta`. At that point its first derivatives vanish and its centered velocity differences are nonpositive. Monotonicity and positive homogeneity of `M+` therefore give
\[
\eta B\Phi(z_\eta)=BU(z_\eta)
\le\mathcal M^+U(z_\eta)
\le\eta\mathcal M^+\Phi(z_\eta).
\]
Thus `Phi(z_eta)<=1+C/(bp)`, independently of `eta`. Along a sequence `eta` decreasing to zero these maximizing points converge inside a fixed compact set. For each fixed `z`,
\[
U(z_\eta)\ge U(z)-\eta\Phi(z),
\]
so continuity at the limiting point shows that `U` attains its global supremum there. Applying the same argument to `-U` when the lower inequality is also available shows attainment of the global infimum.

At a global maximum `(X_0,V_0)`, the first derivatives vanish and all centered velocity increments are nonpositive. Strict lower ellipticity therefore forces
\[
U(X_0,V)=\sup U\qquad\hbox{for every }V\in\mathbb R^d.
\tag{TP2.3}
\]
If any velocity value were smaller, continuity would make a set of positive jump measure strictly smaller, giving `M+U(X_0,V_0)<0`, contradicting the upper profile inequality.

## TP3 — Cutoff-independent open-ball reachability propagates the maximum

**Claim.** Every bounded classical `U` in the domain of TP1 satisfying `BU<=M+U` and attaining a global maximum is constant. Consequently TP1–TP2 exclude every bounded nonconstant backward-focusing profile, in every spatial dimension and at every fixed positive ellipticity ratio.

Here is a direct proof, including the state-dependent continuation. Define the measurable even coefficient
\[
a_*(X,V,w)=\begin{cases}\Lambda,&\delta_w^2U(X,V)\ge0,\\
\lambda,&\delta_w^2U(X,V)<0.\end{cases}
\]
Its full operator is exactly `M+U`. For `delta>0`, construct the finite-rate process `Z=(X,V)` with drift `-B` and jumps `(0,w)`, accepted from a state-independent Poisson proposal measure
\[
dt\,|w|^{-d-\sigma}dw\,du,
\qquad |w|>\delta,\quad 0<u<\Lambda,
\]
when `u<=a_*(Z_{t-},w)`. The proposal rate is finite and independent of the current state, so deterministic linear motion between successive proposals constructs this process directly, even for the merely measurable acceptance coefficient. Its generator is `A_delta=L_delta-B dot D`.

On every fixed compact phase-space ball `B_R`, the local velocity Hessian bound gives
\[
\mathcal A_\delta U\ge-C_R\delta^{2-\sigma},\qquad 0<\delta<1.
\tag{TP3.1}
\]
Indeed `L_*U=M+U>=BU`, and the deleted symmetric integral is bounded in absolute value by `C_R delta^(2-sigma)`, using a Hessian bound on a slightly larger compact set. If `M=sup U`, `U(z_0)=M`, and `tau_R` is the first exit from `B_R`, the finite-Poisson jump formula, expectation and stopping give
\[
\mathbb E_{z_0}[M-U(Z_{T\wedge\tau_R})]
\le C_RT\delta^{2-\sigma}.
\tag{TP3.2}
\]
The value at an exit jump is still defined and bounded, even if the jump overshoots the ball. All derivative bounds are needed only before exit. Formula (TP3.2) follows equally by localization of the finite jump telescoping identity; no process for the infinite-rate rough kernel is asserted.

Suppose now that `U` is smaller than `M` somewhere. Continuity supplies an open ball `G` and `gamma>0` on which `U<=M-gamma`. We prove that, for suitable `R,T,p_0>0` and all sufficiently small `delta`,
\[
\mathbb P_{z_0}(Z_T\in G,\ \tau_R>T)\ge p_0.
\tag{TP3.3}
\]
This contradicts (TP3.2) as `delta` decreases to zero.

Fix any `T>0` and two distinct times `0<t_1<t_2<T`. Under drift `-B`, an inserted velocity jump `w` with remaining time `r` contributes at terminal time
\[
(g(r)w,h(r)w),\qquad
g(r)=e^{-ar}-e^{-br},\quad h(r)=e^{-br}.
\]
The two-jump terminal control matrix is invertible, since
\[
g(r_1)h(r_2)-g(r_2)h(r_1)
=h(r_1)h(r_2)(e^{-r_1}-e^{-r_2})\ne0.
\]
Thus two deterministic velocity jumps steer `z_0` to any chosen target. Perturb the target inside `G` if necessary so that neither prescribed jump vector `w_i` is zero. Choose small neighborhoods of these jump times and vectors so that every resulting two-jump skeleton ends inside a fixed smaller ball in `G`. All these skeletons stay in one compact ball. Choose `eta>0` so that every path uniformly within `eta` of such a skeleton stays in a larger `B_R` and still ends in `G`.

Choose a fixed radius `r>0` smaller than the prescribed mark neighborhoods' distance from zero. Split the proposal noise into `|w|>r` and `delta<|w|<=r`. Let `E_big` be the event that there are exactly two proposals with `|w|>r` on `[0,T]`, one in each prescribed time/mark neighborhood, and that their `u` coordinates lie in `(0,lambda/2)`. Its probability `p_big` is strictly positive and does not depend on `delta<r`. Both proposals are accepted whatever the state is. There are no other large proposals on this event.

Condition on the entire configuration of proposals with `|w|>r`. The remaining small proposal driver is independent. Its accepted sum `M_t^small` is a square-integrable martingale for the conditional small-driver filtration: for every state, evenness gives
\[
\int_{\delta<|w|\le r} w\,a_*(Z,w)|w|^{-d-\sigma}dw=0.
\]
The conditional second moment and Doob inequality give
\[
\mathbb E\left[\sup_{t\le T}|M_t^{\rm small}|^2
\;\middle|\;\hbox{all large proposals}\right]
\le C(d,\sigma)\Lambda T r^{2-\sigma}.
\tag{TP3.4}
\]
This bound is uniform in the conditioned configuration and in `delta`. Knowing the future large proposals causes no problem: they are fixed deterministic data under this conditioning, while the small driver and its predictable acceptance remain a compensated martingale.

On `E_big`, the difference between the actual process and its two-jump skeleton solves a linear drift equation forced only by `(0,dM^small)`. Integration by parts for its matrix exponential bounds its path supremum by `C(B,T) sup|M^small|`. Decrease `r`, if needed, until (TP3.4) and Markov's inequality make the conditional probability of a path error exceeding `eta` at most `1/2`. Although this decreases `p_big`, it leaves it strictly positive and independent of `delta`. It follows that (TP3.3) holds with `p_0=p_big/2`. This proves the claim.

The conditional small-noise estimate is essential. Subtracting its unconditional failure probability from the potentially tiny probability of `E_big` would not justify the argument. Also, `G` is an open ball with a positive continuity gap for one fixed `U`; this argument supplies no uniform estimate for arbitrary measurable receiving sets.

## TP4 — Logarithmically periodic focusing is also excluded

Let `q=-log(-t)` and consider the more general family
\[
u(t,x,v)=U(q,(-t)^{-a}x,(-t)^{-b}v),
\qquad U(q+P,X,V)=U(q,X,V)
\]
for some fixed `P>0`. Assume that `U` is bounded and continuous, locally `C^1` in `(q,X)` and `C^2` in `V`, with derivatives continuous on compact sets of `(R/PZ) times R^(2d)`. Its exact homogeneous profile equation is
\[
\mathcal M^-U\le\partial_qU+BU\le\mathcal M^+U.
\tag{TP4.1}
\]
Every such profile is constant. To see this, maximize `U-eta Phi` on the compact `q` circle and full phase space. At its maximum `partial_q U=0`, so TP2 applies unchanged and supplies a global maximum. In TP3 use the deterministic phase coordinate `q_t=q_0-t mod P` and the measurable coefficient `a_*(q,X,V,w)`. The generator is now `L_delta-B dot D-partial_q`; the same truncation error and conditional martingale estimate apply uniformly in `q`. Given an open neighborhood where `U<M`, choose `T>0` with `q_0-T` in its phase interval, then steer the remaining `(X,V)` coordinates by the same two jumps. The contradiction (TP3.2)–(TP3.3) proves constancy.

Finally, bounded physical source terms do not evade these exact-profile obstructions. Under either ansatz a physical bound `|h|<=H` gives a profile sandwich error at most `H(-t)`. This also holds with an essential bound on `h`: the profile transport and both extremal expressions are continuous, by the compact velocity Hessian bound near zero, dominated convergence on bounded annuli, and the uniform bounded-profile tail estimate. Therefore the almost-everywhere sandwich extends to every point of the open rescaled domain before taking any limit. For TP1 let `t` tend to zero at any fixed `(X,V)`. For TP4 fix a phase `q mod P` and take `q+nP` to infinity. The error tends to zero, and the physical base points lie in any prescribed interior kinetic neighborhood for all sufficiently late scales. Thus the homogeneous profile inequalities follow at every profile point. A source bounded uniformly through the focusing time therefore cannot support a nonconstant bounded exact or log-periodic profile of the stated classical type.

## Exact remaining scope

TP1–TP4 eliminate two full-kernel, nonseparable temporal focusing mechanisms. They do not give a quantitative oscillation contraction: the open-ball radius, target gap, compact localization and positive steering probability can depend on the profile. They also do not exclude nonperiodic cascades, limits lacking compact classical derivative control, logarithmically slow spatial moduli, or families whose profiles change with scale. The main target remains unresolved.
