# Whole-note audit: finite added resets and near-extremal energy

CANDIDATE_VERSION: `finite_reset_extremal_control_20261025b.md`, final reviewed Git blob `5e7d758ef83ce3e1565f6b862e2028f02dd31c29`, SHA-256 `d1e46c7ae72edfe2cf05a591ba76062a8c379e0dcce386901e92bae94c08543d`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate whole-note review by `/root/extremal_profiles/audit_profile_numerics`. The entire initial candidate at blob `36fc23e0767b1774e9f20afe44e41261baa93864` was read and reconstructed. The reviewer requested that the added jump density be predictable/pre-jump, rather than merely adapted. The author made this clarification, explicitly included the exit jump through the predictable stopped integrand, and corrected a compensator typographical error, producing reviewed version `806980a2e0f86a0d28551f3396bd82ac5ea7f2f2`. The reviewer then reconstructed the new-law Dynkin justification below; the author inserted that argument explicitly. Removing only this final inserted paragraph exactly recovers the preceding reviewed Git blob, so no estimates changed. The complete argument and final insertion have been checked. The reviewer previously audited the complete ESO interface and read its LTB dependency. Only this audit file was written by the reviewer; this is not formal verification.

VERDICT: **NO_GAP_FOUND** in FRE1–FRE4 for the repaired, stated actual-law and finite-reset scope. The new law's energy is obtained from its own bounded-test martingale identities, not by an unjustified second-moment transfer of the energy.

## 1. Predictable likelihood, infinite activity and stopping

Use the stopped predictable ratio \(a_s(w)=1_{\{s\le\tau\}}j_s(w)/K_s(w)\), with zero value where needed. For any stopping time \(\tau\), the process \(1_{\{s\le\tau\}}\) is predictable; it includes a jump occurring at the exit time. The assumptions give, pathwise,

\[
\int a_sK_s\,dw\le J_0,
\qquad \int a_s^2K_s\,dw\le AJ_0.
\]

Since \(0\le\log(1+a)\le a\), the expected sum of the nonnegative logarithmic jump contributions through (T\) is at most (J_0T\). The sum is therefore finite almost surely, even when the original jump activity is infinite. Its compensating integral is finite as well. The displayed likelihood is the stochastic exponential of \(\int a(\mathcal N-K\,dw\,ds)\), and is strictly positive; indeed it is at least \(e^{-J_0T}\).

For finite mark truncations or localizations, the product formula gives the (R^2\) drift
\(R_-^2\int a^2K\,dw\). Grönwall yields the uniform bound \(\mathbb ER^2\le e^{AJ_0T}\). This supplies uniform integrability, a mean-one martingale limit, and the same second-moment bound for the complete stopped likelihood. Thus (dQ=R_TdP\) is a probability change of law.

Under this change, the jump compensator before stopping is \((1+a)K=K+j\). This can be checked directly against predictable tests using \(R_s=(1+a_s(w))R_{s-}\) at a jump. After stopping the likelihood is constant. Although the canonical compensated semimartingale drift changes by the appropriate truncation integral, its net change in the bounded-test generator is exactly the **uncompensated** finite operator (J\). No symmetry of (j\) is required.

For the explicit approximants, interlacing a rate-(J_0\) clock and thinning/sampling from (j/J_0\) gives the same type of actual finite perturbation. The likelihood construction already supplies a particular stopped law even without a separate uniqueness assertion. It does not remove the original small jumps.

The common pathwise stopping rule is essential. Bounds on its source set and the valid bounded receiving representative transfer from (P\) to (Q\) by path absolute continuity. This also preserves the relevant null-occupation statements; no arbitrary-stopping terminal density theorem is inserted.

## 2. Transfer only the bounded gaps

For (0\le H\le1\), Cauchy–Schwarz gives

\[
\mathbb E_QH\le(\mathbb E_PR_T^2)^{1/2}
 (\mathbb E_PH^2)^{1/2}
\le C_L\sqrt{\mathbb E_PH},
\qquad C_L=e^{AJ_0T/2}.
\]

ESO's stopped Dynkin bounds under (P\) therefore give (7)–(8), with \(\delta=\min\{1,C_L\sqrt{\varepsilon+\eta T}\}\), at every (r\wedge\tau\). The bound also controls occupations because, by nonnegativity, an unstopped deficit multiplied by \(1_{\{r<\tau\}}\) is bounded in expectation by its stopped counterpart. Its time integral costs at most (T\delta\).

