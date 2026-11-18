# Independent audit of the signed fractional reference

**Reviewed source.** SFR29 v1, Git blob 89a1ee07736e984b9d80f422a64cb28bb9d42552. Independent reconstruction by /root/audit_receivers, 18 November 2026. [Signed fractional reference and the rare-color trace](../notes/receiver_signed_fractional_reference_and_true_trace.md)

**Verdict.** No gap found in (1)–(6) for the stated core, independent reference, positive-floor actual receiving laws and conditional frozen-observer inequality (4). The true odds bound is uniform as the tested exponent \(r\) increases to one. The separate structural clock and the original dominant receipt remain in the comparison.

## Fresh reference and actual receipts

Write \(p_i\) for the conservative conditional one-block output. Draw a fair auxiliary bit independently for each fresh reference block and then a full path from its chosen original conditional law. This realizes \(b=[(p_0+p_1)/2]^{\otimes k}\). The original order-statistic tuple retains its single fixed bit. The elementary domination \(w_i\leq p_i\leq2p_*\) applies to each status. Conditional independence before the original tuple stop then gives \(C_i\leq p_i^{\otimes k}\leq2^k b\). This proof uses the product core and per-block independent reference bits. The common hidden broad subset of COP29 is a different observation. COP's one-block separation and core decoder estimates are the transferable inputs here.

For the fixed cap \(R\alpha\), choose a constant \(c_R=e^{-a_R}\) with \(a_R\) greater than \(2R\) plus the structural modulus prefactor on the logarithmic scale. For small \(\alpha\) the sharp same-time modulus at this radius is less than \(1-2R\alpha\) with a strict margin at least \(c(R)\alpha\). The classical approximation is removed at fixed \(\alpha\). Two ordinary good supports of opposite colors therefore have a fixed separation, and the stated Gaussian or scaled exponential noise gives the indicated very fine error. The ensuing estimates also hold with the actual available error \(e(z)\) in place of that specific decay.

For the dominant color the Euler factor is \((1-\theta)(W_1/W_0)^\theta\). The pointwise bounds \(W_1\leq(2^k+1)b\) and \(W_0\geq\delta b\) give (1) on the actual received measure. For the rare color set \(r=1-\theta\). Subadditivity and \(W_1\geq\epsilon b\) bound its Euler test divided by \(\theta\) by \(\epsilon^{-r}[(C_0/b)^r+\delta^r]\). The crude first term integrates to at most \(2^{kr}|\xi_1|\).

For the fine option, split \(C_0^r\) into its ordinary opposite surviving product patterns. At the exceptional coordinate its ratio to \(p_*\) is at most two for every possible output of the true one-block failure. On each jointly good ordinary coordinate, \(g_1\leq2p_*\) gives the useful pointwise estimate
\[
g_1(g_0/p_*)^r\leq 2^r g_1^{1-r}g_0^r .
\]
On the decoder's color-zero region one can instead use \((g_0/p_*)^r\leq2^r\) and the wrong \(g_1\) mass \(\leq e\). On the complementary region, Hölder applied to the displayed estimate gives \(2^r e^r\) from the wrong \(g_0\) mass. These two bounds retain the claimed constant \(2^r(e+e^r)\), including the limit \(r=1\) directly. There are at least \(n\) such factors at every positive-time true order-statistic receipt. All other ordinary factors are at most \(2^r\), and the actual exceptional measure has mass at most one. Since \(e\leq1\), expansion over the finitely many patterns yields \(C_k[e(z)]^{rn}\). The constants are uniform for \(1/2\leq r\leq1\). Taking the smaller of the crude and fine estimates proves (2), including its explicit \(\epsilon^{-r}\delta^r|\xi_1|\) residual. A time-zero mass is included in the initial population. For \(\delta=0\), (1) needs its stated separate replacement. At \(r=1\) the odds test survives before multiplying by the vanishing factor \(\theta\).

## Signed differentiation and clock

Pointwise the new functional has integrand \((C_0+\delta b)^{1-\theta}[(C_1+\epsilon b)^\theta-(\epsilon b)^\theta]\). Its nonnegativity and the two subadditivity inequalities for exponents \(\theta,1-\theta\) prove (3). Differentiating at fixed populations gives the nonpositive \(\epsilon\) derivative in the source, since \(x^{\theta-1}\) decreases. Thus its explicit contribution along a decreasing \(\epsilon\) is nonnegative. At fixed positive floors the ratio bounds justify differentiation. An additional feature of this integrand is coordinatewise monotonicity in both \(C_i\) at fixed \(b,\delta,\epsilon\). If a nested selection raises both \(C_i\) while the conservative background is continuous, \(J\) has a favorable jump. Any mass-sensitive reformulation must still include the jump of its comparison mass. The proof in the source uses fixed caps to avoid this additional accounting.

Under (4), write \(h=T-s\), \(w=h^{-\Gamma}\epsilon^\theta\) and \(A=J+\epsilon^\theta B\). The favorable \(\epsilon\) term yields \(dJ\geq-(\Gamma/h)A\,ds-dD^A-\epsilon^\theta dB\). Multiplication by \(h^{-\Gamma}\), whose derivative is \(+\Gamma h^{-\Gamma-1}ds\), cancels the \(J\) portion and leaves precisely (5), with the residual \(-\Gamma wB\,ds/h\). The two functions \(A,B\) use the same actual dominant core and background. Formula (4) remains a premise about the compatible physical observer on the varying characteristic. An estimate shown only for a fixed scale does not identify an arbitrary graph trace.

By Hölder, \(B\leq (\int W_0)^{1-\theta}(\int b)^\theta\leq B_{\max}=(1+\delta)^{1-\theta}\). For continuous nonincreasing \(w\), Stieltjes integration by parts gives
\[
\int_{(s_0,s_1]} w\,dB = w_1B_1-w_0B_0+\int_{(s_0,s_1]} B\,d(-w)
\leq w_0(B_{\max}-B_0).
\]
This includes actual jumps of \(B\) with their signs. For \(\epsilon=\epsilon_*h^M\) and \(M\theta>\Gamma\), \(w=\epsilon_*^\theta h^{M\theta-\Gamma}\), and integration of \(\Gamma wB/h\) gives at most \(B_{\max}\Gamma(w_0-w_1)/(M\theta-\Gamma)\). This proves (6) and identifies the structural residual which persists even with the favorable explicit derivative.

Finally \(m=\int W_0\) changes by \(-d|\xi_0|\) on fixed caps, since the reference is conservative and the kernel preserves mass. Substituting \(B=\widehat B+m\) therefore adds \(+w\,d|\xi_0|\) on the right of (5), the stated mass credit with its correct sign. Its subtraction does not remove the original Euler receipt. The initial signed difference, small-\(\epsilon\) rare cost and intermediate scales still require the proposed separate comparison before the unrestricted target could follow.

**Dependencies.** OTR29 v2, 5780e52b21a7af809adce18deb7db5d09d29389e, review d5190ba9f2d942112d2587b01f9521da192aff58. COP29 v1, 79a1f876a21214cbf6e970004c5a769796c95c52, review b9d03c4af640a572f32b64609b6d6a80336d9e60. The conditional status and receipt measures are under the original bit. The independently simulated reference is an additional comparison population.
