# Temporal focusing profiles: a confining maximum barrier

**Status: CHECKED author calculation for TP1–TP2; TP3 is the next proof obligation.** This file concerns a specific possible counterexample mechanism. It does not establish or refute the target estimate.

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

## TP3 — Open propagation step at this checkpoint

To exclude the entire bounded backward-focusing profile class, it remains to propagate the maximum fiber (TP2.3) to every spatial point. A proposed direct proof uses the exact maximizing coefficient for `M+`, truncates jumps below `delta>0` to construct an elementary finite-rate process with drift `-B`, and applies Dynkin's formula to `U` up to a compact exit. The small-jump truncation error is `O(delta^(2-sigma))` on that compact. Two prescribed baseline jumps can steer this linear drift into an arbitrary open phase-space ball with a positive probability independent of `delta`; proving that support statement while retaining state-dependent small-jump acceptance is the current obligation. This is an open-set reachability argument and would not imply the arbitrary-measurable-set occupation estimate required by the main target.
