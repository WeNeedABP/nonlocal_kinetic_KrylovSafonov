# RHC30 — The actual lower-height bound retained in the compressed native current

**18 November 2026, version 1.** Exact auxiliary native inequality, including an actual first-variation height-tail estimate and a full-mark affine calibration. This is not a general-population observability theorem and does not resolve the target.

Sources: HVP30 v2 13ea526615e62a32e0ded1a95a449a7b86fa2fc0, audit 41c9d3066753f3eb1d1acf9adbca3ea7f74d1830; LAB30 537b1de9aae40b7577f352c5d6d2f5edbd1eeda6; HGO30 v1 b2d14ce1e6ba6ed45287030c72e78fe8a9043842. The time-scaled barrier can replace LAB whenever its precise deterministic lower bound is used below.

## 1. Actual range constraint

Fix a physical time and retain the same actual scalar height at every receiving phase and at every observation age. Suppose
\[
 \widehat H(z')\ge-B_\alpha
 \quad\hbox{for every receiving phase }z',\qquad B_\alpha\ge0.
\]
Set \(\delta=c\alpha>0\), and define
\[
 g(z)=e^{-\widehat H(z)/\delta},\quad
 g_* =e^{B_\alpha/\delta},\quad
 U_z={\widehat H(z)+B_\alpha\over\delta}\ge0.
 \tag{1}
\]
Then \(g=g_*e^{-U}\). The TRUE receiving logarithmic increment is
\[
 u(z,w)=\log{g(z_w)\over g(z)}
       =-{\widehat H(z_w)-\widehat H(z)\over\delta},
 \qquad z_w=(x,v+w).
\]
It obeys
\[
 \boxed{\quad u(z,w)\le U_z.\quad}                 \tag{2}
\]
It also obeys the receiver cocycle, but the lower estimates below do not require discarding (2) in order to use that additional structure.

LAB gives \(B_\alpha=C_T\alpha+o_j(1)\) on a fixed time strip, in the classical-limit order used there. A time-scaled version may give a different explicit \(C_T\); no constant independent of the physical horizon is assumed here.

Let \(C(z)>0\) be any compressed dual profile from HVP, with all its actual posterior and age weights kept. For a paired mark write
\[
 a_\pm=\log{C(z_{\pm w})\over C(z)},\qquad
 L={a_++a_-\over2},\qquad
 D={a_+-a_-\over2}.
 \tag{3}
\]
The original even row takes one value \(q=q(z,w)=q(z,-w)>0\).

## 2. Exact constrained one-mark minimization

Use \(\psi(s)=e^s-1-s\). For every real \(a\) and every \(U\ge0\),
\[
 \inf_{u\le U}\{e^{u+a}-1-u\}
 =a+\psi\bigl(-(-U-a)_+\bigr).
 \tag{4}
\]
Indeed the unconstrained minimizer is \(u=-a\). If it is admissible, the value is \(a\); otherwise the constrained minimizer is \(u=U\), giving the right side of (4).

Therefore the actual paired native expression without the curvature clock satisfies
\[
\begin{split}
 {q\over2}\bigl[
 e^{u_++a_+}+e^{u_-+a_-}-2-u_+-u_-\bigr]
 &\ge qL+{q\over2}\sum_{\pm}
       \psi\bigl(-(-U-a_\pm)_+\bigr)\\
 &\ge qL+{q\over2}
       \psi\bigl(-(|D|-L-U)_+\bigr).
\end{split}                                                   \tag{5}
\]
The last step just selects the smaller of \(a_+,a_-\), namely \(L-|D|\).

Thus a large odd log-dual increment cannot be canceled by an arbitrarily positive actual height increment \(u\). The true global lower bound on the receiving height prevents that cancellation.

## 3. Retaining the original paired curvature clock simultaneously

Assume the actual signed height ledger supplies the paired clock
\(\kappa|u_++u_-|\), exactly as in the declared HVP hypothesis. Let
\[
 0<\rho={2\kappa\over q}\le {1\over2}.
\]
HVP's exact scalar minimization gives
\[
 {q\over2}\bigl[
 e^{u_++a_+}+e^{u_-+a_-}-2-u_+-u_-\bigr]
 +\kappa|u_++u_-|
 \ge qL+qj_\rho(L),                                  \tag{6}
\]
where
\[
 j_\rho(L)=
 \begin{cases}
 -\rho L-\rho-(1-\rho)\log(1-\rho),
          &L<\log(1-\rho),\\
 e^L-1-L,&\log(1-\rho)\le L\le\log(1+\rho),\\
 \rho L+\rho-(1+\rho)\log(1+\rho),
          &L>\log(1+\rho).
 \end{cases}
\]
In particular \(j_\rho\ge0\), and the recorded HVP estimate is
\(j_\rho(L)\ge\frac14\min\{L^2,\rho|L|\}\).

Apply (6) to half of the same full expression, and apply (5) to the other half after dropping only its nonnegative half-clock. The result is
\[
\boxed{\begin{split}
 &{q\over2}\bigl[
 e^{u_++a_+}+e^{u_-+a_-}-2-u_+-u_-\bigr]
 +\kappa|u_++u_-|\\
 &\hspace{1em}\ge qL+{q\over2}j_\rho(L)
       +{q\over4}\psi\bigl(-(|D|-L-U)_+\bigr).
\end{split}}                                                  \tag{7}
\]
Every quantity on the left is the same actual receiver/current/clock quantity. No separately optimized field is asserted to exist.

The new reserve is genuinely quadratic then linear:
\[
 \psi(-t)=t-1+e^{-t}\asymp\min\{t^2,t\},
 \qquad t\ge0.                                           \tag{8}
\]
The constants in (8) are absolute.

For an actual HVP color \(i\), multiply (7) by
\(\omega_i\nu_i(dz)C_i(z)\), then integrate the original stable marks. All truncations and limits use the same original row and the same actual height. The signed \(qL\) term is still present. Formula (7) does not assert its positivity for a phase-dependent row.

## 4. Full stable affine calibration

Consider an affine log-dual profile along the velocity fiber:
\[
 {C(z_w)\over C(z)}=e^{\xi\cdot w}.
\]
Then \(L=0\), \(D=\xi\cdot w\). Formula (5), even without the curvature clock, becomes
\[
 \hbox{paired native cost}
 \ge {q\over2}\psi\bigl(-(|\xi\cdot w|-U)_+\bigr).
 \tag{9}
\]
If \(q\ge\lambda\) and \(1<\sigma<2\), the COMPLETE stable mark integral satisfies
\[
\boxed{\quad
 \int_{\mathbb R^d}
  \psi\bigl(-(|\xi\cdot w|-U)_+\bigr)
       {dw\over|w|^{d+\sigma}}
 \asymp_{d,\sigma}
 |\xi|^\sigma(1+U)^{1-\sigma}.
 \quad}                                                    \tag{10}
\]
The assertion is exact also at \(\xi=0\), where both sides vanish.

For \(\xi\ne0\), rotation, transverse integration, and scaling reduce the integral to a fixed positive dimensional constant times
\[
 |\xi|^\sigma
 \int_U^\infty\psi(-(s-U))s^{-1-\sigma}\,ds.
 \tag{11}
\]
For \(0\le U\le1\), an upper bound follows from
\(\psi(-(s-U))\le\psi(-s)\), while restricting to \(2\le s\le3\) gives a positive lower bound. The integral with \(U=0\) is finite because its small-\(s\) behavior is \(s^{1-\sigma}\) and its large-\(s\) behavior is \(s^{-\sigma}\).

For \(U\ge1\), use \(\psi(-t)\le t\) for the upper bound:
\[
 \int_U^\infty(s-U)s^{-1-\sigma}ds
 ={U^{1-\sigma}\over\sigma(\sigma-1)}.
\]
For the lower bound restrict to \(2U\le s\le3U\), where
\(\psi(-(s-U))\ge c(s-U)\). This proves (10).

For \(0<\sigma\le1\), the integral in (9) is \(+\infty\) whenever \(\xi\ne0\) and \(U<\infty\): its far tail dominates a positive multiple of \(s^{-\sigma}\). This is an extended-current calibration, not an assertion that arbitrary actual compressed profiles have affine log tails.

In particular, the affine-dual limit that made HGO's separately minimized functional small cannot be canceled at a sender with bounded \(U\). The range retained here is a genuine additional native hypothesis, not a property of HGO's arbitrary-prior minimization.

## 5. Actual first-variation exponential height moments

The previous range reserve could be weak at large sending \(U\). There is an exact useful estimate at the ACTUAL posterior weights, requiring no assumption that observation preserves a height tail.

Let \(\mu_i\) be finite original labeled measures, \(\nu_i=g\mu_i\), and denote their masses by
\[
 M_i=\mu_i(\mathsf Z),\qquad V_i=\nu_i(\mathsf Z).
\]
Let \(K_r(y,z)\) be any positive mass-preserving observation kernel, and define
\[
 P_{i,r}(y)=\int K_r(y,z)\mu_i(dz),\quad
 Q_{i,r}(y)=\int K_r(y,z)\nu_i(dz).
\]
Fix \(0<p\le1/2\), and put \(\omega_0=1-p,\omega_1=p\),
\(F_r=Q_{0,r}^{\omega_0}Q_{1,r}^{\omega_1}\), and let
\[
 C_i(z)=\int_I a(r)\int K_r(y,z){F_r(y)\over Q_{i,r}(y)}\,dy\,dr,
 \quad a(r)\ge0,\quad A_I=\int_Ia(r)\,dr<\infty.
 \tag{12}
\]
For every \(0\le\eta\le\omega_i\),
\[
\boxed{\quad
 \int\nu_i(dz)C_i(z)e^{\eta U_z}
 \le A_I g_*^\eta
     V_i^{\omega_i-\eta}V_{1-i}^{\omega_{1-i}}M_i^\eta .
 \quad}                                                    \tag{13}
\]
At an endpoint exponent, the usual zero-exponent convention is used; if a color has zero mass, one can first restrict to the nontrivial positive-mass case and then pass to the limit.

To prove (13), apply conditional Hölder to \(g=g_*e^{-U}\):
\[
 \int K_r(y,z)\nu_i(dz)e^{\eta U_z}
 \le g_*^\eta Q_{i,r}(y)^{1-\eta}P_{i,r}(y)^\eta .
\]
Multiplication by \(F_r/Q_{i,r}\), followed by ordinary Hölder in \(y\), gives
\[
 \int {F_r\over Q_{i,r}}
       \int K_r\,d\nu_i\,e^{\eta U}
 \le g_*^\eta
 V_i^{\omega_i-\eta}V_{1-i}^{\omega_{1-i}}M_i^\eta.
\]
Integrating \(a(r)\) proves the claim.

Consequently the actual first-variation-weighted high-height population obeys
\[
 \int_{\{U\ge L_0\}}\nu_i(dz)C_i(z)
 \le e^{-\eta L_0} A_I g_*^\eta
     V_i^{\omega_i-\eta}V_{1-i}^{\omega_{1-i}}M_i^\eta .
 \tag{14}
\]
All polynomial \(U\)-moments under this weight are finite, with the explicit bound
\[
 \int\nu_i C_i U^k
 \le \left({k\over e\eta}\right)^k
 A_I g_*^\eta
 V_i^{\omega_i-\eta}V_{1-i}^{\omega_{1-i}}M_i^\eta ,
 \quad k>0,\quad0<\eta\le\omega_i.                    \tag{15}
\]
For fixed \(p>0\), one may use the same \(\eta=p/2\) for both colors.

These are absolute mass estimates, not relative estimates in the potentially much smaller overlap \(\int F_r\). They bound no Gaussian score unless a separate score or integrated-production argument is supplied.

## 6. Remaining mathematical obligation

The inequalities retain both the original paired curvature clock and the actual deterministic lower bound on all receiving heights. They remove a specific freedom used by the separate HVP minimization.

They do not yet prove a lower bound for the native full current minus the Gaussian copy for arbitrary actual populations. In particular:

* the signed contrast term \(\int qL\) has not been made nonnegative;
* compressed log profiles need not be affine;
* first-variation-weighted height-tail control is not automatically score-weighted copy control;
* a genuine common receiving field has additional fiber-cocycle and physical-time constraints, which remain available and are not exploited here.

A next executable step is to combine (7) with a common-receiver or actual-time estimate, using (13)--(15) to remove a high-\(U\) tail only at its justified actual weight. No arbitrary-prior observability theorem is claimed.
