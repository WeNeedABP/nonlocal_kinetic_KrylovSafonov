# Independent audit of the order-statistic receiving estimate

**Reviewed source.** OTR29 v1, Git blob 28004b5d430372115f827be856dee0fe159d54aa. Written reconstruction by /root/audit_receivers, 18 November 2026. [Order-statistic stopping and true receiving traces](../notes/receiver_order_statistic_stable_trace.md)

**Verdict.** The ordinary receiving law, the decay in (10), its near-unit Euler extension and the claimed uniformity in \(k\) check in the natural order-statistic range \(\lfloor k/2\rfloor+1\leq t_*\leq k\). The printed hypothesis \(t_*>k/2\) omits its upper endpoint constraint. If \(t_*>k\), the order \(q=k-t_*+1\) is nonpositive and the stop is undefined. The two choices used in the note both lie in the valid range. The exponentially small debit concerns positive-time receipts, with all time-zero failures included in the initial face.

## Actual statuses, stopping times and time atoms

Draw one independent threshold per copy, keeping it across all caps and independent of paths and the immutable bit. At a fixed cap the original paths and these thresholds are independent conditional on the single bit. The further conditioning that a tuple survives is implemented by a status indicator. The one-block supermartingale maximal inequality bounds its conditional failure probability by initial mean deficit divided by \(\eta\). A union over subsets of \(q\) conditional failures gives (1), including initial violations. Increasing the cap raises each pathwise feature, so at this same threshold each individual failure, and consequently its \(q\)-th order statistic, can only occur later.

For deterministic \(s>0\), the \(dt\) mark compensator and the countable union of annuli give \(\Pr_i(\Delta V_s\ne0)=0\). The stopped smooth deficit is continuous at \(s\) on the resulting event, including a continuous true box exit where its feature reaches zero. Conditional on the entire phase and feature path, a threshold first crossed at \(s\) must lie in \([M_{s-},M_s]\) for the running maximum of that deficit. At a continuous time this is a singleton, with zero mass under the independent uniform threshold. Thus the individual time law is atomless on \((0,H]\), allowing for a possible atom at zero and a surviving atom at infinity. Independent conditional copies almost surely have no common positive finite failure. All paths with \(q\) or more failures at zero are already removed.

For each positive-time tuple removal there is a unique failing block \(b\) and a unique set \(S\) of the \(q-1\) previously failed blocks. With \(g_i,b_i\) the two unnormalized conditional status densities and \(w_{i,S,j}\) as in the source, the receiving law under original bit \(i\) for this pattern is

\[
\pi_i\,\xi_i(ds,dy_b)\prod_{j\ne b}w_{i,S,j}(s,y_j)\,dy_j .
\]

To verify it, condition first on the complete path, threshold and independent receiving observation of block \(b\), fixing its failure time. Conditional on \(i\) the other blocks then have their ordinary unconditional-in-status laws at that time. Specifying their individual statuses produces the product above. Positive-time ties have zero mass even for a singular continuous failure-time distribution. Formula (2) uses the same conditioning at deterministic time with \(|S|<q\). Neither law assumes that surviving tuples have independent blocks.

## Stable decoder and denominator at a receiver

