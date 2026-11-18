# HVP30 — Exact horizon-compressed exponential current and the retained curvature reserve

**18 November 2026. Status: auxiliary finite-current identity and variational lower bound; independent audit requested.** This eliminates the true receiving height increments only AFTER averaging the same original law over prospective horizons. It applies to arbitrary actual priors and a positive translation observation. It does not prove a Gaussian-copy/Fisher inequality.

Sources: TSCF30 `dd10608b49a555db23ca074d8d8cd01980cc0523`; LAB30 `537b1de9aae40b7577f352c5d6d2f5edbd1eeda6`; HAC30 `c2fe564e6dccbd79b345dd53fe6240a75e1872eb`. The all-mark exponential two-atom extension is being developed separately by the forecast branch.

## 1. Exact current at one physical time

Fix the physical time \(t\) and ONE actual live original population of each immutable color. Write
\[
 \omega_0=1-p,\quad\omega_1=p,\qquad 0<p<1,
\]
\[
 \nu_i(dz)=\exp[-\widehat H(t,z)/\delta]\,\mu_i(dz),
 \qquad\delta>0.
\]
Extra original history labels may be retained under these measures. No posterior or law is replaced. The actual original row \(q(t,z,w)\) is even in \(w\), with \(0<q_{\min}\le q\le q_{\max}\), and is independent of the prospective observation horizon.

At age \(r=T-t\), let
\[
 M_r(x,v)=(x+rv,v),\qquad D_rw=(rw,w),
\]
and use one positive observation density \(K_r(y-M_rz)\). It may be the actual Gaussian/rare-seed kernel. Define
\[
 Q_{i,r}(y)=\int K_r(y-M_rz)\,\nu_i(dz),\qquad
 F_r(y)=Q_{0,r}(y)^{1-p}Q_{1,r}(y)^p,
\]
\[
 b_{i,r}(y)=F_r(y)/Q_{i,r}(y).
\]
The exact variational constraint is
\[
 b_{0,r}^{1-p}b_{1,r}^p=1,\qquad
 \partial_{Q_i}F_r=\omega_i b_{i,r}.                    \tag{1}
\]

Choose a finite positive age weight \(a_t(r)\,dr\) on a common age set \(I_t\), with positive lower age floor. For the intended application it is \(a_t(r)=r^{-\gamma}\) on the section of one fixed horizon band. Put
\[
 C_i(z)=\int_{I_t}a_t(r)\int K_r(y-M_rz)b_{i,r}(y)\,dy\,dr.
 \tag{2}
\]
The profiles \(b_{i,r}\) are the actual active decisions. Assume the displayed positive integrals are finite and nonzero. At fixed-alpha LAB localization with a polynomial-tailed observation, the global likelihood bounds under investigation for the true receipt estimate provide this finiteness. The output space in (2) is the full space. An auxiliary output cutoff introduces translated cutoff boundary terms; those terms must be retained and then removed by a proved integrability passage. No identity below asserts exact cancellation with a fixed output cutoff.

For a true physical velocity receiver \(z_w=(x,v+w)\), define
\[
 u(z,w)=-[\widehat H(t,z_w)-\widehat H(t,z)]/\delta .
\]
This is the SAME actual increment for every \(r\). The exact exponential physical jump/height-tangent block, integrated over the age section, is
\[
 \sum_i\omega_i\int\nu_i(dz)\int q(t,z,w)
 \left[e^{u(z,w)}C_i(z_w)-C_i(z)-u(z,w)C_i(z)\right]\nu(dw).
 \tag{3}
\]
Here \(\nu(dw)=|w|^{-d-\sigma}dw\) is the original stable mark measure; its reuse of the letter is distinguished by the mark variable.

To verify (3), start with the original held-decision receiver \(K_r(y-M_rz_w)b_{i,r}(y)\) and the true exponential height factor. Change the output variable to the sending center. Since \(M_rz_w=M_rz+D_rw\), the resulting average is exactly \(C_i(z_w)\). The sending tangent is \(u C_i\) because the logarithmic height derivative is constant \(-1/\delta\). No receiver value is replaced before this identity.

