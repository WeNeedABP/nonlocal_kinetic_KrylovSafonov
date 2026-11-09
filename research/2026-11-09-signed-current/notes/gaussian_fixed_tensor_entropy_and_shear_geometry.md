# Gaussian fixed-tensor entropy and the signed shear covariance

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: GFT.
Status: **proved auxiliary bounds and exact covariance identities; no closing
coefficient-current inequality**. Independent audit requested.

This note continues the FST fixed physical-cutoff tensor, without changing
that frozen source. A Gaussian velocity observation loses pointwise upper
ellipticity, but retains an entropy-potential bound strong enough for the
usual matrix de Bruijn calculation. Its complete transport correction is
an indefinite shear derivative. Both facts are kept in the same formulas.

## 1. Fixed tensor and Gaussian convention

Use FST2 with one fixed physical radius R>0, row
0<kappa_min<=kappa(t,z,w)<=kappa_max, and 0<sigma<2. At a fixed physical
time suppress t. The actual probability phase measure is mu; mu_0+mu_1=mu
are its two colored submeasures. Thus

\[
M_i(dy)=\frac12\int\mu_i(dz)\int_{|w|\le R}
 \kappa(z,w)\,w\otimes w\,|w|^{-d-\sigma}dw
 \int_{-1}^1(1-|\vartheta|)
       \delta_{z+(0,\vartheta w)}(dy)d\vartheta .
\tag{GFT1}
\]

The row is evaluated at its actual source z. Put M=M_0+M_1 and

\[
K_R=\frac{|S^{d-1}|}{2(2-\sigma)}R^{2-\sigma}.
\]

The reference positive segment measure
\(\frac12|w|^2|w|^{-d-\sigma}dw(1-|\vartheta|)d\vartheta\)
has mass K_R. Its matrix mark \(w\otimes w/|w|^2\) has Frobenius norm
and trace equal to one.

Write \(r_H\) for the d-dimensional centered Gaussian with covariance
\(H^2{\rm Id}\), with H>0 fixed. Set

\[
P_i=\mu_i*_v r_H,\quad P=P_0+P_1,\qquad
N_i=M_i*_v r_H,\quad N=N_0+N_1.
\tag{GFT2}
\]

Before any spatial smoothing, these can be measures in x. Pointwise
ratios are understood using the common spatial marginal and Lebesgue
velocity. Later entropy integrals use full phase Lebesgue measure once
the additional convolution gives a phase density.

Let G be any probability convolution, independent of the colored prior,
and use subscripts G for convolution by G. No PDE for G is needed in
Sections 2--3.

## 2. A pointwise square domination with a broader Gaussian

Fix delta>0 and put \(H_+=\sqrt{1+\delta}H\). For |h|<=R,

\[
\frac{r_H(W-h)^2}{r_H(W)}
 =e^{|h|^2/H^2}r_H(W-2h)
 \le C_{\delta,R/H,d}r_{H_+}(W),
\tag{GFT3}
\]
where one admissible explicit constant is

\[
C_{\delta,R/H,d}
 =(1+\delta)^{d/2}
   \exp\!\left[(1+2/\delta)R^2/H^2\right].
\]

The equality is completion of the square. For the inequality,
\(\sup_W r_H(W-a)/r_{H_+}(W)
=(1+\delta)^{d/2}\exp(|a|^2/(2\delta H^2))\).

Conditional Jensen over the actual source, the Gaussian noise, and the
normalized reference segment measure gives

\[
\frac{\|N\|_F^2}{P}\le C_2 P_+,\qquad
\frac{(\operatorname{tr}N)^2}{P}\le C_2 P_+,
\quad
C_2=(\kappa_{\max}K_R)^2 C_{\delta,R/H,d},
\quad P_+=\mu*_v r_{H_+}.
\tag{GFT4}
\]

For completeness, under the source-plus-Gaussian prior at output O,

\[
N(O)/P(O)=K_R E\!\left[
 \kappa(Z,w)\frac{w\otimes w}{|w|^2}
 \frac{r_H(W-\vartheta w)}{r_H(W)}
 \,\middle|\, O\right].
\]

Jensen, the unit norm of the matrix mark, and GFT3 prove GFT4.
For the trace, the matrix mark is exactly one. The identical estimate
holds color by color, with \(N_i,P_i,P_{i,+}\). It also holds for a
subprobability color of any mass; no division by that mass is used.

The map (p,n)->||n||^2/p is convex on p>0. Applying it to the extra
observation yields

\[
\frac{\|N_G\|_F^2}{P_G}
 \le\left(\frac{\|N\|_F^2}{P}\right)*G
 \le C_2(P_+*G),
\tag{GFT5}
\]

