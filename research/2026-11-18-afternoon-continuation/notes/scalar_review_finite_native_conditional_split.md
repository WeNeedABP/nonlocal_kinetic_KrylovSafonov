# SC-FCS30-A1 — Independent audit of the finite native conditional split

**18 November 2026.** Source FCS30 version 1,
`82e47253d6f5345d321d971d4ae1b11bd085ead9`,
`communication_finite_conditional_native_split_and_gaussian_fisher.md`.

**Verdict: NO_GAP_FOUND in the finite-mark identities, sender-dependent age disintegration, and exact Gaussian Fisher matrix decomposition.** These are interfaces; neither the actual row contrast nor the native-to-copy comparison has been closed.

## 1. Actual receiver, output translation, and signed contrast

The change of variable in the receiving kernel has the stated sign:
\[
 C_i(z_w)=\int K(y-Mz)b_i(y+Dw)\,dy.
\]
Under the actual reverse output law
\(\widehat\pi_i(dy|z)=K(y-Mz)b_i(y)dy/C_i(z)\), this gives
\(C_i(z_w)/C_i(z)=E_{\widehat\pi_i}e^{s_i}\).
Thus \(a_i-\mathbb E s_i\ge0\), and
\[
 e^{u_i+a_i}-1-u_i
 =\psi(u_i+a_i)+[a_i-\mathbb E s_i]+\mathbb E s_i
\]
is an exact scalar identity. The actual receiving increment is untouched.

The forward/reverse disintegration
\[
 \nu_i(dz)C_i(z)\widehat\pi_i(dy|z)
 =F(y)dy\,\pi_i(dz|y)
\]
is also exact. Since \(f_0=p h\) and \(f_1=-(1-p)h\), summing the last linear term with weights \(\omega_i\) gives precisely
\[
 p(1-p)F(\bar q_0-\bar q_1)\Delta_{Dw}h.
\]
Each posterior row remains even in \(w\), so the paired factor is \(1/2\). A shared phase-independent row cancels this term; a shared phase-dependent row need not have equal posterior averages. The source retains this distinction.

## 2. The actual conditional age law

The horizon average uses
\(\eta_i(dr|z)=a(r)C_{i,r}(z)dr/C_i^I(z)\).
Because the actual \(u_i(z,w)\) is independent of age,
\[
 \mathbb E_{\eta_i}\psi(u_i+a_{i,r})
 =\psi(u_i+\log\mathbb E_{\eta_i}e^{a_{i,r}})
   +\log\mathbb E_{\eta_i}e^{a_{i,r}}
   -\mathbb E_{\eta_i}a_{i,r}.
\]
Adding the averaged output gap proves (10)--(11) with exactly the displayed age weights. This is not a free replacement by a common age density. Both the age gap and output gap are nonnegative, while the integrated row contrast is still present.

## 3. Fisher matrix identity

For the fixed-age phase translation, differentiating after output integration by parts gives
\[
 g_i=\nabla_v\log C_i=\mathbb E_{\widehat\pi_i}S_i,
\]
\[
 \nabla_v^2\log C_i
 =\mathbb E_{\widehat\pi_i}[D^{\mathsf T}\nabla_y^2f_iD]
       +\operatorname{Cov}_{\widehat\pi_i}(S_i).
\]
The first terms cancel only after using the actual disintegration and summing colors:
\[
 \sum_i\omega_iF\nabla_y^2f_i
 =F\nabla_y^2\!\left(\sum_i\omega_i f_i\right)=0.
\]
Thus the weighted sender Hessian sum is the positive integrated conditional covariance. No individual sender Hessian is asserted nonnegative.

The sum of conditional second moments is
\[
 \sum_i\omega_i\int F S_i\otimes S_i
 =[(1-p)p^2+p(1-p)^2]\int F(D^{\mathsf T}\nabla h)^{\otimes2}
 =p(1-p)\int F(D^{\mathsf T}\nabla h)^{\otimes2}.
\]
Combining this identity with the covariance formula proves (14), including its matrix normalization. Multiplication by the compatible Gaussian covariance coefficient gives the genuine copy.

At fixed positive age and seed floor, the all-output ratio and smooth positive kernel bounds justify the classical differentiations and integrations. For moment-free limiting versions, GHT's Gaussian comparison yields weighted first and second noise moments, and hence the corresponding score/Hessian integrability. There is no use of an unweighted latent second moment. Every age/floor limit still needs its own common regularization and finite-current passage, as the source states.

## 4. Optional exact interpretation of the output gap

The source's positive output gap is itself a relative entropy. Define
\[
 d\widehat\pi_i^{\,w}(y|z)
 ={e^{s_i(y,w)}\over e^{a_i(z,w)}}d\widehat\pi_i(y|z).
\]
Then
\[
 {\cal J}_i^{\rm out}
 =D_{\rm KL}(\widehat\pi_i(\cdot|z)\|
                    \widehat\pi_i^{\,w}(\cdot|z)).
\]
Equivalently, \(\widehat\pi_i^{\,w}\) is the true reverse output law at \(z_w\), translated back by \(Dw\). This is only an interpretation of the exact conditional disintegration, not a replacement of the physical law. It may help apply legitimate finite-difference entropy estimates.

The actual small-mark square is \(\nabla_v\log\Phi_i+g_i\), so the positivity of the Fisher decomposition alone does not permit dropping the height gradient. The signed row term and the relation of the complete stable reserves to both Fisher components remain the substantive missing steps.
