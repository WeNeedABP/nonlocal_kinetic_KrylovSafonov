# Independent audit of the raw TSC source-cohort decoder

Date: 2026-11-09. Auditor: /root/scalar_endpoint.

CANDIDATE: notes/raw_tsc_cohort_decoder_and_copy_current_gate.md (RTC).
CANDIDATE_VERSION: 63823e2abd360d50e506a018ab3124928fd72626.
VERDICT: **NO_GAP_FOUND in the physical actual-law decoder estimates RTC1--19 and the stated limits of their copied-current use.**

This is written independent algebraic and law/interface scrutiny, not formal verification. It does not prove a copied fidelity estimate, a current upper bound, a common occupation component, or the exact target.

## 1. Sources and actual scope reviewed

The entire RTC candidate was read. Its ten listed supporting blobs were retrieved at the pinned base, hash-verified before exact local materialization, and read completely: AHB 1f03dfed40ed048469ae409ca9921d6bc36be82c; its audit d5e87e80f1a2c0b74929e5175cf22cc0c9cd4bf4; TSC 1e1aabb824239c92006303a1ae982093520012d7; MRP 24bf43568433987c8b6f000bae1ca60d227d8b25; OLU dff516979027fa63cb85d0d789f7e5fd17514f06; LAF b97bed3a45f1e921baa195ee582024fc0d9a3177; its audit 5735d99e8dfff61a37b265b52ceca7fecffb3658; WRC 388afd56a6bba168e8c9702e777c782fc053dc0e; OAL 530a226f46ec24772b35c84ff53b5ed40071585d; and RSC b3e36907824075263398e3104cde262d2a70e309.

The new conditional-curvature and decoder calculation is reconstructed below. The copied-current statement was compared with the exact RSC/WRC conclusions and their displayed hypotheses; this audit does not re-prove the entire earlier spatial-current realization or all of CST's dependencies.

## 2. The Q/P distinction and the positive conditional deficit

TSC constructs a NEW actual predictable even row in the fixed interval
\(\lambda/2\le k^Q\le\Lambda+\lambda/2\).
Its retained immutable initial tag is part of the filtration. The raw tagged deficit is a supermartingale with the continuous increasing compensator \(A\), and
\(dA\ge(\lambda/4)W\,dt\).
RTC uses this decomposition on \(Q\). It does not import the uncorrected raw martingale assertion on \(P\), nor a state-only Markov coefficient.

The polynomial correction \(q=(1+|x|^2+|v|^2)^{\beta_0/4}\) dominates the two-anchor overshoot when alpha is sufficiently small relative to the fixed \(\beta_0\). Its growth exponent is \(\beta_0/2<\sigma\); the full stable tail is integrable. Direct differentiation gives \(|v\cdot\nabla_xq|\le Cq\), and the even paired collision split gives \(|Lq|\le Cq\) for the actual predictable row.

Adding its ordinary smooth-test semimartingale to the already supplied TSC decomposition proves RTC4 by conditional optional sampling. The extra nonnegative limiting drift in \(A\) is favorable and is retained. True postjump exits enter \(D\ge0\); no arbitrary off-contact value of a rough source is evaluated. The stated moment margin pays the localization removal. This yields RTC5 on the same law.

## 3. The delicate source-to-cohort curvature step

Fresh thinning marks existing physical jumps. A source with constant total rate \(\kappa\), even if its mark distribution depends on the prehistory or tag, has the compensator used in RTC6--7. The physical row and its evenness are unchanged. A noneven marked source is never declared a separately drift-free physical driver.

The receiver birth value is nonnegative, so replacing its density by the fixed even dominating bump is a legitimate upper bound. Even pairing then gives, at the actual incoming source,
\[
 \int g(w)D(v+w)\,dw
 \le D(v)+C W(v)+C\alpha q(v).
\]
All three terms are paid by RTC5 and the actual Lyapunov moment. Thus the normalized integral of TRUE postsource birth deficits is \(O(\alpha)\). The argument pays no unproved curvature at the postsource birth itself.

