# The small receiving-mark current has an integrable native clock

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: SMC.
Status: **written auxiliary refinement of inherited CBR; independent audit requested**.

The CBR paired curvature bound is stronger than its previously used global
\(C/\tau\) estimate. Restricting it to marks below the Student scale makes
that entire part of the original signed current integrable. The remaining
marks form a genuine finite physical channel at every positive scale. This
does not supply the derivative or upper-face cancellation of a history
potential.

## 1. A frozen conditional-prior estimate

Fix a physical time. Let \(Y\in\{0,1\}\) be a binary label on an arbitrary
finite phase prior, with any attached latent row \(k(w)\) satisfying

\[
\lambda_*\le k(w)\le\Lambda_*,
\qquad k(w)=k(-w)
\]

pointwise in the latent record. Observe the phase through the genuine joint
kinetic copy of horizon \(\tau>0\), and optionally through an additional
independent probability convolution in the velocity variable. All actual
attached row variables are retained in the conditional expectations.

Assume the inherited SFC relative first and second velocity-score bounds
for the genuine copy, at scale \(\rho=\tau^{1/\sigma}\). Constants can depend
on its fixed positive amplitude. If the nonzero observed tagged densities
are \(p_0,p_1\), positivity and differentiation under convolution give

\[
|D_vp_i|\le C\rho^{-1}p_i,\qquad
|D_v^2p_i|\le C\rho^{-2}p_i,\quad i=0,1.
\tag{SMC1}
\]

Here and below a norm on the Hessian is fixed. An additional independent
probability convolution preserves these inequalities: the derivatives
still fall on the original copy, and the pointwise absolute-value bounds
integrate against a positive measure. This includes the VSW Student
observation \(p_H^+\), without using its possibly much smaller scale \(H\).

If one tagged prior has zero mass, all currents below vanish. Otherwise
the positive copy gives \(p_0,p_1>0\). Write

\[
p=p_0+p_1,\qquad b=p_1/p,\qquad v_b=b(1-b),
\]
\[
a(o,w)=\mathbb E[k(w)\mid O=o]-A_*,
\qquad
\delta k(o,w)=
\mathbb E[k(w)\mid O=o,Y=1]
-\mathbb E[k(w)\mid O=o,Y=0],
\]

where \(A_*<\lambda_*\) is fixed. In particular \(a\ge\lambda_*-A_*>0\).
These coefficient functions remain even in \(w\), regardless of their
dependence on the latent tag, phase or history.

Set

\[
S(o,w)=b(o+w)+b(o-w)-2b(o),\qquad
A_{\rm odd}(o,w)=b(o+w)-b(o-w).
\]

CBR's exact paired integrand is

\[
j(o,w)=v_b\,\delta k\,S
-\frac{a}{4}\left(S^2+A_{\rm odd}^2\right).
\tag{SMC2}
\]

The score bounds imply

\[
|D_vb|\le C\rho^{-1}v_b,\qquad
|D_v^2b|\le C\rho^{-2}v_b,\qquad
|D_v\log v_b|\le C\rho^{-1}.
\tag{SMC3}
\]

For completeness, differentiate
\(b=(1+\exp(-\log(p_1/p_0)))^{-1}\). The first two derivatives of
\(\log(p_1/p_0)\) obey the corresponding bounds in SMC1, yielding the
first two statements in SMC3. The last follows from
\(D\log v_b=(1-2b)D\log(p_1/p_0)\). Thus for \(|w|\le\rho\) the ambiguity
at every point of the two line segments from \(o\) to \(o\pm w\) is at most
\(e^C v_b(o)\). The integral second-difference formula then gives

\[
|S(o,w)|\le C v_b(o)|w|^2/\rho^2.
\tag{SMC4}
\]

Dropping only the favorable square in SMC2 proves

\[
j_+(o,w)\le C v_b(o)^2 |w|^2/\rho^2,\qquad |w|\le\rho.
\tag{SMC5}
\]

Consequently, for every \(0<H\le\rho\), with
\(\nu(dw)=|w|^{-d-\sigma}dw\),

\[
\begin{aligned}
\int p(o)\int_{|w|\le H}j_+(o,w)\nu(dw)\,do
&\le C H^{2-\sigma}\tau^{-2/\sigma}
       \int p(o)v_b(o)^2\,do\\
&\le C H^{2-\sigma}\tau^{-2/\sigma}
       \int p(o)v_b(o)\,do.
\end{aligned}
\tag{SMC6}
\]

The constant includes the finite factor \((2-\sigma)^{-1}\). Every fixed
\(0<\sigma<2\) is allowed. This is an absolute bound on the positive part
of the paired integrand, so no cancellation between small and large marks
or conditional convergence at zero is needed.

## 2. Application to the native live-field ledger

Use exactly VSW's actual common law, its unchanged field \(F_t\in[0,1]\),
the genuine-copy observation \(O_0\), and the additional independent Student
observation \(O_1\). Let

\[
r_j=\mathbb E\operatorname{Var}(F_t\mid O_j),\quad
a_F=\mathbb EF_t(1-F_t),\quad
R=r_1+a(\tau)r_0,\quad r_1\le R.
\]

