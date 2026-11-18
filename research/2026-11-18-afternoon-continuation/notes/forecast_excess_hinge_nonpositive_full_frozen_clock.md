# EXF30 — Excess hinges: a full nonpositive-height frozen clock without a dominance gate

**18 November 2026, version 1.** Proved auxiliary frozen-current theorem; independent audit requested. This removes NPF30's all-output moment-dominance hypothesis for NONPOSITIVE immutable height labels. It does not yet treat the actual positive-height population, the changing native height, true receivers, or the compatible heavy-tail/fine-face requirements.

Sources: SGH30 `f0fb6074c458bc9d92cdd4846b38948139a99e5b`; NPF30 `0ce3f065e91395dcafdf3862f8a4e01ab3eef34e`; GFC28 `2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd`; DFG28 `6c45f5ef67f64b5b5614a29d4c998a536cff4dde`. Root proposed subtracting the exact linear negative-height baseline before optimization. The key new finite-current estimate below avoids taking an absolute star-slot secant.

## 1. Exact excess loss and frozen hypotheses

Let
\[
 \ell_b(h)=(b-h)_+^m-(-h)_+^m,\qquad b>0,\quad m\ge3
\]
with integer \(m\). This is nonnegative for every real \(h\), decreasing and convex in \(h\). For \(h<0\), its second derivative is
\[
 m(m-1)[(b-h)^{m-2}-(-h)^{m-2}]\ge0;
\]
the one-sided derivatives agree at zero when \(m\ge3\).

Use three slots with
\[
 \alpha_*=a=1-2p,\quad \alpha_0=\alpha_1=p,\quad
 0<p\le1/3,\quad \mu_*=\mu_0+\mu_1.
\]
For the theorem in this note, EVERY immutable height satisfies \(h\le0\). Observe the finite latent populations with the actual Gaussian covariance \(\Omega>0\):
\[
 \rho_j(y,dh)=\int G_\Omega(y-z)\mu_j(dz,dh).
\]
Both colors have positive mass. One may first take bounded latent phase and height, positive classical regularization, and a finite stable annulus; all estimates below are uniform in the annulus. Fixed-mark expressions have their natural lower extended interpretation because the direct paired Gaussian kernel has an integrable negative part. No unproved native unboxing or heavy-tail passage is included in the conclusion.

Define
\[
 \Phi_j(y,b)=\int\ell_b(h)\rho_j(y,dh),\qquad
 F(y)=\min_{\prod b_j^{\alpha_j}=1}\sum_j\alpha_j\Phi_j(y,b_j).
 \tag{1}
\]
The loss differs from SGH's fully shifted loss by the decision-independent linear quantity \((1-p)B\), where \(B=\int(-h)^m\rho_*\). Hence its optimizer, KKT multiplier, and optimized Gaussian Hessian correction are unchanged.

There is no negative-height pure-color floor: if only one color is present, send its root and the star root to zero, with the absent root tending to infinity. Then \(F=0\), provided the displayed finite moments hold. This is an exact endpoint statement, not subtraction from a scalar entropy after its first variations have been computed.

For \(h\le0\), \(\Phi_j\) is a positive polynomial in \(b\) with degrees \(1,\ldots,m\). Put
\[
 D_j(y,b)=m^{-1}\partial_{\log b}\Phi_j
       =b\int(b-h)^{m-1}\rho_j,\qquad D_j(y,b_j)=K(y).
\]
The optimizer exists uniquely in logarithmic coordinates for positive color profiles. Set
\[
 t_j=\log b_j,\quad
 \eta_j=\partial_t\log D_j(y,e^t)|_{t_j},\quad
 Z=\sum_j\alpha_j/\eta_j,\quad
 \beta_j={\alpha_j/\eta_j\over Z}.
\]
Positive polynomial degrees give, without any moment-dominance premise,
\[
 1\le\eta_j\le m,\qquad K\le F\le mK,\qquad mKZ\le F.
 \tag{2}
\]
For the last inequality, write the polynomial coefficients at the optimizer as \(c_kb^k\), and apply
\((\sum k c_kb^k)^2\le(\sum c_kb^k)(\sum k^2c_kb^k)\).
Sum with the slot weights.

