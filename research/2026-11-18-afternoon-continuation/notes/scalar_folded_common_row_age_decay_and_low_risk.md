# FAL30 — Folded common-row age decay and the complete low-risk reduction

**18 November 2026, version 1.** This transfers the OAC/RSE estimates to NGE's ORIGINAL common, tag-independent CPB phase law. It does not transfer occupation between laws. The additional ordinary-time wrong-original-tag population is explicitly retained and paid. The substantive moderate-risk native comparison remains open.

Sources: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`, CPB11 read in full; NGE30 `747000e8c1389ef9d089da3424450be41b9b50ab`, Sections 1 and 5–7; OAC30 `0cc83971bd68d383e4a5af2fba6ef5ba9265dc20`, its actual positive-subchannel score lemma and sharp exclusion; RSE30 v2 `4ca0de1988aad792de38da0a1d82f4e17e2cfc2b`, full native range and low-risk integration; RCG30 `66a010624f69a32bda49b54b3affccc564a20843`, endpoint height entropy. Root proposed this same-law folded extension.

## 1. One declared phase law, one common height, immutable initial colors

Use exactly the classical CPB law from NGE, with the original true box exit and no gray or opposite-color stopping. Its increment-even phase row \(q_j(t,z,w)\) is independent of the immutable initial tag \(I\). Both colored populations use the SAME continuation family. Put
\[
 H_j=\min(W_j,1-W_j),\qquad
 \widehat H_j=H_j+B_\alpha-E_j,\qquad
 g=e^{-\widehat H_j/(c\alpha)},\qquad
 \nu_i=g\mu_i .
 \tag{1}
\]
Here \(B_\alpha\ge0\), \(d\widehat H_j=dM_j-d\widehat K_j\) with increasing clock, and NGE supplies a bound \(g\le M_*\) at all senders and receivers. Increase \(M_*\) so that also
\[
 V_i=\nu_i(1)\le M_*,\qquad
 e^{E_j(t)/(c\alpha)}\le M_*,\qquad
 M_*\le C_c(2+T_*)^{C/c}.
 \tag{2}
\]
Fix \(c>0\), \(0<p\le1/2\), physical horizon \(T_*\), covariance amplitude \(0<\theta\le1\), and all remaining structural parameters before alpha. Every classical error is sent to zero first at fixed alpha.

Use precisely the Gaussian-plus-actual-seed observation of OAC/RSD:
\[
 y=M_rz+\Lambda_r(\sqrt\theta A_\sigma G+S_\zeta),\qquad
 \mathbb E|S_\zeta|\le C\zeta.
\]
Write \(Q_{i,r}=K_r*\nu_i\), \(F_r=Q_{0,r}^{1-p}Q_{1,r}^p\), \(E_r=\int F_r\), and \(\mathcal D_{G,r}\) for its actual Gaussian covariance copy. None of these objects is replaced by its OHE-law counterpart.

## 2. Ordinary wrong-original-tag mass

A current record is correct if \(I=0,W_j<1/2\), or \(I=1,W_j>1/2\). Include ties in the bad set. On a wrong record,
\[
 |\operatorname{clip}(W_j)-I|\ge1/2.
\]
CPB11 on the SAME true-box-stopped law gives, uniformly in physical time,
\[
 P(\text{wrong and alive at }t)
 \le C\alpha[1+\log(2+T_*)]+o_j(1)
 \tag{3}
\]
under the declared alpha-horizon restriction. Therefore its actual weighted mass is
\[
 B_i^{\rm tag}(t)\le C M_*\ell_\alpha+o_j(1),\qquad
 \ell_\alpha:=\alpha[1+\log(2+T_*)].
 \tag{4}
\]
Only ordinary-time fidelity is used. No assertion about never crossing is needed, and no original label is reset.

The error is uniform at each fixed alpha before taking its classical limit. It is legitimate to require that error smaller than any prescribed fixed-alpha tolerance, including tolerances depending on the declared positive fine age.

## 3. Good-pair exclusion for all sufficiently short declared ages

Set
\[
 a=\frac1{16\sigma},\quad L=\log(1/r),\quad
 R_L=\sqrt{K_{\rm n}L}.
\]
A record is good if
\[
 \text{its original tag is correct},\qquad
 H_j(t,z)\le\alpha aL,\qquad
 |G|\le R_L,\qquad |S_\zeta|\le R_L.
 \tag{5}
\]
On a correct record the raw own height \(I+(1-2I)W_j\) equals \(H_j\).
Thus two good opposite original tags at the same output have
\[
 W_j(z_1)-W_j(z_0)\ge1-2\alpha aL.
\]
Their actual observation geometry gives
\(d_0(z_0,z_1)\le C_\sigma r^{1/\sigma}R_L\).
Choose
\[
 L_0=L_0(d,\sigma,K_{\rm n}),\qquad r_0=e^{-L_0},
\]
so that \(\log(C_\sigma\sqrt{K_{\rm n}L})\le L/(2\sigma)\) for \(L\ge L_0\).
As in OAC, when
\[
 r_f\le r\le r_0,\qquad
 \alpha\log(1/r_f)\le\sigma,
 \tag{6}
\]
the sharp same-time modulus contradicts the displayed height contrast, uniformly in \(t,r\), after the fixed-alpha classical approximation error is sufficiently small.

Every output therefore contains at most one good original color. This is only an estimate on the original inputs; no good or bad population is removed from the functional or the law.

## 4. Actual risk and copy age bounds, with the tag residual

The integrated weighted bad subchannel mass is at most
\[
 B_i\le C M_*
 \big[r^{a/c}+r^{K_{\rm n}/4}+\zeta+\ell_\alpha\big]+o_j(1).
 \tag{7}
\]
Indeed the high-folded-height part is bounded by
\(e^{E_j/(c\alpha)}r^{a/c}\), the two independent observation-noise probabilities have the OAC bounds, and the ordinary tag part is (4).

For completeness, OAC's positive-subchannel estimate applies to ANY actual flag \(0\le e_i\le1\), including the tag flag. For augmented Gaussian posteriors \(\pi_i\), noise coordinates \(\xi_i\), bad mass \(B_i\), and \(\omega_0=1-p,\omega_1=p,\eta_i=\omega_i/4\), it reads
\[
 p(1-p)\int F_r
   \mathbb E_{\pi_0\otimes\pi_1}
       [e_i|\xi_0-\xi_1|^2]
 \le C_n V_i^{\omega_i-\eta_i}B_i^{\eta_i}
                         V_{1-i}^{\omega_{1-i}} .
 \tag{8}
\]
The proof uses the SAME actual seed as an augmented latent coordinate,
\[
 |\xi|^2G_\Gamma
 \le C_n\varepsilon^{-1}
             G_\Gamma^{1-\varepsilon}G_{2\Gamma}^{\varepsilon},
\]
followed by Holder with \(\eta_i=\omega_i/4\) and score allocation
\(\varepsilon_j=\omega_j/4\). Cross-color score terms use the corresponding enlarged Gaussian for that other color. The constant remains bounded as \(p\) decreases because
\(p(1-p)(p^{-1}+(1-p)^{-1})=1\).
The tag flag need not be independent of the output or posterior.
No latent or seed second moment is assumed.

Every pair has a bad endpoint by Section 3. Positive-population Holder and (8), with the compatible covariance identity
\(\|\Gamma_r^{-1/2}D_r\|^2\le C/(\theta r^{2/\sigma})\), give after the classical limit
\[
 \begin{split}
 E_r&\le C M_*[
 r^{pa/c}+r^{K_{\rm n}p/4}+\zeta^p+\ell_\alpha^p],\\
 \mathcal D_{G,r}&\le\frac{C M_*}{r}[
 r^{pa/(4c)}+r^{K_{\rm n}p/16}
                 +\zeta^{p/4}+\ell_\alpha^{p/4}].
 \end{split}
 \tag{9}
\]
Choose
\[
 K_{\rm n}\ge\max(1,1/(4\sigma c)),\qquad
 \kappa=\frac{p}{64\sigma c},\qquad s=4\kappa.
\]
Then
\[
 \boxed{
 \begin{split}
 E_r&\le C M_*[r^s+\zeta^p+\ell_\alpha^p],\\
 \mathcal D_{G,r}&\le\frac{C M_*}{r}
          [r^\kappa+\zeta^{p/4}+\ell_\alpha^{p/4}].
 \end{split}}
 \tag{10}
\]
The constants retain fixed \(c,p,T_*\) and structural parameters.
In particular \(r_0\) depends on \(c\) through \(K_{\rm n}\); no uniform-in-\(c\) exclusion age is asserted.

## 5. Full native low-risk ages on the same common-row law

The complete RSE native range bound needs a globally bounded exponential weight, the true receiver identity, even rows, and the favorable height clock. These hold for the folded NGE experiment, including the original fold remainder. It does NOT require distinct tag-controlled rows. Thus, with \(\eta=1-\sigma/2\) and \(M_0\ge C M_*\),
\[
 \mathcal N_r
 \ge-\frac{C\theta^{-\sigma/2}}r
          E_r[1+2\log(M_0/E_r)]^\eta .
 \tag{11}
\]
All physical marks and true receivers are retained. The clock may be dropped for this lower bound but is not spent.

At a fixed physical time the weighted priors in (1) do not depend on observation age. The same RPG Markov age channel makes \(E_r\) nondecreasing. The low-risk set
\[
 J_X=\{r\in[r_f,R]:E_r\le M_0e^{-X}\},\qquad X\ge\log3,
\]
is consequently an initial interval. Increase \(M_0\) once to absorb (10), and assume
\(\zeta^p+\ell_\alpha^p\le1/3\).
Using the increasing concave subadditive function
\[
 h_\eta(x)=x[1+\log(M_0/x)]^\eta
\]
on sums at most \(M_0\), the exact RSE cap argument now gives
\[
\begin{split}
 \int_{J_X}h_\eta(E_r)\frac{dr}r
 \le{}&
 C_\eta M_0e^{-X}(1+X)^\eta
       \left[\frac{1+X}s+\log_+\frac R{r_0}\right]\\
 &+C_\eta M_0\log_+\frac R{r_f}
 \left\{
 \zeta^p[1+p\log(1/\zeta)]^\eta
 +\ell_\alpha^p[1+p\log(1/\ell_\alpha)]^\eta
 \right\}.
 \tag{12}
\end{split}
\]
Here alpha is small enough that \(\ell_\alpha<1\).
To verify the only extension, use
\[
 E_r/M_0\le
       \min(e^{-X},r^s)+\zeta^p+\ell_\alpha^p
\]
on \(J_X\cap[r_f,r_0]\), and apply subadditivity separately to its three nonnegative terms. The capped age-power integral is unchanged from RSE.

The genuine Gaussian plus fresh-seed copy satisfies
\[
 \int_{J_X}(\mathcal D_{G,r}+\mathcal P_{\rm fresh,r})\,dr
       \le C_\sigma M_0e^{-X}
 \tag{13}
\]
by the actual Markov age channel, not by conditioning the physical path on a flag. Accumulated-seed transport separately costs
\(C M_0\zeta^p\log_+(R/r_f)\).
Combining (11)–(13) yields the COMPLETE unweighted native-minus-copy lower bound on low-risk ages:
\[
\begin{split}
 \int_{J_X}(\mathcal N_r-\mathcal D_{\rm kernel,r})\,dr
 \ge{}&-C M_0 e^{-X}
 \left\{1+\theta^{-\sigma/2}(1+X)^\eta
       \left[\frac{1+X}s+\log_+\frac R{r_0}\right]\right\}\\
 &-C M_0\log_+\frac R{r_f}
 \left\{
 \zeta^p+
 \theta^{-\sigma/2}\zeta^p[1+p\log(1/\zeta)]^\eta
 +\theta^{-\sigma/2}\ell_\alpha^p
          [1+p\log(1/\ell_\alpha)]^\eta
 \right\}.
 \tag{14}
\end{split}
\]
An empty low-risk interval causes no difficulty. Uniform integration over a bounded physical strip only multiplies the displayed bound by its length.

## 6. Honest alpha schedule and exact remaining advantage

Fix all structural choices and \(T_*,c,p,\theta,X\). Set
\[
 A=\sqrt{\log(1/\alpha)},\qquad
 r_f=e^{-\sigma K A},\qquad
 \zeta=e^{-BA}
\]
with fixed positive \(K,B\). Then
\[
 \ell_\alpha^p[1+p\log(1/\ell_\alpha)]^\eta
          \log(R/r_f)\longrightarrow0,
 \qquad
 \ell_\alpha^{p/4}\log(R/r_f)\longrightarrow0 .
\]
The seed remainders also vanish. Conditions (6), the classical-first exclusion margin, NGE's true-box receipts, and its fine face retain their original order of limits. In particular, at age exponent zero the additional tag error imposes no new parameter conflict.

Therefore the low-risk ages and the fine face can be paid on the ORIGINAL common-row folded law just as on the distinct OHE law, with the explicitly vanishing errors above. The remaining moderate-risk comparison can now be investigated with a single tag-independent phase row and a single common folded phase weight.

This does not mean that the two colors have equal conditional rows after Gaussian observation. Their native posterior distributions differ, and averaging a phase-dependent row against those two posteriors generally gives different coefficients. Any claimed cancellation must still prove that conditional comparison. No common-row native coercivity theorem or resolution of the unrestricted target is claimed here.
