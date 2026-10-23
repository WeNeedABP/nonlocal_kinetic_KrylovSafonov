# Projected sources beyond fixed spatial sets

Version PS1, 2026-10-23. This continues `averaging_probe.md` toward an occupation estimate for sources depending on \((t,x)\) and not on velocity. The full projected-spacetime estimate remains unresolved. The results here are written auxiliary calculations by the `partial_audit` worker and have not yet undergone independent audit.

Put \(\sigma=2s\). The process statements are conditional on an existing nonexplosive kinetic process whose velocity is a pure-jump semimartingale with zero continuous local-martingale covariance, predictable increment-even jump compensator between the prescribed stable bounds, zero compensated velocity drift, and \(dX_t=V_tdt\). Markov dependence is not needed. These statements do not construct such a process for every measurable kernel.

## PS1 — Exact extra term for a general time-dependent source

**Status: CHECKED restricted-source estimate.** Work in dimension one, with the positive finite measure forward solution and source conventions of AP1. Assume the fixed velocity slab estimate at center zero with exponent \(\kappa>0\). Let \(0\le h(t,x)\le1\) be smooth, compactly supported in space, and put
\[
H(t,x)=\int_{-\infty}^x h(t,y)\,dy,
\quad m(t)=\|h(t,\cdot)\|_{L^1_x},
\quad D(t)=\|\partial_t h(t,\cdot)\|_{L^1_x}.
\]
Use \(g_r(v)=\chi(v/r)/v\) from AP1. The exact transport identity is
\[
(\partial_t+v\partial_x)(H g_r)
=h\chi(v/r)+H_t g_r.
\tag{PS1.1}
\]
Thus the new term absent for a fixed spatial source is \(H_tg_r\). Since
\(\|H_t(t,\cdot)\|_\infty\le D(t)\), the same weak-test calculation gives, when \(F=0\),
\[
\begin{aligned}
\int_0^T\!\int h(t,x)\,d\mu_t\,dt
\le{}&S(2r)^\kappa
+CMr^{-1}\left(m(0)+m(T)+\int_0^TD(t)\,dt\right)\\
&+C\Lambda M r^{-1-\sigma}\int_0^Tm(t)\,dt,
\qquad 0<r\le1/2.
\end{aligned}
\tag{PS1.2}
\]
A signed finite source \(F\) adds at most \(Cr^{-1}\int m(t)\,d|F|(t,x,v)\), or \(Cr^{-1}\sup_t m(t)\|F\|_{\rm TV}\). Smooth approximation gives the same inequality for sources of bounded variation in time with values in \(L^1_x\), provided their traces and the corresponding weak testing are used.

For \(F=0\), define
\[
\mathcal A(h)=m(0)+m(T)+\int_0^T[m(t)+D(t)]\,dt.
\]
If \(\mathcal A(h)\le1\), optimizing (PS1.2) yields
\[
\int_0^T\!\int h(t,x)\,d\mu_t\,dt
\le C\mathcal A(h)^{\kappa/(\kappa+1+\sigma)}.
\tag{PS1.3}
\]
The constant has the AP1 parameter dependencies. For general bounded nonnegative \(h\), normalization adds the usual factor \(\|h\|_\infty^{1-\eta}\), with \(\eta=\kappa/(\kappa+1+\sigma)\).

This is a genuine estimate for a class of time-dependent sources, but it is not a projected Krylov estimate in an \(L^p(dt\,dx)\) or Orlicz norm of \(h\). Such a norm does not control the time variation in (PS1.2). For instance, a source whose spatial shape changes increasingly often can have bounded or vanishing spacetime norms while \(\int D(t)dt\) grows. Discarding this term is invalid. AP2's free-transport Cantor example also prevents a generic slab-plus-source-bound theorem from supplying the omitted estimate.

## PS2 — Moving velocity slabs when \(1<\sigma<2\)

