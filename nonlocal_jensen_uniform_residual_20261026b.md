# Uniform nonlocal residual from the one-sided Jensen defect

Status: proved strengthening of SNR; independent algebra and three-scale convergence check by flatness_independent. This is an approximation lemma at every fixed \(0<\sigma<2\), not a nonlocal growth or regularity theorem.

Provenance: assignment_coupling identified the sign-sensitive Jensen-defect bound while reviewing SNR; flatness_independent independently reconstructed the bound and the whole-velocity envelope constants. The source `semiconcave_nonlocal_positive_residual_20261026b.md`, Git `594a4db14327feba93ed9ff74de82388c22f8c84`, already proves the needed almost-everywhere inequality and local operator integrability. Its SNR6 sentence that the positive residual need not tend to zero in \(L^\infty\) is **incorrect under its stated hypotheses**. The present note repairs that negative claim while retaining the valid positive \(L^p\) and \(L^1\) arguments. The previous independent SNR audit is correspondingly qualified by this correction.

## JSR1. Statement

Let \(W\) be bounded and continuous on a time/spatial strip with the whole velocity space, locally Euclidean semiconcave, and a viscosity lower supersolution of

\[
 TW+\mathcal M^-_\sigma W\le H,
 \qquad T=\partial_t+v\cdot\nabla_x,
 \tag{JSR1.1}
\]

on an open interior phase region. Here \(H\) is constant and

\[
 \mathcal M^-_\sigma W
 =\frac{2-\sigma}{2}\int_{\mathbb R^d}
 F(\delta_w^2W)|w|^{-d-\sigma}\,dw,
 \quad F(a)=\lambda a^+-\Lambda a^-
          =\Lambda a-(\Lambda-\lambda)a^+.
\]

For ordinary nonnegative Euclidean mollifications \(U_\delta=W*\rho_\delta\), on every compact \(K\) strictly inside the equation region,

\[
 \bigl\|(TU_\delta+\mathcal M^-_\sigma U_\delta-H)_+\bigr\|_{L^\infty(K)}
 \longrightarrow0\qquad(\delta\downarrow0).
 \tag{JSR1.2}
\]

The convergence is for each fixed order. No rate uniform as \(\sigma\uparrow2\) is claimed. If the whole-velocity function has uniform Lipschitz constant \(L\) and uniform upper velocity Hessian bound \(C_{\rm sc}\) on a slightly larger bounded time/spatial strip, then

\[
 \bigl\|(TU_\delta+\mathcal M^-_\sigma U_\delta-H)_+\bigr\|_{L^\infty(K)}
 \le L\delta+
 \frac{|S^{d-1}|(\Lambda-\lambda)}{\sigma}
 C_{\rm sc}^{\sigma/2}(8L\delta)^{1-\sigma/2}.
 \tag{JSR1.3}
\]

The harmless value zero is used when \(L=0\) or \(C_{\rm sc}=0\). The mollifier is supported in the Euclidean ball of radius \(\delta\). Increasing \(L\) accommodates the full Euclidean gradient and all neighborhoods in this display.

## JSR2. Exact Jensen identity

Fix the base \(z\) and velocity increment \(w\), and write

\[
 a_\eta=\delta_w^2W(z-\eta),\qquad
 \mathbb E_\delta a=\int a_\eta\rho_\delta(\eta)\,d\eta.
\]

Velocity translation commutes with Euclidean convolution, so the second difference of \(U_\delta\) is \(\mathbb E_\delta a\). The defect is exactly

\[
 \begin{split}
 J_\delta(z,w)
 &:=F(\mathbb E_\delta a)-\mathbb E_\delta F(a)\\
 &=(\Lambda-\lambda)
 \bigl[\mathbb E_\delta a^+-(\mathbb E_\delta a)^+\bigr]
 \ge0.
 \end{split}
 \tag{JSR2.1}
\]

For sufficiently small \(w\), local semiconcavity gives \(a_\eta\le C_{\rm sc}|w|^2\), uniformly in \(z\in K\) and the mollifying shifts. Therefore

\[
 0\le J_\delta(z,w)
 \le(\Lambda-\lambda)C_{\rm sc}|w|^2.
 \tag{JSR2.2}
\]

This is the crucial one-sided bound: arbitrarily large negative second differences do not enlarge the positive Jensen defect.

On a compact set containing the three receiving points and their mollifier neighborhoods, let \(L_R\) be a Lipschitz bound for \(W\). If \(|w|\le R\), then

\[
 |a_\eta-a_0|\le4L_R|\eta|,
\]

and the 1-Lipschitz positive-part map gives