The original physical row for each mark remains the SAME actual increment-even row in \([\lambda,\Lambda]\), with its retained latent/history dependence. There is no per-color change of law.

## 2. Exact Gaussian geometry and global profile reserve

Positive-polynomial Gaussian structure gives joint convexity of
\[
 (y,t)\longmapsto
 \log D_j(y,e^t)+\tfrac12y^{\mathsf T}\Omega^{-1}y.
\]
As in NPF, the exact logarithmic decision constraint implies
\[
 D^2\log K\succeq-\Omega^{-1}.                              \tag{3}
\]
There is also exact semiconvexity
\[
 D^2\log F\succeq-\Omega^{-1}.                              \tag{4}
\]
Indeed the logarithm of the positive sum defining the objective, after adding the common Gaussian quadratic, is jointly convex in \((y,t_*,t_0,t_1)\). Partial minimization over the affine logarithmic constraint preserves convexity. The identity \(\log\inf=\inf\log\) applies because the quantities are positive.

For an output displacement \(v\), write
\[
 b_v=v^{\mathsf T}\Omega^{-1}v,\quad
 R_v=\Delta_v^2\log K+b_v\ge0,\quad
 W_j=\eta_j^{-1}R_v-\Delta_v^2t_j\ge0.
\]
Then
\[
 \sum_j\alpha_jW_j=ZR_v,\qquad
 \int K R_v\le b_v\int K,\qquad
 {\cal K}_v:=-\int K\Delta_v^2\log K\le b_v\int K.
 \tag{5}
\]
The entropy identity and regularized integrations are exactly GFC/NPF's. All nonnegative remainders are retained during the standard localized calculation.

For every real \(s\), the full profile Bregman remainder obeys
\[
 {\cal B}_j(y;s):=
 \Phi_j(y,b_je^s)-\Phi_j(y,b_j)-mKs
 \ge mK\psi(s),\qquad \psi(s)=e^s-1-s.                    \tag{6}
\]
This follows term by term from \(\psi(ks)\ge k\psi(s)\), \(k\ge1\), and \(\partial_t\Phi_j=mK\). Both signs and arbitrary finite \(s\) are included.

Define \({\cal D}_{j,v}\) as the integral of the two remainders in (6) for \(s=t_j(y\pm v)-t_j(y)\), and let \({\cal D}_v=\sum_j\alpha_j{\cal D}_{j,v}\).
The exact change of receiving variable gives
\[
 C_{j,v}:=\int K\Delta_v^2t_j
 =\int K(1-\mathfrak m)[t_j(y+v)-t_j(y)],
 \quad\mathfrak m=K(y+v)/K(y).
\]
GFC's scalar entropy Young inequality, now with the UNSCALED logarithmic secant, yields
\[
 \boxed{\quad
 m|C_{j,v}|\le
 \varepsilon{\cal D}_{j,v}
       +{4m\over\varepsilon}{\cal K}_v,\quad0<\varepsilon\le1 .
 \quad}                                                   \tag{7}
\]

## 3. The full original paired mark: the star term needs no secant estimate

Let \(A_j(y)\in[\lambda,\Lambda]\) be the \(q\)-weighted \(D_j\)-profile divided by its unweighted profile at the actual sending optimizer. Taylor's identity, with the complete positive receiving remainder, gives
\[
 J_v\ge{\lambda\over2}{\cal D}_v
       +{m\over2}\int K\sum_j\alpha_jA_j\Delta_v^2t_j .
 \tag{8}
\]
Here \(J_v\) is the ORIGINAL frozen paired physical current. In direct held-decision form it is the integral of the active loss against
\([G(y-z+v)+G(y-z-v)-2G(y-z)]q/2\). Thus all actual incoming terms remain present.