**Status: CHECKED conditional process lemma.** Fix \(\sigma>1\). The positive-power construction VS1 can choose
\[
1<p<\sigma,\qquad \kappa=\sigma-p>0,
\]
by decreasing its already-small exponent \(\kappa\) if needed. Let \(a(t,x)\) be a deterministic \(C^1\) function with
\[
|a|\le A_0,\qquad
|\partial_ta+v\cdot\nabla_xa|\le A_1
\quad\text{at the process's base points before a stopping time }\tau\le T.
\tag{PS2.1}
\]
Suppose before \(\tau\), \(|V_t|\le R_v\), and the kernel bounds hold there. For fixed \(e\in\mathbb S^{d-1}\), the following estimate holds:
\[
\mathbb E\int_0^\tau
\mathbf1_{\{|e\cdot V_t-a(t,X_t)|<r\}}\,dt
\le C(1+A_1T)r^\kappa,
\qquad0<r\le1.
\tag{PS2.2}
\]
Constants depend on \(d,\sigma,\lambda,\Lambda,A_0,R_v\); the boundedness of the initial velocity is included in the stopping-region assumption.

### Proof

Repeat the bounded cap in VS4 with the base-coordinate bound \(|e\cdot v-a|\le R_v+A_0\). It gives nonnegative bounded functions
\[
W_r(t,x,v)=c_*r^\kappa
\big[M-F_r(e\cdot v-a(t,x))\big]
\]
such that \(\|W_r\|_\infty\le Cr^\kappa\) and
\[
-L_KW_r\ge
\mathbf1_{\{|e\cdot v-a(t,x)|<r\}}
\tag{PS2.3}
\]
at all allowed base points. Because \(p>1\), the derivative of
\((r^2+y^2)^{p/2}\), on the fixed region before the cap, is bounded uniformly in \(0<r\le1\). The cap is outside the base region and its global Lipschitz bound is also uniform in \(r\). Consequently
\[
|YW_r|\le Cr^\kappa A_1,
\qquad Y=\partial_t+v\cdot\nabla_x.
\]
The forward generator is \(Y+L_K\). From (PS2.3),
\[
(Y+L_K)W_r\le Cr^\kappa A_1
-\mathbf1_{\{|e\cdot v-a(t,x)|<r\}}.
\]
Stopped Dynkin's formula and nonnegativity of the terminal barrier yield (PS2.2). The barrier is bounded at velocity overshoots; no moment issue occurs there. Its lack of smoothness at the cap is outside every base point used by the equation, where jumps into the exterior are evaluated only through bounded values.

### Exact low-order limitation of this argument

If \(\sigma\le1\), the VS1 exponent satisfies \(p<1\). Its derivative can have size \(r^{p-1}\) near zero. The same calculation then gives a transport-error size \(A_1r^{\kappa+p-1}=A_1r^{\sigma-1}\), which need not vanish. Thus the displayed proof does not establish (PS2.2) for \(\sigma\le1\). This is a failure of this barrier estimate, not a proof that moving-slab occupation fails.

## PS3 — Arbitrary spatial sets in a smooth accelerating frame, for \(\sigma>1\)

**Status: CHECKED consequence of PS2 and the reciprocal-velocity test.** In dimension one, let \(\gamma\in C^2([0,T])\), with bounded \(\gamma'\) and \(\gamma''\), and use a process stopped before leaving a fixed velocity ball. For every Borel \(A\subset\mathbb R\) of \(|A|\le1\),
\[
\mathbb E\int_0^\tau\mathbf1_A(X_t-\gamma(t))\,dt
\le C|A|^{\kappa/(\kappa+1+\sigma)}.
\tag{PS3.1}
\]
The constants additionally depend on the displayed bounds for \(\gamma\) and the stopping velocity radius. There is an identical statement for a fixed projection \(e\cdot X_t-\gamma(t)\) in higher dimensions.

Indeed, with \(H'=b\), \(0\le b\le1\), \(\|H\|_\infty\le m=\int b\), set
\[
\Phi(t,x,v)=H(x-\gamma(t))g_r(v-\gamma'(t)).
\]
Then
\[
Y\Phi=b(x-\gamma(t))\chi((v-\gamma'(t))/r)
-\gamma''(t)H(x-\gamma(t))g_r'(v-\gamma'(t)).
\]
The second term has magnitude at most \(C\|\gamma''\|_\infty m r^{-2}\), while the collision term has magnitude at most \(C\Lambda m r^{-1-\sigma}\). Since \(\sigma>1\) and \(r\le1\), \(r^{-2}\le r^{-1-\sigma}\). Endpoint terms are at most \(Cm/r\). Apply PS2 with \(a(t,x)=\gamma'(t)\) to the complementary slow-velocity part, then optimize exactly as in AP1. Approximation of Borel sets is unchanged.

This proves an occupation estimate for sources \(h(t,x)=b(x-\gamma(t))\), including nonsmooth measurable spatial profiles. It does not cover arbitrary spacetime sources: a small spacetime set can contain many different trajectories and need not fit one frame with controlled acceleration.

## PS3a — A Burgers-center slab estimate valid for every \(0<\sigma<2\)

**Status: CHECKED conditional process lemma.** In dimension one, let \(\tau\le T\), suppose \(|V_t|\le R_v\) before \(\tau\), and suppose the kernel bounds hold at every base point before stopping. Suppose a bounded \(C^1\) field \(a(t,x)\) has bounded \(a_x\) and solves
\[
a_t+a a_x=0
\tag{PS3a.1}
\]
on the process's spatial-time region before stopping. Then the moving-slab estimate (PS2.2), with a constant depending on \(\|a_x\|_\infty\), holds for every \(\sigma\in(0,2)\), including \(\sigma\le1\).

Indeed set \(y=v-a(t,x)\). The additional structure gives
\[
Ya=a_t+v a_x=(v-a)a_x=y a_x.
\]
For any VS1 exponent \(p=\sigma-\kappa>0\), not necessarily greater than one,
\[
|y\phi_r'(y)|
=p y^2(r^2+y^2)^{p/2-1}
\le p(r^2+y^2)^{p/2}.
\tag{PS3a.2}
\]
This is bounded uniformly in \(r\) on the fixed base region. In the capped barrier, therefore,
\[
|YW_r|\le Cr^\kappa\|a_x\|_\infty.
\]
The collision lower bound is exactly the one used in PS2. Stopped Dynkin's formula proves
\[
\mathbb E\int_0^\tau
\mathbf1_{\{|V_t-a(t,X_t)|<r\}}dt
\le C(1+T\|a_x\|_\infty)r^\kappa.
\tag{PS3a.3}
\]

For example, \(a(t,x)=x/t\) on a bounded spatial region and \(1\le t\le2\) satisfies (PS3a.1) with bounded derivatives. The free-transport Cantor measure in AP2 is entirely supported on \(v=x/t\), so it violates (PS3a.3) as \(r\downarrow0\). This explicitly exhibits a consequence of the positive lower diffusion bound that the generic averaging counterexample lacks. It does not yet imply uniform integrability of the projected spacetime law: an arbitrary small spacetime set need not arise from one smooth Burgers foliation, and no covering or approximation theorem with controlled constants is supplied.

## PS4 — An exact obstruction in the simplest projected Monge–Ampère test

**Status: CHECKED algebraic obstruction, not an impossibility theorem for ABP methods.** In dimension one, let \(U(t,x)\) be a smooth convex function and consider the affine-in-velocity test
\[
P(t,x,v)=U_t(t,x)+vU_x(t,x).
\]
For \(\sigma>1\), its affine velocity collision term is zero under the symmetric kernel whenever the corresponding first-moment calculation is legitimate; alternatively the following is simply a calculation of its transport term. Write
\[
D^2_{t,x}U=\begin{pmatrix}A&B\\B&C\end{pmatrix},\qquad C>0,
\quad D=AC-B^2\ge0.
\]
Then
\[
YP=A+2vB+v^2C
=\frac D C+C\left(v+\frac BC\right)^2.
\tag{PS4.1}
\]
Specifying a Monge–Ampère lower bound \(D\ge h^2\) does not yield a universal pointwise lower bound \(YP\ge ch\). For example, \(A=\varepsilon\), \(B=0\), \(C=1/\varepsilon\), \(v=0\) gives \(D=1\) but \(YP=\varepsilon\). The valid arithmetic-geometric-mean inequality is only
\[
YP\ge2\sqrt D\,|v+B/C|.
\]
Thus the trace along the transport direction retains a degeneracy near the moving center \(-B/C\). The velocity operator contributes nothing for this affine test. Applying PS2 to that center would require control of its transport derivative, which involves third derivatives of \(U\); a Monge–Ampère determinant and gradient bound alone do not provide that control. This is the precise missing interface in this direct convex-potential attempt.

## Remaining projected-source obligation

No estimate of the form
\[
\sup \mathbb E\int_0^\tau h(t,X_t)\,dt
\le C\|h\|_{L^q_{t,x}}
\]
with some finite \(q\), nor a general Orlicz replacement, has been proved or refuted here for the full uniformly stable adapted kernel class. PS1 pays for temporal variation; PS3 pays for one controlled accelerating frame; PS4 identifies why the simplest convex test does not remove those costs. A successful general projected estimate must use additional consequences of positive diffusion beyond the global slab bound and the distributional transport equation. Even such a projected estimate would need a separate, explicit argument to imply the target oscillation reduction.
