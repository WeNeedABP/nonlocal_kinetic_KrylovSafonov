# Independent review of critical cap derivatives at every stable order

**Frozen item.** MCP29 v1, Git blob `64e64ba848e38e2af1224cb56ace6887cf34c5c1`, in `notes/native_critical_cap_gradient_all_orders.md`. I checked the earlier CCP29 and CLG29 sources `30dd8df2a37c231b4a4395b34cb16c663e88316f` and `0f639642ef4130d5db6204811dd22e250d8ee8e4`, and the frozen reviews `db4e75515b79007f3a92fda206438745fa676676` and `b4881b50b65643874aefa840c22c916f22a140c4`.

**Verdict.** The true nested cap estimate (1), the posterior estimates (5)–(7) and the pre-deletion bound (8) hold for all \(0<\sigma<2\) under the stated observer, positivity and finiteness hypotheses. The claimed *single exact count* corollary immediately after (1) needs a corrected logarithmic envelope. The issue affects that separately stated corollary and an extension to nonnested latent arrays, not the physical cap application.

## Earliest invalid step in the single-count statement

The unnormalized exact-count laws \(K_n\) have masses \(e^{-\mu}\mu^n/n!\), where \(0<\mu<\infty\) is the fixed total counted intensity. Thus
\[
 \frac{\int K_{n+4}}{\int K_n}
  =\mu^4\,\frac{n!}{(n+4)!}.
\]
With respect to the probability \(K_n/\int K_n\), the expectation of \(K_{n+4}/K_n\) is at most this number, whether or not \(K_{n+4}\) has additional support. For example at least half this probability has ratio at most \(2\mu^4 n!/(n+4)!\). On such outputs the literal single-count bracket \(1+\log(n+4)+\log^2(2+L_*)+\log(K_{n+4}/K_n)\) is negative for all sufficiently large \(n\), with \(\mu,L_*\) fixed. An exterior constant cannot fix its fractional power.

The actual moment envelope from (5)–(7) has \(C(n+4)^4\exp(C\log^2(2+L_*))\,K_{n+4}/K_n\) *inside* its logarithm. Keeping \(1+\log_+\) of this entire expression, or bounding it by \(C[1+\log(n+4)+\log^2(2+L_*)+\log_+(K_{n+4}/K_n)]\), gives a valid count-kernel result. The simplification to the v1 bracket with fixed unit coefficients is justified for nested caps since \(Y_{q+4}\ge Y_q\) there. A common positive convolution maintains this property. Completely independent, nonnested input arrays would need the same positive-part qualification.

## Integration by parts in independent compact packets

At level \(j\), counts in each time bin have mean \(\lambda_a b_j\), \(b_j=2^{j\sigma}\). A positive-probability core has \(\zeta\ge\zeta_*>0\); its count itself is Poisson. Chernoff bounds there and on the full upper counts give \(P(H_j\ne1)\le C e^{-c b_j}\). Hence the first exact success \(J_*\) is finite almost surely. The cutoff in the *integer count* is constant under amplitude differentiation. The soft cutoff vanishes before either \(S_a\) denominator can approach zero. Weighted mean times remain in two separated bins.

For a unit prescribed endpoint direction \(e\), the definitions give exactly \(\sum_{a,l}L_{u_l} V_l=H_j e\). At nonzero derivatives \(\nabla_{v_l}\bar u_a=(u_l-\bar u_a)\nabla\zeta_l/S_a\), hence \(O(2^j/b_j)\); the same bound holds for \(\nabla_{v_l}H_j\) and the derivatives of \(b^{(a)}\). Differentiating \(\zeta_l/S_a\) costs at most \(C2^j/b_j\) per packet, with \(N_a\le C b_j\) on the relevant region. Also \(\sum_l|V_l|\le C\) and \(|\nabla\log\rho_j|\le C2^j\) on the fixed scaled support of \(\zeta_l\). This proves (3), with no sign-definite field or differentiation of an event boundary required. Each \(V_l\) vanishes outside a compact core where the differentiated amplitude density is smooth and positive.

