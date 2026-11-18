# Weighted Brier current in the compatible kinetic Gramian

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **NWB31**, version 1.
Status: auxiliary simplification of NEX31 v2; independent audit requested.
The signed native reserve/dilation estimate remains open.

Use exactly the actual tag-dependent sign-controlled laws and truncated
exponential losses of NEX31 **v2**, blob
`e8a992132cb017d23a6b8964dc206e2e3069eff5`. Version 1's different folded-law
drift premise is invalid and is not used. Fix \(k=\theta/\alpha\),
\(g=\alpha^\eta\), \(0<\eta<1\), and \(b=e^{-kg}\).

## 1. An explicit weighted risk removes the outer multiplier

Take one fixed bounded positive probability weight
\(\rho(y)=C\exp[-(1+|y|^2)^{b_0/2}]\), \(b_0>a\), and set

\[
E_\rho(t,r)=\int\rho(y)Q(P_0,P_1)dy,
\qquad Q(P_0,P_1)={P_0P_1\over P_0+P_1}.
\tag{NWB1}
\]

This is a new fixed weighting of the Brier risk, not NEX's formal
\(p\to1\) substitution, which would remove its reference. The actual
population derivatives are

\[
\beta_i=\rho Q_i,\qquad 0\le\beta_i\le\rho,
\qquad \sum_i\beta_iP_i=\rho Q.
\tag{NWB2}
\]

No deterministic padding is needed. The retained compact color masses
proved under the selected laws in NEX v2 ensure \(P_i>0\); alternatively,
bounded concave regularization can be removed at each fixed positive age.
The reference never depends on time, horizon, the source law, or \(\alpha\).

## 2. Compatible observation and exact physical direction of dilation

Replace the diagonal observation by FKG30's compatible Gramian

\[
D_r=\binom{rI}{I},\qquad
\Gamma_r=\int_0^r s^{2/\sigma-1}D_sD_s^Tds,
\qquad
G_r(Y)=\det(\Gamma_r)^{-1/2}C_a
 \exp[-(1+|\Gamma_r^{-1/2}Y|^2)^{a/2}].
\tag{NWB3}
\]

Here \(0<a<\min(1,\sigma)\), and the center is the original future free
chart \(\Xi_r=(X+rV,V)\). Write
\(u=\Gamma_r^{-1/2}(y-\Xi_r)\),
\(B_r=r^{1/\sigma}\Gamma_r^{-1/2}D_r\), and
\(Q_{\rm hom}=d(1+2/\sigma)\). Direct differentiation gives

\[
\Gamma_r'=r^{2/\sigma-1}D_rD_r^T,\qquad
B_r^TB_r=(2+4/\sigma)I,
\]
\[
r\partial_r^{\rm shape}\log G_r
=-Q_{\rm hom}+{a\over2}(1+|u|^2)^{a/2-1}|B_r^Tu|^2.
\tag{NWB4}
\]

The shape derivative holds the free-chart argument fixed. Its positive
part is now in the actual physical mark direction. This identity is
inherited from FKG30 sections 6--7, blob
`c8b280815e3e4b819260dc09a2addd6345481ed4`, read completely. It is not a
new identity claimed here.

Since \(\Gamma_r=S_r\Gamma_1S_r\), all of NEX's logarithmic full-mark,
opposite-tilt product, and fine-face estimates persist with structural
constants. In particular \(|L_{c_i}\log G_r|\le C\Lambda'/r\), and the
integrated observation KL defect is at most \(C\Lambda'/r\).

## 3. Complete current and actual receivers

Let \(\mathcal R=(\lambda/4)A_W\) be the directly proved own-error
drift reserve on the new selected laws. Define \(\operatorname{Res}_\rho\)
and \(\operatorname{Dil}_\rho\) by NEX13--14 with (NWB2)--(NWB3).
The exact NEX4 Fenchel inequality and (NWB2) give

\[
dE_\rho\ge-\left({\gamma\over r}+k e_j\right)E_\rho\,dt
+(\operatorname{Res}_\rho-\operatorname{Dil}_\rho)dt
-C\|\rho\|_\infty b\left({\Lambda'\over r}+k e_j\right)dt
-dD_{\rm box},\qquad\gamma=C\Lambda'.
\tag{NWB5}
\]

Every actual gray receiver has zero loss. For a true box receiver,
the full finite-removal secant is bounded using \(Q_i\le1\), at every
point of the removal interval, by

\[
\psi_i(z_{\rm rec})\int\rho(y)G_r(y-\Xi_r(z_{\rm rec}))dy.
\tag{NWB6}
\]

At fixed \(\alpha\) and positive floor \(r_f\), the convolution in (NWB6)
is at most \(C_\alpha e^{-c_\alpha|z_{\rm rec}|^a}\). The global classical
cutoff gives \(\psi_i\le e^{C_\alpha R_j^\alpha}\), while a true receiver
has \(|z_{\rm rec}|\ge R_j\). Since \(\alpha<a\),

\[
D_{\rm box}\le C_\alpha
 e^{C_\alpha R_j^\alpha-c_\alpha R_j^a}\longrightarrow0.
\tag{NWB7}
\]

The one actual receiving measure has mass at most one. This proof is
linear in that measure and therefore includes time atoms and diffuse
exit time distributions. It does not sum square roots of infinitesimal
exit masses and does not need a lower population bound to control the
derivative at the receiver. Simultaneous gray/box exits are charged once.

## 4. Faces and exact remaining condition

The original compact initial near-bit masses give a positive coarse
\(E_\rho\). NEX's sharp-pair argument and
\(Q\le\tfrac12\sqrt{P_0P_1}\) give, for
\(r_f=\alpha^{\sigma K}\),

\[
E_\rho(T-r_f,r_f)\le C_\theta\alpha^{\theta K/2+o(1)}.
\tag{NWB8}
\]

Choose \(\theta>2\sigma\gamma\), then fixed \(K>0\) with
\(\sigma K\gamma<1/2\). The weighted fine face tends to zero. The
relative original source after \(j\to\infty\) costs
\(O_\theta(\alpha r_f^{-\gamma})\to0\). The additive error has the
super-polynomially small factor \(b=e^{-\theta\alpha^{\eta-1}}\).
Thus the sufficient remaining native condition is

\[
\liminf_j\int_{T_1}^{T_2}\int_0^{T-r_f}(T-t)^{-\gamma}
(\operatorname{Res}_{\rho,j}^T-
\operatorname{Dil}_{\rho,j}^T)dt\,dT\ge-o_\alpha(1).
\tag{NWB9}
\]

NWB9 is **unproved**. The compatible direction and bounded explicit
first variations simplify its concrete content. They do not establish
its sign or a coercive estimate. Removing \(\rho\) would be a different
claim: a pointwise square-root bound for one finite removal cannot be
summed over arbitrary time-resolved receiver masses, and positivity of
the reserve alone does not justify discarding reserve that escapes when
\(\rho\) is sent to one.

The next calculation is the actual exponential Doob-entropy form of the
remaining reserve, with its correct entropy direction, to determine which
drift or kinetic trace it controls.
