# Deterministic focal balls at every stable order and both signs of contrast

18 November 2026. AFC29 v2. Auxiliary theorem. Version 2 clarifies initial mixtures at
zero contrast; the bounds and proof remain the same.

## Statement

Let \(\sigma=2s\in(0,2)\), \(D=d+\sigma\), \(m=(\Lambda+\lambda)/2\),
\(e=(\Lambda-\lambda)/2\), and \(\eta=e/m\). Use the existing conservative
pure-jump kinetic laws of SFB29, with increment-even predictable flat-truncation
rows, and fix a positive compact time strip and compact initial phases and
target centers. There are \(C_0,c_0>0\) depending only on \(d,\sigma\).
For every strict contrast and sufficiently small \(r\), every such law has
\[
  {\mathbb P}(|X_T-y|<r,\ \sup_{l\le T}|V_l|\le B)
      \ge c r^{d+C_0\eta},\qquad
  {\mathbb P}(|X_T-y|<r)\le C r^{d-C_0\eta}.                 \tag{1}
\]
The constants \(B,c,C\) and radius threshold may depend on the structural
tuple and the designated compacts. The upper estimate is informative
when \(C_0\eta<d\). SFB29 gives a better lower exponent for sufficiently
large contrast. The universal bounds also work for the terminal forecast
\(X_T+uV_T\), uniformly for \(0\le u\le u_0\) with \(u_0\) fixed.
The bounds use a deterministic observation time, chosen independently
of the law. At zero contrast the unweighted forecast conditional on the initial
phase has its translated, scaled stable density. A random initial phase
gives the corresponding mixture.

For each strict contrast, each \(T>0\) and each \(y\), there are two
specific deterministic increment-even rows and their actual conservative
kinetic laws. One row makes the terminal target ball thin and the other
makes it thick:
\[
 \begin{split}
 {\mathbb P}^{-}(|X_T-y|<r)&\le C r^{d+c_0\eta},\\
 {\mathbb P}^{+}(|X_T-y|<r,\ \sup_{l\le T}|V_l|\le B)
                         &\ge c r^{d-c_0\eta}.                       \tag{2}
 \end{split}
\]
Both rows are fixed before \(r\) is chosen. The thin-row bound is even
uniform in the initial phase; the thick-row constants are uniform on its
fixed initial compact. We choose \(c_0<d/2\). In particular, the variation
of the best uniform focal-ball exponent around \(d\) is of linear order
in the relative contrast at zero on **both** sides. This extends FPH29's
Cauchy-order thin row and quantifies the positive SFB29 power when
contrast is small. These are single-center statements about actual laws.

## 1. A self-contained isotropic stable test with two derivatives

Let \(p=\sigma/2\). Let \(S\) be the sum of points of the Poisson measure
on \((0,\infty)\) with intensity \(c_p a^{-1-p}da\), normalized so its
Laplace transform is \({\mathbb E}e^{-zS}=e^{-z^p}\). The sum is finite
a.s. since the small points have finite total expectation and the large
points have finite count. The exponential formula gives the transform.
In particular every negative moment is finite, by integrating the
transform against \(z^{b-1}dz/\Gamma(b)\), \(b>0\).
The inequality
\(1_{\{S>L\}}\le(1-e^{-S/L})/(1-e^{-1})\) yields
\({\mathbb P}(S>L)\le C L^{-p}\) for all \(L>0\).
For all sufficiently large \(L\),
\[
                 {\mathbb P}(L\le S\le3L)\ge c L^{-p}.              \tag{3}
\]
Demand one Poisson point in \([L,2L]\) and no other point above \(L\).
This has probability \(cL^{-p}\) up to structural factors. The independent
sum of the remaining points below \(L\) has mean \(C L^{1-p}\), so is at
most \(L\) with probability at least \(1/2\) for all large \(L\).

