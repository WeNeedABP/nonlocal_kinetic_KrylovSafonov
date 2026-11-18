# FCS30 — Exact finite conditional splitting of the native exponential current

**18 November 2026, version 1.** A full-mark algebraic interface for actual general populations. It retains the true receiving height, the original sender row, the actual output decisions and the common physical clock. It supplies a positive output-and-age conditional reserve and an exact Gaussian Fisher decomposition. The remaining sender-row contrast is displayed explicitly; no coercivity theorem is claimed.

Sources: HVP30 v2 `13ea526615e62a32e0ded1a95a449a7b86fa2fc0`; RHC30 `5542ec3c38c7dcca88b003870e9fe1609bdf55b1`; FHK30 `ee233e57159a010da309ca588757cce51fe0bd01`; NGE30 `747000e8c1389ef9d089da3424450be41b9b50ab`. Both NGE's folded experiment and OHE30's explicitly different own-tag experiment fit the algebra below. The original current formulas were read directly; the conditional split and the matrix identity are reconstructed here. No exhaustive novelty claim about earlier repository identities is made.

## 1. Actual populations and the reverse output kernel

Fix a physical time. Let \(\nu_i\) be its actual exponential-weighted color measures and \(q_i(z,w)=q_i(z,-w)\) the actual physical rows. These objects are independent of the prospective age \(r\). Let \(u_i(z,w)\) be the true logarithmic receiving weight increment. It too is independent of age.

Use one common translation observation kernel
\[
 K_r(y-M_rz),\qquad M_r=e^{rN},\qquad
 M_r(z+(0,w))=M_rz+D_rw,\quad D_rw=(rw,w).
\]
The Gaussian-plus-independent-seed kernel is admissible. Put
\[
 Q_{i,r}(y)=\int K_r(y-M_rz)\nu_i(dz),\qquad
 F_r=Q_{0,r}^{1-p}Q_{1,r}^{p},\qquad
 \omega_0=1-p,\quad\omega_1=p,
\]
\[
 b_{i,r}=F_r/Q_{i,r},\quad f_{i,r}=\log b_{i,r},\quad
 C_{i,r}(z)=\int K_r(y-M_rz)b_{i,r}(y)\,dy .
\]
At every output,
\[
 \sum_i\omega_i f_{i,r}(y)=0.                         \tag{1}
\]

Define the ACTUAL reverse output probability, given a sender, by
\[
 \widehat\pi_{i,r}(dy\mid z)
 ={K_r(y-M_rz)b_{i,r}(y)\,dy\over C_{i,r}(z)}.
 \tag{2}
\]
This is an algebraic disintegration of the true first-variation weight. It is not a physical change of law or an independently selected observation prior.

For a physical mark define
\[
 s_{i,r}(y,w)=f_{i,r}(y+D_rw)-f_{i,r}(y),
\quad
 a_{i,r}(z,w)
 =\log{C_{i,r}(z_w)\over C_{i,r}(z)} .
\]
Changing only the output integration variable in the translated receiving kernel gives the exact identity
\[
 e^{a_{i,r}}
   =\mathbb E_{\widehat\pi_{i,r}}e^{s_{i,r}} .
 \tag{3}
\]
Consequently
\[
 {\cal J}^{\rm out}_{i,r}
 :=a_{i,r}-\mathbb E_{\widehat\pi_{i,r}}s_{i,r}\ge0.
 \tag{4}
\]
This is the conditional logarithmic moment-generating-function gap.

## 2. Exact native split at each finite original mark

Let \(\psi(v)=e^v-1-v\). The actual oriented native factor satisfies
\[
\begin{split}
 e^{u_i}C_{i,r}(z_w)-C_{i,r}(z)-u_iC_{i,r}(z)
 =C_{i,r}(z)\big[
 &\psi(u_i+a_{i,r})+{\cal J}^{\rm out}_{i,r}\\
 &+\mathbb E_{\widehat\pi_{i,r}}s_{i,r}\big].
\end{split}                                                \tag{5}
\]
Both terms before the final conditional expectation are nonnegative. No receiving height has been optimized or replaced.