After a genuine source stop, apply the conditional inequality to its actual future. For exponential ages, the product with \(e^{-(t-s)/h}\) leaves both the terminal deficit and the damping deficit with favorable nonnegative signs. It gives
\[
 c_0\mathbb E\!\left[\int_s^T h^{-1}e^{-(t-s)/h}W_t\,dt
                 \,\middle|\,\mathcal F_s\right]
 \le D_s/h+C_T\alpha q(Z_s).
\]
For uniform ages, integrate the conditional cumulative curvature budget to \(s+h\) and divide by \(h\). Summing normalized actual births proves the real cost \(C_T\alpha(1+h^{-1})\). The seed contributes only the old curvature budget. This reconstructs RTC8--9 without a terminal count correlation or a future-dependent compensator.

Constant source rate in the filtration containing \(I\) also verifies the exact population mass and each tag mass, including the seed.

## 4. Tail, receiver cutoff, and the o(h) diagonal

Compact initial velocity support gives the weak-critical old-law maximal tail \(C_TR^{-\sigma}\): split at \(R/2\), use the large-jump count and the small-jump quadratic maximal inequality, with no annular drift because the full row is even.

At a source birth, the prevelocity uses this old-law tail, the source increment is bounded, and the conditional postbirth increment has the same bound with its elapsed time factor. Integrating the probability age kernel gives RTC10 uniformly in \(h\). This is a source-history estimate, not Holder's inequality applied to an age-weight moment. The compact-initial-law premise is essential to the stated exponent.

The clipped own deficit is bounded by \(D\) at EVERY receiver. The full even polynomial receiver average is therefore at most \(D+CW+C\alpha q\); its infinite tail remains present. For \(|v|\le R\), averaging over \(B_R\) costs exactly \(R^\sigma\): its volume cancels the \(R^d\) part of the lower receiver density. The raw complementary gap is one. No OEG logarithmic-gap factor belongs in this law.

Consequently
\[
 e_{\alpha,h,R}\le C_T(R^\sigma\alpha/h+R^{-\sigma}).
\]
With \(R^\sigma=(h/\alpha)^{1/2}\) and \(h=\alpha^\theta\), \(0<\theta<1/3\), this gives
\[
 e_{\alpha,h,R}/h\le C_T\alpha^{(1-3\theta)/2}\longrightarrow0.
\]
The receiver radius grows after the fixed-alpha raw law has been constructed globally. The source's own mark radius and rate remain fixed; no uniform reset-radius limit is smuggled into this estimate.

## 5. Physical information and the copied limitation

RTC18 follows by the total variation bound of a signed difference by the sum of the two positive decoder errors. For any tagged physical measure, the Bayes quadratic risk is at most the error of this binary decoder. Exact equality of the tag masses then proves RTC19 without assuming spatial Lebesgue densities.

Neither fact controls the cohort posterior in an old-law-weighted refit on a set where the cohort mass is tiny. The explicit seed comparison is only \(e^{-t/h}\) for exponential ages and degenerates after age \(h\) for the uniform seed. RTC correctly keeps OAL's stronger componentwise comparison as an additional interface.

The raw spatial modulus gives only exponentially small guaranteed separation of fixed near-zero and near-one decoder levels. A polynomial copy scale does not preserve that decoder merely from RTC17. The conflict identified in Section 6 is exactly the displayed one in WRC9: its direct copied estimate needs \(hS/n\to\infty\), whereas the stated current-transfer diagonal has \(h=\tau^M\) and \(S=\log(1/\tau)\), so \(hS\to0\).

RSC retains all rectangle faces. For fixed completed reset radius, its first-order source/current identity is valid on the same type of actual law. At \(\sigma>1\), its legal subsequent velocity-tail removal isolates
\(\int w(-\partial_\tau E)\), which is nonnegative by the independent-copy information contraction. RTC does not erase or reverse that term. For \(\sigma\le1\), the unproved physical first-moment removal is also correctly retained.

## Disposition

The physical common RAW decoder with error \(o(h)\) is supported on the actual TSC law under the stated initialization and source-mark premises. Its conditional-curvature payment is explicit and its law differs from the original MRP martingale law. The copied-information/current comparison and spatial communication remain open. No correction to the reviewed RTC bytes is required by this audit.