Define the smooth, radial, radially decreasing probability density
\[
     P(z)=(4\pi)^{-d/2}{\mathbb E}
              [S^{-d/2}\exp\{-|z|^2/(4S)\}].
\]
It has Fourier transform \(e^{-|\xi|^\sigma}\). With
\(\langle z\rangle=(1+|z|^2)^{1/2}\),
\[
  c\langle z\rangle^{-D}\le P(z)\le C\langle z\rangle^{-D},\qquad
  |D^jP(z)|\le C\langle z\rangle^{-D-j}\quad(j=1,2).                \tag{4}
\]
Indeed for \(b=|z|\) large, (3) with \(L=b^2\) proves the lower bound.
Each order-\(j\) Gaussian derivative has magnitude at most
\(C S^{-(d+j)/2}e^{-b^2/(8S)}\). On \(S\ge b^2\) its expectation is
bounded by \(C b^{-d-j-2p}\) by the tail estimate. On
\(2^{-k-1}b^2<S\le2^{-k}b^2\), \(k\ge0\), the same power is multiplied by
\(C 2^{(k+1)((d+j)/2+p)}e^{-2^k/8}\), which is summable. On compacts use
the negative moments and strict positivity. Higher negative moments
also justify differentiation.

Use \(\nu(dw)=|w|^{-d-\sigma}dw\), \(L_qP=\tfrac12\int
\delta_w^2P q(w)\nu(dw)\), and \(b_{d,\sigma}=\int(1-\cos w_1)d\nu>0\).
Differentiating the Fourier transform of
\(t^{-d/\sigma}P(z/t^{1/\sigma})\) at \(t=1\) gives
\[
        L_1P+(b_{d,\sigma}/\sigma)(dP+z\cdot\nabla P)=0.             \tag{5}
\]
The equality is pointwise because both sides are continuous, using (4).
For every bounded, even row perturbation \(h\), at every sender,
\[
                         |L_hP|\le C\|h\|_\infty P.                  \tag{6}
\]
For \(|z|=b\ge4\), marks \(|w|\le b/2\) cost at most
\(C b^{-D-2}\int_{|w|\le b/2}|w|^2d\nu\). On the complement the
outgoing term costs \(C b^{-\sigma}P(z)\); the incoming term costs at
most \(C b^{-D}\int P\). On bounded senders use paired Taylor expansion,
the finite large-mark intensity and the positive compact minimum.

## 2. Uniform absolute exponents and the terminal ball

Set \(A=mb_{d,\sigma}\). For any admissible row \(q\),
\[
 |L_qP+(A/\sigma)(dP+z\cdot\nabla P)|\le CeP.                      \tag{7}
\]
Thus adding \((A/\sigma)C_1\eta P\) to the left-hand expression before
taking the absolute value makes it positive with margin \(eP\), for a
structural \(C_1=C_1(d,\sigma)\); subtracting it makes it negative.
For \(k(l)=T-l+u\) and \(R(l)^\sigma=A\int_l^T k(s)^\sigma ds\),
\(Y_l=X_l+k(l)V_l-y\) satisfies \(dY_l=k(l)dV_l\).
The exact generator of \(R^{-\beta}P(Y/R)\) is
\(k^\sigma R^{-\beta-\sigma}[L_{\widetilde q}P+
(A/\sigma)(\beta P+z\cdot\nabla P)]\).
The reindexed flat-truncation row stays even, and bounded testing on strips
away from \(T\) gives the appropriate sub- or supermartingale. At the time
\(t_r\) defined by \(R(t_r)=r\), the corresponding lower and upper
expectation bounds for \(P(Y_{t_r}/r)\) are
\((r/R(0))^{d\pm C_1\eta}P(Y_0/R(0))\), with the plus sign in the lower
bound.

For the upper bound, (6), now on the fixed scale \(r\), shows by Gronwall
\({\mathbb E}P(Y_T/r)\le e^{C\Lambda/A}{\mathbb E}P(Y_{t_r}/r)\).
The remaining operational duration is exactly \(1/A\) after the time
change \(d\tau=(k(l)/r)^\sigma dl\). Since \(P\ge c\) on \(B_1\),
this proves the upper estimate in (1).

