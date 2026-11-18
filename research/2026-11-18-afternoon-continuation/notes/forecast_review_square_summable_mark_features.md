# Independent audit of HFC30

**18 November 2026. Source audited:** \`414ffc9af85e6a1f03b28ddd1b952ac7396e8d79\`,
\`notes/scalar_square_summable_mark_features_occupation.md\`.

**Verdict: NO_GAP_FOUND in the countable-feature occupation theorem and
the stated full-feature-box Hölder deduction.** The latter uses the
separately audited CB2–CB7/NB2 bridge, exactly as HMC does. The budget
\(KC_f\) is an additional structural hypothesis; arbitrary bounded
increment-even rows do not have a known uniform such budget.

Sources checked in this audit: HFC as above; HAO
\`0cb62d1a2a6a0c079fcea5fadec94d11fc82d9a1\`, independently audited in
\`a526d5f015ca033bc5e0982604ee6aec52f1a927\`; HMC
\`184e39a61669320a86be09b4da6d97b60743d16f\`, whose new interfaces are
audited in \`1fc0b93f86debc0bd1619e03637b545c5db8c263\` and whose
inherited closure dependencies are audited in
\`dc7644932478307983e07eba1381471a9106ad39\`.

## 1. Exact convergence and the receiving-endpoint inequality

Weighted Cauchy–Schwarz gives
\[
 \sum_{j>N}|b_ja_j|
 \le
 \left(\sum_{j>N}|b_j|^2/c_j\right)^{1/2}
 \left(\sum_{j>N}c_j\right)^{1/2}
 \le\sqrt K\left(\sum_{j>N}c_j\right)^{1/2}.
\]
This is a uniform absolute tail bound for every permitted actual
feature value. Thus the row series is measurable/predictable and
conditional expectation and Gaussian convolution pass through it.

At fixed physical time, the observed feature \(A_j\) is the conditional
mean of the SAME actual feature measure at every observation age.
The deterministic baseline cancels between receiving endpoints.
A second weighted Cauchy–Schwarz gives exactly
\[
 |\Delta A_{\rm row}|^2
       \le K\sum_jc_j|\Delta A_j|^2.
\]
It is an inequality for the actual effective row, not an approximation
of the process by a different feature law.

The original ellipticity hypothesis remains the premise used for
the negative stable entropy term. The deterministic baseline itself
need not be elliptic in the occupation-only statement. It is bounded
because the full actual row is bounded and the feature sum is bounded.

## 2. The positive feature shift is essential and sufficient

The individual feature may be negative or zero. Applying HAO's
one-sided global perspective lower bound directly to such a feature
would be unjustified: its positive ratio interval was used in that
bound. HFC explicitly avoids this by replacing \(A_j\) with
\(F_j=2+A_j\in[1,3]\).

The shifted feature has exactly the same endpoint differences.
Its positive coefficient measure is \(2\mu+\mu^{a_j}\), with ratio
in \([1,3]\) before and after Gaussian smoothing. Therefore the
full HAO Bregman bridge and fixed-feature age telescope apply with
uniform constants. Its integrated perspective satisfies
\(V(p,pF_j)\le9p^\gamma\).

The native endpoint debit is nonnegative, so Tonelli applies to
the countable feature sum and the angular integral. The total
coefficient is exactly \(KC_f\). No factor equal to the number of
features occurs, and no feature derivative is introduced.

## 3. Fine-face absorption and initial laws

The actual Gaussian-copy estimate uses only the original lower
ellipticity bound and the fixed stable order. Its amplitude weights
are therefore unchanged. Each shifted-feature telescope ends at
the same fine-face density as in HAO. The total new right side is
\[
 C(\gamma-1)KC_f
        \sum_n w_n\theta_n^{-\sigma/2}E_\gamma(p_n).
\]
The same super-exponential amplitude sum reduces this to a constant
times the existing fine face. Choosing gamma close to one as a
function of the displayed structural budget absorbs it.

The actual row is still bounded, so HAO's absolute convergence of
the entropy derivative and infinite Gaussian cascade continues to
hold. The countable feature expansion is used only for a nonnegative
upper bound on the debit. There is no illicit differentiation of
the infinite feature series.

The initial Gaussian face depends only on the probability mass and
its covariance. Consequently no additional moment or initial-density
assumption enters this extension.

## 4. Full-feature-box selector and uniform tail continuity

The stronger envelope
\[
 \lambda+\sum_j|b_j|\le q_0
                  \le\Lambda-\sum_j|b_j|
\]
makes every independent feature sign choice admissible.
The tested generator series is absolutely convergent because
\[
 \sum_j|b_j|\le\sqrt{KC_f}.
\]
Hence minimization is attained by
\(a_j=-\operatorname{sign}J_{j,\omega}G\), with the stated choice
at equality, and its value is the baseline generator minus the
sum of absolute tested feature integrals.

Continuity in phase is justified also for the infinite selector sum,
not only term by term. On each classical comparison compact,
\[
 \sum_{j>N}\int|J_{j,\omega}G|\,d\omega
 \le C\sqrt K\left(\sum_{j>N}c_j\right)^{1/2}
       \sup_{z\in K'}\int|\delta_w^2G(z)|\,\nu(dw).
\]
The last quantity is finite in the declared classical domain and
the tail tends uniformly to zero. Thus the infimum is a uniform
limit of phase-continuous functions. The fixed-good-time Fubini
argument from HMC leaves only a deterministic null set of times,
which every Dynkin time integral ignores.

Restoring lambda below eta replaces the baseline there by lambda
and all feature profiles there by zero. The feature budget and
the full-box envelope both persist. The resulting row has the
explicit finite-proposal construction, with the same small-increment
comparison error as HMC. Kinetic scaling and deterministic time
reversal preserve the budget.

These are exactly the new interfaces needed by the separately
reviewed growth, covering, and exterior-tail bridge.

## 5. Examples and the scope boundary

For disjoint radial shells and amplitudes \(\varepsilon_j\), the
choice \(c_j=\varepsilon_j^2\) gives \(K=1\) and
\(C_f=\sum_j\varepsilon_j^2\), exactly as stated.
For geometric shells and amplitudes proportional to \(1/j\),
the displayed Lévy-weighted quadratic-action sum diverges even
though this feature budget is finite. This comparison is correct
and does not claim the absence of every alternative inherited
factorization.

Conversely, fixed-amplitude independent shells do not have the
displayed summable budget. The proof does not let gamma or its
constant remain uniform as that budget diverges. Thus the result
does not contradict the inherited unrestricted full-phase
occupation obstructions and does not resolve the unrestricted
kinetic Hölder target.
