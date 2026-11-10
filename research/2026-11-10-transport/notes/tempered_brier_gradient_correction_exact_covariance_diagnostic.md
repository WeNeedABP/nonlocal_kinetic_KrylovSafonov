# A risk-sized tempered gradient correction: exact surviving covariance

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **TBG**. Status: exact auxiliary identity and scoped diagnostic;
audit requested. This does not prove a closing inequality or refute the target.

The archived BBF already derives a full binary Fisher ledger and its signed
higher derivative terms. This note tests only a smaller correction made
quantitatively fine-admissible by TBC and CBF. It records its exact first
variation on the scalar ballistic characteristic, then identifies what it
fails to cancel. No new general Fisher formalism is claimed.

## 1. Exact law, correction, and fine face

Use TBC's actual conservative natural-Doob cohort and observation, with all
its stated native hypotheses supplied on that same law:
\[
 c=L-\tau,\quad O=X_c+\tau V_c+W_\tau,\quad
 P_i=N_{c,i}{\cal H}_\tau,\quad P=P_0+P_1,\quad u=P_1/P.
 \tag{TBG1}
\]
The observed birth coordinate is retained; formulas below are integrated
over it and applied separately on its fibers. Write
\(a_\tau=\tau^{1+1/\sigma}\), \(U=u(1-u)\), and define
\[
 R=\int PU,\qquad F=\int P|\nabla u|^2,\qquad
 G=a_\tau^2 F,\qquad C_\kappa=R+\kappa G.
 \tag{TBG2}
\]
This is the Brier gradient functional, without the factor \(U^{-1}\)
in the binary Shannon Fisher functional. TBC14 gives
\[
 0\le G\le C\int PU^2\le C_0R.
 \tag{TBG3}
\]
Consequently \(C_{-\varepsilon}\) lies between
\((1-\varepsilon C_0)R\) and \(R\) whenever
\(0<\varepsilon<C_0^{-1}\). Under CFL's same-law linear spatial
fidelity and CBF's correlated ballistic moment hypotheses,
\[
 \int_{L_0}^{2L_0}G_L(e^{-z})\,dL\le C/z.
 \tag{TBG4}
\]
In particular its boundary vanishes at the polynomial floor
\(\tau=\alpha^b\), fixed \(b>0\), in the native order of limits.
This quantitative face and positivity are the only new premises relative
to the archived correction discussion. They do not estimate its derivative.

## 2. Exact first variation and scalar current

Put
\[
 g=\nabla u,\qquad D=P^{-1}\operatorname{div}(P\nabla u)
        =\Delta u+\nabla\log P\cdot\nabla u.
\]
Integration by parts gives the first variation of \(F\):
\[
 \delta F=\sum_{i=0}^1\int\Psi_i\,\delta P_i,
 \qquad \Psi_i=|g|^2+2(u-i)D.
 \tag{TBG5}
\]
Indeed \(\delta u=(\delta P_1-u\delta P)/P\), and the gradient
variation contributes \(-2\int\operatorname{div}(P\nabla u)\delta u\).
In particular \(\Psi_1-\Psi_0=-2D\).

Keep the full transformed physical row and copy row:
\[
 Q=q(t,X,V,w)h(V+w)/h(V),\quad k_0(w)=A_0\ell(w),
 \quad A(o,w)=E[Q\mid O=o]-k_0(w),
 \quad c(o,w)=\operatorname{Cov}(I,Q\mid O=o).
 \tag{TBG6}
\]
Let \(j=\tau w\), \(\Delta_jf(o)=f(o+j)-f(o)\), and
\(D_+=D(o+j)\). The weak density current on the characteristic is
minus the translation current with color coefficients
\((1-u)A-c\) and \(uA+c\). Applying (TBG5) therefore gives
\[
 F'=-\int P\int A\{\Delta_j|g|^2+2\Delta_ju\,D_+\}\nu(dw)
       +2\int P\int c\,\Delta_jD\,\nu(dw).
 \tag{TBG7}
\]
For clarity, the coefficient of \(A\) follows from the exact identity
\[
 (1-u(o))\Psi_0(o+j)+u(o)\Psi_1(o+j)
       =|g(o+j)|^2+2\Delta_ju\,D(o+j).
\]
Combining TBC21 with the derivative of \(a_\tau^2\), the complete
corrected current is
\[
\begin{split}
 C_\kappa'={}&\kappa(2+2/\sigma)G/\tau\\
 &+\int P\int 2c\,\Delta_j(u+\kappa a_\tau^2D)\,\nu(dw)\\
 &-\int P\int A\left\{|\Delta_ju|^2+
       \kappa a_\tau^2[\Delta_j|g|^2+2\Delta_ju\,D_+]\right\}\nu(dw).
\end{split}
 \tag{TBG8}
\]
There is no derivative of the rough coefficient in this formula. The
full odd small-mark drift and all large marks remain in (TBG6)--(TBG8).

