# Audit of the all-order scalar gauged-flux receiver theorem

Date: 2026-11-09 UTC. Auditor: /root/scalar_endpoint.
Candidate: ../notes/all_order_scalar_gauged_flux_receivers.md,
frozen blob dd9b3202636301eabad8732fd430dab4d4c6c083 (AGF).

Verdict: **NO_GAP_FOUND in the stated auxiliary scalar scope.**

This is a post-freeze reconstruction of the complete note. Before it was frozen I discussed the outer component's derivative scales, weighted-mark exponents, and the need to retain gauge noninvariance and the receiving complement. I did not supply the outer-annulus constant-gauge proposal. That limited prior contribution is disclosed; the conclusions below follow from a fresh check of the frozen formulas.

## 1. Inputs and scope checked

I read the full AGF candidate, EAS 82d96c4214e4f1670b56d9ffdcda025aee382d0f, its paired_trace audit, RAE 03a7b6bf2967a41c6b9ab457accb72270e640022, and RAE's matching audit bdd659bc6a7b3ad941431c8d823dae4a52dbe956. The frozen FLS 817f3d4f519649256f097195eefc1ded52737b12, FBC d9cb6f9af96966330d863a87a00cc414aae1ad03 and FAR db7602eb027fb385a6367eb568d494b47da9d89e are my own preceding notes and were checked at their explicit scopes. GSB cfb435dc4e0f691e35cec53661e0001c5776df42, SLC 6f839e31065f19a7f1d23f904088410ed41dde6e and the RTC/LHP source interfaces had been read in full. For the unbounded aggregate marks in AGF I separately reconstructed the LHP local-moment extension in Section 7 below.

The claim is scalar, all \(0<\sigma<2\), and uses an arbitrary actual predictable increment-even row in its original structural interval. The globally defined renormalized flux is signed. Its specified receiving localization is positive. The normalized current estimate is for a revealed annulus at literal birth. Neither positive-age propagation, a hidden-mixture estimate, a local kinetic diffusion, nor the unrestricted target is claimed.

## 2. The outer reference is finite and the full operator is unchanged

For a single original annulus, differentiation gives
\[
 B_a'(r)=-{\rm sign}(r)
        \int_{\max(a/2,|r|)}^a k(q)q^{-1-\sigma}dq
                         \quad(0<|r|<a).
\]
The derivative is continuous at \(a/2\) and at \(a\). Its jump at zero is
\(-2\int_{a/2}^a k(q)q^{-1-\sigma}dq\), exactly the central atom in AGF2. Its magnitude and the global Lipschitz constant have the stated \(a^{-\sigma}\) scale.

The reference \(B_a(-u)\) is finite for every \(u\), since only an annulus bounded away from zero is used. This avoids the atomic logarithmic-reference defect that RAE explicitly avoids by an averaged reference at order one. There is no contradiction with that earlier warning.

For \(|v|\le2M\), Lipschitz continuity bounds
\[
 |B_a(v-u)-B_a(-u)|\le2C_1Ma^{-\sigma}.
\]
Both terms are zero when \(|u|>a+2M\), so the same bound includes \(\chi_a(u)\). Adding \(4C_1Ma^{-\sigma}\chi_a\) proves both sides of AGF4. This establishes positivity only on the stated receiving interval.

For any fixed compact receiving interval, the outer terms are bounded absolutely by \(C(|v|+M)a^{-\sigma}\), uniformly in the incoming history. Their geometric sum converges for EVERY \(\sigma>0\). The inner flux has globally finite velocity mass of order \(M^{2-\sigma}\); integrating it against a finite incoming measure therefore gives a locally finite measure even if that incoming measure has velocity atoms.

