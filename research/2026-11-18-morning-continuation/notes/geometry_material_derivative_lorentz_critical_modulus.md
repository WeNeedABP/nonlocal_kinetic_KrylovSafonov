# Material-derivative Lorentz bounds and characteristic oscillation in dimension one

MLO29 v1, 18 November 2026. Let \(d=1\), \(\sigma=2s\), \(T=\partial_t+v\partial_x\). The original measurable full row and bounded classical solution hypotheses are as in the authoritative target. Write
\[
     D=2+2\sigma,\qquad Q=D-\sigma=2+\sigma,\qquad p_* = D/\sigma .
\]
Here \(D\) is the exponent of full spacetime phase volume under kinetic rescaling. Put \(M=\|f\|_{L^\infty(D_{\rm orig})}+\|h\|_{L^\infty(Q_{\rm orig})}\). All assertions are for the original interior output with its uniform past, spatial and velocity margins.

* If \(\|Tf\|_{L^{p,\infty}(Q_{\rm orig})}<\infty\) for some \(p>p_*\), the original Euclidean Hölder estimate holds with \(M+\|Tf\|_{p,\infty}\) on the right and constants depending also on \(p\). A class with \(\|Tf\|_{p,\infty}\le K M\) has the requested right-hand side with additional dependence on \(K\).
* For \(1\le q<\infty\) and \(Tf\in L^{p_*,q}\), the interior Euclidean modulus \(\omega_f(l)=\sup_{|z-z'|\le l}|f(z)-f(z')|\) obeys, at a structural \(l_0>0\),
\[
     \left(\int_0^{l_0}\omega_f(l)^q\,\frac{dl}{l}\right)^{1/q}
       \le C_q(M+\|Tf\|_{p_*,q}),\qquad
     \omega_f(l)\le C_q(M+\|Tf\|_{p_*,q})
                         [1+\log(l_0/l)]^{-1/q}.                 \tag{1}
\]
In particular the \(L^{p_*,1}\) endpoint yields a uniform Dini integral. For \(p=p_*,q=\infty\), the unit ball \(M+\|Tf\|_{p_*,\infty}\le1\) still has a common modulus of continuity.
* An alternative condition suffices for the original Hölder conclusion with constants depending on its bound. On the characteristic sampling region \(S_r\) in every sufficiently small local backward box \(C_r\), assume
\[
                \int_{S_r}|Tf|\,dt\,dx\,dv
                       \le K r^Q\,\operatorname{osc}_{C_r} f.       \tag{2}
\]
One may take the whole indicated observation age band in \(S_r\). It suffices, in particular, that along almost every actual free characteristic of fixed velocity the temporal variation on that band is at most \(K\) times the oscillation along the same segment, uniformly in the charts. This includes a uniform finite number of monotonicity intervals along these true characteristics. Their speed is the observed velocity, which need not equal the Galilean center's velocity.

## A one-scale alternative on a fixed set of characteristic labels

Use the backward box, receiving-strip clipping and notation \(s=-a,y,z\) of SPR29 `d3ef98d97765cac48e427a99d92536b113805b64`; in a physical chart of radius \(r\), \(t=t_c+r^\sigma s,\ x=x_c+r^\sigma s v_c+r^{1+\sigma}y,\ v=v_c+rz\). For each fixed number \(N\), choose \(N\) disjoint open windows \(I_n\subset(1/2,2/3)\). Let \(P=K_0\times J\) be the fixed rectangle of CFM29 §1, `300da3dc9fe8ce72a4d2d010201172e3b0152c86`. Its strictly interior comparison gives constants \(\rho_N,c_N>0\). Uniformly from \(C_{\rho_N}\), the gated first actual tag in each window dominates \(c_N1_P db\,dz\) at record coordinates \((y_\tau+a_\tau z_\tau,z_\tau)\). Past states, true postvelocities and exit all have their original meanings. The rectangle has the same positive measure for every finite \(N\), although \(c_N,\rho_N\) may decrease.

