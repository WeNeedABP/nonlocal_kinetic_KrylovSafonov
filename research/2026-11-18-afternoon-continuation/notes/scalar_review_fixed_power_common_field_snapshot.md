# Independent review of FOS30 v2

**18 November 2026. Reviewer: /root/repository_identity.**
Authoritative source: `351964023851c6467663191f91c52c91f5a537a5`,
`notes/communication_fixed_power_common_field_native_snapshot.md`.
Earlier source `5db1b33ba77d3181483182c9fbe9000881f5bea4` was read completely before reviewing the two added v2 corollaries.

**Verdict: NO_GAP_FOUND in the stated finite Euclidean snapshot counter-calibration.**
This is not a full-future solution, an evolved CPB/OHE population, an exact sharp-anchor realization, or a counterexample to the authoritative target. The true physical-time moderate-risk premise remains open.

## 1. Periodic coefficient and actual clock

The periodic generator convention is consistent:
\(L_\sigma\cos=-c_\sigma\cos\),
\(A_{\cos}=2c_\sigma|\cos|\), and its circle average is \(4c_\sigma/\pi\).
For \(q_1=m_0+(\Lambda/2)\operatorname{sgn}(\delta^2 f)\) and the actual extremal comparison row
\(k^*=m_0+((\Lambda-\lambda)/2)\operatorname{sgn}(\delta^2 f)\),
\[
 L_{q_1}f-L_{k^*}f=\lambda A_f/4.
\]
With \(Y_1=(c\alpha/p)(a-f)+G\alpha\), the selected-law clock is
\(\lambda c\alpha A_f/(4p)\), exactly the source's (7).
It cancels the corresponding tangent contribution in (8), leaving
\(p\int L_{q_1}B-\int B L_{k^*}f\).
Replacing the extremal comparison row by \(m_0\) would change this calculation.

At fixed \(p\), expansion of the two Gaussian convolutions gives
\[
 B=1-a+\frac ap[1-(1-p)e^{-p\tau}]\cos+O_{C^2}(a^2).
\]
The first-order coefficient in the full current is
\[
 \frac a4[\lambda-\Lambda(1-p)e^{-p\tau}]
                         \int A_{\cos}.
\]
The full-mark \(O(a^2)\) remainder follows from its \(C^2\) bound at small marks and its supremum at large marks. For \(p=1/4,\lambda=1,\Lambda=4,\tau\le1\), the first-order coefficient has a fixed strictly negative margin. The majority current integrates to zero because its row and weight are constant on its own plateau.

## 2. Global field, true receivers, and the material jet

The two smooth periodic masks are supported strictly inside disjoint flat spatial regions. Velocity marks leave \(x\) unchanged, so EVERY true receiver stays in its sender's plateau, including arbitrarily large marks.

For sufficiently small alpha at fixed \(\kappa\), the stated range of \(W\) holds. Its Lipschitz constant can be bounded by \(C(\epsilon^{-1}+\kappa+1)\). Interpolation of that bound with oscillation \(1-2G_\kappa\alpha\) proves the global alpha-Hölder upper modulus when \(G_\kappa\ge1+\log L_\kappa\). The smallness condition on alpha is allowed to depend on the already fixed \(\kappa\). This is an upper modulus, not exact two-anchor saturation.

The smooth sign-selector error is bounded by
\(C\alpha^2\int \min(w^2,1)|w|^{-1-\sigma}dw\).
On the minority plateau its exact clock is nonnegative and differs from the ideal \(\lambda A_W/4\) by at most that amount. The free-flight-coordinate construction realizes the prescribed bounded MATERIAL derivative at one time. It does not assert the comparison equation or upper modulus on a positive future strip.

## 3. Uniform all-output homogenization

The positive envelope
\(h=\rho e^{-B/(c\alpha)}\)
has bounded logarithmic derivatives through every fixed order. The TLB barrier has fixed exponent \(0<\beta<\min(1,\sigma)\), so its derivatives required here are globally bounded after division by alpha.

At ages in \([1,2]\), the Gaussian covariance and its inverse-shear transform are uniformly comparable to \(\kappa^{-2}I\). Conditional on the velocity-noise coordinate, the remaining spatial variance is likewise comparable to \(\kappa^{-2}\). A bounded periodic primitive of \(A_i-1\) gives a relative homogenization error \(C\epsilon\kappa\). The relative assertion is justified by the positive envelope: its log-Lipschitz bound compares the conditional envelope throughout a Gaussian fluctuation to its value at the conditional center. The conditional mean may depend on the velocity coordinate; the bound is uniform in that mean.

