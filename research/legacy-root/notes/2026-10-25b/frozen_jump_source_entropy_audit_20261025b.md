# Audit: frozen-jump source entropy under Gaussian observation

CANDIDATE_VERSION: `frozen_jump_source_entropy_20261025b.md`, Git blob `3d3c19fd30db2350e166962c7145f1cb0fd156a6`, SHA-256 `92a7d95aae5697289a5d085a9a24692c07c20670d90a89ce3f1ee4b1c1ed55d3`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate written audit by `/root/extremal_profiles/audit_profile_numerics`. The complete frozen candidate was read and its derivations reconstructed. A separate subagent independently checked FJE1–FJE2 and found no gap in the stated scalar estimates. TCG3–TCG4 were read for the stable covariance and Palm convention. This is a mathematical review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: FJE1–FJE5 as endpoint-channel comparisons, including their stable-clock cost bound. Construction of the original process, applicability of its frozen maps, a consistent smoothed path law, projected occupation, and the target regularity statement are not established here.

VERDICT: **NO_GAP_FOUND** in the stated endpoint-channel scope. No material repair is required. The distinction between conditional source information and absolute old-source information is essential and is correctly retained.

## 1. Transformed Gaussian endpoint KL

For an odd increasing bi-Lipschitz (F), (F(0)=0) and (|F(y)|\le L|y|). Change of variables applies to its absolutely continuous inverse and gives the exact identity

\[
D(F(Y_s)\|N(0,L^2s))
=\log L-\mathbb E\log F'(Y_s)-\tfrac12
  +\frac{\mathbb EF(Y_s)^2}{2L^2s}.
\]

The Jacobian logarithm is bounded between \(\log l\) and \(\log L\), while the last moment is at most (L^2s). This proves FJE1.1 and finiteness of all its entropy terms. The nonsmooth case needs no derivative beyond the almost-everywhere bi-Lipschitz Jacobian. Gaussian convolution preserves oddness and the two-sided increment-slope bounds, so the claimed heat-smoothed maps retain these hypotheses if the original frozen maps have them.

Keeping the same label law gives the joint KL as the average conditional KL. The conditional vertical translation into phase space is an injective measurable map with a measurable inverse on its image, so it introduces no density requirement in the position coordinate. A common observation channel then contracts relative entropy. No old-state derivative appears.

## 2. Small observation ratio and the quadratic gain

