# A strict Gaussian frozen-clock obstruction at the scalar Cauchy order

**GCO30 v1, 18 November 2026. Author: /root/communication.**

This note proves that the \(\gamma<1\) premise in GBC30 cannot be obtained merely by tuning the amplitude of its compatible Gaussian. The obstruction already occurs for \(d=1,\sigma=1\) and a constant increment-even row. It is a limitation of that frozen Gaussian comparison, not a counterexample to the research target.

The proof is exact and does not rely on numerical quadrature.

## 1. The frozen comparison being tested

GBC30 considers

\[
 (1-\varepsilon)L_cG_r-\partial_rG_r
             \ge-\frac{\gamma_0}{r}G_r,
 \qquad0<\varepsilon<1,
 \tag{1}
\]

with the compatible Gaussian covariance

\[
 \Sigma_r=a_0\Gamma_r,\qquad
 \Gamma_r=\int_0^r s^{2/\sigma-1}D_sD_s^T\,ds,
 \qquad D_s=(s,1)^T,\qquad a_0>0.
 \tag{2}
\]

The native current in GBC additionally has a nonnegative contrast penalty in its clock exponent. It suffices here to obstruct \(\gamma_0<1\) already in (1).

Take \(d=1,\sigma=1\) and any constant row coefficient \(c>0\), with Lévy measure \(|w|^{-2}dw\). Such a row is within the original elliptic class, and within the comparison class of the folded row whenever its constant is selected in that declared interval.

Write \(z=\Sigma_r^{-1/2}Y\). The compatible normalized mark vector has norm \(\sqrt6\). Let \(e_r\) be its unit direction and put

\[
 p=e_r\cdot z.
\]

The orthogonal Gaussian factor cancels from all ratios for a physical velocity mark.

## 2. Exact dilation and generator reduction

At this structural tuple, \(Q=3\), and the compatible Gaussian score is

\[
 r\,\partial_r\log G_r(Y)
      =-3+3p^2=3(p^2-1).
 \tag{3}
\]

This formula is independent of \(a_0\). A velocity mark shifts \(p\) by

\[
 \frac{\sqrt6}{\sqrt{a_0}\,r}\,w.
\]

Consequently, if \(g(p)=e^{-p^2/2}\) and

\[
 J(p)=\operatorname{PV}\int_{\mathbb R}
           \frac{g(p+h)/g(p)-1}{|h|^2}\,dh,
 \tag{4}
\]

then

\[
 r\,\frac{L_cG_r(Y)}{G_r(Y)}
     =u\,J(p),\qquad
 u=\frac{c\sqrt6}{\sqrt{a_0}}>0.
 \tag{5}
\]

The principal value is equivalently the paired even integral; it is finite for every \(p\).

Thus (1) requires

\[
 \gamma_0\ge3(p^2-1)-(1-\varepsilon)uJ(p)
                  \qquad\text{for every }p\in\mathbb R.
 \tag{6}
\]

## 3. The Cauchy generator is strictly negative where the dilation score is one

Set

\[
 p_0=\frac2{\sqrt3},\qquad y=\frac{p_0}{\sqrt2},
 \qquad y^2=\frac23.
\]

The Fourier transform of the Gaussian, or a direct integration by parts, gives

\[
 (-\Delta)^{1/2}g(p)
   =\sqrt{\frac2\pi}
       \left[1-\sqrt2\,p\,e^{-p^2/2}
                        \int_0^{p/\sqrt2}e^{t^2}\,dt\right].
 \tag{7}
\]

One elementary derivation is to write its Fourier cosine integral as
\(\sqrt{2/\pi}\int_0^\infty \xi e^{-\xi^2/2}\cos(p\xi)\,d\xi\).
If \(S(p)=\int_0^\infty e^{-\xi^2/2}\sin(p\xi)\,d\xi\), integration by parts gives \(S'=1-pS\), \(S(0)=0\); solving this ODE yields (7).

At \(p_0\), the term subtracted from one in (7) is

\[
 2y e^{-y^2}\int_0^y e^{t^2}\,dt
  =2y^2e^{-y^2}\int_0^1 e^{y^2v^2}\,dv
  \le2(1-e^{-2/3})<1.
 \tag{8}
\]

The first inequality uses \(v^2\le v\) on \([0,1]\). The strict last inequality follows from \(\log2>2/3\), which itself follows from strict Jensen applied to \(x\mapsto1/x\) on \([1,2]\).

Therefore \((-\Delta)^{1/2}g(p_0)>0\). With the Lévy normalization in (4),

\[
 J(p_0)=-\pi\,\frac{(-\Delta)^{1/2}g(p_0)}{g(p_0)}<0.
 \tag{9}
\]

But (3) gives exactly

\[
 3(p_0^2-1)=1.
\]

Equations (6) and (9) prove

\[
 \boxed{\quad\gamma_0>1
       \quad\text{for every finite }a_0>0,\ c>0,
                       \text{ and }0<\varepsilon<1.\quad}
 \tag{10}
\]

Thus taking a large Gaussian amplitude cannot make the *full* frozen exponent less than one. It only makes the strictly negative generator term at this one point smaller; other points retain the dilation obstruction.

## 4. There is even a uniform gap above one

The obstruction is stronger than pointwise strictness. Put

\[
 A_0=-J(p_0)>0,\qquad B_0=\max\{J(2),0\}<\infty,
 \qquad v=(1-\varepsilon)u>0.
\]

Applying (6) first at \(p_0\), then at \(p=2\), yields

\[
 \gamma_0\ge
       \max\{1+A_0v,\ 9-B_0v\}.
\]

Minimizing this elementary maximum over all \(v\ge0\) gives

\[
 \boxed{\quad
 \gamma_0\ge1+\frac{8A_0}{A_0+B_0}>1.
 \quad}
 \tag{11}
\]

If \(B_0=0\), the right side is nine and the same argument applies. The constants are explicit finite one-dimensional integrals. Their numerical values are not needed.

The positive gap in (11) is independent of the Gaussian amplitude, the constant row coefficient, and the retained fraction \(1-\varepsilon\). Adding GBC's contrast penalty cannot improve it.

## 5. Scope and mathematical consequence

GBC30's decision-uniform Bregman budget and its no-extra-age-factor native error remain valid. This note does not find a gap in those derivations. It identifies a real restriction of the additional frozen-Gaussian premise required for its conditional conclusion.

At the scalar Cauchy tuple, a closure must therefore change or avoid that premise. Possibilities include a different observation profile, an exact native signed absorption, or a rigorously controlled outer-concave current. Merely optimizing the amplitude of the same compatible Gaussian is insufficient.

The inverse-power mark clock of a scaled log-fast mixture is a different object. Its reduction by a large fixed observation amplitude, as used in HKS/FQS, is consistent with this obstruction because those constructions still retain the separate auxiliary dilation.

## 6. Exact sources and audit scope

- GBC30 v1: `75938f0c5391498ee283f78d9a18ec1b32963c8e`.
- Compatible Gramian source FKG30:
  `c8b280815e3e4b819260dc09a2addd6345481ed4`.
- HKS30:
  `6530a02272d4911661cf1c7526ca4187ebf4bc43`.

The author independently checked GBC30 Sections 2--8, including the positive affine continuation of its universal convex test, its true receiving Bregman domination, paired Gaussian contrast identity, output normalization at both true endpoints, and the declared \(\gamma<1\) horizon integral. **No gap was found in that conditional reduction.** Equations (7)--(11) above are a new direct calculation of a tuple where the premise cannot hold for the stated Gaussian family.

The original all-order, all-dimensional target remains unresolved.
