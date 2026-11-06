# A one-dimensional moment interaction bound and the singular-marginal constraint

Version MI1, 2026-10-23. This is a new auxiliary calculation by the `partial_audit` worker. It does not establish the target estimate or a general projected Krylov estimate. Independent review is pending.

## MI1 — Exact interaction identity

**Status: CHECKED written calculation.** Let \(m,j,q\) be smooth integrable functions of \((t,x)\in[0,T]\times\mathbb R\), with
\[
\begin{pmatrix}m&j\\j&q\end{pmatrix}\succeq0,
\quad |j|\le Rm,\quad q\le R^2m,
\quad \sup_t\int m(t,x)dx\le M.
\]
Suppose
\[
\partial_tm+\partial_xj=g_0,
\qquad \partial_tj+\partial_xq=g_1,
\tag{MI1.1}
\]
where the sources are integrable. Define
\[
\mathcal M(t,x)=\int_{-\infty}^xm(t,y)dy,
\quad G_0(t,x)=\int_{-\infty}^xg_0(t,y)dy,
\quad I(t)=\int\mathcal M(t,x)j(t,x)dx.
\]
Integration of the first equation gives \(\mathcal M_t=-j+G_0\). Hence
\[
\begin{aligned}
I'(t)
&=\int(-j+G_0)j+\mathcal M(-q_x+g_1)\,dx\\
&=\int(mq-j^2)\,dx+\int G_0j\,dx+\int\mathcal M g_1\,dx.
\end{aligned}
\tag{MI1.2}
\]
The boundary terms in space vanish by integrability, or by first doing the calculation for compactly supported smooth data and then taking cutoffs. Since \(0\le\mathcal M\le M\), \(\int|j|\le RM\), and \(|I(t)|\le RM^2\),
\[
\int_0^T\!\int(mq-j^2)\,dx\,dt
\le2RM^2+RM\|g_0\|_{L^1}+M\|g_1\|_{L^1}.
\tag{MI1.3}
\]
This is a direct positive-tensor interaction estimate. No external compensated-integrability theorem is needed for it.

## MI2 — Application to measure-valued kinetic moments

**Status: CHECKED conditional deterministic consequence.** Suppose a positive finite kinetic measure \(dt\,\mu_t(dx,dv)\) is supported on \(|v|\le R\), has mass at each time at most \(M\), and solves the forward equation with finite-measure boundary/source terms. This includes the occupation law of a process killed on leaving a bounded kinetic cylinder, whenever the usual killed weak equation is available.

Take fixed bounded smooth velocity tests \(\phi_0,\phi_1\) equal respectively to \(1,v\) on a neighborhood of \([-R,R]\). The target upper bound and increment-evenness give a uniform bound on \(|L_K\phi_i|\), by the centered second-difference integral. Thus velocity integration supplies the distributional equations (MI1.1) for the moment measures
\[
m(dt,dx)=dt\int\mu_t(dx,dv),\quad
j(dt,dx)=dt\int v\,\mu_t(dx,dv),\quad
q(dt,dx)=dt\int v^2\,\mu_t(dx,dv),
\]
with finite signed measure sources \(g_0,g_1\). Any kinetic boundary measure contributes only its integral against the fixed bounded tests, so its total variation is controlled by the boundary measure's mass. No second moment of velocity overshoots is required, since the test functions are bounded outside the receiving region.

Extend the moments by zero outside \([0,T]\), adding their endpoint traces to the sources. The extended sources have total variations at most
\[
\|\widetilde g_0\|\le\|g_0\|+2M,
\qquad
\|\widetilde g_1\|\le\|g_1\|+2RM.
\]
Convolve in \((t,x)\) with a nonnegative smooth compactly supported approximate identity \(\rho_\varepsilon\). Positivity of the moment matrix and the bounds \(|j|\le Rm\), \(q\le R^2m\), are preserved. Also \(\sup_t\int m_\varepsilon dx\le M\). Apply MI1 on the whole time line, whose endpoint interaction terms now vanish. This gives
\[
\int_{\mathbb R^2}(m_\varepsilon q_\varepsilon-j_\varepsilon^2)\,dt\,dx
\le C_I,
\quad
C_I=4RM^2+RM\|g_0\|+M\|g_1\|.
\tag{MI2.1}
\]
The constant is independent of the mollification scale. A spatial cutoff can be inserted first if desired; its source terms have finite mass because velocities are bounded. This is an estimate on the actual moment measures, with no assumption that they already have densities.

### The singular projected marginal is necessarily monokinetic

