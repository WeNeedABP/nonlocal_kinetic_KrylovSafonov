# Independent audit of the linear two-minimizer auxiliary comparison

**SC-LDS30-A1, 18 November 2026.**
Auditor: /root/repository_identity.
Source audited: LDS30 v2, blob
\`8e0eee66b4c41121506040b40890c4be270a79b4\`,
intended source path
\`forecast_linear_auxiliary_stability_for_trimmed_taper.md\`.

**Verdict: NO_GAP_FOUND in the stated auxiliary claims.**
This is an audit of the ordinary-output comparison, its FQS dilation application, and the explicit augmentation derivative. It does not certify a comparison of full native receiving reserves or a resolution of the research target.

The auditor read LDS30 v1 completely, independently reconstructed its proof, requested the two clarifications below, and then fetched v2 and verified that both were incorporated. The supporting FQS30 and ETP30 sources were read completely.

## 1. Correct endpoint KKT signs

Assume \(a_1>a_0\). Since \(a_0\) cannot be the upper endpoint,
\[
 F_0'(a_0)-F_1'(\delta-a_0)\ge0.
\]
Since \(a_1\) cannot be the lower endpoint, the augmented derivative satisfies
\[
 F_0'(a_1)-F_1'(\delta-a_1)
 \le R_1'(\delta-a_1)-R_0'(a_1).
\]
These are exactly the signs used in LDS(6), including both possible endpoint cases. Monotonicity then makes the unaugmented derivative difference at \(a_1\) nonnegative.

Put \(d=a_1-a_0\), \(b_1=\delta-a_1\). The height fence gives \(s-h>0\). Thus, term by term,
\[
 F_1'(b_1+d)\ge
 \left(1+\frac d{b_1+h_-}\right)^{q-1}F_1'(b_1).
\]
Together with the KKT inequality at \(a_0\), this proves the Bernoulli lower bound for the derivative gap.

## 2. Both displacement regimes are valid

If \(d\le b_1+h_-\), the augmentation bound
\[
 R_1'(b_1)\le qR_1(b_1)/(b_1-h_+)
\]
and
\[
 (b_1+h_-)/(b_1-h_+)\le5/3
\]
give both \(dF_1'(b_1)\le C_qR_1(b_1)\) and \(d\Delta D\le C_qR_1(b_1)\).
Every derivative encountered along the displacement is bounded by \(F_0'(a_1)\), so the total absolute component change is at most \(2dF_0'(a_1)\). This gives the claimed linear bound.

If \(d>b_1+h_-\), every power argument at the old second-coordinate decision satisfies \(b_1+d-h<2d\). Therefore
\[
 dF_1'(b_1+d)\ge(q/2)F_1(b_1+d).
\]
Writing \(I\) for the increase in the first loss and \(J\) for the decrease in the second yields
\[
 I-J\ge(q/2-1)J,\qquad
 I+J\le\frac{q+2}{q-2}(I-J).
\]
The base excess is bounded by the optimized augmented excess \(Q\). This completes the long-displacement estimate with no smallness requirement on the augmentation multiplier.

There is no cancellation hidden in the absolute-value claim: for each fixed color and output, all individual own losses change with the same sign because they are nondecreasing in that color's decision coordinate. The integrated absolute individual change therefore equals the absolute change of the integrated component.

## 3. Small relative gradients and the zero-measure case

Under \(R_i'\le\rho F_i'\), \(\rho\le1\), the derivative gap is at most \(\rho F_1'(b_1)\). If this latter derivative is positive, the full power inequality implies
\[
 d/(b_1+h_-)\le(1+\rho)^{1/(q-1)}-1<1.
\]
Only the short-displacement case remains, and the same proof bounds the total base component change by the actual added loss \(R_{\rm act}\). Hence
\[
 R_{\rm act}\le Q\le C_qR_{\rm act}.
\]

In v1 the division by \(F_1'(b_1)\) was not separately qualified. Because zero measures are permitted, the displacement bound itself is false for arbitrary choices of minimizers when both base components vanish. The requested v2 correction handles this case explicitly: \(F_1'(b_1)=0\), together with KKT and the relative-gradient premise, forces the other base derivative to vanish. Strict positivity of every power argument then forces both base measures to be zero. Both augmentations are constant by the relative-gradient bound. The desired loss comparisons are immediate, with no displacement assertion. Thus the final theorem is unaffected.

## 4. PCM derivative bounds and fixed-scale scope

For \(s>0\), \(k\ge0\),
\[
 P_q(s,k)=s^q-(s-k)_+^q
\]
is nonnegative, nondecreasing, and convex for \(q>2\). The exact inequality
\[
 0\le \partial_sP_q(s,k)\le(q/s)P_q(s,k)
\]
follows by subtracting \((q/s)P_q\) from the derivative and simplifying; the result is nonpositive. Positive Pareto mixing, taper multiplication, actual-prior integration, and an arbitrary nonnegative multiplier preserve the bound.

The ratio to the unperturbed decision derivative is bounded by
\[
 \min(1,(q-1)\zeta C/s).
\]
Integrating against \(\chi\zeta^{-1-\chi}d\zeta\) gives the stated
\(C_{q,\chi}b(\kappa/(\epsilon-g))^\chi\) relative-gradient estimate on the genuinely stopped live law \(C\le\kappa\).

The second requested v2 correction explicitly fixes a structural \(\delta>0\) in Sections 5--7. This is necessary for the displayed \(Q\le Cb\,m_C^\chi\) estimate with a constant uniform in \(\alpha\). If \(\delta\) varies, the natural bound contains \(\delta^{-\chi}\). Version 2 now states that limitation.

For fixed \(\delta\), the fractional-clock estimate follows directly from
\[
 P_{\chi,N}(s,C)\le C_\chi C^\chi s^{q-\chi},
\]
Cauchy--Schwarz, \(2\chi\le1\), and the fixed raw taper moments. It is valid at the tested base optimizer without assuming any conditional output moment.

## 5. FQS dilation comparison and parameter bookkeeping

The FQS source uses \(b_A-1=c_{\rm profile}/\log A\). On the normalized observation region \(|Z|\le e^{A^2}\),
\[
 [\log(e+|Z|^2)]^{b_A-1}\le C
\]
with a fixed constant once the structural profile parameters are chosen. Thus the compatible logarithmic age score is bounded there.

Outside that region, the fast density and the fixed-power Student component have uniformly exponentially small tails in \(A^2\). The score grows at most by a fixed logarithmic power. Consequently every fixed score moment over the tail is \(O(e^{-cA^2})\). This argument is under the independent declared observation law, not under a posterior or a mark-weighted native law.

On the core, LDS(5) bounds the integrated absolute change of base losses by \(C_qQ\), and the added loss at the augmented optimizer is at most \(Q\). On the tail, fixed decision-independent raw-loss polynomials dominate both minimizing losses, including the taper factor, so independence of the observation noise supplies the stated tail error. This proves
\[
 |\mathrm{Dil}_b-\mathrm{Dil}_0|
 \le \frac{CQ}{r}+\frac{C(1+b)e^{-cA^2}}r.
\]
Under the relative-gradient premise, replace \(Q\) by \(C R_{\rm act}\).

For \(A=L^\theta\), \(L=\log(1/\alpha)\), \(1/2<\theta<1\), one has \(A=o(L)\) and \(A^2/L\to\infty\). Hence:
- \(\alpha^\eta e^{CA}\to0\) for every fixed \(\eta>0,C<\infty\);
- \(e^{-cA^2}\alpha^{-C_1}e^{C_2A}\to0\) for every fixed \(c>0,C_1,C_2\);
- the relative-gradient coefficient in LDS(29) tends to zero for fixed trimming exponent \(r_{\rm trim}<1\).

The actual phase fence yields \(h_-=O(\alpha L)=o(\epsilon)\) and \(g=\alpha A=o(\epsilon)\). The trimmed good-input loss is \(O(\epsilon^q)\) after the integrated taper moment. Its price therefore survives every fixed age factor \(e^{CA}\). The previously established ETP/FQS bad-input faces must still be retained with their declared parameter ordering. In particular, when bounding the augmented fine risk, one may use \(E_b\le E_0+Cb\,m_C^\chi\); it is unnecessary to multiply every base bad-input price by \(b\).

## 6. The new time derivative and the exact scope boundary

With \(r=T-t\) and \(b(r)=r^{-\nu}\),
\[
 \partial_t b(r)=\nu b(r)/r.
\]
At the augmented risk's actual minimizing decision, the envelope derivative therefore contributes exactly
\[
 +\nu R_{\rm act}(r)/r.
\]
There is no derivative of the optimizing decision. A sufficiently large fixed \(\nu\) can pay the stated dilation *difference*, and all parameter choices remain legal because its maximal size is only \(e^{CA}\).

This does not establish a signed comparison of full currents. The full receiving Fenchel reserves are evaluated at two different actual decisions, and the ordinary-output comparison does not transfer to a \(dK\)-weighted population. The source correctly retains the inverse-kernel difference, both native clock terms, true stopping secants, and the signed derivative of any later integrating weight as separate obligations.

Accordingly, this audit certifies the linear auxiliary stability lemma and the explicit dilation payment only. It does not certify the missing native receiving-reserve comparison or the unrestricted Hölder statement.

## 7. Frozen sources read

- LDS30 v1: \`d6c8e59ac874c35dc1526406b0093507b1a6d673\`.
- LDS30 v2, audited final version: \`8e0eee66b4c41121506040b40890c4be270a79b4\`.
- FQS30: \`39c3b06d8d93225dcef4cca9979c689f843f0c6a\`.
- ETP30: \`20486e40ead791c69f849ca896fa73d73ca697d1\`.

The two v2 changes are scope/degeneracy repairs, not changes to the nondegenerate fixed-\(\delta\) estimates.