Replacing \(h(z+\xi)\) by \(h(z)\) costs \(O(\kappa^{-1})\) uniformly over the whole output space because
\[
 |h(z+\xi)/h(z)-1|\le e^{C|\xi|}-1.
\]
The remaining marginal velocity convolution is exactly the periodic \(P_{p\tau}\) expression.

For one or two rescaled physical-velocity derivatives, place derivatives on the Gaussian kernel. The same argument uses fixed Gaussian score moments, including the one additional score from the periodic-primitive integration. Multiplying each physical derivative by \(\kappa^{-1}\) keeps those moments uniformly bounded. Since the periodic leading profiles have fixed positive lower bounds, quotient differentiation and Gaussian backprojection preserve the stated global boundedness and rescaled derivative convergence of \(b_i,C_i\).

Thus this is not only a compact-output limit, and no unbounded Gaussian first variation is hidden in the tails.

## 4. Full stable marks, barrier terms, and ordered limits

Formula (26) agrees with (27): the term
\(-gC\,L_q\log g\) in the jump-tangent expression cancels with the \(L_q\log g\) part of the source-free height clock, leaving \(gC\,T\log g\).

After \(w=z/\kappa\), paired small-mark Taylor terms are bounded by \(Cz^2\). For large rescaled marks, every plateau receiver satisfies \(g_i(z_w)\le Z_\kappa\), and \(C_i\) is globally bounded. The oscillatory log-height increment is bounded; the barrier increment is bounded by \(C|z|^\beta\) after rescaling. Hence (28) is a genuine dominating function on the COMPLETE real mark line.

The ordinary material barrier term need not have a pointwise absolute \(O(\alpha)\) bound. The source correctly uses its weighted integral:
\(|TB|/\alpha\le C(1+R^\beta)\), integrable against the decaying envelope. This contributes \(O(Z_\kappa)\), negligible relative to \(Z_\kappa\kappa^\sigma\).

At each fixed \(\kappa\), alpha tends to zero to recover the smooth-selector limit; then \(\kappa\) grows. Uniformity over the compact age band follows from the displayed Gaussian and full-mark domination. The risk normalization \(Z_\kappa{\cal H}\) is retained. Because \(Z_\kappa\) loses only a power of \(\kappa\), taking \(\kappa\) polynomial in \(X\) places the whole negative-current band above an exponentially small low-risk threshold.

## 5. Added actual-seed extension

The global ratio bound is preserved exactly by the SAME positive seed convolution. At each fixed \(\kappa\), global relative first and second derivative bounds for the Gaussian profiles are also preserved by this convolution. Consequently the optimized \(b_i^\zeta\) and backprojections \(C_i^\zeta\) have bounds uniform in sufficiently small \(\zeta\).

The actual first-moment seed estimate gives convergence to zero uniformly in the compact age band. This supplies local \(C^2\) convergence of the profiles and backprojections. Uniform full-mark domination from Section 4, together with the finite actual sender measures, justifies convergence of the complete native currents. One need not claim uniform convergence of likelihood ratios over infinitely remote outputs.

The actual fresh auxiliary Poisson copy is nonnegative; accumulated signed seed transport is paid separately by RSD at each fixed \(\kappa\). Therefore it cannot reverse the strict snapshot negativity for sufficiently small declared seed amplitude. No new seed law is selected.

## 6. Added common folded-row corollary

This corollary was independently identified during the present audit and incorporated by the author into v2.

On the actual tag-0 plateau \(W<1/4\) for every velocity; on the tag-1 plateau \(W>3/4\). Since all velocity receivers stay on their own plateau,
\[
 H_{\rm fold}=Y_i,\qquad
 \delta_w^2H_{\rm fold}=\delta_w^2Y_i
\]
at every used sending edge. The same equality holds for the material trace.
Thus the single CPB selector
\[
 q_{\rm fold}
 =m_0-\frac\Lambda2\psi\!\left(
        \delta_w^2H_{\rm fold}/[\alpha^2\min(w^2,1)]\right)
\]
agrees with the actual rows used in the calculation. Its original fold remainder vanishes on these used edges, and its clock is exactly the computed own-height clock there. The shared exponential folded weight also agrees with each used own weight.

Hence even a common phase row and common folded phase weight do not repair the instantaneous arbitrary-prior assertion. The example still lacks evolved populations, the whole future equation, and exact sharp-anchor contact. Those chronology and source hypotheses are not tested by this snapshot construction.