and the same statement for the trace and each color. This is uniform
over G, over the actual phase prior, and over all measurable rows in
the stated class. The constant depends only on the fixed
\(d,\sigma,R,H,\delta,\kappa_{\max}\).

FST25 separately gives the lower ellipticity

\[
N_G\ge c_*P_G\,{\rm Id},\qquad
c_*=\frac{\kappa_{\min}|S^{d-1}|}
 {2d(2-\sigma)}R^{2-\sigma}e^{-R^2/(2H^2)}.
\tag{GFT6}
\]

No upper pointwise bound \(N_G\le CP_G{\rm Id}\) is asserted.

## 3. The actual 1<p<2 matrix entropy potential

Let 1<p<2. Assume \(P_G\) is a full phase density in L^p. Since

\[
P_+*G=P_G*_v r_{\sqrt{\delta}H},
\]

Hölder and L^p contraction of the additional Gaussian give

\[
\begin{aligned}
\mathcal V_p(G)
 &:=\int\frac{\|N_G\|_F^2}{P_G^{\,2-p}}
   =\int\frac{\|N_G\|_F^2}{P_G}P_G^{p-1}\\
 &\le C_2\int(P_+*G)P_G^{p-1}
 \le C_2\|P_G\|_p^p .
\end{aligned}
\tag{GFT7}
\]

The same bound holds for
\(\int(\operatorname{tr}N_G)^2/P_G^{2-p}\), and, color by color,

\[
\int\frac{\|N_{i,G}\|_F^2}{P_{i,G}^{\,2-p}}
 \le C_2\|P_{i,G}\|_p^p
 \le C_2\|P_G\|_p^p.
\tag{GFT8}
\]

Define \(u_G=P_{1,G}/P_G\) and
\(D_G=N_{1,G}-u_GN_G\). The elementary inequality

\[
\frac{\|D_G\|_F^2}{P_G}
 \le 2\frac{\|N_{1,G}\|_F^2}{P_{1,G}}
     +2\frac{\|N_G\|_F^2}{P_G}
 \le4C_2(P_+*G)
\]

therefore implies

\[
\int\frac{\|D_G\|_F^2}{P_G^{\,2-p}}
 \le4C_2\|P_G\|_p^p.
\tag{GFT9}
\]

The zero-color case is interpreted by continuity. A trace-discrepancy
version follows identically. GFT9 is only a size estimate:
D_G is nonlinear in the observed densities. It does NOT inherit a
linear heat equation or monotonicity merely from GFT7.

For comparison, let S be any constant positive semidefinite phase
matrix and let \(G_\theta\) be Gaussian convolution with covariance
\(2\theta S\), optionally composed with another fixed common
convolution. Put \(p_\theta=P*G_\theta\),
\(n_\theta=N*G_\theta\), and \(A_\theta=n_\theta/p_\theta\).
Then the exact fixed-prior de Bruijn identity is

\[
\begin{aligned}
-\partial_\theta\int p_\theta^p\|A_\theta\|_F^2
=\int p_\theta^p\sum_{j,k}\{&
2|\nabla A_{\theta,jk}|_S^2
+4(p-1)A_{\theta,jk}
 \langle\nabla A_{\theta,jk},\nabla\log p_\theta\rangle_S\\
&+p(p-1)A_{\theta,jk}^2|\nabla\log p_\theta|_S^2\}.
\end{aligned}
\tag{GFT10}
\]

Each bracket is nonnegative for 1<p<2. Completing its square, or
minimizing over \(\nabla\log p_\theta\), gives

\[
-\partial_\theta\mathcal V_p(G_\theta)
 \ge\frac{2(2-p)}p
 \int p_\theta^p\sum_{j,k}|\nabla A_{\theta,jk}|_S^2.
\tag{GFT11}
\]

Another exact completion is
\(2|X+(p-1)Y|^2+(p-1)(2-p)|Y|^2\), where
\(X=\nabla A_{\theta,jk}\) and
\(Y=A_{\theta,jk}\nabla\log p_\theta\), with the S inner product.
This records the additional weighted density-score control.

GFT10 follows by differentiating the convex perspective
\(\|n\|^2p^{p-2}\), using
\(\partial_\theta(p,n)=S:D^2(p,n)\), and integrating by parts.
It first holds with standard smooth positive data and cutoffs.
At strictly positive full covariance, finite source measures and the
fixed bounded segment shifts have all needed weighted Gaussian score
and likelihood moments; cutoffs and Gaussian approximation give the
same identity whenever the displayed terms are finite. Inequality
versions follow by lower semicontinuity.