Each added or subtracted outer gauge is constant in receiving velocity, so it vanishes against a compact test's second derivative. The finite-annulus Taylor identity has the original paired normalization: \(\int_{-q}^{q}(q-|r|)dr=q^2\). Inner small-mark limits are paid by \(\int_0^M q^{1-\sigma}dq<\infty\), and outer generator remainders are uniformly \(O(R^{-\sigma}\|\phi\|_\infty)\). This reconstructs AGF6 for the FULL original generator, with no omitted tail or point-evaluation singularity.

## 3. Positive mass scales, background and exact sum

The inner mass scale is \(n_a=a^{2-\sigma}\). The outer gauged kernel has height \(O(Ma^{-\sigma})\) on a receiving interval of length \(O(M)\), so its mass scale is \(n_a=M^2a^{-\sigma}\). The two geometric series in AGF7 converge and have total \(M^{2-\sigma}Z_\sigma\).

Each normalized component is bounded by a structural multiple of its stated background: for inner annuli this is the increment density \(p_{a^\sigma}(v-u)\); for outer annuli it is \(\chi_a(u)r_M(v)\). The latter lower comparison follows from the reset background itself. One common \(C_0\) therefore makes every incoming mass at most one.

The product \(q_j/n_j=(M^{2-\sigma}Z_\sigma)^{-1}\) is independent of the annulus. Positive summation of the localized components gives exactly AGF9. The backgrounds are part of the actual birth density and are explicitly retained.

For the outer reset mass, summing the geometric weights \(q_j\asymp2^{-j\sigma}\) over \(a_j+2M\ge|u|\) gives
\[
 \chi_M(u)\asymp \min\{1,(M/(M+|u|))^\sigma\}.
\]
The finite compact regime is absorbed by the structural comparison constants. The uncut inner background is necessary for the same-prior stable-convolution comparison and is indeed left uncut.

## 4. Receiving derivatives and the normalized birth current

For an outer annulus, division by \(n_a=M^2a^{-\sigma}\) gives
\[
 |B_a'|/n_a\le C/M^2,\qquad
 (B_a'')_{\rm reg}/n_a\le C/(M^2a)\le C/M^3.
\]
The gauge has no receiving derivatives before multiplication by \(\psi_M\). Its cutoff derivatives contribute at most \(C/M^2\) and \(C/M^3\) as well, since its size on the cutoff support is \(O(Ma^{-\sigma})\). The central delta coefficient after normalization is \(O(M^{-2})\psi_M(u)\). This is precisely AGF11 as an inequality of measures.

No derivative of the incoming indicator \(\chi_a(u)\) or of the incoming measurable row occurs. They are held fixed while differentiating the receiver. No endpoint delta has been omitted at \(|v-u|=a/2\) or \(a\).

For \(\epsilon=\tau^{1/\sigma}\le M\), the reset density is at least \(c/M\) on the \(\epsilon\)-neighborhood of every incoming \(u\) in the support of \(\psi_M\). The copy's first relative score gives the lower comparison
\[
 P_{i,j}\ge c(\epsilon/M)
       \int\psi_M(u)g_\tau(o-z)\,\mu_i(dz).
\]
Thus the central atom costs at most \(C/(M\epsilon)P_{i,j}\) after copying; the regular part costs \(CM^{-2}P_{i,j}\) and is smaller. The first relative score is \(C/M\). At larger copy scale, the derivatives can instead fall on the fixed independent copy.

The EAS quotient calculation therefore applies with scale \(M\) to every outer component, in all three order ranges. Inner cutoff derivatives cost no more than the original EAS scales because \(a\le M\). This proves AGF12.

For the inner group, componentwise comparison uses the SAME incoming prior, with stable convolution time \(a_j^\sigma\). The reference risks are nondecreasing in that time, whereas the EAS upper function \(B_\sigma(a,\tau)\) is nonincreasing in \(a\). The opposite-monotonicity covariance estimate is applied to the normalized inner weights. For the outer group, the common scale-\(M\) bound is enough even if incoming tag fractions vary or an entire group has zero mass.