At this one physical time, perform the inherited Bernoulli completion:
conditional on the entire latent record, let
\(Y\) have success probability \(F_t\), using fresh auxiliary randomness.
The posterior is \(u_j=\mathbb E[F_t\mid O_j]\), its row covariance is
\(\operatorname{Cov}(F_t,k\mid O_j)\), and its Bayes risk is precisely

\[
\mathbb E u_j(1-u_j)=r_j+a_F.
\tag{SMC7}
\]

This completion is used only in the frozen observation calculation. It
does not create a new immutable physical tag or claim a new physical law.

Split the actual original-\(k\) collision current \(T_1\) from VSW into
its even mark regions \(|w|\le H\) and \(|w|>H\). SMC6 gives

\[
(T_1^{\le H})_+
\le
\int P_1\int_{|w|\le H}j_+\nu
\le
C H^{2-\sigma}\tau^{-2/\sigma}(r_1+a_F).
\tag{SMC8}
\]

The same bound holds at observation level zero. The row reference \(A_*\)
in the current need not equal the copy amplitude: its only use above is
the favorable sign \(a>0\), while the score constants come from the
unchanged genuine copy.

## 3. One schedule pays the small current and keeps a short finite history

Choose, compatibly with VSW,

\[
H(\tau)=\varepsilon_0\tau^{1/\sigma}
       \ell(\tau)^{-p},\qquad
\ell(\tau)=\log(e/\tau),\quad 0<\tau\le\tau_c\le1,
\]
\[
0<\varepsilon_0\le1,\qquad
p>\max\{1/\sigma,\;1/(2-\sigma)\}.
\tag{SMC9}
\]

This strengthens only the freely chosen logarithmic exponent. It retains
\(p\sigma>1\), needed by VSW's original source and scale ledger. Define

\[
c_{\rm sm}(\tau)
=C\varepsilon_0^{2-\sigma}
  [\tau\,\ell(\tau)^{p(2-\sigma)}]^{-1}.
\tag{SMC10}
\]

Then SMC8 becomes

\[
(T_1^{\le H})_+\le c_{\rm sm}(\tau)(R+a_F),\qquad
\int_0^{\tau_c}c_{\rm sm}(\tau)\,d\tau<\infty.
\tag{SMC11}
\]

At a positive risk floor \(\eta\),

\[
\frac{(T_1^{\le H})_+}{R+\eta}
\le c_{\rm sm}(\tau)
+\eta^{-1}c_{\rm sm}(\tau)a_F.
\tag{SMC12}
\]

The inherited native bound \(a_F\le C D\), uniformly at physical times
and total diagonal parameter, therefore pays the total normalized
small-mark current by \(C+C D/\eta\). If \(D=O(\alpha)\) and
\(\eta=\alpha^\theta\), \(0<\theta<1\), the second term vanishes.
This bound is uniform in the positive fine-copy floor; take that floor
to zero only after applying the fixed-law, positive-floor ledger.

The complementary physical channel \(|w|>H(\tau)\) has rate at most

\[
K(\tau)\le C_{d,\sigma}\Lambda H(\tau)^{-\sigma}.
\]

A window \(h(\tau)=cH(\tau)^\sigma\) has \(K(\tau)h(\tau)\le Cc\).
This is the finite-history channel considered in the signed-history
investigation. Its rate tends to infinity at the fine face, so all
history identities still require strict-prefix construction and the
separately justified limiting order. SMC alone does not define those
identities.

There is also room in the same schedule for a genuinely second-order
observation remainder:

\[
h(\tau)/\tau^2
=c\varepsilon_0^\sigma
 [\tau\ell(\tau)^{p\sigma}]^{-1}\in L^1(0,\tau_c).
\tag{SMC13}
\]

Equation SMC13 is only an integrability check. No such remainder has
been derived here. A first-order remainder of size \(1/\tau\) would
remain unpaid.

## 4. Exact gain and remaining obligation

In the reduced VSW inequality, \(T_1^{\le H}\) can now be moved into the
already integrable debit. Thus the only original receiving coefficient
current still requiring a signed estimate is \(T_1^{>H}\), with all
large tails retained. This is a finite mark channel at each positive
copy scale. It need not have bounded total clock near the native fine
face.

The estimate also holds for an arbitrary frozen prior conditioned on
additional latent data, if the stated independent copy and score bounds
are retained. This observation does **not** identify the derivative of
a history-conditioned physical population with the frozen current:
selection, conditioning and both moving history faces must still be
calculated explicitly. In particular no derivative or time continuity
of the measurable state row is asserted.

Exact dependencies:

- CBR, `research/2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  blob `5dd3b3572b229db29b7b87e036d95964a0d24507`: paired integrand and relative-score curvature argument.
- VSW, `research/2026-11-08-endpoint-communication/notes/vanishing_weight_student_native_ledger.md`,
  blob `83abcf0a852fb2d5de3db0c0ee7b8052f577771f`: actual law, two observations, Bernoulli completion and native risk ledger.
- SFC, `standard_unrevealed_future_copy_balance_20261027a.md`,
  blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`: the genuine-copy relative first and second velocity-score input, used as inherited by CBR/VSW.
- BWS v2, blob `34b3b24d6f800105b68a0a57d94480350fe613d0`: the separately proved actual upper-event label-shift payment. It is context, not an input to SMC1--12.

This is a targeted small-mark refinement of an existing curvature estimate.
The original exact target and the large-mark signed history estimate
remain unresolved.
