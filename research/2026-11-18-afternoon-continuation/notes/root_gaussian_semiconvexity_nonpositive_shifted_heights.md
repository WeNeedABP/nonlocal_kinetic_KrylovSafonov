# NHG30 — Exact Gaussian semiconvexity for nonpositive shifted heights

Date: 18 November 2026. Author: /root.
Version 2. Status: proved auxiliary observation identities; independent audit requested. This does not include the full original-mark current or the changing native height.

Use SGH30's three-slot envelope with weights
\(\alpha_* =1-2p,\ \alpha_0=\alpha_1=p,\ 0<p\le1/3\), and integer \(m\ge3\).
Let \(\mu_*=\mu_0+\mu_1\) be finite positive measures of a phase signal \(z\in\mathbb R^n\) and a NONPOSITIVE dimensionless height \(h\le0\). Assume the \(m\)-th negative-height moment is finite and each color has positive mass. Fix the actual common covariance \(\Omega>0\), and write
\[
 \rho_j(y,dh)=\int G_\Omega(y-z)\mu_j(dz,dh),\quad
 \Phi_j(y,b)=\int(b-h)^m\rho_j(y,dh),
\]
\[
 M_j(y,b)=\int(b-h)^{m-1}\rho_j(y,dh),\quad
 D_j(y,b)=bM_j(y,b).
\]
Define the actual optimized density and KKT multiplier by
\[
 F(y)=\inf_{\sum_j\alpha_j t_j=0}
           \sum_j\alpha_j\Phi_j(y,e^{t_j}),\qquad
 D_j(y,b_j(y))=K(y),\quad b_j=e^{t_j}.
 \tag{1}
\]
SGH proves existence, uniqueness and smoothness of this interior optimizer. The argument below also gives direct semiconvexity, stronger than SGH's general defective inequality in this nonpositive-height subcase.

## 1. A positive polynomial gives joint convexity

Put \(u=-h\ge0\). The binomial identity is exact:
\[
 \Phi_j(y,e^t)
 =\sum_{k=0}^m {m\choose k}e^{kt}
       \int u^{m-k}G_\Omega(y-z)\,\mu_j(dz,du).
 \tag{2}
\]
After multiplication by \(\exp(\frac12 y^T\Omega^{-1}y)\), each integrand is a positive constant times
\[
 u^{m-k}\exp\{kt+y^T\Omega^{-1}z-\tfrac12z^T\Omega^{-1}z\}.
\]
It is an exponential of an affine function of \((y,t)\), with nonnegative measure weights. Thus
\[
 (y,t_*,t_0,t_1)\longmapsto
 \frac12y^T\Omega^{-1}y+
 \log\left[\sum_j\alpha_j\Phi_j(y,e^{t_j})\right]
 \tag{3}
\]
is jointly convex. This follows directly from Hölder's inequality for a Laplace transform; no smoothness of the latent measure is required.

An infimum of a jointly convex function over the fixed affine subspace
\(\sum_j\alpha_jt_j=0\) is convex in \(y\), by the epigraph projection property (or by interpolating two feasible minimizing decisions). The logarithm is increasing, so it commutes with this positive infimum. Therefore
\[
 \boxed{\qquad D_y^2\log F(y)\succeq-\Omega^{-1}.\qquad}
 \tag{4}
\]
The Hessian formulation is classical here, and the convex-function formulation also covers limiting profiles.

## 2. The multiplier K has the same exact semiconvexity

The polynomial \(D_j(y,e^t)=e^tM_j(y,e^t)\) has only nonnegative coefficients and powers \(1,\ldots,m\). Hence
\[
 (y,t)\longmapsto \tfrac12 y^T\Omega^{-1}y+\log D_j(y,e^t)
\]
is jointly convex as well. At the actual optimum put
\[
 \eta_j=\partial_t\log D_j(y,e^t)|_{t=t_j}
       =1+(m-1)b_jN_j/M_j,\qquad
 g_j=\nabla_y\log M_j(y,b_j)|_{\text{fixed }b_j},
\]
\[
 Z=\sum_j\alpha_j/\eta_j,\qquad
 \beta_j=(\alpha_j/\eta_j)/Z .
\]
The exact differentiated KKT identity gives
\(\nabla\log K=\sum_j\beta_jg_j\).

For any displacement \(v\), apply the joint first-order convexity inequality at \((y,t_j(y))\) and \((y+v,t_j(y+v))\). With \(b_v=v^T\Omega^{-1}v\), it reads
\[
 \log K(y+v)-\log K(y)
 \ge v\cdot g_j+\eta_j[t_j(y+v)-t_j(y)]-\tfrac12 b_v.
\]
Multiply by \(\beta_j\) and sum. The decision term is exactly zero because
\(\beta_j\eta_j=\alpha_j/Z\) and both optimizing decisions satisfy the same logarithmic constraint. Thus
\[
 \boxed{\quad
 \log K(y+v)\ge\log K(y)+v\cdot\nabla\log K(y)-\tfrac12 b_v.
 \quad}
 \tag{5}
\]
In particular \(D^2\log K\succeq-\Omega^{-1}\).

