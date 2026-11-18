# SC-MNO30-A1 — Independent review of the compensated two-oscillator snapshot

**18 November 2026. Verdict: NO_GAP_FOUND in the stated auxiliary snapshot scope.**

Reviewed source: MNO30 v1, blob `f829a1083cbd88952fd6c35e2e6d4f5fc8a480b2`,
`notes/scalar_materially_nonincreasing_opposite_oscillation_obstruction.md`.
The reviewer read the complete frozen source, reconstructed its coefficient,
and checked its use of FOS30 v2 `351964023851c6467663191f91c52c91f5a537a5`.
The reviewer authored FOS's embedding and had independently checked MNO's
periodic coefficient before receiving the frozen note. This is a written
mathematical review, not formal verification.

## 1. Complete current and the actual clock

With \(f_i=a_i\cos-|a_i|\), \(Y_i=G\alpha-c\alpha f_i\),
and the common original row \(k^*=\lambda\), the material jet is
\(TY_i=c\alpha L_\lambda f_i\). MND therefore changes the logarithmic
material derivative to \(|L_\lambda f_i|\), while leaving every
\(\Delta_w f_i\) unchanged.

The exact enlarged clock is
\[
 \dot K_i^\downarrow/(c\alpha)
      =L_{q_i}f_i+|L_\lambda f_i|.
\]
For the ideal sign selector,
\((q_i-\lambda)\delta_w^2f_i\ge(\lambda/2)|\delta_w^2f_i|\);
hence the original clock and its enlargement are nonnegative.
Adding this complete clock to the actual receiving current cancels
the true logarithmic tangent and gives exactly
\[
 \sum_i\omega_i\left[
       \int L_{q_i}(g_iC_i)\,dm+
       \int g_iC_i|L_\lambda f_i|\,dm\right].
\]
The absolute value is correctly outside the complete original mark
integral. It has not been replaced by an integral of absolute increments.

For the smooth finite-alpha selector, the lost sign estimate is
\(O(\alpha^2)\) before height normalization, as in FOS/OHE.
The common deterministic source subtraction in the stated barrier
construction pays this error. It contributes \(O(\alpha)\) after
division by \(c\alpha\), and does not alter the limiting coefficient.

## 2. Independent coefficient reconstruction

Writing \(q=1-p\), the first harmonics of the two actual sender weights are
\[
 B_0:\ a_0+p(a_1-a_0)e^{-s},\qquad
 B_1:\ a_1-q(a_1-a_0)e^{-s}.
\]
Both constant terms are \(1-q|a_0|-p|a_1|+O(a^2)\).
The two Gaussian convolutions each contribute \(e^{-s/2}\), so the
combined factor is \(e^{-s}\), with the convention that \(s\) is the
Gaussian variance.

For any first harmonic \(d_i\cos\),
\[
 \int L_{q_i}(d_i\cos)\,dm
      =(\Lambda c_\sigma/\pi)d_i\operatorname{sgn}(a_i).
\]
The material contribution is
\(2\lambda c_\sigma|a_i|/\pi+O(a^2)\).
Substituting \(a_0=-\eta a,\ a_1=a\) gives exactly
\[
 \frac{c_\sigma a}{\pi}
 \left[(\Lambda+2\lambda)(p+q\eta)
      -2\Lambda pq(1+\eta)e^{-s}\right]+O(a^2).
\]
For the declared fixed constants the bracket is
\(4.635-6.06e^{-s}\le-0.819\) on the entire stated age band.
The \(O(a^2)\) remainder is uniform in that compact band and integrable
over every stable mark by paired \(C^2\) control near zero and boundedness
at infinity. Thus the strict negative margin is rigorous for sufficiently
small fixed \(a\).

The small positive \(\eta\) is fixed before alpha. The source correctly
does not pass continuously through the different selector at \(\eta=0\).

## 3. Common field, Euclidean priors, barrier and seed

The two plateau formulas in source (13) give precisely the two declared
own heights and satisfy \(Y_0+Y_1=1\) globally. Every velocity receiver
stays on its original spatial plateau. Thus the same actual edges also
use one common folded phase height and one tag-independent folded row.
The constant original comparison row \(\lambda\) is legal everywhere.

FOS's homogenization proof applies to any two fixed positive smooth
periodic velocity profiles. Replacing its constant majority profile by
\(e^{f_0}\) preserves all uniform positivity, global output-ratio bounds,
two rescaled derivatives, and actual Gaussian backprojection estimates.
The slow Student/barrier envelope is unchanged.

The inequality
\(\big||u+v|-|u|\big|\le|v|\) correctly controls the barrier correction
inside the MND absolute material term. Its integrated cost is
\(O(Z_\kappa)\), whereas the oscillatory current is
\(Z_\kappa\kappa^\sigma\). All true receiving tails have the same integrable
dominator as FOS; there is no omitted large-mark complement.

The actual common rare-seed convolution preserves the global likelihood
ratio, and the fixed-parameter \(C^2\) convergence plus the full-mark
dominator gives the asserted native-current convergence. The fresh
Poisson production is nonnegative and RSD's accumulated signed seed
term tends to zero separately. No infinite Gaussian current is subtracted.

## 4. Scope retained

This disproves a universal instantaneous moderate-risk coercivity
statement based only on the listed snapshot and compensated-record
properties. It does not disprove MND's signed full-current comparison,
whose hypotheses include the actual physical-time experiment and every
gate. The histories in this counter-calibration are initialized at the
snapshot. No full-future sharp solution, authorized initial ensemble,
or exact prescribed anchor contact is constructed.

The physical-time integrated premise in OMC30 therefore remains open.
