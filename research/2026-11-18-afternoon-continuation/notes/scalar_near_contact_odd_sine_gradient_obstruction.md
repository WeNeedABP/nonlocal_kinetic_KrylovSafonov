# ODP30 — Near-sharp Hölder contact does not control odd native gradients pointwise

**18 November 2026. Author:** `/root/repository_identity`.
**Status:** proved scoped obstruction. The global Hölder constraint and the two sending-point paired-curvature clocks do not imply a pointwise small gradient mismatch. This is not an ancient Pucci solution or a counterexample to the research target.

The motivation is SCF30, blob `3401120582cbbfda9dae3f79984671181e4d4796`: exact sharp contact forces opposite folded gradients and retains Gaussian Fisher information, whereas an estimate away from contact has a negative error involving
\[
 |\nabla_vH_0+\nabla_vH_1|^2.
\]
The examples below test whether that error can be bounded using only the contact deficit and the original pointwise absolute paired second differences. They show that it cannot.

Fix \(0<\alpha<1\) and \(0<\sigma<2\). All limits below hold at these fixed exponents.

## 1. An exact smooth bounded Hölder contact base

Let \(r_\alpha\in(0,\pi)\) be the unique solution
\[
 (r_\alpha/2)\cot(r_\alpha/2)=\alpha.
\]
Set
\[
 B(v)=\frac{\sin(r_\alpha(v-\tfrac12))+\sin(r_\alpha/2)}
                    {2\sin(r_\alpha/2)} .
\]
Then
\[
 B(0)=0,\quad B(1)=1,\quad B'(0)=B'(1)=\alpha,\quad
 [B]_{C^\alpha(\mathbb R)}=1.
\]
For the seminorm, the largest sine increment at separation \(r\) is \(2|\sin(r/2)|\). The ratio \(2\sin(r/2)/r^\alpha\) has its maximum on \([0,\pi]\) at \(r_\alpha\). At \(r\ge\pi\) its upper bound \(2/r^\alpha\) is no larger than its value at \(\pi\), hence cannot improve this maximum. Scaling the sine by the displayed frequency and amplitude proves the assertion.

Write
\[
 c_\alpha=[\sin]_{C^\alpha(\mathbb R)}
          =2\sin(r_\alpha/2)/r_\alpha^\alpha .
\]
The function \(B\) is bounded and smooth. In particular its complete absolute paired stable curvature is finite at every point.

## 2. Vanishing contact deficit, bounded complete clocks, diverging mismatch

Let
\[
 k_n=(2n+1)\pi,\qquad
 \delta_n=k_n^{-(1-\alpha)/2},\qquad
 \epsilon_n=\frac{\delta_n}{c_\alpha k_n^\alpha},
\]
and restrict to sufficiently large \(n\) that \(\delta_n<1/8\). Define
\[
 W_n(v)=(1-2\delta_n)B(v)+\epsilon_n\sin(k_nv),
 \qquad S_n=[W_n]_{C^\alpha},\qquad U_n=W_n/S_n .
\]
Because the perturbation has seminorm exactly \(\delta_n\),
\[
 1-2\delta_n\le S_n\le1-\delta_n.
\]
The lower bound uses the unperturbed values at \(0,1\), since \(\sin k_n=0\). Therefore
\[
 [U_n]_{C^\alpha}=1,\qquad U_n(0)=0,\qquad
 U_n(1)=\frac{1-2\delta_n}{S_n},
\]
and the actual pair deficit is
\[
 0\le\Delta_n:=1-[U_n(1)-U_n(0)]
 \le\frac{\delta_n}{1-2\delta_n}\longrightarrow0.       \tag{1}
\]
This is exact seminorm normalization. Attainment of a separate global maximizing pair for \(U_n\) is not needed or asserted.

At both sending points the oscillation has zero centered second difference for **every** mark:
\[
 \delta_w^2\sin(k_nv)=2\sin(k_nv)(\cos(k_nw)-1)=0,
 \qquad v=0,1.                                      \tag{2}
\]
Consequently
\[
 \int_{\mathbb R}|\delta_w^2U_n(v_i)|
                  |w|^{-1-\sigma}\,dw
 =\frac{1-2\delta_n}{S_n}
   \int_{\mathbb R}|\delta_w^2B(v_i)|
                  |w|^{-1-\sigma}\,dw ,
 \quad v_i=0,1.                                    \tag{3}
\]
No small-mark cutoff, tail cancellation estimate, or limiting approximation is involved in (2)--(3).

For all large \(n\), the lower sender is below \(1/2\) and the upper sender above \(1/2\). Thus their local own folded heights are \(H_0=U_n\) and \(H_1=1-U_n\). Their mismatch is
\[
 H_0'(0)+H_1'(1)
 =U_n'(0)-U_n'(1)
 =\frac{2\epsilon_nk_n}{S_n}
 =\frac{2}{c_\alpha S_n}k_n^{(1-\alpha)/2}
 \longrightarrow+\infty.                            \tag{4}
\]