The factors \(W_j=\prod_{k<j}(1-H_k)\) do not depend on the level-\(j\) amplitudes. The soft telescoping sum equals one by the first exact success. Conditional on counts, times and all other bank coordinates, integrate each amplitude divergence against its own density. The resulting signed score is bounded by \(\sum_{j\le J_*}C2^j\le C'2^{J_*}\). One may first use a finite telescoping sum: its unintegrated remainder against a bounded smooth derivative goes to zero, and the integrated scores are dominated by the integrable \(2^{J_*}\) using the unconditional bad-level bound. For \(m\) derivatives, use \(m\) separately thinned banks and one reserved local-mean bank. Earlier scores are functions of their respective banks alone, so no score derivative or repeated integration through an amplitude cutoff appears; the bound is \(C_m2^{\sum J_d}\). For each prescribed order the same original uncounted noise can be split by independent thinning with smaller rates, so the physical observer is unchanged even though its proof decomposition and constants depend on \(m\). The CLG fixed-cutoff densities also contain a structural scaled compact core on which to take the needed smooth subbanks.

## Conditional bad-level estimate

Remove one full level of one derivative bank, keeping the reserved local-mean smoothing and the true exact outer count \(n\), and call the resulting subdensity \(f_n\). Its removed centered displacement \(W\) and count data are independent of \(f_n\). An unrestricted duplicate \(W'\) restores the exact law. Its variance is \(O(2^{-j(2-\sigma)})\), giving \(P(|W'|\le1)\ge c\) uniformly for large \(j\); finitely many low levels are covered by the positive empty-bin probability. The actual four counted insertion has a lower density throughout \(B_2(w)\). Convolution with the duplicate therefore has the same lower bound, up to a constant, on \(B_1(w)\). Comparing the local mean of \(f_n(y-w)\) with this piece gives (5); the precise total Poisson count factor is \((n+4)!/n!\le(n+4)^4\). This step restores the unconditioned level *before* comparing with the genuine \(K_{n+4}\).

For the actual bad removed level one needs the entire displacement, without imposing \(|W|\le1\) there. Its bounded packet amplitudes give \(|W|\le C N\), \(N\) Poisson of mean \(Cb_j\). For any fixed \(C'\), \(\exp[C'\log^2(2+CN)]\le C_\varepsilon e^{\varepsilon N}\). Cauchy–Schwarz with \(P(B_j)\le C e^{-cb_j}\) and \(Ee^{2\varepsilon N}=\exp[Cb_j(e^{2\varepsilon}-1)]\) leaves \(C e^{-c'b_j}\) for sufficiently small \(\varepsilon\). Separating the \(L_*\) term in the squared logarithm proves (6) for the actual bad-event endpoint sublaw. Since \(J_*=l\ge1\) implies \(B_{l-1}\), summing with \(e^{\tau 2^{l\sigma}}\) is finite for \(\tau<c'2^{-\sigma}\). At \(l=0\) the zero-shift insertion pays \(K_n\). Convolve with each \(y_{q-n}\) and use the identical latent cap \((q+4)-(n+4)=q-n\) to prove (7).

Under posterior conditioning the derivative banks can be dependent. AM–GM and convexity nevertheless give
\[
 e^{\tau 2^{\sigma\sum J_d/m}}\le
 \frac1m\sum_{d=1}^m e^{\tau 2^{\sigma J_d}}.
\]
Integrate the resulting tail as in CLG to obtain the \(m/\sigma\) exponent for the relative density derivative. The independent local-mean bank supplies smooth versions in moving normalized phase variables. Continuity upgrades the distributional estimate throughout their positive set, with a common dominating measure on the unmoved coordinates. The derivative product rule gives the same order for \(\log Y_q\).

## Actual inner clock and cap sum

At \(q\ge5\) with \(Y_{q-4}>0\), the two bounded CCP shifts majorize the cap gaps along the compact physical translation segment by \(C A_q^*\). The Euclidean length of \((w_*,w_*)\) is \(\sqrt2\eta\), still within a fixed bounded-shift constant. Pair only the undeleted even terms at the same original sender. Their lower bound is \(-C x\,\min(1,\eta^2(A_q^*)^{2/\sigma})\) after sign pairing, with the constant part from the original directed minimization. The split at \((A_q^*)^{-1/\sigma}\) is symmetric; integration in \(r^{-1-\sigma}dr\) costs \(C A_q^*\), and \(d\nu(w)=h^{-1}d\nu(w_*)\). This gives (8) per moving physical axis. The \(q-4\) to \(q+8\) logarithms telescope over consecutive caps with the same \(x\), weight and observer, subject to their actual boundary integrals and with the explicit ordinary clock terms included. The true negative receiving term and possible further receipts remain to be paid in their physical form.