A genuine death still subtracts its actual receiving first-variation flux from (3). That removal is NOT hidden in \(C_i\). The ordinary covariance, accumulated-seed transport and new-Poisson currents are also separate.

## 2. Exact elimination of an unrestricted receiving increment

For \(A,C>0\) and \(u\in\mathbb R\),
\[
 e^uA-C-uC
 =C\,\psi\!\left(u+\log(A/C)\right)+C\log(A/C),
 \qquad \psi(s)=e^s-1-s.                              \tag{4}
\]
Thus the full original current (3), before true removals and with the nonnegative height clock dropped, is bounded below by
\[
 \sum_i\omega_i\int\nu_i(dz)\,C_i(z)
                 L_{q(t,z,\cdot)}\log C_i(z).
 \tag{5}
\]
The exact nonnegative remainder in (4) remains available. Equality in the scalar minimization occurs at \(u=\log(C/A)\); the actual field is not replaced by that minimizer. Minimizing separately in both orientations weakens the bound and does not presume that the two resulting increments form a genuine field.

All formulas are first paired on a symmetric finite annulus. A full-limit assertion requires the actual common integrability or lower-semicontinuity passage. No subtraction of separately infinite currents is intended.

## 3. Retaining the real native absolute-curvature clock

LAB permits its fixed deterministic source majorant to be enlarged so that the modified height's increasing part satisfies
\[
 d\widehat K(t,z)\ge
   \kappa\int|\delta_w^2\widehat H(t,z)|\,\nu(dw)\,dt
 \tag{6}
\]
for a fixed \(\kappa>0\). Indeed
\[
 |\delta_w^2H|\le|\delta_w^2W|+R_w
\]
at every live own branch, and the extra barrier clock can pay
\(\int|\delta_w^2B_\alpha|\nu\). Shrink \(\kappa\), if necessary, so that
\[
 0<\rho_{\min}:=2\kappa/q_{\max}
 \le 2\kappa/q(t,z,w)\le1/2.                          \tag{7}
\]
The exponential first variation of (6), after the SAME horizon average, is
\[
 \kappa\sum_i\omega_i\int\nu_i(dz)C_i(z)
                   \int|u(z,w)+u(z,-w)|\,\nu(dw).
 \tag{8}
\]
Thus its exact weight matches (3). It is not an unweighted path budget inserted into a conditional expression.

Set
\[
 L_i(z,w)=\frac12\log
 \frac{C_i(z_w)C_i(z_{-w})}{C_i(z)^2}.
 \tag{9}
\]
For a fixed even row value \(q\), put \(\rho=2\kappa/q\).
By the arithmetic-geometric mean inequality at fixed
\(s=[u(z,w)+u(z,-w)]/2\),
\[
 \begin{split}
 &\frac q2\left[
 e^{u_+}\frac{C_i(z_w)}{C_i(z)}
 +e^{u_-}\frac{C_i(z_{-w})}{C_i(z)}
 -2-u_+-u_-\right]
       +\kappa|u_++u_-|\\
 &\hspace{20mm}\ge q[e^{s+L_i}-1-s]+2\kappa|s|.
 \end{split}                                          \tag{10}
\]
The minimum over the ONE common scalar \(s\) is exact. Define
\[
 {\mathfrak f}_{q,\kappa}(L)
 =q\begin{cases}
 (1-\rho)L-\rho-(1-\rho)\log(1-\rho),
       &L<\log(1-\rho),\\
 e^L-1,&\log(1-\rho)\le L\le\log(1+\rho),\\
 (1+\rho)L+\rho-(1+\rho)\log(1+\rho),
       &L>\log(1+\rho).
 \end{cases}                                         \tag{11}
\]
Differentiating the one-dimensional objective on \(s>0\) and \(s<0\), with the subgradient interval at zero, verifies (11).