Both group numerators are bounded by their group risk times their respective upper function. Dividing by the total risk and then integrating yields AGF13. The small-bin geometric weights have finite mean absolute index; hence the logarithmic scale costs are summable. Absent-tag bins contribute zero. No positive lower Bayes-risk bound is assumed.

## 5. The actual source and the strict Lp threshold

The GSB gamma source with \(0<a_0<\min(1,2-\sigma)\) has near-origin density \(M^{-a_0}|w|^{a_0-1}\) and stable outer tail. Its domination by \(CM^\sigma\nu\) gives a genuine channel at rate \(\kappa_M=c_*M^{-\sigma}\). The sharper \(a_0=2-\sigma\) lies in \((0,1)\) only when \(\sigma>1\), exactly the optional range stated in AGF.

For an inner bin, the largest mark ratio on \(|w|\le M\) is at \(|w|\asymp a_j\), with size
\[
                     (a_j/M)^{2-\sigma-a_0}\le1.
\]
On \(|w|>M\) its ratio is \(O((a_j/M)^2)\). Thus the weighted mark \(H_j=q_jh_j/\Gamma_M\) is bounded, and its \(p\)-th moment is at most \(Cq_j\). The roots sum.

For an outer bin, polynomial-tail moderation gives
\[
 r_M(u+w)\le C(1+|u|/M)^{1+\sigma}r_M(w)
                                  \le C(1+|u|/M)^{1+\sigma}\Gamma_M(w).
\]
Its incoming support has \(|u|\le a+2M\). Raising the ratio to \(p-1\), and integrating the remaining probability density, gives the factor \((a/M)^{(1+\sigma)(p-1)}\). Multiplying by \(q_j^p\asymp(M/a)^{p\sigma}\) leaves exactly
\[
                       (a/M)^{p-1-\sigma}.
\]
The root sum converges under \(p<1+\sigma\). In particular \(p=2\) is allowed precisely in the displayed strict range \(\sigma>1\). This improvement over FLS does not contradict FLS's \(L^2\) calibration, because the underlying positive flux has changed by a nontrivial constant gauge.

The affine weights in AGF17 have negative compensator at most \(\int f\), so their stated floor is pathwise. The order-\(p\) compensated-jump estimate applied to the TRUE weighted marks proves AGF18 after summing the roots. There is no use of independent source futures or a bounded-count shortcut for an unbounded mark. Conditional expectation given the initial tag is preserved by the same martingale argument.

The source in each immutable bin retains the true incoming rate-weighted partner. Its tag masses and its \((X,I,J)\) projection match the true birth, so SLC's square and all four signed-current faces apply. This is an immutable-bin affine construction; it is not the later refreshed-bin multiplicative construction RBP.

## 6. The native deficit exponent is obtained from the original off-contact rows

The inner part is the ordinary finite segment source, enlarged only by an even stable-tail translation background. Its integrated receiving deficit is paid by the incoming deficit, the FULL original raw absolute curvature, and the original Lyapunov correction.

For the outer part, the entire positive localized gauged contribution is dominated by \(C\chi_M(u)r_M(v_{\rm rec})\). The preceding tail ratio loses \((1+|u|/M)^{1+\sigma}\), while \(\chi_M\) pays the power \(\sigma\). On \(|u|\le K\), this gives the FINITE even increment majorant \(C_M(1+K)r_M(w)\), exactly AGF19. Enlarging to this positive majorant is legitimate for the nonnegative corrected own deficit. Its even pairing produces \(C_{T,M}\alpha K\), with the full raw curvature and range correction retained.

For \(|u|>K\), the clipped error is at most one and the source mass is \(O_M(|u|^{-\sigma})\). Hence
\[
 \mathbb E[1_{\{|V|>K\}}|V|^{-\sigma}]
   \le K^{-\sigma}\mathbb P(|V|>K)
   \le C_TK^{-2\sigma}.
\]
The reset's sub-\(\sigma\) moment and the incoming Lyapunov bound pay the remaining \(O(\alpha)\) correction. No receiving point is claimed to be a proximal contact, and no off-contact source row is replaced.