Write \(\Delta=\Lambda-\lambda\), \(\overline A=\sum_j\beta_jA_j\), and \(\beta_{\rm min}=\beta_0+\beta_1\). Since
\[
 \sum_j\alpha_jA_j\Delta_v^2t_j
 =\sum_j\alpha_j(\overline A-A_j)W_j,
\]
we have
\[
 \sum_j\alpha_jA_j\Delta_v^2t_j
 \ge-\Delta[a\beta_{\rm min}W_*+pW_0+pW_1].
\]
The exact positivity relation in (5), rather than an absolute star secant, gives
\[
 a\beta_{\rm min}W_*
 \le \beta_{\rm min}ZR_v
 =p(\eta_0^{-1}+\eta_1^{-1})R_v
 \le2pR_v.                                                \tag{9}
\]
This is the factor that avoids an extra power of \(m\).

For the two colored terms, \(\eta_i^{-1}\le1\), (5), and (7) give
\[
 \int mK W_i
 \le m b_v\int K+m|C_{i,v}|
 \le m(1+4/\varepsilon)b_v\int K
                        +\varepsilon{\cal D}_{i,v}.
\]
Consequently
\[
 J_v\ge{\lambda\over2}{\cal D}_v
 -{p\Delta\over2}\left[
       m(4+8/\varepsilon)b_v\int K
                +\varepsilon({\cal D}_{0,v}+{\cal D}_{1,v})
                   \right].
\]
Choose \(\varepsilon=\min(1,\lambda/(2\Delta))\) when \(\Delta>0\). The colored regret is absorbed using \(p({\cal D}_0+{\cal D}_1)\le{\cal D}_v\). Thus
\[
 \boxed{\quad
 J_v\ge{\lambda\over4}{\cal D}_v
                -C_{\lambda,\Lambda}\,mp\,b_v E,
 \qquad E=\int F .
 \quad}                                                   \tag{10}
\]
If \(\Delta=0\), the exact constant-row current is \(\lambda{\cal D}_v/2\). Constants in (10) are independent of \(m,p\).

## 4. Finite reserve versus the actual optimized Gaussian Fisher form

The positive-polynomial coefficient identity is unchanged after baseline subtraction:
\[
 D_j(y,b_je^s)-K-\eta_jKs\le{\cal B}_j(y;s).               \tag{11}
\]
Each polynomial term on the left carries the factor \(k/m\le1\).

Set
\[
 Q_{j,v}={1\over2}\int
 [D_j(y+v,b_j(y))+D_j(y-v,b_j(y))-2K(y)]\,dy.
\]
Changing the receiving variable, using (11), and then \(\eta_j\Delta_v^2t_j\le R_v\), gives
\[
 Q_{j,v}\le\tfrac12{\cal D}_{j,v}
                         +\tfrac12 b_v\int K .
\]
At fixed decision \(b_j(y)\), \(D_j\) is a Gaussian-convolved positive profile. Gaussian semiconvexity and \(\cosh u\ge1+u^2/2\) therefore give, for \(b_v\le1\),
\[
 {\cal D}_{j,v}\ge
       e^{-1/2}\int K(v\cdot g_j)^2-2b_v\int K,
 \quad g_j=\nabla_y\log D_j|_{\text{fixed }b_j}.            \tag{12}
\]

SGH's exact heat correction remains
\[
 {\cal V}_v=\int mKZ\operatorname{Var}_\beta(v\cdot g_j).
\]
Use the star score as a variance center. Since \(Z\beta_i=p/\eta_i\le p\),
\[
 {\cal V}_v
 \le mp\int K\sum_{i=0,1}(v\cdot g_i-v\cdot g_*)^2
 \le4mp\int K\sum_j(v\cdot g_j)^2.
\]
Since \(a\ge p\), equation (12) yields
\[
 \boxed{\quad
 {\cal D}_v\ge {e^{-1/2}\over4m}{\cal V}_v
                         -6p b_vE,\qquad b_v\le1 .
 \quad}                                                   \tag{13}
\]
The loss of \(1/m\) in the positive Fisher coefficient is explicit.

## 5. Every large mark, without a hidden truncation

