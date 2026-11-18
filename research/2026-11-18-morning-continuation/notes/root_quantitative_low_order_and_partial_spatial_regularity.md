# Quantitative small-order estimates with one uncontrolled spatial direction

**RSO29 v1, 18 November 2026.** Write \(\sigma=2s,\ p=1+\sigma,\ \theta=\lambda/\Lambda\). There is a numerical \(c_d>0\) such that the following holds for \(0<\sigma\le c_d\theta\), with \(c_d\le1/2\).

* In \(d=1\) the full original target estimate holds at the explicit Euclidean exponent \(\sigma^2/[64(1+\sigma)]\), with all measurable original rows allowed.
* In any \(d\), fix \(0<\eta\le1\). Allow the solution to depend arbitrarily on **all** velocity components, on time, and on one spatial direction \(e\). Assume finite partial spatial seminorm
\[
 J=\sup_{\substack{(t,x,v),(t,y,v)\in Q,\,x\ne y\\e\cdot(x-y)=0}}
        \frac{|f(t,x,v)-f(t,y,v)|}{|x-y|^\eta}.
\]
Then the target norm is bounded by \(C(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}+J)\) at Euclidean exponent \(\min(\sigma^2/(64p),\eta/2)\). The constant is uniform in \(e\), which may vary with the solution. In particular solutions independent of the \(d-1\) transverse position variables require no extra norm; no transverse velocity invariance of the field or coefficient is assumed.

This is a quantitative extension of [LSH29](native_one_dimensional_small_order_holder.md). Only the first bullet is unrestricted in its dimension. We keep the full jump kernel and prove the projected comparison on the true \(d\)-dimensional paths, without treating their scalar projections as solutions of a closed scalar PDE.

## Normalization at the level of the original PDE