\[
 0\le J_\delta(z,w)
 \le8(\Lambda-\lambda)L_R\delta.
 \tag{JSR2.3}
\]

For every increment, boundedness gives \(J_\delta\le4(\Lambda-\lambda)\|W\|_\infty\).

## JSR3. General compact-uniform convergence

SNR2 and SNR4 establish that (JSR1.1) holds almost everywhere and that the full operator is locally absolutely integrable in the base variables. Thus convolving that inequality and using Fubini is legitimate. The exact transport commutator is

\[
 TU_\delta-(TW)*\rho_\delta
 =\int \eta_v\cdot\nabla_xW(z-\eta)\rho_\delta(\eta)\,d\eta,
 \tag{JSR3.1}
\]

whose absolute value is at most \(L_K\delta\) on \(K\). The remaining residual is bounded by

\[
 \frac{2-\sigma}{2}
 \int J_\delta(z,w)|w|^{-d-\sigma}\,dw.
 \tag{JSR3.2}
\]

Choose \(0<r<r_0<R\), where \(r_0\) is a fixed semiconcavity neighborhood radius. On \(|w|<r\), use (JSR2.2); on \(r\le|w|\le R\), use (JSR2.3); on \(|w|>R\), use boundedness. Uniformly in \(z\in K\), this gives

\[
 C_1 r^{2-\sigma}
 +C_2(2-\sigma)L_R\delta r^{-\sigma}
 +C_3(2-\sigma)\|W\|_\infty R^{-\sigma},
 \tag{JSR3.3}
\]

where constants may depend on the fixed order and ellipticity data. First make \(r\) small, then \(R\) large, then \(\delta\) small, keeping those two radii fixed. Together with the commutator this proves (JSR1.2). In particular global velocity Lipschitz regularity is not needed for qualitative uniform convergence.

## JSR4. Explicit rate and the envelope application

Under the uniform whole-velocity Lipschitz and semiconcavity bounds, the two estimates combine globally into

\[
 J_\delta(z,w)
 \le(\Lambda-\lambda)
 \min\{C_{\rm sc}|w|^2,8L\delta\}.
\]

The radial integral is explicit:

\[
 \begin{split}
 &\frac{2-\sigma}{2}|S^{d-1}|
 \int_0^\infty\min\{Cr^2,D\}r^{-1-\sigma}\,dr\\
 &\hspace{1cm}=
 \frac{|S^{d-1}|}{\sigma}C^{\sigma/2}D^{1-\sigma/2}.
 \end{split}
 \tag{JSR4.1}
\]

Adding (JSR3.1) proves (JSR1.3).

The valid whole-velocity group inf-convolution in SNR5 supplies precisely such uniform constants on a smaller bounded time/spatial strip, for each fixed envelope parameter \(\epsilon>0\). Indeed, every near-minimizing shift is uniformly inside the allowed shift ball. For a fixed endpoint \(y\), the quotient

\[
 y\circ z^{-1}=(y_t-t,y_x-x-t(y_v-v),y_v-v)
\]

has derivatives depending only on bounded \(t\) and the bounded difference \(y_v-v\), never the absolute velocity. The near-minimizer comparison therefore gives Lipschitz and upper Hessian bounds uniform over all velocities. Local upper velocity Hessian bounds with this same constant imply global semiconcavity on each full velocity fiber, by integrating along line segments. Thus the quantitative estimate applies to the inf-convolution, even when the original bounded exterior data are merely Borel.

The order of approximation is: fix an interior strip and envelope parameter \(\epsilon\); mollify and let \(\delta\downarrow0\) at the fixed order; only then let \(\epsilon\downarrow0\). Dependence of \(L,C_{\rm sc}\) on \(\epsilon\) causes no difficulty in that order. The exponent \(1-\sigma/2\) degenerates near two, so the display is not a uniform-in-order approximation rate.

## JSR5. Consequence and remaining obligation

Any coefficient-uniform hitting estimate already valid for the smooth lower supersolutions can now pass through this approximation using only the bounded stopping horizon: the positive source error contributes at most its \(L^\infty\) norm times that horizon. A separate \(L^p\) occupation estimate is unnecessary for this approximation step.

No such full nonlocal kinetic hitting or one-sided growth estimate is proved here. The existing two-sided classical Hölder estimate does not by itself supply one. Moreover an inf-convolution preserves the lower inequality, not automatically the upper inequality of a two-sided viscosity Pucci class. Thus this lemma does not construct classical two-sided approximants, continue the good-order interval to every order, or resolve the original problem. It removes the asserted residual-occupation obstruction from this particular one-sided smoothing interface and leaves the underlying nonlocal hitting/one-sided estimate as the substantive missing input.