Set
\[
 S=\{s\in(-2/3,-1/2),\ (y-sz,z)\in P\}.
\]
Thus fixed \((b,z)\in P\) gives \(y=b+sz\), and the derivative along its line is exactly \(T_{\rm unit}=\partial_s+z\partial_y\). The change \((b,z)\mapsto(y,z)\) has Jacobian one at fixed \(s\). The image \(S_r\) under the physical chart lies inside \(C_r\), and \(|S_r|=|S|r^D\). This full-band choice suffices throughout.

Given any finite \(K\ge0\), there are \(\rho,\delta,\epsilon_0>0\) depending only on \(K\) and the structural tuple with the following property. If a clipped normalized classical sandwich has \(|U|\le1\) on the receiving strip, source error at most \(\epsilon_0\) on the comparison half box, and
\[
                       \int_S |T_{\rm unit}U|\le K,                \tag{3}
\]
then \(\operatorname{osc}_{C_\rho}U\le2-\delta\).

Indeed fix \(\kappa=1/4\). For each window and characteristic label consider the two predicates that \(U(-a,b-az,z)\le1-\kappa\) throughout, respectively \(U(-a,b-az,z)\ge-1+\kappa\) throughout. Measurability follows by continuity and a countable dense subset. If the inner oscillation is at least \(2-h_0\), each predicate has label measure at most \((h_0+\epsilon_0)/(\kappa c_N)\). This is the TPR29 true first-tag comparison `c1ac9c91a7304ccbcf8e3ff98a5e70454419296c` with precisely the CFM29 characteristic record: test \(\chi(z)(1\mp U)\), select its minimizing even row, replace the row below a vanishing fixed-test cutoff, and stop at the actual first tag, genuine exit or window end. The test is nonnegative at every other receiving outcome. The cutoff error vanishes at each fixed classical test. Hence outside a set of label measure at most \(2N(h_0+\epsilon_0)/(\kappa c_N)\), every window contains both strict opposite values. On each such line the sum of the absolute material variations is at least \(N(2-2\kappa)\). Choose \(N\) so \(|P|N(2-2\kappa)/2>K\), then take \(h_0,\epsilon_0\) sufficiently small to keep at least half of \(P\). This contradicts (3). Decreasing the inner radius does not change this inference.

In any interval normalization of half-width \(A\) on \(C_r\),
\[
        \int_S |T_{\rm unit}U|
                   =\frac{r^{-Q}}{A}\int_{S_r}|Tf|.                \tag{4}
\]
Clipping exterior velocities leaves \(U\) unchanged on \(S\). Assumption (2) gives (3) with \(2K\); the full-tail iteration in SPR29 §3 now proves the restricted Hölder conclusion. The per-line variation condition implies (2) by integrating the line bound over \(P\) in unit coordinates. Fixed \(r\) means actual physical lines \(x=x_c+r^{1+\sigma}b+(t-t_c)v\), with \(v=v_c+rz\). An affine change of the range preserves all ratios.

## Critical scale recurrence and the Lorentz estimate

Fix once and for all \(K=1\) in (3), obtaining its constants. Choose \(0<\eta\le\rho\) with \(\eta^\sigma<1/4\). Choose \(\beta>0\) sufficiently small and write \(q_0=\eta^\beta<1\). In particular \(\beta<\min(1,\sigma)\), \(2q_0\ge2-\delta\), and the SPR29 clipping error \(C\Lambda[\eta^{-\beta}/(\sigma-\beta)-1/\sigma]\) is below half the one-scale source tolerance. Start at a structural radius \(R>0\) fitting every output top, set \(r_k=R\eta^k\), and take an initial enclosing interval of half-width \(A_0=C M\), with the harmless zero-data case treated separately. The constant ensures the initial normalized physical source uses at most the remaining half tolerance.

Inductively keep intervals nested and let \(A_{k+1}=q_0 A_k\) at a step where the quantity in (4) is at most one. At an expensive step retain the old interval and \(A_{k+1}=A_k\). The improvement just proved allows the smaller interval on the cheap steps. The tail proof applies with these variable amplitudes: \(A_j/A_k\le q_0^{-(k-j)}\) for \(j\le k\), giving the same envelope \(2\eta^{-\beta}\max(1,|z|)^\beta-1\) on the receiving strip by nesting, including the initial global bound. Also \(A_k\ge A_0q_0^k\), so the normalized physical source is uniformly bounded by its initial value times \(\eta^{k(\sigma-\beta)}\). No expensive step enlarges a box interval.

