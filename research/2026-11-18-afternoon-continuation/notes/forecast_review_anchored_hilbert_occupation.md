# Independent audit of HBP30 v2

**18 November 2026. Source audited:** \`57031d3a3b7f1aea83aec39792d3c71b42963e1f\`,
\`notes/scalar_anchored_hilbert_feature_occupation.md\`.

**Verdict: NO_GAP_FOUND in the anchored Hilbert occupation theorem and
the stated coefficient-class separation.** The main theorem is an
actual-law occupation estimate; the strict HFC separation is explicitly
an almost-everywhere phase-kernel statement. A separate class-preserving
selector is needed for a Hölder deduction.

The review includes HAO v2
\`1ea2739e3064b519b0eebe5ff54d780806b3b267\`, including its added weak
chain-rule and moment-free convergence details. My earlier full HAO
audit is \`a526d5f015ca033bc5e0982604ee6aec52f1a927\`.

## 1. Convexity and why the anchor is necessary

For \(0\le\beta=2-\gamma\le1\), direct differentiation gives
\[
 D^2(p^{-\beta}\|Q\|^2)[(s,Z)]^2
 =2p^{-\beta}\|Z-\beta Qs/p\|^2
   +\beta(1-\beta)p^{-\beta-2}\|Q\|^2s^2.
\]
The source's convexity statement, including its Hilbert-valued form,
is correct.

The stated unanchored counterexample is valid for fixed gamma greater
than one. If \(A=0\), \(\|A'\|=1\), and \(v/u\to0\), the unanchored
Bregman divergence divided by \(u^\gamma\) tends to zero. It cannot
control \(\|A-A'\|^2\) from below uniformly. HBP does not use this
false unanchored estimate.

## 2. Exact finite anchored projection

The anchored functional is the restriction of the ambient perspective
under the LINEAR map \((p,Q)\mapsto(p,(Rp,Q))\), so its Bregman
divergence is exactly the corresponding ambient divergence.

With \(U=(R,A)=rV+W\), \(V=(R,A')\), and \(W\perp V\), the normalized
divergence is precisely the sum in (4). The scalar bracket is
nonnegative by joint convexity. Its displayed minimum formula is
correct for \(1<\gamma\le2\). Version 2 separately states the
gamma-one bracket \((r-1)^2\), avoiding a false extension of that
minimum formula to the endpoint.

The anchor gives \(W_0=R(1-r)\) and
\(\|V\|^2\le2R^2\). Hence
\[
 \|A-A'\|^2=(r-1)^2\|V\|^2+\|W\|^2
              \le3\|W\|^2.
\]
This proves the exact lower bound
\(B_{V_R}\ge u^\gamma\|A-A'\|^2/3\).
The constant is independent of the Hilbert dimension and uniform at
both displayed gamma endpoints. The upper potential bound
\(V_R(p,pA)\le2R^2p^\gamma\) is immediate.

## 3. The actual Hilbert bridge and its constants

Strong measurability, separability, and the bounded actual feature
give a Bochner-integrable vector coefficient measure. Its conditional
mean and every positive Gaussian smoothing stay in the radius-\(R\)
ball by conditional Jensen.

The finite Bregman estimate therefore yields (6). In the Gaussian
two-endpoint bridge, each of the two triangle-square terms has factor
two, and each endpoint variance is bounded by three times the same
perspective gap. The total coefficient twelve in (7) is correct.
The lower-rank Gaussian is legitimately handled fiberwise.

For the scalar actual effective row, deterministic \(q_0\) cancels
between endpoints, and
\[
 |\Delta A_{\rm row}|^2
    =|\langle b,\Delta A\rangle|^2
    \le B^2\|\Delta A\|^2.
\]
The original scalar row's ellipticity supplies the coercive stable
energy. The Hilbert feature enters only the upper bound on its
nonnegative debit; the original row is never projected onto a
finite-dimensional coefficient approximation.

The feature measure is fixed through the entire radial and
observation-age integral at each physical time and direction.
The same HAO telescope thus costs at most \(2R^2\) times the fine
entropy, giving the stated total budget proportional to \((BR)^2\).
No hidden Hilbert-dimension factor or coordinate summation appears.

## 4. Cascade and weak analytic passage

HAO's Gaussian-copy coefficient and amplitude weights depend on the
scalar coercive ellipticity and the physical dimensions, not on the
feature dimension. The anchored potential merely changes the
absorbable fine-face debit by the factor \((BR)^2\).
Choosing gamma close to one gives the asserted estimate.

I also checked the added analytic details in HAO v2 Section 9.
The cutoff \(\chi_R(M_{S-t}z)\) has exact material cancellation,
so its use does not introduce an unbounded velocity moment.
After this cancellation the remaining Gaussian and paired-jump
derivatives are uniformly approximated by their cutoff versions.
The bounded actual coefficient measures give polynomial Gaussian
derivative bounds in the inverse amplitude. Consequently the
horizon density is absolutely continuous in \(L^1\) on a positive
fine-age strip, and the bounded-range \(u^\gamma\) chain rule applies.

The terminal positive copy in a finite amplitude sum is explicitly
retained and tends to zero because its growth is only exponential
in the index while the weights decay quadratically in the exponent.
The same actual fine-face measures appear after the age telescope.
The approximate-identity limit uses only total mass one. These steps
do not require initial phase moments.

## 5. Strict separation from summable-coordinate boxes

The identity-table kernel in Section 6 has the stated factorization
\(a(z)=e_n\), \(b(r)=\varepsilon e_l\), with feature norm at most one
and profile norm at most epsilon. It is an admissible even kernel.

For an a.e. phase-kernel HFC factorization, the feature vectors belong
to the compact Hilbert cube
\[
 \{x:|x_j|\le\sqrt{c_j},\ \sum_jc_j<\infty\}.
\]
Finite-coordinate compactness and the uniform square tail prove this
compactness directly. Averaging the deterministic profile over each
positive-width radial band preserves its norm bound. Fubini and
countability allow phase points to be selected in every positive-
measure cell from one common full-measure set.

Subtracting the two band identities cancels every deterministic
baseline and gives
\(\langle B_n,A_n-A_m\rangle=\varepsilon\).
The resulting uniform separation of infinitely many \(A_n\) is
impossible in that compact cube. Version 2 correctly limits this
argument to phase-kernel factorizations; it does not infer the same
statement from a representation asserted only along an occupation
law that might never visit some cells.

## 6. Scope

The theorem covers a bounded Hilbert feature ball, a strictly larger
class than the summable-coordinate box in the precise sense above.
It remains a structural factorization hypothesis. The occupation
theorem does not assign every measurable even radial row such a
factorization, and it does not by itself resolve the unrestricted
classical Hölder target.