The full fold-remainder clocks are also uniformly bounded. Indeed \(U_n\to B\) uniformly and \(B(0)=0,B(1)=1\), so one fixed \(r_0>0\) keeps all receivers with \(|w|\le r_0\) in the same fold branch as either sender. Their fold remainders vanish there. On \(|w|>r_0\), boundedness of all \(U_n\) bounds the remainders uniformly, and the stable tail has finite mass. Hence, for the same fold convention as CPB/RHI,
\[
 \sup_n\sum_{i=0,1}
 \left[\int|\delta_w^2U_n(v_i)|\,\nu(dw)
            +\int R_{n,i}(w)\,\nu(dw)\right]<\infty.  \tag{5}
\]

Thus even a contact deficit tending to zero and bounded **complete** sending-point clocks do not control the gradient mismatch. In particular a bound
\[
 |\nabla H_0+\nabla H_1|^2
 \le C\,\omega(\Delta)\,[1+A_0+A_1+R_0+R_1],
 \qquad \omega(\Delta)\to0,
\]
cannot follow from those inputs alone.

## 3. A same-time kinetic version with both clocks exactly zero

The pointwise issue persists even if the local equation is imposed at the two senders.

Use the explicit same-time anisotropic gauge
\[
 \rho((x,v),(x',v'))=
 \max\{|v-v'|,\ |x-x'|^{1/(1+\sigma)}\},
\]
and let \(\beta=\alpha/(1+\sigma)\). Let \(B_\beta(x)\) be the preceding contact base with exponent \(\beta\). Put \(a(x)=\cos(\pi x)\), so \(a(0)=1,a(1)=-1\).

The product satisfies
\[
 [a(x)\sin(kv)]_{C^\alpha_\rho}
 \le c_\alpha k^\alpha+c_\beta\pi^\beta.
\]
This follows by splitting the two factors and using
\(|\Delta v|^\alpha,|\Delta x|^\beta\le\rho^\alpha\).

Define
\[
 \epsilon_n=\frac{\delta_n}
 {c_\alpha k_n^\alpha+c_\beta\pi^\beta},\qquad
 W_n(x,v)=(1-2\delta_n)B_\beta(x)
                 +\epsilon_na(x)\sin(k_nv),
\]
and again normalize by its exact \(C^\alpha_\rho\) seminorm \(S_n\).
The same inequalities \(1-2\delta_n\le S_n\le1-\delta_n\) hold, and the two senders
\[
 z_0=(0,0),\qquad z_1=(1,0)
\]
have deficit tending to zero and folded-gradient mismatch \(2\epsilon_nk_n/S_n\to\infty\).

At each sender, **every** raw paired velocity second difference is exactly zero. Moreover all receiving values at \(z_0+w\) remain near zero, and all at \(z_1+w\) remain near one, uniformly over every \(w\in\mathbb R\). Thus every fold remainder is zero as well:
\[
 A_W(z_0)=A_W(z_1)=0,\qquad R_w(z_0)=R_w(z_1)=0
 \quad\text{for all }w.                              \tag{6}
\]
For the time-independent field, the transport term is also zero at these senders, since their velocities are zero. Every even original row therefore satisfies
\[
 (\partial_t+v\partial_x+L_q)W_n(z_i)=0,\qquad i=0,1. \tag{7}
\]
The full generator in (7) vanishes by the exact centered cancellation, not by truncating it.

This stronger version is a **same-time** geometric calibration. It does not assert the full ancient spacetime modulus or the equation away from the two sending points. It therefore cannot be used as a counterexample to a global PDE-based, actual-occupation estimate.

## 4. What survives and what must be used instead

At exact contact, nonnegativity of the synchronously translated deficit forces its first derivative to vanish. The counterexample does not challenge that fact. It shows that this derivative conclusion has no pointwise quantitative stability at a small positive deficit, because odd oscillations are invisible to the two centered clocks.

The finite-mark information is better behaved. If
\[
 D(w)=\rho^\alpha-[U(z_1+w)-U(z_0+w)]\ge0,
\]
then \(D(w),D(-w)\ge0\) directly control the **finite** odd mismatch by the sending deficit plus the paired second differences. A retained genuine quadratic mark remainder can interpolate that finite bound with the stable kernel. Such a bound uses amplitudes, not an uncontrolled limiting derivative.

An application to the research problem would still need the actual posterior pair weights, legal comparison with the original native clock, and any field equation or actual-occupation information beyond the pointwise geometry. No such integrated conclusion is claimed here.
