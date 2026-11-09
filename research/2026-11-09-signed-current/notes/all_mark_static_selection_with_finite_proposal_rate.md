# All-mark static selection with finite proposal rate

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **FSCAP**.
Status: **proved auxiliary refinement; independent audit requested**.

The SCE static experiment can be constructed on all stable marks with
finite proposal rate. Capping its selector loses only
\(\epsilon^{4-\sigma}\) times the critical copied-risk clock. This
improves the \(\epsilon^{2-\sigma}\) loss from simply discarding small
marks. It does not pay the derivative of the experiment as the copy
age changes.

## 1. Same static prior and paired current

Retain SCE's fixed hidden tagged state \((Z,I)\), fixed observation
\(O=Z+Y_\tau\), and unchanged even coefficient
\[
0\le q(Z,w)\le M_0,\qquad M\ge2M_0.
\]
Let \(r=\tau^{1/\sigma}\). At a current finite history, write
\[
u=P(I=1\mid O,H),\quad U=u(1-u),\quad
a=E[q(Z,w)\mid O,H],\quad
c=\operatorname{Cov}(I,q(Z,w)\mid O,H).
\]
For the current same-kernel posterior field \(u(o)\), set
\[
d=\frac{u(o+(0,w))+u(o-(0,w))-2u(o)}2,\qquad
e=\frac{(u(o+(0,w))-u(o))^2+(u(o-(0,w))-u(o))^2}2.
\]
Thus \(e\ge d^2\). With the deterministic retained floor \(c_0\ge0\),
the paired positive-current candidate and two-flag gain are
\[
T=2cd-(a+c_0)e,\qquad
G=\frac{c^2}{a}+\frac{c^2}{M-a}.
\tag{FSCAP1}
\]
Zero-denominator terms have their continuous zero value. In
particular \(a=0\) forces \(c=0\) and \(T\le0\).
Completing the first square gives \(T_+\le c^2/a\le G\), as in SCE.

Fix \(0<\epsilon\le\epsilon_0\le1\), and define
\[
\alpha_\epsilon(w)=\min\left(1,\frac{|w|^2}{\epsilon^2r^2}\right),
\qquad
\widetilde p=\min\left(\frac{T_+}{G},\alpha_\epsilon\right),
\tag{FSCAP2}
\]
with the first quotient zero if \(G=0\). All these quantities use
the same current posterior and unchanged latent row.

## 2. Exact loss and the improved small-mark power

For \(0<\alpha\le1\), completing the coefficient square gives
\[
\begin{aligned}
T-\alpha G
&\le 2cd-(a+c_0)e-\alpha c^2/a\\
&\le (a/\alpha)d^2-(a+c_0)e\\
&\le M_0(\alpha^{-1}-1)d^2.
\end{aligned}
\tag{FSCAP3}
\]
The endpoint \(a=0\) was handled above. The retained \(c_0e\) only
improves this estimate. Consequently
\[
0\le T_+-\widetilde pG=(T-\alpha_\epsilon G)_+
\le M_0(\alpha_\epsilon^{-1}-1)_+d^2.
\tag{FSCAP4}
\]

SCE's likelihood factorization preserves the original fixed-floor
relative first and second copy scores at every finite history.
For \(|w|\le\epsilon_0r\), these give
\[
|d|\le C_{\mathrm{sc}}\,U\,|w|^2/r^2.
\tag{FSCAP5}
\]
For clarity this is a local mark estimate. Its use of \(U\) at the
central output follows by integrating the relative second score
along a segment of length at most \(\epsilon_0r\), with the bounded
relative first score comparing \(u(1-u)\) along that segment.
No large-mark relative second-increment bound is being asserted.

Let \(s_{d-1}\) be the surface area of the unit sphere. Integrating
FSCAP4--5 against the entire stable mark measure gives the explicit
bound
\[
\boxed{\quad
\int(T_+-\widetilde pG)\,\nu(dw)
\le
\frac{2s_{d-1}M_0 C_{\mathrm{sc}}^2}
 {(2-\sigma)(4-\sigma)}
 \epsilon^{4-\sigma}r^{-\sigma}U^2.
\quad}
\tag{FSCAP6}
\]
Indeed only \(|w|<\epsilon r\) contributes, and the radial integral is
\[
r^{-4}\int_0^{\epsilon r}
\big[(\epsilon r)^2s^{1-\sigma}-s^{3-\sigma}\big]\,ds
=
\frac{2\epsilon^{4-\sigma}r^{-\sigma}}
 {(2-\sigma)(4-\sigma)}.
\]
Since \(U^2\le U/4\), this is also a small critical error linear in
the current binary risk.