Combining (3), (8), (10) gives the complete finite-annulus native lower bound
\[
 \boxed{\quad
 {\cal N}_{\rm native,avg}^{\rm before\ removal}
 \ge\sum_i\omega_i\int\nu_i(dz)C_i(z)
             \int {\mathfrak f}_{q(t,z,w),\kappa}
                         (L_i(z,w))\,\nu(dw).
 \quad}                                               \tag{12}
\]
Every actual receiving height was used before the inequality. The actual row still occurs in (12).

## 4. An explicit positive reserve beyond the signed log current

Write
\[
 {\mathfrak f}_{q,\kappa}(L)=qL+q\,{\mathfrak j}_\rho(L).
\]
Then
\[
 {\mathfrak j}_\rho(L)
 =\sup_{|a|\le\rho}
  \left[aL-\{(1+a)\log(1+a)-a\}\right]\ge0.            \tag{13}
\]
This follows either from (11) or by truncating the convex dual of
\(\psi(L)\). Since \((1+a)\log(1+a)-a\le a^2\) for
\(|a|\le1/2\), choose
\(a=\operatorname{sgn}(L)\min(|L|/2,\rho)\) to obtain
\[
 \boxed{\qquad
 {\mathfrak j}_\rho(L)\ge
       \frac14\min\{L^2,\rho|L|\}.
 \qquad}                                             \tag{14}
\]
Thus (12) retains a genuine quadratic/saturated-linear reserve of the paired logarithmic curvature of the horizon-compressed dual profile. This is stronger than dropping the entire true height clock after (5).

The reserve is not yet the optimized Gaussian Fisher form. Establishing such a comparison, with the actual horizon weights and any row-contrast term, remains the main mathematical task.

## 5. Exact constant-row Jensen cancellation

If the original row is independent of the phase and color at this fixed physical time, though it may depend on \(t,w\), the signed log part in (5) is nonnegative after summing colors.

For each \(i,z\), normalize the positive measure
\[
 a_t(r)K_r(y-M_rz)b_{i,r}(y)\,dy\,dr
\]
by its mass \(C_i(z)\). Jensen gives
\[
 C_i(z)\log\frac{C_i(z_w)}{C_i(z)}
 \ge \int a_t(r)K_r(y-M_rz)b_{i,r}(y)
      \log\frac{b_{i,r}(y+D_rw)}{b_{i,r}(y)}\,dy\,dr .
 \tag{15}
\]
Multiplying by \(\nu_i\) and integrating the actual latent phase makes
\(Q_{i,r}b_{i,r}=F_r\). The weighted color sum on the right is exactly zero by (1), at BOTH output locations. Hence
\[
 \sum_i\omega_i\int\nu_i(dz)C_i(z)
          \log\frac{C_i(z_w)}{C_i(z)}\ge0.             \tag{16}
\]
This holds for each oriented mark on the full output space under the stated integrability. It does not assert that an untranslated output cutoff preserves the cancellation. Multiplication by a phase-independent nonnegative row and even pairing preserve it.

For a phase-dependent row, the multiplication must remain inside the latent integral and (16) does not license the same cancellation. Its contrast term is real. This note does not assume source-receiver symmetry.

Even in the constant-row case, mere nonnegativity does not pay the backward Gaussian copy. At a single horizon, a two-atom geometric profile can make the log ratios affine and the paired curvature zero. Averaging the common receiving increments before minimization is essential to the quantitative HAC calculation.

## 6. Exact scope and next executable statement

Equations (3)--(4) are exact for the actual exponential loss and all true receivers. Equations (10)--(14) preserve a declared fraction of the real original curvature clock. They apply before the independently required true-removal payment. They do not assume any smooth density of the native law.

The remaining deterministic observation inequality would compare the right side of (12), integrated in physical time, with the actual backward covariance/Fisher debit plus a small \(p/r\) clock or another weighted vanishing error. One must retain the phase-dependent row, the same actual priors, and the full original mark complement.

This is a new explicit form of the integrated native gate, not a solution of it. It is compatible with both the full-stable instantaneous obstruction and the positive two-atom horizon calibration. The unrestricted target remains OPEN.
