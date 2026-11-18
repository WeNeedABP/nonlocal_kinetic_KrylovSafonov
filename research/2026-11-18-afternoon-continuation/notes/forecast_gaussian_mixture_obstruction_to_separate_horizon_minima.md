# HGO30 — A Gaussian-mixture obstruction to the separately minimized HVP functional

**18 November 2026, version 2.** Proved obstruction to a proposed ARBITRARY-PRIOR observation inequality for the weakened HVP right side. This is not a counterexample to the actual common-height native current, to the CPB trajectory law, or to the target. The same calculation identifies an exact positive reserve lost when height increments are minimized separately by color.

Sources: HVP30 v2 13ea526615e62a32e0ded1a95a449a7b86fa2fc0; its audit 41c9d3066753f3eb1d1acf9adbca3ea7f74d1830; FHK30 ee233e57159a010da309ca588757cce51fe0bd01.

## 1. Fixed finite Gaussian priors

Fix \(1<\sigma<2\), \(d\ge1\), \(p\in(0,1)\), and the age band \([1,2]\). Let the two weighted latent priors be probability Gaussians on the full kinetic phase space, with common covariance \(I_{2d}\), means \(m_0=0\) and \(m_1=e\), where \(e\) is one unit velocity direction.

Use the same compatible pure-Gaussian observation as FHK, with amplitude \(\theta>0\):
\[
 Q_{i,r}(y)=G_{\Sigma_r}(y-M_rm_i),\qquad
 \Sigma_r=M_rM_r^{\mathsf T}+\Omega_r,\qquad
 \Omega_r=\theta\Omega_r^0 .
\]
The matrices \(M_r,\Omega_r^0\) and their inverses are uniformly bounded on the fixed age band. Write
\[
 P_r=M_r^{\mathsf T}\Sigma_r^{-1}M_r
 =\left[I+M_r^{-1}\Omega_rM_r^{-\mathsf T}\right]^{-1}.
\]
Uniformly in \(r\in[1,2]\),
\[
 P_r=I+O(\theta),\qquad
 \sup_{r,s\in[1,2]}\|P_r-P_s\|\le C\theta .
 \tag{1}
\]

The log likelihood ratio is affine:
\[
 h_r(y)=\log(Q_{1,r}/Q_{0,r})
        =\ell_r\cdot y+\kappa_r,\qquad
 \ell_r=\Sigma_r^{-1}M_re.
\]
Put \(c_0=p\), \(c_1=-(1-p)\), so the actual active coefficients are
\(b_{i,r}=e^{c_i h_r}\).

## 2. HVP's compressed profiles have only O(theta) slope variation

The exact HVP profile is
\[
 C_i(z)=\int_1^2\int G_{\Omega_r}(y-M_rz)b_{i,r}(y)\,dy\,dr.
\]
Gaussian integration gives
\[
 C_i(z)=\int_1^2 A_i(r)\exp[c_i z\cdot P_re]\,dr,
 \qquad A_i(r)>0.
 \tag{2}
\]
In particular, \(\log C_i\) is convex.

At a physical velocity mark \(w\), the relevant exponential slopes in (2) are
\[
 s_i(r)=c_i\,e_v^{\mathsf T}P_re .
\]
Their range, in every direction, has diameter at most \(C\theta|w|\) by (1). Normalize the positive age weights in (2) at the sending \(z\). Then
\[
 L_i(z,w)
 =\frac12\log\frac{C_i(z+e_vw)C_i(z-e_vw)}{C_i(z)^2}
\]
is half the logarithm of the product of two opposite exponential moments of this bounded-range random slope. Hoeffding's elementary bounded-range estimate gives the quadratic bound; the range itself gives the linear bound. Thus, UNIFORMLY in \(z\),
\[
 \boxed{\quad
 0\le L_i(z,w)
       \le C\min\{\theta^2|w|^2,\theta|w|\}.
 \quad}                                                   \tag{3}
\]
This estimate does not require any control of the age weights conditioned on \(z\).

For \(L\ge0\), HVP's exact minimized cost satisfies
\[
 0\le{\mathfrak f}_{q,\kappa}(L)\le(q+2\kappa)L.
\]
The upper bound is obtained by evaluating its scalar minimization at the admissible choice \(s=-L\). Therefore the full HVP right side obeys
\[
\begin{split}
 {\cal H}_\theta
 &:=\sum_i\omega_i\int\nu_i(dz)C_i(z)
           \int{\mathfrak f}_{q(z,w),\kappa}(L_i(z,w))\nu(dw)\\
 &\le C\theta^\sigma
              \sum_i\omega_i\int\nu_i(dz)C_i(z)
 \le C\theta^\sigma .
\end{split}                                               \tag{4}
\]
The last sum is exactly \(\int_1^2E_r\,dr\le1\). The stable integral in (4) is complete:
\[
 \int_0^\infty\min(\theta^2s^2,\theta s)s^{-1-\sigma}\,ds
 =\theta^\sigma
      \left({1\over2-\sigma}+{1\over\sigma-1}\right).
\]
This is the reason for the declared restriction \(\sigma>1\). The construction does not claim the same finite upper estimate at lower orders.