This does not bound \(\mathbb E_Q\int\Gamma f\) by Cauchy–Schwarz: no second moment of that energy has been established or used.

## 3. The reset drift budget and Dynkin under the new law

For a high start, positivity of (j\) gives \((Jf)^+\le J_0(1-f)\), so its integrated expectation is at most (J_0T\delta\). Under (Q\), the drift of (f\) is (b+Jf\). Signed Dynkin gives

\[
\mathbb E_Q\int(Jf)^-
\le\mathbb E_Q\int(Jf)^+
 +f_0-\mathbb E_Qf_\tau+\eta T
\le J_0T\delta+\delta+\eta T.
\]

For a low start use \((Jf)^-\le J_0f\), then solve the same signed identity for the positive part. Both cases give exactly

\[
\mathbb E_Q\int_0^\tau|Jf|\,ds
\le(2J_0T+1)\delta+\eta T.
\]

The use of Dynkin under (Q\) can be justified without presupposing the energy estimate. The change-of-law covariation of the (f\)-martingale with the likelihood contributes \(\int\Delta f\,aK=Jf\), absolutely bounded by (J_0\). Hence the stopped process (f-f_0-\int(b+Jf)\) is a bounded local martingale on the finite horizon and therefore a true martingale. Localize the squared-test identity; its energy is nonnegative and its other terms are bounded/integrable. Monotone convergence for the energy and bounded convergence for the remaining terms justify the integrated square identity and prove finiteness under (Q\). Alternatively the explicit finite-interlacing construction supplies the same localized formulas. This is the relevant closure of the new-law interface.

## 4. Energy constants and projected common mass

The square identity under (Q\) contains \(2f(b+Jf)+\Gamma_Qf\). Inserting the drift budget gives, for the high start,

\[
\mathbb E_Q\int\Gamma_Qf
\le2\varepsilon+4\eta T+(4J_0T+2)\delta,
\]

and, for the low start,

\[
\mathbb E_Q\int\Gamma_Qf
\le4\eta T+(4J_0T+3)\delta.
\]

These are exactly (11)–(12). Their sum is at most \(2\varepsilon+8\eta T+(8J_0T+5)\delta\). The favorable one-sided estimate would not follow for an arbitrary signed deletion of jumps.

Let \(K_*=\lambda(R+r)^{-d-\sigma}|B_r|\) denote ESO's fiber comparison constant, using the common lower bound. Since (K+j\ge K\), this constant remains valid. The two squared gap occupations cost at most (2T\delta\). Repeating ESO's variance and completion-of-square calculation yields the explicit sufficient bound

\[
\|\nu_+^Q\wedge\nu_-^Q\|
\le \frac{8\varepsilon+32\eta T}{K_*}
 +\left(\frac{32J_0T+20}{K_*}+8T\right)\delta.
\]

It has precisely (13)'s claimed form. No density assumption on the projected measures is needed, and separate reference/reset laws for the two starts are allowed with common constants.

## 5. Concrete reset and remaining scope

For the uniform receiving-ball reset, \(\int j=\rho\) and \(|w|\le R+r\) on its support before stopping. Lower ellipticity therefore gives
\(j/K\le\rho(R+r)^{d+\sigma}/(\lambda|B_r|)\), as asserted. The selected reset destination is fresh uniform velocity; position remains unchanged. The added kernel can be asymmetric, so the modified law is an auxiliary law whose solution drift is paid explicitly by (Jf\).

All limiting near-extremum statements keep (A,J_0,T\) fixed. Sending a reset rate to infinity together with the solution gap would require controlling the exponentially growing (C_L\), which this note does not claim. The full residual jump process remains present. Neither this finite likelihood nor velocity resetting establishes positive projected spatial overlap, a common position, or the target's oscillation reduction.

ISSUES: the initial merely-adapted wording was repaired to predictable pre-jump evaluation, with the exit jump explicitly retained. No remaining material gap found in the final frozen candidate. The conclusion remains conditional on the ESO actual-law/bounded-receiving interface and on a separately proved positive overlap premise.
