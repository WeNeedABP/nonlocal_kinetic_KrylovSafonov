# Smoothing a backward caloric function against an actual forward law

**Status: self-checked conditional identities and endpoint obstruction.**
This tests a variant of RV7 requested by the parent researcher. A
bounded backward caloric function is used instead of a forward initial
posterior. The product source is retained exactly. No target estimate
is obtained.

## BL1 — The product does not satisfy the common forward equation

Write \(A_t=v\cdot\nabla_x+L_t\), and suppose \(P_t\) is an actual
weak forward probability law, \(\partial_tP_t=A_t^*P_t\). Let
\(u_t+A_tu=0\), with \(0\le u\le1\), be a classical backward
caloric function for which the following jump pairings are integrable.
Set \(Q_t=u(t,\cdot)P_t\). Then
\[
\partial_tQ_t=A_t^*Q_t+\mathcal S_t,
\qquad
\langle\mathcal S_t,\varphi\rangle
=\int P_t(dz)\int K_t(z,w)
 \delta_wu(t,z)\,\delta_w\varphi(z)dw,
\tag{BL1.1}
\]
where \(\delta_wu(z)=u(z+(0,w))-u(z)\). To verify the sign, use
\(L(u\varphi)=uL\varphi+\varphi Lu+
\int K\delta_wu\delta_w\varphi\), differentiate
\(\int u\varphi\,dP_t\), and cancel the backward equation. The
transport product rule produces no additional source.

In particular, with
\[
R(t)=\int u(t,z)^2P_t(dz),\qquad
\mathcal E_u(t)=\int P_t(dz)\int K_t(z,w)|\delta_wu(t,z)|^2dw,
\]
one has
\[
R'(t)=+\mathcal E_u(t).
\tag{BL1.2}
\]
This is the usual martingale square identity. The sign is opposite
to the forward-posterior identity in RV2.

## BL2 — The additional source costs actual energy, but leaves the covariance defect

Use exactly RV7's triangular smoothing, raw stable reference measure,
and \(c=\lambda/2\). Put
\(p_h=S_hP_t\), \(q_h=S_h(uP_t)\), \(b_h=q_h/p_h\),
\(R_h=\int p_hb_h^2\), and \(J_h=R-R_h\ge0\).
Define \(a_{w,h}\) and the coefficient covariance \(c_{w,h}\)
as in RV7, with the label \(u(t,\cdot)\). Then RV7.3 has exactly
one additional term:
\[
\partial_tR_h
=-\mathcal E_{a_h-c}(p_h,b_h)-\mathcal F_{M_h}(p_h,b_h)
 +\mathcal C_h+2\langle\mathcal S_t,S_hb_h\rangle.
\tag{BL2.1}
\]
Here \(\mathcal C_h\) is the covariance term in RV7.3. The convolution
kernel is centrally symmetric, so the adjoint of \(S_h\) is itself.
By BL1.1 and Cauchy–Schwarz,
\[
|\langle\mathcal S_t,S_hb_h\rangle|
\le\sqrt{\mathcal E_u(t)}
 \left(\int P_t(dz)\int K_t(z,w)|\delta_wS_hb_h(z)|^2dw\right)^{1/2}.
\]
Jensen inside the convolution gives the exact useful comparison
\[
\int P_t(dz)\int K_t(z,w)|\delta_wS_hb_h(z)|^2dw
\le\mathcal E_{a_h}(p_h,b_h).
\tag{BL2.2}
\]
Indeed, velocity increments commute with convolution, and integrating
the resulting square averages gives
\(S_h(k_wP_t)=p_ha_{w,h}\) for each increment \(w\).

Since \(a_h-c\ge a_h/2\), Young's inequality implies
\[
2|\langle\mathcal S_t,S_hb_h\rangle|
\le\tfrac14\mathcal E_{a_h}(p_h,b_h)+4\mathcal E_u(t).
\]
At least \(\lambda/4\) of the bare stable square energy remains
available. Repeat RV7's small-jump covariance estimate and absorb the
large-jump covariance with \(\lambda/8\) of that energy. The result is
\[
\partial_tR_h-\partial_hR_h
\le\frac{\widetilde C_*}{h}J_h+4\mathcal E_u(t),
\tag{BL2.3}
\]
where
\(\widetilde C_*\le C(d,\sigma,\lambda)
[(\Lambda-\lambda)+(\Lambda-\lambda)^2/\lambda]\).
Thus the new product source is controlled by actual martingale energy,
but the same singular-scale covariance defect remains.

Along \(h=H-t\), BL1.2 and BL2.3 yield
\[
\frac d{dt}J_{H-t}(t)+\frac{\widetilde C_*}{H-t}J_{H-t}(t)
\ge-3\mathcal E_u(t).
\tag{BL2.4}
\]
It has the same weighted-endpoint direction as RV7.8. The argument
does not produce a full-contrast observability estimate merely by
switching from a forward posterior to a backward caloric function.

## BL3 — Smoothness alone does not give an arbitrarily high endpoint power

The triangular stable smoother contains rare jumps of order one in
velocity with probability of order \(h\). Consequently even bounded
\(C^\infty\) labels generally have posterior smoothing loss of order
\(h\), rather than \(h^{2/\sigma}\).

Here is an exact first-order calculation. Let \(p>0\) be a smooth
probability density, let \(u\) be a bounded smooth nonconstant
velocity-dependent label, and assume \(p,pu\) lie in the \(L^1\)
domain of the reference vertical stable generator \(L_0\) and of
the initial derivative of the triangular family. For example,
Schwartz \(p>0\) and a smooth bounded trigonometric \(u(v)\) suffice.
The triangular exponent has
\[
\left.\partial_h\Phi_h(\xi,\eta)\right|_{h=0}
=\frac c2\psi_0(\eta),
\]
so \(\partial_hS_h|_{0}=(c/2)L_0\). Differentiating the
perspective \(\int(S_h(pu))^2/(S_hp)\), with its bounded derivatives
on \(0\le pu\le p\), gives
\[
R-R_h
=\frac{ch}{2}\int p(z)\int
 |u(z+(0,w))-u(z)|^2\nu(dw)dz+o(h).
\tag{BL3.1}
\]
The coefficient is strictly positive for a positive density and,
for example, \(u(v)=(1+\sin v)/2\). Higher ordinary derivatives of
that label do not remove this linear contribution. Such a terminal
label is fully compatible with a smooth backward caloric function
for a constant Cauchy kernel: its sine coefficient is multiplied by
the appropriate exponential factor at earlier times.

For a terminal label depending only on position, the vertical
contribution vanishes. Its spatial displacement under the triangular
smoother is stable with intensity proportional to \(h^{1+\sigma}\).
The bounded smooth-label predictor bound therefore gives
\(J_h=O(h^{1+\sigma})\) under bounded spatial derivatives. This is
a useful special case, but still a fixed power; it is not an
arbitrarily high power obtainable by additional smoothness. Neither
case resolves the weighted endpoint at arbitrarily large contrast.

No statement here supplies a process representation for all target
kernels, a uniform modulus for arbitrary terminal labels, or the
missing macroscopic label mixing estimate.