Disintegrate the kinetic measure over its projected marginal \(m\). Let
\[
u=\frac{dj}{dm},\qquad c=\frac{dq}{dm},\qquad
\mathcal V=c-u^2\ge0
\]
be conditional mean velocity, conditional second moment, and conditional variance. Put \(\nu=\sqrt{\mathcal V}\,m\), a positive finite measure. For every mollification point, write the convolution as integration with respect to the positive measure \(\rho_\varepsilon(z-\zeta)m(d\zeta)\). Then
\[
\begin{aligned}
m_\varepsilon q_\varepsilon-j_\varepsilon^2
&=m_\varepsilon(\mathcal V m)*\rho_\varepsilon
 +m_\varepsilon(u^2m)*\rho_\varepsilon
 -(um*\rho_\varepsilon)^2\\
&\ge m_\varepsilon(\mathcal V m)*\rho_\varepsilon
\ge (\nu*\rho_\varepsilon)^2.
\end{aligned}
\tag{MI2.2}
\]
Both inequalities are Cauchy–Schwarz with that positive measure. By (MI2.1), \(\nu*\rho_\varepsilon\) is uniformly bounded in \(L^2(dt\,dx)\). Weak \(L^2\) compactness and convergence as distributions imply that \(\nu\) is absolutely continuous and
\[
\left\|\frac{d\nu}{dt\,dx}\right\|_{L^2}\le\sqrt{C_I}.
\tag{MI2.3}
\]

If \(m=m_{\rm ac}+m_{\rm sing}\) is its Lebesgue decomposition, the singular part of \(\nu\) must vanish. Therefore
\[
\mathcal V=0\quad m_{\rm sing}\text{-almost everywhere}.
\tag{MI2.4}
\]
A probability measure of zero variance is a point mass. Hence, at \(m_{\rm sing}\)-almost every projected point, the conditional velocity law is \(\delta_{u(t,x)}\). This is a genuine necessary condition on any singular projected spacetime marginal.

Quantitatively, for every \(\delta>0\), the restricted projected measure \(m\mathbf1_{\{\mathcal V\ge\delta\}}\) has an \(L^2\) density bounded by \(\sqrt{C_I/\delta}\). The interaction estimate gives no such control of the remaining small-variance mass.

## MI3 — Exact variance-production identity and its uncontrolled term

**Status: CHECKED diagnostic identity under smoothness and finite moment assumptions.** This subsection is not asserted for rough moments without a separate limiting/renormalization argument.

For clarity, consider a smooth law with collision jumps restricted to \(|w|\le a\), zero symmetric drift, and enough finite moments. Its first four velocity moments are \(m,j,q,r_3\). Collision preserves the zeroth and first moments, while
\[
\partial_tq+\partial_xr_3=\mathcal A,
\quad
\mathcal A(t,x)=\int\mu_t(x,dv)\int_{|w|\le a}w^2K(t,x,v,v+w)dw
\ge c_\sigma\lambda a^{2-\sigma}m(t,x).
\tag{MI3.1}
\]
Write \(u=j/m\), \(p=q-j^2/m=m\mathcal V\), and the central third-moment flux
\[
c_3=r_3-3u q+2u^3m.
\]
Using the mass and momentum equations gives exactly
\[
\partial_tp+\partial_x(up+c_3)+2p\partial_xu=\mathcal A.
\tag{MI3.2}
\]
For example, subtracting the equation for \(mu^2\), whose transport defect is \(-2u\partial_xp\), from the equation for \(q\) produces (MI3.2).

The positive lower diffusion bound indeed produces conditional variance. However the term \(2p\partial_xu\) and the derivative of \(c_3\) have no uniform bound under the target hypotheses. Small variance alone does not bound those terms: the derivative of the conditional mean may grow as variance shrinks. Moreover (MI2.4) supplies only a measurable conditional mean on a possibly singular marginal; it does not imply the \(C^1\) Burgers regularity required in PS3a.

Thus it is invalid to combine (MI2.4) directly with the smooth moving-center barrier and conclude that singular mass vanishes. A chain-rule, structural, or quantitative low-variance estimate is still required. The full jump operator also has large-jump terms in the moment balances; truncating them in MI3 is explicitly a diagnostic simplification, not a replacement for the target kernel.

## Exact next obligation

Prove a uniform bound on projected mass in the low-conditional-variance region, using positive jump production without differentiating the arbitrary measurable center \(u=j/m\); or prove sufficient structure/approximation of the singular monokinetic component to apply a moving-center barrier with controlled constants. MI1–MI2 isolate this remaining issue and give complete control of the complementary high-variance part. They do not settle projected uniform integrability or the original backward Hölder estimate.