Let
\[
 \pi_{i,r}(dz\mid y)
 ={K_r(y-M_rz)\nu_i(dz)\over Q_{i,r}(y)},\qquad
 \overline q_{i,r}(y,w)=\int q_i(z,w)\pi_{i,r}(dz\mid y).
\]
The two disintegrations satisfy
\[
 \nu_i(dz)C_{i,r}(z)\widehat\pi_{i,r}(dy\mid z)
       =F_r(y)\,dy\,\pi_{i,r}(dz\mid y).               \tag{6}
\]
Writing \(h_r=\log(Q_{1,r}/Q_{0,r})\), the complete oriented native jump current is therefore
\[
 {\cal N}_r^{\rm jump}
   ={\cal P}_r+{\cal R}_r,                            \tag{7}
\]
where
\[
 {\cal P}_r=
 \sum_i\omega_i\int\nu_i(dz)C_{i,r}(z)
       \int q_i(z,w)
       [\,\psi(u_i+a_{i,r})+{\cal J}^{\rm out}_{i,r}\,]\nu(dw)
 \ge0
\]
and the EXACT signed sender-row contrast is
\[
 {\cal R}_r=
 p(1-p)\int F_r(y)\int
 [\,\overline q_{0,r}(y,w)-\overline q_{1,r}(y,w)\,]
 [\,h_r(y+D_rw)-h_r(y)\,]\nu(dw)\,dy .                 \tag{8}
\]
Evenness pairs (8) into
\[
 {\cal R}_r={p(1-p)\over2}\int F_r(y)\int
 [\,\overline q_{0,r}-\overline q_{1,r}\,]\,
       \delta_{D_rw}^2h_r(y)\,\nu(dw)\,dy .            \tag{9}
\]
All rows and posteriors in these expressions are the actual ones. A favorable actual height-clock measure is added unchanged to (7).

If the physical row is one common phase-independent function \(q(w)\), then (1) makes \({\cal R}_r=0\) exactly. If the row depends on phase or tag, (8)--(9) remain. Bounds on the interval of possible rows do not make that contrast zero.

The identities first hold on common finite annuli. In the seeded classical setting, actual likelihood-ratio and smooth-kernel bounds permit the standard finite regularizations and passages. When a positive component has an extended limit, a difference of unrelated infinite limits is not authorized: the complete original current and the paired contrast must remain on the same regularization.

## 3. Horizon averaging yields an additional honest conditional reserve

Let \(I\) be an actual age section and \(a(r)\ge0\) an integrable age weight. Define
\[
 C_i^I(z)=\int_I a(r)C_{i,r}(z)\,dr,
\qquad
 \eta_i(dr\mid z)
 ={a(r)C_{i,r}(z)\,dr\over C_i^I(z)}.
\]
This is the true sender-conditional age law. It is generally different for different senders and colors; it is not replaced by the two-atom measure \(E_r\,dr/\int E_r\).

The combined reverse law is
\(\eta_i(dr\mid z)\widehat\pi_{i,r}(dy\mid z)\). Put
\[
 a_i^I(z,w)=\log{C_i^I(z_w)\over C_i^I(z)},\qquad
 {\cal J}^{\rm age}_i
 =\log\mathbb E_{\eta_i}e^{a_{i,r}}
             -\mathbb E_{\eta_i}a_{i,r}\ge0.
\]
Then exactly
\[
 a_i^I=\log\mathbb E_{\eta_i}e^{a_{i,r}},
\]
and the joint conditional gap splits as
\[
 \boxed{\quad
 a_i^I-\mathbb E_{\eta_i\widehat\pi_i}s_{i,r}
  ={\cal J}^{\rm age}_i
       +\mathbb E_{\eta_i}{\cal J}^{\rm out}_{i,r}.
 \quad}                                                   \tag{10}
\]
Because the genuine \(u_i(z,w)\) does not depend on age, the horizon-averaged native current has the exact positive part
\[
\begin{split}
 {\cal P}_I=
 \sum_i\omega_i\int\nu_i(dz)C_i^I(z)\int q_i(z,w)
 \big[\,\psi(u_i+a_i^I)
       +{\cal J}^{\rm age}_i
       +\mathbb E_{\eta_i}{\cal J}^{\rm out}_{i,r}\,\big]\nu(dw),
\end{split}                                                \tag{11}
\]
plus the integrated contrast \(\int_Ia(r){\cal R}_r\,dr\) and the actual favorable clock.