The same calculation applies independently to each LINEAR colored
density/tensor pair. It does not say that the nonlinear discrepancy
potential in GFT9 decreases.

## 4. Exact Galilean equation for the same fixed tensor

We now specify a Gaussian kinetic observation and keep its complete
transport correction. Use physical time s and a fixed terminal
parameter t>s. In Galilean coordinates

\[
(y,v)=(x-sv,v),\qquad
L_s=\binom{-s\,{\rm Id}}{{\rm Id}},\qquad
E=\binom{{\rm Id}}0,\qquad
D_s=L_s^\top\nabla=\nabla_v-s\nabla_y .
\]

For this section M is the FULL actual fixed-cutoff tensor, so
\(\kappa=q\). Push all measures into these coordinates. Exact FST3
becomes

\[
\partial_s\mu_s
 =\sum_{j,k}D_{s,j}D_{s,k}M_{s,jk}+J_{{\rm out},s}.
\tag{GFT12}
\]

The finite outer measure retains all its actual receiving values and
has total variation at most
\(2L|S^{d-1}|R^{-\sigma}/\sigma\).
The representation is unchanged color by color.

For a phase covariance matrix K, let g_K mean the centered Gaussian
with covariance \(2K\). Define

\[
\beta=H^2/2,\qquad
\Sigma_{s,t}=\int_s^t L_rL_r^\top dr,\qquad
K_{s,t}=\beta L_sL_s^\top+\theta\Sigma_{s,t},
\quad\theta>0.
\tag{GFT13}
\]

The first term is the fixed PURE physical-velocity observation at
physical time s; the second is a genuine positive Gaussian kinetic
observation. Put

\[
p=\mu_s*g_{K_{s,t}},\quad
n=M_s*g_{K_{s,t}},\quad
j=J_{{\rm out},s}*g_{K_{s,t}}.
\]

Because
\[
\partial_s K_{s,t}
=-\theta L_sL_s^\top
 -\beta(EL_s^\top+L_sE^\top),
\]
the exact density equation is

\[
\partial_s p
=\sum_{j,k}D_{s,j}D_{s,k}(n_{jk}-\theta p\delta_{jk})
 -2\beta\sum_j E_j^\top\nabla D_{s,j}p+j.
\tag{GFT14}
\]

The second term is the full constant mixed flux. In physical
coordinates it is \(-H^2\sum_j\partial_{x_jv_j}p\).
No derivative of the measurable physical tensor label was taken.
All labels in GFT10--11 are held fixed at this physical s.

For the ordinary p-entropy \(\int p^p\), with the exponent interpreted
from context, the contribution of this mixed flux is

\[
+2\beta p(p-1)\int p^p
  (E^\top\nabla\log p)\cdot(D_s\log p).
\tag{GFT15}
\]

For a binary posterior u=p_1/p and the convex quadratic energy
\(\mathcal B=\int p u^2\), its contribution is

\[
+4\beta\int p(E^\top\nabla u)\cdot(D_su).
\tag{GFT16}
\]

The corresponding contribution to binary risk
\(\int p_1-\mathcal B\) has the opposite sign. Neither integrand in
GFT15--16 has a fixed sign. They are not actual transport-source
tests supplied by CPB.

## 5. The mixed term is a signed shear-covariance derivative

At the same fixed physical prior mu_s introduce a separate shear
parameter gamma:

\[
K(s,t;\theta,\beta,\gamma)
 =\beta L_\gamma L_\gamma^\top+\theta\Sigma_{s,t}.
\tag{GFT17}
\]

Differentiating gamma, with mu_s and M_s fixed, gives

\[
\partial_\gamma K
=-\beta(EL_\gamma^\top+L_\gamma E^\top).
\]

Consequently, evaluated at gamma=s,

\[
\left.\partial_\gamma\int
   (\mu_s*g_{K(s,t;\theta,\beta,\gamma)})^p
 \right|_{\gamma=s}
=\hbox{the mixed contribution in GFT15},
\tag{GFT18}
\]

and the corresponding derivative of \(\mathcal B\) is exactly GFT16.
This is the complete two-parameter covariance identity. The gamma
direction is indefinite. GFT10--11 require a positive semidefinite
covariance direction and cannot be applied to gamma by discarding its
negative part.

The quantitative loss along that shear is visible already in dimension
one. Apply the determinant-one Galilean shear that makes s=0, and set
h=t-s, delta_gamma=gamma-s. Then

