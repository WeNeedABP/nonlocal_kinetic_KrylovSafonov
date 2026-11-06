# A deterministic projected occupation estimate, and the limit of slab-only averaging

Version AP1, 2026-10-23. These are new auxiliary calculations by the `partial_audit` worker, not a proof or disproof of the target. The procedure and exact target were read, together with `velocity_slab.md` and the finite-time forward-concentration obstruction. The full joint-density route is not used below.

Put \(\sigma=2s\in(0,2)\). The notation \(\mu_t\) denotes a positive finite measure on \(\mathbb R_x^d\times\mathbb R_v^d\), not necessarily a density. Its spacetime measure is \(dt\,\mu_t\).

## AP1 — Upper bounds on jumps plus velocity slabs control fixed spatial sets in dimension one

**Status: CHECKED by written derivation and self-review; independent audit pending.** The precise deterministic statement also treats fixed spatial projections in every dimension.

Suppose \(\mu_t\), \(0\le t\le T\), is a weak forward solution
\[
\partial_t\mu_t+v\cdot\nabla_x\mu_t=L_K^*\mu_t+F
\tag{AP1.1}
\]
with endpoint traces, \(\sup_t\mu_t(\mathbb R^{2d})\le M\), and \(F\) a signed finite spacetime measure of total variation at most \(B\). Here \(K\) is increment-even and has the target upper bound at \(dt\,\mu_t\)-almost every receiving base point. The usual weak identity is required for smooth compactly supported tests. No density or first velocity moment is assumed. The case \(F=0\) is the principal application.

Fix \(e\in\mathbb S^{d-1}\) and \(a\in\mathbb R\). Assume a slab estimate
\[
\int_0^T\!\int
\mathbf1_{\{|e\cdot v-a|<r\}}\,d\mu_t\,dt
\le S r^\kappa,\qquad 0<r\le1,
\tag{AP1.2}
\]
for some \(\kappa>0\). Then the one-dimensional measure
\[
\nu_{e,a}(A):=\int_0^T\!\int
\mathbf1_A(e\cdot x-at)\,d\mu_t\,dt
\]
satisfies, for all Borel sets \(A\subset\mathbb R\) of finite Lebesgue measure,
\[
\nu_{e,a}(A)\le C |A|^{\eta},
\qquad \eta=\frac{\kappa}{\kappa+1+\sigma}>0,
\quad |A|\le1.
\tag{AP1.3}
\]
The constant depends only on \(d,\sigma,\Lambda,T,M,B,S,\kappa\) and a fixed cutoff. In particular, if (AP1.2) is uniform in \(e,a\), so is (AP1.3). The lower ellipticity bound enters through a proof of (AP1.2), such as the slab barrier in `velocity_slab.md`; it is not separately used in this implication.

For \(d=1,e=1,a=0\), this is uniform integrability of the **time-integrated spatial marginal on arbitrary measurable spatial sets**. It is not an estimate on arbitrary sets in \((t,x)\), nor on arbitrary sets in \(x\in\mathbb R^d\) when \(d>1\).

### Proof: a bounded spatial primitive and a reciprocal-velocity test

Choose an even smooth \(\chi:\mathbb R\to[0,1]\) equal to zero on \([-1,1]\) and equal to one off \((-2,2)\). Define the smooth bounded function
\[
g_r(y)=\frac{\chi(y/r)}{y},
\]
where it is set to zero near \(y=0\). It has the exact scaling
\[
g_r(y)=r^{-1}g_1(y/r),\qquad yg_r(y)=\chi(y/r).
\]
Thus \(\|g_r\|_\infty\le C/r\) and \(\|g_r''\|_\infty\le C/r^3\). For \(G_r(v)=g_r(e\cdot v-a)\), increment-evenness gives the absolutely convergent centered-difference formula. Splitting jumps at \(|w|=r\) yields
\[
\begin{aligned}
|L_KG_r|
&\le C\Lambda\left(
r^{-3}\int_{|w|<r}|w|^{2-d-\sigma}\,dw
+r^{-1}\int_{|w|\ge r}|w|^{-d-\sigma}\,dw\right)\\
&\le C_{d,\sigma}\Lambda r^{-1-\sigma}.
\end{aligned}
\tag{AP1.4}
\]
The estimate is uniform in the kernel's base-point dependence, \(e\), and \(a\).