Put \(g=|Tf|\) on the original interior and extend it by zero for rearrangement. For \(t>0\) denote its decreasing rearrangement by \(g^*\) and \(g^{**}(t)=t^{-1}\int_0^t g^*(u)\,du\). Write \(m_k=|S|r_k^D\). An expensive step, by (4), has
\[
 A_k<r_k^{-Q}\int_{S_{r_k}}g
       \le |S|^{Q/D}m_k^{1/p_*}g^{**}(m_k)=:b_k .
\]
The scalar \(b_k\) is independent of the box center. In both cases
\[
                 A_{k+1}\le q_0 A_k+(1-q_0)b_k.                    \tag{5}
\]
At \(p>p_*\), the elementary weak bound \(g^*(u)\le\|g\|_{p,\infty}u^{-1/p}\) gives \(b_k\le C \|g\|_{p,\infty}r_k^{\sigma-D/p}\). Choose \(\beta<\sigma-D/p\) as well. Iterating (5) gives \(A_k\le C (M+\|g\|_{p,\infty})\eta^{k\beta}\), uniformly in the top. A neighboring pair based at its later time fits into a backward physical box of radius \(C l^{1/(1+\sigma)}\). Thus the Euclidean exponent is \(\beta/(1+\sigma)\).

At \(p=p_*\), for every \(1\le q<\infty\),
\[
                           \|(b_k)\|_{\ell^q}\le C_q\|g\|_{p_*,q}.
\]
For \(u\in[m_{k+1},m_k]\), monotonicity of \(g^{**}\) bounds \(u^{1/p_*}g^{**}(u)\) below by a fixed multiple of its value at \(m_k\). These intervals are disjoint. Finally
\[
 t^{1/p_*}g^{**}(t)=\int_0^\infty e^{-(1-1/p_*)s}
             (te^{-s})^{1/p_*}g^*(te^{-s})\,ds .
\]
Minkowski on logarithmic measure \(dt/t\) bounds its \(L^q\) norm by a fixed multiple of the Lorentz norm defined with \(g^*\). The case \(q=1\) is included. Iteration of (5) dominates all centers simultaneously by a fixed exponentially summable convolution of \(b_k\) plus \(q_0^k A_0\); its \(\ell^q\) norm has the claimed bound. The kinetic oscillation at each radius \(r_k\) is bounded by twice this common envelope. Since the Euclidean radii \(c r_k^{1+\sigma}\) also form a geometric sequence, monotonicity of \(\omega_f\) gives the integral in (1). Its pointwise logarithmic estimate follows by integrating on \([l,l_0]\), along with the global bound at larger distances.

## Weak critical endpoint

Normalize \(M+\|Tf\|_{p_*,\infty}\le1\), and fix a target half-width \(0<e<1/4\). For any box amplitude \(A\ge e\), (4) and weak Hölder give \(\int_S|T_{\rm unit}U|\le C/e\) at all radii. Use the one-scale constants associated to this finite \(K=C/e\). Choose its shrinkage radius and a positive tail exponent as above, so the clipping uses less than half its source tolerance. Begin at a smaller uniform \(R_e>0\) with \(R_e^\sigma/e\) below the remaining tolerance. The global bounded range gives an initial interval of half-width one. At every step until the half-width first falls below \(e\), the material bound (3) holds and the normalized physical source is covered. Therefore a fixed factor \(q_e<1\) decreases the interval on each of these finitely many steps. This yields a positive uniform radius for oscillation at most \(2e\), depending only on \(e\) and the structural data. This proof asserts a common modulus, without claiming a Hölder rate at the weak critical endpoint.

The original target controls only the bounded value and original source. The material work norms in this note and the relative class (2) are additional inputs. CFM29 identifies the exact signed-curvature budget under the true native sender law and the growing Lebesgue material work of an unrestricted sharp sequence; formula (4) requires the latter sampling measure.