## 3. The genuine Gaussian copy remains order theta

The geometric overlap is
\[
 E_r=\exp[-p(1-p)e^{\mathsf T}P_re/2].
\]
It is bounded below by a fixed positive constant for small theta. Moreover,
\[
 D_r^{\mathsf T}\ell_r
       =e_v^{\mathsf T}P_re=e+O(\theta)
\]
in the selected velocity component. The actual pure-covariance copy magnitude is
\[
 {\cal D}_r
 =\theta p(1-p)r^{2/\sigma-1}E_r
                      |D_r^{\mathsf T}\ell_r|^2 .
\]
Consequently,
\[
 \boxed{\quad
 \int_1^2{\cal D}_r\,dr\ge c_p\theta .
 \quad}                                                   \tag{5}
\]
For \(1<\sigma<2\), equations (4)--(5) show that
\({\cal H}_\theta/\int{\cal D}_r\to0\) as \(\theta\downarrow0\).

Thus no arbitrary-prior theorem can bound a fixed positive fraction of the copy by the separately minimized HVP functional uniformly at small covariance. In particular, if theta is decreased only polynomially in a large cutoff \(X\), a far-error allowance \(Ce^{-cX}\) cannot repair this example: the missing copy is polynomially large compared with that allowance.

The priors are finite, smooth, and Gaussian. They are not the actual two disjoint CPB live color supports. No disjoint-support approximation or classical kinetic solution is asserted here.

## 4. What separate minimization discarded: an exact common-height Jensen gap

At a common sending phase, the actual height increment is the SAME for both colors. Let \(\nu=\nu_0+\nu_1\), \(f_i=d\nu_i/d\nu\), and set
\[
 \alpha_i(z)=\omega_i f_i(z)C_i(z),\qquad
 C(z)=\alpha_0(z)+\alpha_1(z),\qquad
 \eta_i(z)=\alpha_i(z)/C(z).
\]
For a fixed receiving phase, write
\[
 R_i(z,w)=C_i(z+e_vw)/C_i(z),\qquad
 A(z,w)=C(z)\sum_i\eta_i(z)R_i(z,w).
\]
Before any colorwise minimization, the exact native expression with one common increment \(u\) is
\[
 e^uA-C-uC.
\]
Its scalar minimum is \(C\log(A/C)\). Relative to the separate minima, the additional nonnegative reserve is exactly
\[
 \boxed{\quad
 C\left[\log\left(\sum_i\eta_iR_i\right)
                 -\sum_i\eta_i\log R_i\right]\ge0 .
 \quad}                                                   \tag{6}
\]

Writing \(d=\log R_0-\log R_1\), the Bernoulli log-moment function gives the quantitative bound
\[
 \log(\eta_0e^d+\eta_1)-\eta_0d
 \ge c\,\eta_0\eta_1\min\{d^2,|d|\}.
 \tag{7}
\]
For \(|d|\le1\), this follows from the second derivative, uniformly comparable to \(\eta_0\eta_1\). For \(|d|\ge1\), use convexity and monotonicity of the ratio of a convex nonnegative function to distance from its zero.

This extra reserve repairs the overlapping-Gaussian calibration algebraically. At theta zero, \(P_r=I\) and \(C_i(z)=e^{c_i h_{\rm prior}(z)}\). With \(f_i=d\nu_i/d(\nu_0+\nu_1)\), the precise density convention is
\(\alpha_i=\omega_i f_0^{1-p}f_1^p\) relative to \(\nu_0+\nu_1\); equivalently, writing the Gaussian Lebesgue densities as \(G_i\),
\(\alpha_i\,d\nu=\omega_iG_0^{1-p}G_1^p\,dz\).
Hence \(\eta_i=\omega_i\), while
\(\log R_0-\log R_1=e\cdot w\). On any compact sending set and any fixed positive-measure mark annulus where \(e\cdot w\ne0\), (6)--(7) have a strictly positive limit. The true common-increment lower bound therefore contains a positive contribution independent of theta, which was absent from (4).

## 5. Remaining structural restrictions

The actual live color supports in the CPB construction are disjoint, so the overlap factor \(\eta_0\eta_1\) can be zero at almost every sender. Equation (6) is therefore not a complete native repair.

A genuine height also obeys the receiver consistency relation
\[
 u(z,w)+u(z_w,w')=u(z,w+w')
\]
on each velocity fiber, and the same field must satisfy the actual evolution at later physical times. Separate sender/mark minimization in HVP discards these restrictions as well. The present obstruction identifies that weakening; it does not authorize replacing the actual field by the independently minimizing increments.

The next useful deterministic statement must retain some combination of common sending height, common receiving height, fiber consistency, actual sharp-field range, or physical-time occupation. Merely extending FHK's two-atom covariance argument to the already separately minimized HVP right side is false in the declared sigma range.