First let \(b\in C_c^\infty(\mathbb R)\), \(0\le b\le1\), and set
\[
m=\int_\mathbb R b(y)\,dy,
\qquad H(y)=\int_{-\infty}^y b(z)\,dz.
\]
Then \(0\le H\le m\), \(H'=b\). Use the time-dependent test
\[
\Phi(t,x,v)=H(e\cdot x-at)g_r(e\cdot v-a).
\]
Its transport derivative is exactly
\[
(\partial_t+v\cdot\nabla_x)\Phi
=b(e\cdot x-at)\chi((e\cdot v-a)/r).
\tag{AP1.5}
\]
Its collision term is \(H(e\cdot x-at)L_KG_r\). The forward weak identity therefore gives
\[
\begin{aligned}
&\int_0^T\!\int b(e\cdot x-at)\chi((e\cdot v-a)/r)\,d\mu_t\,dt\\
&\quad=\left[\int\Phi\,d\mu_t\right]_{0}^{T}
-\int_0^T\!\int H(e\cdot x-at)L_KG_r\,d\mu_t\,dt
-\int\Phi\,dF.
\end{aligned}
\]
Consequently,
\[
\int_0^T\!\int b(e\cdot x-at)\chi((e\cdot v-a)/r)\,d\mu_t\,dt
\le Cm\big((2M+B)r^{-1}+\Lambda TM r^{-1-\sigma}\big).
\tag{AP1.6}
\]
The remainder is supported on \(|e\cdot v-a|<2r\). For \(0<r\le1/2\), positivity, \(b\le1\), and (AP1.2) bound it by \(S(2r)^\kappa\). Thus
\[
\int b\,d\nu_{e,a}
\le C\big(r^\kappa+m r^{-1-\sigma}\big),
\qquad 0<r\le1/2.
\tag{AP1.7}
\]
For small \(m\), choose \(r=m^{1/(\kappa+1+\sigma)}\). This gives \(Cm^\eta\). For the remaining \(m\le1\), use the total-mass bound \(TM\), enlarging the constant by a parameter-dependent factor.

To justify the noncompact test, multiply \(\Phi\) by fixed smooth cutoffs at velocity radius \(N\) and spatial radius \(N^2\). The transport error from the spatial cutoff is bounded by \(C_r N/N^2\) on the support of the velocity cutoff, so its integral tends to zero without a velocity moment assumption. The velocity-cutoff products have uniformly bounded values and second velocity derivatives for fixed \(r\). Their collision terms converge pointwise and are bounded by a common integrable centered-difference majorant, using the upper kernel bound. Dominated convergence against the finite measures then proves the displayed weak identity for \(\Phi\). Endpoint and \(F\) terms converge by boundedness. The same argument applies to time intervals whose endpoint traces are available.

Finally, apply (AP1.7) to smooth approximations of compact subsets of an open set \(O\subset\mathbb R\) of finite measure, with \(\int b\le |O|\), to obtain \(\nu_{e,a}(O)\le C|O|^\eta\). Outer regularity of Lebesgue measure gives (AP1.3) for every Borel \(A\) of finite measure. In particular, Lebesgue-null sets have zero \(\nu_{e,a}\)-mass.

### AP1a — An actual integrability consequence

The measure \(\nu_{e,a}\) has a density \(q_{e,a}\). Let
\[
p_*:=\frac1{1-\eta}>1.
\]
For sufficiently large \(L\), its superlevel set satisfies
\[
L\,|\{q_{e,a}>L\}|
\le\nu_{e,a}(\{q_{e,a}>L\})
\le C|\{q_{e,a}>L\}|^\eta.
\]
Thus \(|\{q_{e,a}>L\}|\le(C/L)^{p_*}\). Together with finite mass, this is a uniform weak-\(L^{p_*}\) bound and yields local \(L^p\) bounds for every \(1<p<p_*\). This conclusion is stronger than a pointwise Fourier-decay statement and was proved directly for arbitrary measurable spatial sets.

## AP2 — Slab nonconcentration and a transport equation alone do not give spacetime UI

**Status: CHECKED explicit obstruction to a proposed generic averaging implication.** This example does not satisfy the target lower diffusion bound; its purpose is to identify information that cannot be discarded after deriving slab estimates.

Let \(\zeta\) be the standard middle-thirds Cantor probability measure, translated to a compact set \(C\subset[1,2]\). Write \(\kappa_0=\log2/\log3\). The elementary cylinder-interval estimate gives
\[
\zeta((a-r,a+r))\le C r^{\kappa_0},
\quad0<r\le1,
\tag{AP2.1}
\]
uniformly in \(a\). One proof chooses \(n\) so \(3^{-n-1}<r\le3^{-n}\); an interval of length \(2r\) meets at most a fixed number of level-\(n\) Cantor intervals, each of mass \(2^{-n}\).

In dimension one define, for \(1\le t\le2\),
\[
\mu_t(dx,dv)=\delta_{tv}(dx)\,\zeta(dv).
\tag{AP2.2}
\]
For every smooth compactly supported test \(\varphi\),
\[
\frac d{dt}\int\varphi(x,v)\,d\mu_t
=\int v\partial_x\varphi(tv,v)\,\zeta(dv).
\]
Hence \(\partial_t\mu+v\partial_x\mu=0\) on \((1,2)\). It is a positive finite measure solution with zero right side, so it meets any mere finite-measure or negative-Sobolev **upper bound** placed on that right side. It also satisfies the uniform time-integrated velocity-slab estimate (AP2.1).

Its spacetime spatial marginal is nevertheless supported on
\[
E=\{(t,x):1\le t\le2,\ x/t\in C\}.
\]
For every fixed \(t\), the section \(tC\) has one-dimensional Lebesgue measure zero; by Fubini, \(E\) has two-dimensional Lebesgue measure zero. The marginal assigns it total mass one. Thus positivity, global velocity-slab nonconcentration, and a transport equation with an arbitrarily well-controlled right side do **not** imply absolute continuity or uniform integrability of the spatial-time marginal.

This does not contradict AP1. Time integration of the spatial variable alone smooths this example: each individual trajectory traverses an interval with speed \(v\ge1\). AP1 controls \(\nu(A)\) for a fixed spatial set \(A\); AP2 concerns sets \(E\) whose spatial sections vary with time.

For a literal family of smooth-density counterexamples to a uniform-integrability version of the same generic averaging assertion, mollify the initial joint measure in \((x,v)\) by nonnegative smooth approximate identities and transport it freely. Velocity-slab estimates remain uniform (convolution preserves the interval bound up to a fixed factor), while the spacetime spatial marginals converge weakly to the singular measure above. On a common compact box, uniform integrability would force every such limit to be absolutely continuous; hence that smooth family is not uniformly integrable. These remain zero-diffusion examples, not admissible target kernels.

## AP3 — Why fixed one-dimensional projections cannot replace the full spatial marginal in higher dimensions

**Status: CHECKED geometric diagnostic for the generic slab-only route.** In \(d=2\), replace the velocity above by \(V(y)=(y,y^2)\), \(y\sim\zeta\), and set \(X_t=tV(y)\), \(1\le t\le2\). This again gives a positive free-transport measure solution. For any \(|e|=1\), the velocity slab is the polynomial sublevel set
\[
|e_1y+e_2y^2-a|<r,
\qquad y\in[1,2].
\]
This set is a union of at most a fixed number of intervals, each of length at most \(C\sqrt r\), uniformly in \(e,a\). To verify the length bound, on any component interval of length \(\ell\), evaluate the quadratic at three equally spaced points. Polynomial interpolation bounds both nonconstant coefficients by \(Cr\ell^{-2}\) (using \(\ell\le1\)), whereas \(e_1^2+e_2^2=1\). Thus \(\ell\le C\sqrt r\). The Cantor interval estimate therefore gives uniform velocity-slab mass at most \(Cr^{\kappa_0/2}\).

The spatial occupation is supported on
\[
\{(ty,ty^2):1\le t\le2,\ y\in C\},
\]
a planar null set. Indeed the map \((t,y)\mapsto(ty,ty^2)\) is Lipschitz on the compact square, and \([1,2]\times C\) is a planar null set; Lipschitz maps preserve null sets in the same dimension. Thus even the time-integrated **full** spatial marginal can be singular in dimension two under generic transport plus global slab information. Every fixed one-dimensional projection can still have an integrable density as in AP1.

Again this example lacks the lower stable diffusion bound. It refutes a deduction that retains only the slab and transport information, not the original diffusion equation.

## Exact progress and remaining obligation

AP1 proves a concrete deterministic projected occupation modulus, and in dimension one it proves uniform integrability of the time-integrated spatial marginal on arbitrary fixed spatial sets. It requires no joint-density bound and is compatible with the receiving-velocity concentration in `finite_time_nonconcentration.md`.

The missing step is a measure estimate on arbitrary subsets of spacetime \((t,x)\), or a direct oscillation mechanism that can use the fixed-projection occupation bound. AP2–AP3 show why a generic averaging lemma using only slab estimates and a bound on the transport right side cannot supply that step. Any successful extension must exploit more of the sign, state-dependent jump structure, or local-in-\((t,x)\) consequences of the lower ellipticity bound. No such extension or full target solution is claimed here.