For a fixed original row \(q\in[\lambda,\Lambda]\), let \(b^q\) minimize the \(q\)-weighted profile objective. Put \(R=\Lambda/\lambda\). The two KKT multipliers satisfy
\[
 \lambda K\le K_q\le\Lambda K.
\]
Indeed otherwise all three roots would be strictly on the same side of the original roots, contradicting the same product constraint. Since \(D'_j/D_j=\eta_j\ge1\),
\[
 |\log(b_j^q/b_j)|\le\log R.
\]
The exact constraint gives
\[
 \sum_j\alpha_j|\log(b_j^q/b_j)|
 \le2p\bigl(|\log(b_0^q/b_0)|+|\log(b_1^q/b_1)|\bigr)
 \le4p\log R.
\]
Supporting-plane convexity at the original optimizer, whose \(q\)-weighted logarithmic profile derivatives are at most \(m\Lambda K\), gives
\[
 \min_b\sum_j\alpha_j\Phi_j^q(b)
       -\sum_j\alpha_j\Phi_j^q(b_j)
 \ge-4m\Lambda p(\log R)K .
\]
Every actual receiving optimizer is feasible for this same constrained minimization. Hence for each oriented mark, and therefore for its paired version,
\[
 J_v\ge-C_{\lambda,\Lambda}mpE.                            \tag{14}
\]
The bound is zero for \(R=1\). This includes ALL large original marks.

With \(v=Lw\) and \(\kappa=\|\Omega^{-1/2}L\|\), integrate (10), (13) on \(|w|\le1/\kappa\), and (14) on the complement against the original stable measure. The isotropic ball integral gives
\[
 \boxed{\quad
 J_{\rm full}\ge {c_*\over m}\kappa^{\sigma-2}{\cal V}_L
                       -C_*mp\,\kappa^\sigma E .
 \quad}                                                   \tag{15}
\]
The constants depend only on \(d,\sigma,\lambda,\Lambda\). The full current may be positive infinite before an appropriate tail regularization; the displayed lower bound and all-mark inclusion do not assert a finite native upper current.

## 6. Actual kinetic covariance and the \(pm^2\) clock

Use the compatible covariance
\[
 \Omega(t,T)=2\theta_m\int_t^T
       (T-u)^{2/\sigma-1}L_uL_u^{\mathsf T}\,du,\qquad
 \theta_m=\theta_0m^{-2/\sigma},
\]
where \(\theta_0>0\) is sufficiently small and structural. The exact Gaussian derivative is
\[
 -\theta_m(T-t)^{2/\sigma-1}{\cal V}_{L_t}.
\]
The kinetic Gramian identity gives
\(\kappa^\sigma=C_{\sigma,\theta_0}m/(T-t)\). Both the positive coefficient in (15) and the copy coefficient scale as \(m^{-2/\sigma}(T-t)^{2/\sigma-1}\); choosing \(\theta_0\) sufficiently small absorbs the copy with a retained positive half. Thus, in the legitimate frozen-law calculation,
\[
 \boxed{\quad
 {dE\over dt}\ge
 \theta_m(T-t)^{2/\sigma-1}{\cal V}_{L_t}
       -{\Gamma_*pm^2\over T-t}E .
 \quad}                                                   \tag{16}
\]
There is no negative-height moment-dominance hypothesis in this theorem.

Algebraically \(p=\varepsilon/m^2\) makes the frozen clock a small fixed structural multiple of \(\varepsilon\). This is NOT yet a native parameter closure. In particular, the covariance now depends on \(m\); any coarse horizon and native fixed-strip constants must be recalculated. The SGP/PST Student moment condition and a power-hinge full-mark upper bound impose competing tail requirements when \(p\) is this small. Those conditions cannot be silently combined. Actual positive heights, changes of height at jumps, true stopping receivers, and the fine-input modulus remain separate research obligations.

## 7. Precise gain and remaining interface

The new result is a complete all-mark Gaussian frozen-current/Fisher estimate for a positive three-slot excess loss, with arbitrary nonpositive immutable height profiles and no all-output \(K/B\) condition. The proof retains the actual correlated row and the complete finite receiving reserve. Its pure-color endpoint is exactly zero even with negative heights.

It is not a proof of the repository's unrestricted kinetic Hölder target. It does not discard positive heights from the actual law or replace their native receivers. It also does not replace an infinite full Gaussian receiving current by a finite heavy-tail one without checking the tail inequalities. These are the next interfaces to resolve.
