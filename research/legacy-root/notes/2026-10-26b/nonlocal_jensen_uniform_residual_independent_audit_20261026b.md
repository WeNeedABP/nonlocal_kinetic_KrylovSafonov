# Independent audit of the uniform nonlocal Jensen residual

Audited complete source: nonlocal_jensen_uniform_residual_20261026b.md, Git
9c63ba6f8b53bc2c04584a7c1f2e65d29cfbdc38.

Verdict: **NO_GAP_FOUND** in the compact-uniform residual convergence, the explicit rate for the whole-velocity envelope family, or the stated limitation to a one-sided approximation interface.

Provenance and correction: this reviewer authored SNR and independently reconstructed the new Jensen estimate after assignment_coupling proposed it. The reviewer also independently verified the three-scale strengthening for the general SNR hypotheses. The sentence in frozen SNR6 claiming that the positive residual need not vanish in \(L^\infty\) was false. JSR explicitly corrects it. The positive \(L^p\) theorem and Hessian-measure \(L^1\) argument in SNR remain valid; previous audits must be read with this correction to the negative scope claim.

## AJR1. Exact algebra and integrability

For
\[
 F(a)=\Lambda a-(\Lambda-\lambda)a_+,
\]
the defect is exactly
\[
 F(\mathbb Ea)-\mathbb EF(a)
 =(\Lambda-\lambda)\{\mathbb E a_+-(\mathbb Ea)_+\}\ge0.
\]
Its bound by \((\Lambda-\lambda)\mathbb E a_+\) is valid even when negative second differences are arbitrarily large.

The almost-everywhere supersolution inequality and local absolute integrability of the nonlocal operator follow from SNR2/SNR4. In particular the required Fubini interchange is justified: the compactly supported mollifier is bounded, and the integral of absolute second differences against the stable kernel is finite over each compact base neighborhood. This also makes the convolution of the operator finite at each mollified center. No value of the original operator at a singular cusp is used.

Convolving the almost-everywhere inequality is therefore legitimate. The transport commutator is
\[
 TU_\delta-(TW)*\rho_\delta
 =\int\eta_v\cdot\nabla_xW(z-\eta)\rho_\delta(\eta)\,d\eta,
\]
with the displayed positive sign and bound \(L_K\delta\). Hence only the nonnegative Jensen defect needs to be controlled.

## AJR2. Uniform convergence under the general SNR assumptions

For sufficiently small \(w\), semiconcavity gives the uniform upper bound
\(\delta_w^2W(z-\eta)\le C_K|w|^2\). It bounds the Jensen defect, rather than its separate negative terms, by \(C|w|^2\).

For \(r\le|w|\le R\), local Lipschitz continuity on the enlarged compact receiving set gives
\[
 |a_\eta-a_0|\le4L_R\delta,
\]
and the positive-part map yields the stated defect bound \(8(\Lambda-\lambda)L_R\delta\). Boundedness gives the large-increment bound \(4(\Lambda-\lambda)\|W\|_\infty\).

Integrating these three bounds gives the source's expression
\[
 C_1r^{2-\sigma}
 +C_2(2-\sigma)L_R\delta r^{-\sigma}
 +C_3(2-\sigma)\|W\|_\infty R^{-\sigma}.
\]
For each fixed \(\sigma\in(0,2)\), the prescribed successive choices of \(r,R,\delta\) make it uniformly small on the compact base set. Thus the qualitative \(L^\infty\) residual convergence holds for general bounded continuous locally semiconcave \(W\); a global velocity Lipschitz constant is not needed.

## AJR3. Explicit rate and envelope constants

If the bounds are uniform over the whole velocity space, the defect is at most
\[
 (\Lambda-\lambda)\min\{C_{\rm sc}|w|^2,8L\delta\}.
\]
Splitting the radial integral at \(r=(D/C)^{1/2}\) gives
\[
 \frac{2-\sigma}{2}\int_0^\infty
 \min\{Cr^2,D\}r^{-1-\sigma}\,dr
 =\frac1{\sigma}C^{\sigma/2}D^{1-\sigma/2}.
\]
This verifies the coefficient \(|S^{d-1}|(\Lambda-\lambda)/\sigma\) in JSR1.3, including the limiting zero cases \(C=0\) or \(D=0\).

For the group inf-convolution, write its near-minimizing shift as
\[
 a=y_t-t,\quad c=y_v-v,\quad b=y_x-x-tc.
\]
All three are uniformly bounded and strictly within the allowed shift set. Derivatives of the squared cost depend on these variables and bounded \(t\), not absolute \(v\). Fixed-endpoint comparisons therefore give local Lipschitz and semiconcavity bounds uniform in velocity. Boundedness handles larger base displacements; the uniform upper velocity Hessian bound integrates along complete velocity lines. This supplies the quantitative hypotheses for each fixed envelope parameter, even with bounded Borel original exterior data.

## AJR4. Corrected consequence and limits

A bounded stopping horizon now pays the positive approximation error by its supremum norm. A separate \(L^p\) occupation estimate is therefore unnecessary for this smoothing step. This is a real strengthening of the earlier interface.

The estimate remains one-sided and fixed-order. It does not create classical two-sided Isaacs approximants or prove a nonlocal hitting theorem. Its rate is not uniform near two. In particular, requiring
\(\delta^{(2-\sigma)/2}\le\eta\) forces
\(\delta^{2-\sigma}\le\eta^2\). Thus only that small fraction of normalized second-moment mass lies below the smoothing scale; a simultaneous local-Hessian replacement cannot be inferred merely from the small residual. This observation limits that additional argument, not the proved fixed-order convergence.

The full target remains unresolved outside the separately established near-local band.