Since \(b\le b+u\), one has \(D_j\le\Phi_j\). At the optimizer,
\[
 0<K(y)\le F(y).
 \tag{6}
\]
The trial decision \(b_j=1\) bounds the integral of \(F\) by a constant times the total mass plus the declared negative-height moment. Thus both \(F\) and \(K\) have finite mass.

## 3. Exact finite translation entropy bounds

For either \(Q=F\) or \(Q=K\), let
\[
 {\cal K}_Q(v)=\int Q(y)
       \left(\frac{Q(y+v)}{Q(y)}-1\right)
       \log\frac{Q(y+v)}{Q(y)}\,dy .
\]
Mass preservation and a change of variables give
\[
 {\cal K}_Q(v)=-\int Q(y)\Delta_v^2\log Q(y)\,dy.
\]
This is the sum of the two relative entropies between the equal-mass densities \(Q\) and its translate. Semiconvexity gives the exact bounds
\[
 \boxed{\quad 0\le{\cal K}_Q(v)
          \le (v^T\Omega^{-1}v)\int Q.\quad}
 \tag{7}
\]
Here is a direct justification requiring no phase moment. For any unit vector \(e\), write \(s_e=\partial_e\log Q\) and \(c_e=e^T\Omega^{-1}e\). Semiconvexity implies
\(\partial_{ee}Q\ge Qs_e^2-c_eQ\).
Multiply by a smooth compact cutoff \(\chi_R^2\) equal to one on the radius-\(R\) ball, with second derivatives bounded by \(C/R^2\), and integrate twice by parts. Then
\[
 \int\chi_R^2Qs_e^2
 \le c_e\int\chi_R^2Q+\int Q\,\partial_{ee}(\chi_R^2)
 \le c_e\int Q+(C/R^2)\int Q .
\]
Fatou yields \(\int Qs_e^2\le c_e\int Q\). Hence \(\nabla Q\in L^1\), and the cutoff distributional identity gives \(\int\nabla Q=0\). Integrating
\[
 \log Q(y)-\log Q(y+v)
 \le-v\cdot\nabla\log Q(y)+b_v/2
\]
against \(Q\) bounds each translate relative entropy by \(b_v\int Q/2\). Its negative part is integrable because \(r\log r\ge-1/e\), applied relative to the translated density. Summing the two finite relative entropies proves both the change-of-variable identity and (7). This direct cutoff argument was supplied independently by /root/repository_identity during review.

Consequently GFC's scalar entropy Young inequality applies with either \(F\) or \(K\) as the translating reference density. This is a legitimate ingredient, not a proof of the complete physical-current inequality.

## 4. Exact scope and the positive-height obstruction

This result uses the NONPOSITIVE sign of every retained height. For a positive height \(h>0\), the function \((b-h)_+^m\) is not a positive polynomial in \(b\), and its logarithm on the active interval is concave rather than convex in \(\log b\):
\[
 \frac{d^2}{d(\log b)^2}\log(b-h)^m
       =-\frac{mbh}{(b-h)^2}<0.
\]
One cannot apply (3) to arbitrary signed native heights. SGH's defective bound is still the general statement.

Subtracting a running positive-height record would make heights nonpositive, but its negative-height moments and stopping receipts would be new obligations. The present lemma does not authorize that replacement or identify the transformed record with the original native height.

The finite-mark expansion around the logarithmic optimizer retains a nonnegative profile regret and a linear term \(mK\sum_j\alpha_jA_j\Delta t_j\), with all actual posterior row averages \(A_j\in[\lambda,\Lambda]\). Independently of any height-weighted star/color relation,
\[
 \left|\sum_j\alpha_jA_j-A_*\right|\le2p(\Lambda-\lambda).
\]
This small minority factor is available. The variable elasticities \(\eta_j\), the complete even-paired current, and its retained Fisher comparison still have to be controlled. Equation (7) alone does not supply them.

Sources: SGH30, blob f0fb6074c458bc9d92cdd4846b38948139a99e5b; GFC28, blob 2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd; DFG28, blob 6c45f5ef67f64b5b5614a29d4c998a536cff4dde.


Version 1 is blob 6dda6a365ed4783c3c3c75d1fe946ec6e373c518. Version 2 makes the finite translate-entropy justification explicit using a compact-cutoff Fisher estimate.