The one-block probability \(a_r\leq1/4\) ensures a uniform positive mass in one compact ball for each correct good subpopulation, by the original one-block phase moment. The lower SKR convolution profile on this ball and its density ceiling give \(w_{1-i,S',b}/g_i\leq C e^{Dz}(1+|y_b|)^M\), \(M=2(d+\sigma)\). One may take \(D=M(1+\sigma)\) after changing fixed multiplicative constants. This argument uses one-block masses. A joint surviving tuple mass could decrease exponentially with \(k\). Fix \(\theta\in(0,1/2]\) with \(M\theta<\min(1,\sigma)\). Sampling independent observation noise at the actual first failure and using the supremum phase moment gives (7) independent of \(k\), including overshoots.

The sharp modulus separates opposite good supports at the stated noise radius after the fixed-\(\alpha\) errors are paid. The tail bound \(p(z)\) therefore controls a mistake uniformly conditional on any good physical source, by the translation-invariant noise. Integrating on the two decoder cells and applying Hölder yields \(p(z)^\theta+p(z)^{1-\theta}\) for each good-good affinity. Upon choosing any \(t_*\) good indices by statuses before observing the noise, fewer than \(t_*-\lfloor k/2\rfloor\) mistakes among them ensure a strict majority of all \(k\) labels. A union bound on their independent observations proves (5). For a total surviving mass \(M_0\leq1\), binary Jensen gives \(M_0H_{\rm bin}(e/M_0)\leq e[1+\log(1/e)]\) for Bayes error \(e\). This upper function is increasing up to one and \(e\leq1/2\).

At a \((b,S)\) receipt, a term of the **ordinary surviving** density is \(\pi_i g_i(y_b)\prod_{j\ne b}w_{i,S,j}(s,y_j)\), by choosing that same \(S\) in (2). This is a pointwise lower bound on the correct denominator, including at receiving observations which are atypical for \(g_i\). The positive kernel gives positive \(g_i\). An empty failed-status factor has zero weight in the corresponding receipt. For odds \(x=P_{1-i}/P_i\), use \(\log(1+x)\leq C_\theta x^\theta\), then split \(P_{1-i}^\theta\) by subadditivity over the ordinary opposite patterns \(S'\). The other \(k-1\) integrations give exactly the affinities in (9). At least

\[
n=\max(0,(t_*-1)+(t_*-1)-(k-1))=\max(0,2t_*-k-1)
\]

indices are good on both sides. All remaining ordinary affinities are at most one because each status mass is at most one. At \(b\), (6)–(7) bound the receiving integral by \(C^\theta e^{D\theta z}\) times its uniformly bounded true moment. This is the distinction between the sharp ratio test at the receiving block and the ordinary good-good affinities at the other blocks.

## Constants, Euler tests and the rectangle

The bit factor for one pattern is \(\pi_i^{1-\theta}\pi_{1-i}^\theta\). The number of terms is at most \(2k\,2^{k-1}2^k\). The good-good constants contribute at most \(C_\theta^k\) after enlarging this fixed base. With the one-block moment cost, this proves \(k C_\theta^k\exp[-\theta(cn-D)z]\) for all the positive-time receiving mass. For \(t_*=\lceil3k/4\rceil\), \(n\geq k/2-1\). Take \(k_*\) so \(cn-D\geq ck/4\). Then choose \(z_*\) large enough to absorb \(\log k+k\log C_\theta\), using \(\log k\leq k\). The resulting \(c_*,k_*,z_*\) are independent of \(k,z,\alpha,j\) in the specified order and may depend on the fixed one-block data and \(\theta\). This proof also covers \(q=1,t_*=k\), for which \(n=k-1\).

For Brier the actual gradient is \((x/(1+x))^2\leq x^\theta\). For \(p\in[1-\theta,1]\), differentiation of the homogeneous power risk gives \(\beta_i=x^p(1-p+px)/(1+x)^{2p}\). At \(0\leq x\leq1\) this is at most \(x^p\leq x^\theta\). At \(x\geq1\) it is at most \(x^{1-p}\leq x^\theta\). These bounds hold with a constant independent of \(p\) in that range. The tested gradients are those of the entire ordinary surviving population \(P_i\), and the integrations are against the actual receiving measure.

The killed weak equation, band sign and weighted chain rule follow as in NST29, with the new order-statistic stop. Positive-time receiving mass is atomless, so the current posterior suffices on that part. At zero the initial faces use the actual removed subpopulation. For each fixed \(k\), the product of all-good terms gives a positive compact lower mass when needed for the finite-floor chain rule. BRC's explicit \(k\)-linear covariance bound still comes from its blockwise current. Integrating (10) in ordinary \(dh\) gives at most \(C e^{-(\sigma+c_*k)z_0}\) in the exponential regime. No comparison of the remaining covariance term and the two signed physical-time faces with a uniform coarse face is proved.

**Dependencies.** Checked NST29 v2 a0fbac212c45452d907074e56c23cd70ff49eb03, its full v1 reconstruction 036fceb321dfd6fe9583613cb1a30f297f9a0841 and v2 addendum 9b06d00837ef97e6fb7a3ce71d47c8c7761e4c5c. CPH28 203550292c339b52f4060eec2822bbe13cd2c620 and review 8b697f4a5c9392162acdbe430aafc23d4da3ca7b give the earlier factorization precedent. BRC28 ea7e5c9007b96aa5216c747a94e20e286222abe1 and review 91800df81c7a70cc0e01a22c98bc671728cacfcf give the surviving rectangle's physical current input.