In the original classical problem replace \(t,x,v\) by \(t'=\Lambda t,\ x'=\Lambda x,\ v'=v\). The transport and the collision operator in the new equation yield bounds \(\theta,1\) for the multiplier and source \(h/\Lambda\). The new domain has time extent and spatial radius \(\Lambda\) and velocity radius one. On the image of the interior target one has a uniform positive buffer to the initial and lateral boundaries and to the velocity boundary. Use backward kinetic cylinders of one fixed small radius depending on \(\Lambda,\sigma\): spatial radius \(r^p\), elapsed time \(r^\sigma\), velocities in a ball of radius \(r\) and the deterministic Galilean displacement over that time. They fit in the equation domain around the inner target. Galilean translations and kinetic rescaling on such a cylinder preserve \(\theta,1\) and the original full receiver tails. The partial seminorm is multiplied by fixed factors under these changes. Local estimates imply the stated Euclidean estimate by comparing nearby pairs in one such buffered cylinder and boundedness for separated pairs. At the upper time face the backward local estimate extends to the face by classical continuity. Equivalently the weighted compactness argument can be run directly on the transformed domain with its fixed positive buffers. These operations precede the sharp blowup and do not change the numerical unit-contact modulus after it. Thus the threshold below need only depend on the ratio and dimension. For the rest of the proof \(\Lambda=1,\lambda=\theta\).

## Collapse of controlled spatial directions in a sharp blowup

Take \(a=\sigma^2/64\) in dimension one and \(a=\min(\sigma^2/64,p\eta/2)\) in the second bullet. Suppose the corresponding uniform same-time kinetic \(a\)-seminorm fails on the required interior buffers, with the sum of the right-hand norms normalized to one. The fixed-exponent weighted construction STF3–5 (substantive Git blob 13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43) then produces the exact sharp ancient profile \(U\), with unit contact and same-time modulus \(\rho^a\), \(\rho=(|\Delta v|^8+|\Delta x|^{8/p})^{1/8}\). The use at one fixed exponent follows directly from the unbounded weighted seminorm \(S_n\) at that exponent in STF3. Failure of every exponent is unnecessary for this implication. The original exterior values and vanishing rescaled bounded source are those of STF3. In dimension one proceed directly to the projected geometry. In higher dimension rotate each sequence member to one fixed \(e\) before compactness, using the spherical domains and bounds. If \(r_n,b_n,A_n\) are the STF pair scale, boundary weight, and oscillation, then \(A_n\ge(1-o(1)) S_n(r_n/b_n)^a\) and \(S_n\to\infty\). At fixed compact normalized phase, a transverse displacement \(h\perp e\) changes its rescaled field by no more than
\[
       J\,|h|^\eta r_n^{p\eta}/A_n
             \le C|h|^\eta b_n^a r_n^{p\eta-a}/S_n\ \longrightarrow0 .
\]
All these compact phase points are eventually in the original equation region. Hence \(U=U(t,e\cdot x,v)\) at every point. For \(d=1\) this is automatic. By translating the transverse comparison coordinate to equality, the global same-time bound tightens to
\[
 |\Delta U|\le \rho_e^a,\qquad
 \rho_e=\left(|\Delta v|^8+|e\cdot\Delta x|^{8/p}\right)^{1/8}.
\]
The two original sharp anchors still have \(\rho_e=1\), since their value gap is one and their original \(\rho\) is one. After translation and rotation/reflection their velocities satisfy \(v_0=0,\ |v_1|\le1\), and their scalar starting positions satisfy \(e\cdot x_0=0,\ 0\le e\cdot x_1\le1\).

## Actual marked comparison in a scalar spatial coordinate and the complete velocity

Use MRP at both genuine anchors with the true \(d\)-dimensional even rows \(\theta\le q\le1\), in the common forward-flight convention \(X'=V\). Our \(a\le\sigma^2/64\) obeys the required small exponent ceiling, for instance with MRP moment parameter \(\sigma/2\). Take the capped logarithmic support \(B_a\) in LSH29 with \(\rho_e\) in place of \(\rho\). It is a function of one projected position and \(d\) velocity variables. For \(0<\sigma\le1/2\) its Hessian and its transport derivative on the translated characteristic have bounds \(C_d a\), uniformly in \(\sigma\). In the future chart its mark is \(((t-s)e\cdot w,w)\); in the ordinary chart it is \((0,w)\). The paired bound at \(|w|\le1\) and the outer bound \(C_da(1+\log |w|)|w|^a\) are exactly the annular derivative/large-mark estimates of LSH29, with spherical area depending only on \(d\). Consequently the two nonnegative opposite-anchor slacks from LSH29 (1), using \(B_a\), cost at most \(C_d aH/\sigma^2\) in expectation at any own stopping time up to \(H\).

Conditional at a deterministic start, or at an individual own stop, the true velocity maximum on duration \(h\) satisfies \(\Pr(\sup|\Delta V|>y)\le \min(1,C_d h y^{-\sigma}/\sigma)\). Count outer marks using the \(d\)-dimensional stable tail and use the inner compensated second moment. The physical projection satisfies \(|e\cdot(X_{t+h}-X_t-hV_t)|\le h\sup|\Delta V|\). Thus the sharp same-time bound and the true martingale give
\[
  |U(t+h,e\cdot(x+hv),v)-U(t,e\cdot x,v)|
     \le [e^3\max(1,C_d/\sigma)\,h]^{a/\sigma}.
\]
One may use LSH29's individual deterministic-start proof. Alternatively at each true receipt time prove this on its marginal records first for rational durations by conditional optional sampling, then for every real duration in the available time by continuity. Applying it at either of two subsequently joined records requires only this pointwise inequality. It is independent of transverse starting position.

Choose \(H=\sigma/A_d\) with \(A_d\) a sufficiently large constant so that each anchor law has probability at least \(3/4\) of \(\sup_{t\le H}|V_t-v_i|\le1\), and \(H\le1/16\). Let \(c\in\mathbb R^d\) range in the fixed solid cone \(k=e\cdot c\ge |c|/2,\ |c|=R\ge32/H\). On the prehistory staying within one of its initial velocity, the full true postvelocity density dominates \(\gamma_d\theta R^{-d-\sigma}dc\), with \(\gamma_d>0\) independent of \(\sigma\). Thin to this finite subchannel and record its first mark, with default time \(H\). The predictable compensation and subsequent restriction to the positive no-excursion event are justified exactly as in LSH29 (6)–(7): that event has no earlier selected mark, and is used only after compensation. Along each such path \(t\mapsto e\cdot X_t-kt\) sweeps \([-3kH/4,-kH/2]\) with inverse density at least \(1/(k+2)\). Thus both marked marginals dominate the same law on the scalar intercept \(b=e\cdot X_t-kt\) and full velocity \(c\), with density
\[
      c_d'\theta\,R^{-d-\sigma} k^{-1}
            1_{\{-3kH/4<b<-kH/2\}}\,db\,dc
\]
on that cone. Disintegrating the true dominated records over this common sublaw makes those labels identical. The two receipt times then differ by at most \(2/k\le4/R\). Their physical transverse positions may differ; the field and the support in the present comparison are independent of those positions. Each capped support exceeds one at the two far receiving velocities.

Combining the marginal costs, time comparison and the positive cone surface area gives, with \(M=C_d'/\sigma\) chosen above both the velocity threshold and the temporal coefficient,
\[
  c_d''\theta H \int_M^\infty [1-(M/R)^{a/\sigma}]R^{-1-\sigma}dR
       =c_d''\theta H M^{-\sigma}
               \frac{a}{\sigma(\sigma^2+a)}
       \ \le C_d H a/\sigma^2 .
\]
Because \(a\le\sigma^2\) and \(\inf_{0<\sigma\le1/2}(C_d'/\sigma)^{-\sigma}>0\), this is impossible for \(\sigma\le c_d\theta\) after choosing \(c_d>0\) strictly smaller than the resulting numerical bound. Hence the fixed-exponent same-time estimate holds. STF2's interior characteristic bridge, including its treatment of the essential bounded source and untouched exterior tails, gives the Euclidean exponent \(a/p\). This proves both statements. A higher-dimensional sharp family in this order range must evade every such collapse to one spatial direction; the projected receipt alone leaves unrestricted transverse values uncontrolled.