## 3. A genuine finite-proposal all-mark experiment

For each fixed \(\tau>0\), the deterministic carrier has finite mass:
\[
M\int\alpha_\epsilon(w)\,\nu(dw)
=
Ms_{d-1}
\left(\frac1{2-\sigma}+\frac1{\sigma}\right)
(\epsilon r)^{-\sigma}.
\tag{FSCAP7}
\]
Construct proposals from this fixed finite Poisson carrier, thinning
each proposal at the current output/history with probability
\(\widetilde p/\alpha_\epsilon\). This thinning is independent of the
latent state conditional on the already observed output and history.
At every retained proposal reveal BOTH outcomes of the Bernoulli
experiment with acceptance probability \(q(Z,w)/M\).

On each bounded operational-time interval the number of carrier
proposals is finite almost surely, uniformly over all adaptive
histories. Thus recursive construction does not require an
infinite-history existence theorem or a lower mark cutoff.
The optional thinning flag contains no extra latent information
conditional on the observed output/history.

The likelihood of a retained history still factors as
\[
\mathcal A_H(o)
\prod_j q(Z,w_j)^{A_j}[M-q(Z,w_j)]^{1-A_j}.
\tag{FSCAP8}
\]
All selector and no-proposal factors are in the common factor
\(\mathcal A_H(o)\). The posterior is therefore the original
observation convolution of a reweighted static prior. Its relative
phase scores remain those used in FSCAP5, without differentiating
the selector in the posterior quotient. The joint density of output
and history does contain \(\mathcal A_H\); it is not claimed to have
the same score.

The instantaneous revealed-information gain is exactly
\(\widetilde pG\). The selected Hellinger action is no larger than
in SCE, because \(\widetilde p\le T_+/G\). Its pathwise bound is
therefore \(Cr^{-\sigma}\), with a constant independent of
\(\epsilon\) and of the history. In particular, for the expected
posterior risk \(\mathcal R(s,\tau)\),
\[
e^{-Cs r^{-\sigma}}\mathcal R(0,\tau)
\le\mathcal R(s,\tau)\le\mathcal R(0,\tau).
\tag{FSCAP9}
\]
The same conditional Hellinger argument as in SCE applies; the
finite carrier now also supplies existence on all marks.

The exact risk derivative and FSCAP6 yield
\[
0\le
E_H\int T_{H,+}\nu(dw)+\partial_s\mathcal R(s,\tau)
\le C\epsilon^{4-\sigma}r^{-\sigma}\mathcal R(s,\tau).
\tag{FSCAP10}
\]
Here expectation includes the fixed output law and current history.
No prior is changed between the current and the selected experiment.

## 4. Scope of the improvement

FSCAP gives a finite proposal construction and a sharper discarded
current. It does not remove the critical factor
\(r^{-\sigma}=\tau^{-1}\), and its expected proposal count has the
larger constant \(\epsilon^{-\sigma}\).

When \(\tau\) varies, both the likelihood factor and the capped
selector change. SCE18--20's selector work and distinct posterior
Dirichlet terms remain. In particular the score cancellation in the
posterior quotient does not cancel the derivative of the joint
output/history measure. No favorable complete kinetic current or
native fine-face theorem follows from FSCAP10 alone.

Exact inputs:

- SCE, static_two_outcome_selection_preserves_copy_scores.md,
  30d4bf1ccdd13ad233d9881c22319e839360a485.
- Its independent audit,
  native_audit_static_two_outcome_score_experiment.md,
  34f0fd67e1546bc065f6d9b1516574a95834334c.
- CSM, curvature_selected_mark_information_clock.md,
  bfd13423a1af65528770783aa64daa8212e48007,
  for the paired source/gain convention and Hellinger comparison.

The next executable use is to differentiate this finite-carrier
experiment with the complete joint likelihood retained, and test
whether its additional terms align with the same native current.