\[
K=
\begin{pmatrix}
 \beta\delta_\gamma^2+\theta h^3/3&
 -\beta\delta_\gamma-\theta h^2/2\\
 -\beta\delta_\gamma-\theta h^2/2&
 \beta+\theta h
\end{pmatrix},
\]

\[
\det K=\beta\theta h
 (\delta_\gamma^2-\delta_\gamma h+h^2/3)
       +\theta^2h^4/12.
\tag{GFT19}
\]

The Gaussian likelihood cost for the physical segment direction is
controlled by the scalar leverage

\[
\ell=L_s^\top K^{-1}L_s
=\frac{\beta\delta_\gamma^2+\theta h^3/3}
 {\beta\theta h(\delta_\gamma^2-\delta_\gamma h+h^2/3)
       +\theta^2h^4/12}.
\tag{GFT20}
\]

In dimension d these same 2-by-2 blocks tensor with the identity.
At the actual pure-vertical alignment gamma=s,

\[
\ell=(\beta+\theta h/4)^{-1}\le\beta^{-1}.
\]

At the fully transported alignment gamma=t,

\[
\ell=\frac{4(3\beta+\theta h)}
 {\theta h(4\beta+\theta h)}
 \sim\frac3{\theta h}\quad(h\downarrow0).
\tag{GFT21}
\]

A physical shift of size R then has likelihood moments with exponential
cost of order \(\exp(cR^2/h)\). Thus the uniform fixed-H bound is lost
before one can simply integrate the shear derivative from s to t.

For clarity, the smaller window
\[
|\gamma-s|\le c\sqrt{\theta/\beta}\,h^{3/2}
\]
does retain \(\ell\le C_c/\beta\): use
\(\delta_\gamma^2-\delta_\gamma h+h^2/3\ge h^2/12\)
in GFT20. The full displacement h lies outside this window as
h tends to zero. This calculation does not exclude a different
two-parameter potential; it identifies the exact loss in the naive
shear integration.

Adding an independent x-Gaussian whose covariance increases with
copy age does not correct the sign. Indeed, an added
\(\zeta(h)EE^\top\), \(\zeta'\ge0\), contributes
\(-\zeta'(h)\Delta_y p\) to GFT14 because h=t-s.
The directed equation subtracts that copy diffusion. The full
second-order phase matrix remains indefinite. Reversing this sign
requires a different observation path and its actual fine-face cost;
it is not a free positive diffusion.

## 6. What is available, and the remaining same-current obligation

GFT4--11 supply a uniform fixed-cutoff coefficient entropy bound and
a positive-covariance de Bruijn dissipation despite the unbounded
pointwise Gaussian coefficient. FST's actual receiving-trace argument
still supplies its coarse native alignment; this note does not replace
that trace by a Gaussian-density assertion.

Three further steps have NOT been proved:

1. A potential based on these linear tensor labels must control the
   actual binary coefficient--color covariance in FST15, including
   its receiving refit. GFT9 is a size bound, not that derivative.
2. The complete signed shear term GFT15 or GFT16 must be included.
   It cannot be erased by treating the fixed vertical Gaussian as a
   transported oblique Gaussian.
3. A proposed potential for FPRC must have its actual averaged
   fine-face bound. Boundedness by a density entropy in GFT7 does not
   by itself make that fine face vanish.

FPRC permits a copy derivative at fixed physical time and so avoids
differentiating the measurable tensor label in physical time. The
identities here meet that fixed-label requirement, but no inequality
\(J\le-\partial_\tau Q+hR+\text{paid error}\) for the SAME remaining
signed current has been derived. The target Hölder problem therefore
remains unresolved.

## 7. Provenance

- FST v2, \`fixed_segment_tensor_native_coarse_refit.md\`,
  blob \`59d39643e1bcfea79a06556ecbedca48b80b5d34\`:
  actual source tensor, OPRT native refit, fixed-label decomposition,
  exact mixed transport flux and Gaussian finite-moment bounds.
- FPRC, \`fixed_physical_time_potential_rectangle_closing_criterion.md\`,
  blob \`69127e75d8c458e52af236d9be511b51efe55ca8\`:
  fixed-physical-time copy-derivative closing criterion.
- The local matrix de Bruijn interface is in Hao--Zhang,
  *Harnack estimates for nondivergence kinetic equations*,
  [arXiv:2609.15534v1](https://arxiv.org/html/2609.15534v1),
  Section 2.1, Lemmas 2.1--2.5. GFT10--11 are independently derived
  above. No conclusion of that paper is applied to the indefinite
  equation GFT14.
- GFT3--9 and the explicit shear-leverage computation GFT19--21
  are the new elementary bounds recorded here.