These identities are legal on each positive copy floor. The proof of
TBC6 extends to the four finite spatial derivative orders needed here:
differentiate its explicit smooth Lévy density factors, then put all
derivatives on one compound-Poisson density factor. Thus \(D\),
\(\Psi_i\), and their first two derivatives are bounded on a positive
floor by constants times the appropriate fixed inverse powers of
\(a_\tau\). The even small-mark density current has a second difference;
the odd small-mark row is \(O(|w|)\) times a first difference. Both are
integrable against \(\nu\) for \(\sigma<2\). The natural-Doob large-mark
rate is bounded. Applying the same estimates after one spatial
derivative gives locally \(L^1\) time derivatives of the densities and
their gradients. One may prove the chain rule with spatial cutoffs and
finite mark cutoffs first, then use these majorants to pass to the full
identity. No coefficient smoothness or generator-domain assumption on
an unsmoothed posterior is used.

## 3. The original even covariance is still present

On small marks, TBC22 decomposes the even part of the physical covariance
as \(c_q+\operatorname{Cov}(I,qE_h\mid O)\), where
\(c_q=\operatorname{Cov}(I,q\mid O)\) and \(E_h=O(|w|^2)\).
The exact original even-row term in (TBG8) is therefore
\[
 \int P\int_{|w|\le1} c_q(o,w)\,
       \delta_{\tau w}^2(u+\kappa a_\tau^2D)(o)\,\nu(dw).
 \tag{TBG9}
\]
The correction replaces the unpaid posterior curvature by a curvature
of \(u+\kappa a_\tau^2D\). It does not cancel it algebraically.

Here is a precise calibration inside the range of the copy channel.
Work on a torus only for this algebraic test, take \(P=1\), and let
\(u=1/2+\eta[\cos(k\cdot o)+\cos(2k\cdot o)]\).
The wrapped TBC kernel has strictly positive Fourier multipliers
\(e^{-\Psi_\tau(k)}\). Choosing \(\eta>0\) sufficiently small makes
the inverse-copied color densities nonnegative, so this posterior is
indeed obtained by the stated positive copy. Here \(D=\Delta u\), and
the two multipliers in (TBG9) are
\[
 1-\kappa a_\tau^2|k|^2,\qquad
 1-4\kappa a_\tau^2|k|^2.
 \tag{TBG10}
\]
No single scalar \(\kappa\) makes both zero. For the positive correction
\(R-\varepsilon G\), both factors are larger than one. This tests
an alleged universal cancellation identity; it is not a native cohort
counterexample and says nothing by itself about further native payment.

The remaining mean-row term has its own sign issue. In the same flat
diagnostic, take \(A=A(w)\ge0\), independent of the output, and \(c=0\).
Translation invariance and integration by parts give
\[
 \int\Delta_j|g|^2=0,\qquad
 \int\Delta_ju\,D_+=-\tfrac12\int|\Delta_jg|^2.
\]
Thus, apart from the explicit scale derivative, (TBG8) becomes
\[
 \int A(w)\left[-\int|\Delta_ju|^2+
             \kappa a_\tau^2\int|\Delta_jg|^2\right]\nu(dw).
 \tag{TBG11}
\]
Positive \(\kappa\) introduces a positive higher derivative term;
negative \(\kappa\) keeps this diagnostic sign favorable but amplifies
the covariance multipliers in (TBG10). For nonconstant \(P\), the exact
weighted expression is (TBG8), without a claimed sign.

## 4. Decision and precise remaining obligation

The new fine face does make this risk-sized correction admissible and,
with the negative sign, comparable to risk. Its complete derivative
still contains the original even-row covariance, now at higher spatial
order, and a signed weighted second-order term. The \(C/z\) face alone
does not pay a positive \(G/\tau\) clock. Consequently this scalar
gradient correction does not furnish an integrable linear/Osgood
inequality from the presently established estimates.

A successful continuation must estimate the combined terms in (TBG8)
using a new native input, or use a different functional with a proved
cancellation or coercive sign. The two-mode test excludes only the
proposed algebraic cancellation by a fixed scalar multiple; it does
not exclude a nonlocal correction, a scale-dependent operator, or a
native-dependent integrated estimate.

Exact dependencies:

- TBC, `tempered_ballistic_copy_scores_and_conditional_native_ledger.md`,
  blob `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`.
- CBF, `correlated_ballistic_log_trace_and_polynomial_fine_floor.md`,
  blob `938529b7a5bb5f0cd8a5a514b8c591de0e652fa2`.
- CFL, `clipped_native_curvature_and_direct_linear_spatial_fidelity.md`,
  blob `78b977763852b4f062973019e640907d09d831bd`.
- Archived BBF, `research/2026-11-09-signed-current/notes/ballistic_binary_fisher_native_fine_face_and_full_ledger.md`,
  blob `bb782dd31ae58a21c4fd68c99c57ecc4234668ba`, for prior-art scope only;
  no unproved BBF sign or current estimate is imported.