Thus two different sources of a positive finite reserve are visible: conditional output variation at one age, and variation of the sender's dual increment across ages. FHK's two-atom affine-output calculation is a special case in which the output increment is constant in output, so the second mechanism is essential. General populations retain BOTH mechanisms.

Equation (11) is an identity, not an assertion that either reserve controls the full Gaussian copy. In particular the true sender-dependent age weights cannot be discarded.

## 4. Exact Gaussian Fisher splitting at a fixed age

The following local matrix identity describes the infinitesimal content of the two fixed-age terms. It is not a replacement of the stable integral by a second-order generator.

At a fixed age write
\[
 S_i(y)=D_r^\top\nabla_y f_{i,r}(y),\qquad
 g_i(z)=\nabla_v\log C_{i,r}(z).
\]
Differentiating the convolution, with the actual output decision held as a function of output, gives
\[
 g_i(z)=\mathbb E_{\widehat\pi_{i,r}}S_i,
\]
\[
 \nabla_v^2\log C_{i,r}(z)
 =\mathbb E_{\widehat\pi_{i,r}}
       [D_r^\top\nabla_y^2 f_{i,r}D_r]
       +\operatorname{Cov}_{\widehat\pi_{i,r}}(S_i).
 \tag{12}
\]
Multiplying by the true weights and using (1), (6), the Hessian term cancels AFTER summing colors:
\[
 \boxed{\quad
 \sum_i\omega_i\int\nu_i C_{i,r}\,
             \nabla_v^2\log C_{i,r}
 =\sum_i\omega_i\int\nu_i C_{i,r}\,
             \operatorname{Cov}_{\widehat\pi_{i,r}}(S_i)
 \succeq0 .
 \quad}                                                   \tag{13}
\]
Individual sender Hessians need not be nonnegative.

The law of conditional covariance now gives the exact matrix decomposition
\[
\boxed{\begin{split}
 &p(1-p)\int F_r\,
   [D_r^\top\nabla_y h_r]\otimes[D_r^\top\nabla_y h_r]\,dy\\
 &\quad=\sum_i\omega_i\int\nu_i C_{i,r}
       \big[g_i\otimes g_i+\nabla_v^2\log C_{i,r}\big].
\end{split}}                                               \tag{14}
\]
Its two integrated summands are nonnegative by (13). For the compatible covariance, multiplying the trace by
\(\theta r^{2/\sigma-1}\) gives exactly the Gaussian-copy production.

These formulas are valid first with bounded smooth regularizations. In the actual seeded setting, the global ratio and fixed positive age bounds justify differentiation and integration by parts. Alternatively the Gaussian-mixture score moments give the corresponding finite-energy passages. No unweighted latent second moment is needed. The translation argument itself permits the independent seed: the Gaussian covariance debit still acts through the same output Hessian, while fresh-seed and accumulated-seed derivatives remain separate.

At small marks,
\[
 {\cal J}^{\rm out}_{i,r}(z,\epsilon w)
 ={ \epsilon^2\over2}
       \operatorname{Var}_{\widehat\pi_{i,r}}(S_i\cdot w)
        +o(\epsilon^2).
\]
The other native square is the actual
\((\nabla_v\log\Phi_i+g_i)\cdot w\), not \(g_i\cdot w\) alone. This is precisely where the common receiving field and its range or cocycle constraints are needed.

## 5. What remains unpaid

Equations (7)--(14) neither delete the original sender-row contrast nor bound it by a small multiple of the copy. A phase-independent row cancels it algebraically; an arbitrary true row does not.

Even after a signed contrast estimate, the complete stable reserves in (11) must be related to the Gaussian copy in (14) with the actual sending heights, receiving increments, and sender-conditional age weights. A pointwise local Fisher calculation is insufficient for that step, and independently minimizing \(u_i\) loses the exact range and common-field constraints.

The purpose of this note is to keep that general-population interface exact. It adds no physical law, no new stop, no fitted prior, and no extra age-clock assumption.