Balancing \(\alpha K\) and \(K^{-2\sigma}\) gives
\(K=\alpha^{-1/(1+2\sigma)}\) and exponent \(2\sigma/(1+2\sigma)\). The constants are fixed-horizon and fixed-\(M\) constants, as stated.

The conditional future deficit/curvature estimate is then applied at the actual POSTstate before compensation. Multiply by the nonnegative aggregate source mark, retain its actual future, and use AGF20. This yields AGF22 with the stated \(1+\|f\|_\infty\) factor. It does not require a bounded aggregate event mark or an \(L^2\) estimate at the lower orders.

## 7. Explicit local-moment check for sigma at most one

I checked the non-global-first-moment assertion separately. Let
\[
 H=\sum_jH_j,\qquad
 S_t^H=\int_{(0,t]}\!\int H_s(w)\,\mathcal N_M(ds,dw).
\]
For any \(\beta\in(0,\min(1,\sigma))\), the aggregate receiving kernel obeys
\[
 \int H(z,w)\Gamma_M(w)(1+|u+w|^\beta)dw
                                  \le C_{M,\beta}(1+|u|^\beta).
 \tag{A1}
\]
The localized flux has bounded receiving velocity; the reset has a finite \(\beta\)-moment; the inner stable translation mixture has \(\beta\)-moment at most \(CM^\beta\). Its incoming mass is bounded. This proves A1 directly, including the unbounded event mark.

Conditional actual postsource moment estimates and compensation therefore give, on each fixed horizon,
\[
               \mathbb E[S_t^H(1+|V_t|^\beta)]<\infty.
 \tag{A2}
\]
The bound is uniform over a fixed copy interval and retains its fixed \(M,T\) dependence. The same argument gives the inherited weak-critical receiver/future tail. No first absolute velocity moment is asserted when \(\sigma\le1\).

Now choose \(\max(0,\sigma-1)<\beta<\min(1,\sigma)\), so \(q=1+\beta\) lies strictly above both \(1\) and \(\sigma\). In LHP's product proof of the LVM local \(q\)-moment estimate, replace its ordinary source count by \(S^H\). The terminal weighted \(\beta\)-moment is paid by A2. At fixed \(\tau\), the additional finite-variation age derivative is bounded by a constant times
\[
                 1+\kappa_M^{-1}\|f'\|_\infty S_t^H,
\]
with the finite compensator convolution included. Its product with the \(\beta\)-velocity envelope is again integrable by A2. The simultaneous jump term is the TRUE POSTvalue weighted by \(f(\tau)H/\kappa_M\), paid directly by A1.

These are every new term in LHP14's product calculation. The resulting observation-local \(q\)-moment and output-boundary limit therefore hold with the same order of limits. The copy contribution uses \(\mathbb E W=1\). This supplies the claimed genuine spatial-current realization without an unavailable global first moment. The auxiliary constants may depend on fixed \(f,M,T\); the audit does not infer a uniform long-history cutoff rate.

## 8. Gauge and receiving-complement guards are essential and present

The global second derivative in AGF6 is taken BEFORE multiplication by the receiving cutoff. Therefore the exact physical equation is AGF23, with the complementary signed flux and all cutoff derivative cancellations retained. The positive source represents only \(\psi_M\widetilde J_M\).

The new gauge is not FLS's decaying normalization. Under a forward-null bounded row perturbation, the difference of such normalized full fluxes has zero second derivative and may contain a receiver-constant part. Localizing that part changes the positive birth and is cancelled by its complement in the full equation. AGF explicitly preserves this fact and does not import FLS19's exact full-flux measure invariance.

The result is consequently a valid scalar source/birth theorem at every original order, with the displayed strict moment range and native exponent. It supplies no higher-dimensional derivative theorem for angularly rough rows, no local process realization, and no estimate of the same live positive-age covariance current. Those remain mathematical obligations, not consequences of the audit.