For the unweighted lower bound there is also a direct last-step argument.
For the normalized original pure-jump law on a fixed operational interval
of duration \(1/A\), with starting coordinate \(z\), the probability
to end in \(B_1\) is at least \(c\langle z\rangle^{-D}\). Indeed, the
maximal inequality SFB29 (5) bounds the probability of ever leaving
\(B_{C(1+|z|)}\) by \(1/8\) with structural \(C\).
In a short positive final subinterval label actual jumps landing in
\(B_{1/4}\) at the constant receiver density
\(c_2(1+|z|)^{-D}1_{B_{1/4}}(z')\,dz'\), stopped at departure or first
label. It is dominated by the original row on this compact. Choose \(c_2\)
small enough that the possible label count has expected value at most
\(1/8\). The live probability is at least \(3/4\). Stopped compensation
gives a first-label probability at least \(c_3(1+|z|)^{-D}\).
After it the conditional maximal bound ensures that the path ends in
\(B_1\) with probability at least \(3/4\), by the initial choice of the
short final subinterval. This proof works conditionally on the starting
history. With (4) it converts the lower expectation at \(t_r\) into
the true terminal ball. No lower comparison of an arbitrary terminal
law with a stable density is used.

## 3. The compact-path refinement

This section explains how the better exponent survives a **fixed** physical
velocity compact, which is needed for native receiving grounds.
Normalize \(P\) by its maximum for this section. Choose fixed \(M\ge4\),
a smooth nonincreasing cutoff \(\psi\) equal to one on \((-\infty,0]\)
and zero on \([1,\infty)\), and let
\(\chi(z)=\psi(\kappa\log(\langle z\rangle/\langle M\rangle))\),
\(0<\kappa\le1\). Uniformly for all original rows,
\[
 L_q(P\chi)-\chi L_qP\ge
 c\lambda\,1_{\{|z|\ge M\}}(1-\chi(z))P(z)-C\Lambda\kappa P(z).
                                                                    \tag{8}
\]
Here \(M\) may be increased by a fixed structural factor. On
\(|w|\le\langle z\rangle/4\), apply paired Taylor expansion to
\(P(z+w)(\chi(z+w)-\chi(z))\). Its second derivative on that ball is
bounded by \(C\kappa P(z)\langle z\rangle^{-2}\), using (4) and the
logarithmic cutoff derivatives. Its constant term is zero, and its linear
term cancels by evenness. This part costs \(C\kappa P(z)\).
On \(|w|>\langle z\rangle/4\), a negative term requires
\(|z+w|\ge|z|\), by radial monotonicity of the cutoff. Then
\(P(z+w)\le P(z)\), and
\[
  [\chi(z)-\chi(z+w)]_+
     \le C\kappa\log(1+|w|/\langle z\rangle).
\]
The integral of this logarithm on the exterior is at most
\(C\langle z\rangle^{-\sigma}\). Finally when \(|z|\ge M\) keep the
positive exterior jumps landing in \(B_1\), on which \(\chi=1\);
their weighted arrival is at least \(c\lambda(1-\chi(z))P(z)\).
These disjoint favorable marks prove (8).

The extra dilation term \(Pz\cdot\nabla\chi\) costs at most \(C\kappa P\).
For \(\beta_0=d+C_1\eta\) the uncut margin from (7) is at least \(eP\).
If \(\chi\ge1/2\), its retained margin is at least \(eP/2\).
If \(\chi<1/2\), then \(|z|>M\) and (8) supplies \(c\lambda P/2\).
Choose \(\kappa\) small in terms of \(e,\lambda,\Lambda,A\); the compact
test \(\phi=P\chi\) now obeys
\[
           L_q\phi+(A/\sigma)(\beta_0\phi+z\cdot\nabla\phi)\ge0.
\]
Take \(\beta=\beta_0+\eta\). The conditional dyadic argument SFB29
(4)--(7) applies to this test: its support is fixed, and the unchanged
row has a positive unit-core entrance floor there. This allows each
dyadic velocity-excursion failure to be subtracted using the strictly
positive gap \(\rho^{\beta_0}-\rho^\beta\). The sum of allowed excursions
\(L\sum_j h_j^{1/\sigma}\) is finite. FEF29 section 1 proves the same
argument for \(u\ge0\) using scale ratios in a fixed compact inside
\((0,1)\). The preparatory step covers the fixed initial phases.
This proves (1) on a fixed \(B\), with \(C_0=C_1+1\).

## 4. One row for each direction, valid at all radii

Choose a fixed radial \(0\le\chi_0\le1\), zero on \(B_{1/2}\) and one
outside \(B_1\). From (4),
\[
              \tfrac12\int\chi_0(w)|\delta_w^2P(z)|\,d\nu
                   \ge c_*P(z) \quad\text{for every }z.              \tag{9}
\]
At large \(|z|\), retain jumps landing in \(B_{1/2}\) where the paired
increment is uniformly positive. On the remaining compact select a
large fixed annulus where both arriving values sum to at most \(P(z)\).
For \(\psi_0(s)=s/\sqrt{s^2+\tau^2}\) with \(\tau>0\) sufficiently small,
\(s\psi_0(s)\ge |s|-\tau\), so (9) remains true up to a fixed factor
with the integrand replaced by
\(\chi_0\psi_0(\delta_w^2P/P)\delta_w^2P\).
Set \(k_\pm(z,w)=m\pm e\chi_0(w)\psi_0(\delta_w^2P(z)/P(z))\).
The plus row gives a uniform positive margin \(c eP\) in (7) before
absolute values; the minus row gives a negative margin of the same size.
Thus \(d+c_2\eta\) works as a supersolution exponent for the minus row,
while \(d-2c_2\eta\) works as a subsolution exponent for the plus row
and retains a positive margin \(c eP/2\). Reduce \(c_2=c_2(d,\sigma)>0\)
so that \(2c_2<d\). Formula (8) and the same compact dyadic argument
with \(\beta=d-c_2\eta>\beta_0=d-2c_2\eta\) give (2) for the plus row.
The minus row uses the unweighted terminal upper procedure in section 2.

For completeness the physical row for \(u=0\) is
\[
 q_\pm(l,x,v,w)=k_\pm\!\left(
    (x+(T-l)v-y)/R(l),\, (T-l)w/R(l)\right),\quad 0\le l<T.
\]
It is bounded, measurable, deterministic and even at its own sender.
It equals \(m\) on \(|w|<R(l)/(2(T-l))\). On each substrip strictly
before \(T\), this cutoff has a positive lower bound, so one constructs
the law using constant \(m\)-stable small jumps and finitely many larger
proposals at rate \(\Lambda\nu\) accepted with probability \(q/\Lambda\).
The flat-truncation annular drift vanishes by evenness. Join successive
strips tending to \(T\). On their union the actual jumps above one have
finite expected count; the compensated smaller jump martingale is bounded
in \(L^2\) from \(\int_{|w|\le1}|w|^2d\nu<\infty\). Both terms thus have
terminal limits. Extend \(X\) continuously, set \(V_T=V_{T-}\), and
continue after \(T\) with the constant row. This provides the actual
laws used in (2).

These ball estimates permit the FEF29 density and sender-debit exponent
\(\gamma\) to be taken at most \(\min\{\sigma-\varepsilon,C_0\eta\}\).
They give no Lebesgue minorization, full phase overlap or resolution of
the kinetic Hölder target. References: SFB29 v1
(f59f3ef98ad76cebb2c74072f73eb5d89923dd6e), FEF29 v1
(b195755a5ba85d219d70d19528dd701c0a9de40b), FPH29 v1
(a61c161df3d0b22348ac1b73eff9ec08163f7774).