Symmetry and \(|Z|\le L|Y_s|\) give
\(\mathbb E e^{\theta Z}=\mathbb E\cosh(\theta Z)\le e^{\theta^2L^2s/2}\).
For independent copies (Z,Z'), direct Gaussian integration and Tonelli yield

\[
1+\chi^2(\operatorname{Law}(Z+G_A)\|G_A)
=\mathbb E e^{ZZ'/A},
\]

including as an identity of nonnegative extended integrals before finiteness is proved. Conditional subGaussian control followed by the standard Gaussian identity for a square exponential gives, with (r=L^2s/A<1),

\[
\mathbb E e^{ZZ'/A}
\le\mathbb E e^{L^2s(Z')^2/(2A^2)}
\le (1-r^2)^{-1/2}.
\]

For (r\le1/2), the last expression minus one is at most (r^2). The reference-change identity FJE2.4 also has the correct sign and factor: the expectation of the Gaussian log-density ratio contributes
\(\tfrac12[\log(1+r)-r(1+m)/(1+r)]\), with (m=\mathbb EZ^2/A\). Since (m\ge0), this is at most (r^2/4). Thus the stated (2r^2) bound is valid. For (r>1/2), convolution of FJE1 gives the contrast bound, and (C=2+4\log(L/l)\) works throughout.

The centering improvement is real. Minor wording qualification only: the aside that a nonzero mean may lead to an (O(s/A)) cost implicitly retains a mean of size (O(\sqrt{s})\). Completely unrestricted translations can have larger cost. This does not affect any stated odd-map estimate.

## 3. Covariance reduction and the source posterior

Whitening sends the signal direction to \(\Sigma^{-1/2}e_v\), whose squared length is \(e_v^T\Sigma^{-1}e_v=1/A\). Rotation leaves one scalar signal channel and an identical independent Gaussian factor in the orthogonal directions. The effective scalar noise variance is therefore exactly (A\), not the raw velocity variance. In block form,

\[
A=\Sigma_{vv}-\Sigma_{vx}\Sigma_{xx}^{-1}\Sigma_{xv}.
\]

The translated reference covariance is correctly \(\Sigma+L^2s e_ve_v^T\). The full source label must be retained during this comparison. On standard Borel spaces the conditional laws exist, and the chain rule gives precisely the marginal KL plus the (P_O\)-averaged posterior KL in FJE3.3.

The conditional-information assertion can be checked by a further exact decomposition. Put (W=z_J). Under the reference, given (W), the output is independent of the remaining label and the conditional label law agrees with the actual one. Consequently

\[
D(P_{J,O}\|R_{J,O})
=I_P(J;O\mid W)
 +\mathbb E_{P_W}D(P_{O\mid W}\|R_{O\mid W}).
\]

This proves FJE3.4; the same argument works for the unsmoothed vertical endpoint measures. It does not bound (I(J;O)). The separated old-velocity example with an identical linear map has zero comparison KL while retaining almost \(\log M\) label information, so the candidate's warning is quantitatively valid.

## 4. Stable-clock integration and its precise scope

Splitting the mark integral at (q=A/L^2) gives exactly

\[
\int_0^\infty\min\{1,(L^2q/A)^2\}q^{-1-\alpha}\,dq
=(L^2/A)^\alpha
  \left(\frac1{2-\alpha}+\frac1\alpha\right).
\]

Both endpoints are integrable for the stated (0<\alpha<1\). For the full future covariance, the two separated intervals in TCG3 yield
\(A_h\ge c\min(U,V)\), where (U,V\) are independent positive stable increments over intervals of length comparable to (h\). Their Mellin–Laplace negative-moment formula proves \(\mathbb EA_h^{-\alpha}\le C/h\). This is a full-clock assertion; finite cutoffs of the future covariance can leave it singular.

The Palm calculation counts current marks while retaining this full future covariance and excluding the current mark from it. Its distribution is then independent of the inserted current mark. The expected sum of the local upper bounds over a physical interval of length (T\) is at most a constant times (T/h\), with clock normalization and derivative scales included in the constant. Current-mark cutoffs pass by monotone convergence. The argument needs an independently sampled Gaussian observation conditional on its covariance; it does not assert that a state-dependent physical future endpoint itself is such an observation.

No posterior gradient has been pulled outside an expectation. The uniform conditional endpoint bound is first applied at each covariance, after which its scalar upper bound is averaged. The remaining (1/h\) is genuinely nonintegrable at zero, and this calculation supplies no cross-scale cancellation.

## 5. Finite histories versus infinite-activity paths

At finite cutoff, a reference chain can be defined using the corresponding Gaussian endpoint transition from each source history. Conditional KL chain rule bounds a history of (N\) events by (N\log(L/l)\), or its expectation when the common clock is included. This endpoint-history statement is compatible with singular continuous Brownian interpolation path laws when diffusion coefficients differ.

The observation-refined comparisons use a separately specified Gaussian channel at each event. They do not by themselves define the transitions of one smoothed process and cannot be substituted into a path-entropy chain rule. FJE5 correctly preserves this distinction, the divergence of the unsmoothed event count, the missing absolute old-source information, and the unresolved connection to projected physical-time occupation.

MOST_FRAGILE_STEPS_RECONSTRUCTED: the Gaussian-mixture \(\chi^2\) identity and variance-reference correction; the conditional mutual-information decomposition with the old phase point retained; and current-mark-only Palm truncation with the full future stable covariance.

ISSUES: no material gap found under the frozen stated hypotheses. All conclusions remain auxiliary endpoint-channel estimates.
