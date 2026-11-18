# Signed weak annular perturbations of a rough Hilbert-factor row

**HWD29 v2, 18 November 2026.** A summable signed discrepancy within rescaled increment annuli preserves full phase-spacetime occupation entropy about a rough finite- or Hilbert-factor coefficient. It also gives the exact classical Hölder estimate with a time-averaged, interval-specific factor and discrepancy budget. This uses signed testing of the physical entropy difference. Squaring the pointwise coefficient difference would lose the cancellation.

## A sender-side budget

Set \(\sigma=2s_{\rm PDE}\), \(\nu(dw)=|w|^{-d-\sigma}dw\). Use the dyadic radii \(r_j=2^j\), normalized annulus \(E\), measure \(\omega_\sigma\), and bounded-Lipschitz norm of WAD29. For any comparison interval \(I\subset[0,1]\) of length \(H>0\), let \(\bar q_I(t,z,w)\) be an even multiplier between \(\lambda\) and \(\Lambda\) with a Hilbert factorization
\[
 \bar q_I(t,z,w)=\langle \beta_I(t,z),c_I(t,w)\rangle,\qquad
 \sup_{t,z}\|\beta_I(t,z)\|\ \sup_{t,w}\|c_I(t,w)\|\le R,
\]
in the a.e. measurable sense of HHC1. It may depend on the physical sender. Define
\[
 e_{I,j}(t,z)=C_0^{-1}
   \|(q(t,z,r_j\xi)-\bar q_I(t,z,r_j\xi))\,d\omega_\sigma(\xi)\|_{\rm BL},
 \qquad C_0=2\Lambda\omega_\sigma(E).
\]
These numbers belong to \([0,1]\). For \(0<u\le1\) put
\[
 \omega(u)=
 \begin{cases}
 u^\sigma(1+\log(1/u))^{1-\sigma},&0<\sigma<1,\\
 u(1+\log(1/u)),&\sigma=1,\\
 u,&1<\sigma<2,
 \end{cases}
 \qquad\omega(0)=0 .
\]
Assume each \(I\) has a comparison as above satisfying the single averaged bound
\[
 {1\over H}\int_I\operatorname*{ess\,sup}_{z\in B_1\times B_1}
       \sum_{r_j\le H^{1/\sigma}}\omega(e_{I,j}(t,z))\,dt\le B.        \tag{1}
\]
Then the exact interior Euclidean Hölder estimate holds with constants depending on \(d,\sigma,\lambda,\Lambda,R,B\). The norm inside the frequency sum is signed, and the phase supremum is outside that sum. Neither the amplitudes of the actual coefficients on single marks nor the reference's physical oscillations need to vanish. The proof below also supplies uniform full-phase occupation entropy in normalized kinetic units for existing global conservative original laws with the corresponding actual-sender budget and a bounded initial positive moment. In that separate existing-law assertion the chosen reference factorization, its ellipticity, and the discrepancy are all taken for the same reference representative at the actual \(dt\,d\mathbb P\,d\nu\) senders. An ambient almost-everywhere factorization alone need not hold along a singular law. The classical cutoff application below has positive-time phase densities.

## Testing the true residual before taking absolute values

Normalize the duration to one by kinetic dilation and a Galilean translation, allowing a fixed dilate of the dyadic mesh. Use the precise two-oblique stable probability convolution \(K_h\) of FRA3 (\(0<h\le1\)), with the first oblique slope fixed sufficiently small in terms of \(R\) and the ellipticity parameters, and the second slope equal to one. Let \(\mu_t\) be the actual unconditioned probability law with zero continuous velocity martingale characteristic and symmetric zero drift. Set \(p_h=K_h*\mu_t\). Its Hilbert-factor numerator is \(K_h*(\beta_I(t,\cdot)\mu_t)\). In the exact flowed equation FRA3.4, separate the rough positive reference \(\bar q_I\) (with its actual posterior under \(\mu_t\)) and the signed physical mark residual \(a=q-\bar q_I\). The commutator and the two positive oblique terms are unchanged, and the reference term's residual velocity floor is at least \(\lambda/2\).

Testing this additional residual against \(1+\log p_h\) gives exactly
\[
 R_h(t)=\tfrac12\int\mu_t(dz)\int a(t,z,w)
   [\Psi_h(z+(0,w))+\Psi_h(z-(0,w))-2\Psi_h(z)]\,\nu(dw),           \tag{2}
\]
where \(\Psi_h=K_h^**\log p_h\), with the adjoint convolution convention. The derivative of total mass vanishes in this term and the \(1\) drops out. True paired marks at the same sender occur before the \(\mu_t\) integration. The original row itself is never replaced by a nearest deterministic path law. For an extension to predictable rows, \(\mu_t(dz)a(t,z,w)\) can be read as its actual marked sender record, with the following discrepancies evaluated before expectation.

SKR28 v2 §§1–3 give, for any positive convolution of \(K_h\) and the physical direction \((0,w)\), globally bounded first and second log derivatives in normalized velocity units, as well as a two-way polynomial translation ratio \(C(1+|w|/h^{1/\sigma})^{2(d+\sigma)}\). They follow from the constant isotropic kinetic stable factor with slope one, so the first small oblique slope introduces no derivative assumption on \(\bar q_I\). Each of these bounds applies to \(p_h\). Thus the centered second-difference in (2), as a function of \(\xi=w/r_j\in E\), has the following bounds at every sender, with \(\eta=r_j/h^{1/\sigma}\):
\[
 \begin{array}{c|cc}
 &0<\eta\le1&\eta\ge1\\ \hline
 \|\delta^2_{r_j\xi}\Psi_h\|_\infty & C\eta^2 & C(1+\log\eta)\\
 \operatorname{Lip}_E(\delta^2_{r_j\xi}\Psi_h)&C\eta^2&C\eta .
 \end{array}                                                         \tag{3}
\]
Indeed derivatives and translated differences of \(\log p_h\) have these bounds before applying the positive adjoint average. For small marks pair the two opposite gradients and use the Hessian on the full radius-two ball as in WAD29. For large marks use the polynomial ratio for the supremum and the bounded normalized log gradient for the Lipschitz seminorm. A global constant in \(\Psi_h\) plays no role. On positive floors the signed expectations in (2) are well defined by localization below.

Applying either the signed BL estimate or the unsigned bound \(|a|\le2\Lambda\) on each entire shell shows that the magnitude of its contribution is bounded by
\[
 C r_j^{-\sigma}{\mathbb E}\begin{cases}
     e_{I,j}(t,Z_t)\eta^2,&0<\eta\le1,\\
     \min\{e_{I,j}(t,Z_t)\eta,1+\log\eta\},&\eta\ge1 .
 \end{cases}                                                         \tag{4}
\]
Integrate over the **independent auxiliary width** \(0<h\le1\) at fixed physical \(t\). For \(r_j\le1\) the substitution \(h=r_j^\sigma\eta^{-\sigma}\) bounds the integral of (4) by \(C{\mathbb E}\omega(e_{I,j}(t,Z_t))\). The small-\(\eta\) part is \(O(e)\). For the outer part integrate \(\min(e\eta,1+\log\eta)\eta^{-1-\sigma}\) from one to infinity. If \(\sigma>1\) use \(e\eta\) throughout. When \(\sigma\le1\) split at \(\eta=e^{-1}(1+\log(1/e))\) for \(0<e\le1\), where \(e^{-1}\) denotes the reciprocal of the discrepancy. Direct integration gives exactly the displayed \(\omega\) up to a structural multiple, also for \(\sigma=1\). When \(r_j>1\) use just the unsigned logarithmic bound, whose width integral is at most \(C r_j^{-\sigma}(1+\log r_j)\). The exterior dyadic sum is uniformly finite even on a dilated mesh. Altogether
\[
 \int_I\int_0^1 |R_h(t)|\,dh\,dt
 \le C[\,1+\int_I{\mathbb E}
               \sum_{r_j\le1}\omega(e_{I,j}(t,Z_t))\,dt\,]           \tag{5}
\]
in normalized units, with normalized duration one.

## Exact entropy and the original classical equation

For clarity, one can derive (5) with the low-density entropy regulator already in place. Add \(\delta g\) to \(p_h\) in FRA6, using a fixed strictly positive normalized Student density \(g(z)=c(1+|z|^2)^{-m}\) with \(m\) large enough for all the finite moments used there, and add the corresponding admissible comparison vector times \(\delta g\) to the Hilbert numerator. The time-dependent admissible vector can be chosen as in THF/HHC by a Borel phase average or the canonical positive constant extension. The Student floor's log derivatives are bounded and its shift ratio is polynomial, so (3) holds uniformly in \(\delta\) for \(\log(p_h+\delta g)\). The log-gradient/Hessian statement for the sum follows from its relative derivative bounds. Its translation ratio is the larger of the two component bounds. The added Student has \(|v\cdot\nabla_xg|\) and the two oblique generators integrable against \(1+|\log g|\): for small marks use its first two derivatives, and for large marks use integrable logarithmic translation and the spare positive moment. The weighted \(L^1\) regularization errors in the physical chain rule and the bounded Hilbert-perspective gradients tend to zero on every fixed positive width floor as in FRA6. The physical residual in (2) has only the original sender multiplier \(q-\bar q_I\); the added regulator has its declared reference coefficient. Its bounded physical mark absolute variation and the weighted kernel estimates also justify the fixed-floor usual annular localization. Condition (4) is used for the subsequent signed width integral.

Apply FRA5.2–5.6 and HFA2 to the reference part with the actual original \(p_h\). The Hilbert two-solution width identity only freezes \(\beta_I(t,Z_t)\) at each physical clock and uses that the numerator and denominator have exactly the same auxiliary convolution. It requires no physical-time derivative of \(\beta_I\), and in particular does not require \(\mu_t\) to solve the reference equation. The only additional quantity on the right of the integrated entropy estimate is a fixed structural multiple of (5). The physical entropy edges, positive moments, low-density limiting procedure, and reference-convolution ceiling are those of FRA6. The genuine original law therefore has time-and-phase occupation density \(\rho\) with
\[
 \int_0^1\!\int \rho\log_+\rho\le C(d,\sigma,\lambda,\Lambda,R,B,
                                     \text{initial moment})           \tag{6}
\]
in normalized coordinates. FRA7's projected occupation modulus follows by splitting large velocities using the actual maximal moment bound. Under (1) one may evaluate its physical supremum for a cutoff law with positive-time densities, as follows.

Extend the original multiplier by \(\lambda\) off the local domain and after any required cutoff restart. On each comparison interval extend its own Hilbert reference by the same scalar there, adjoining one scalar Hilbert coordinate as in HHC2. Repair the jointly null exceptional bases independently for that interval. Replace both rows by \(\lambda\) on whole small dyadic shells below a mesh endpoint \(\delta_0\downarrow0\). This preserves the signed budget and preserves a uniformly bounded Hilbert factorization of the reference, by adjoining or masking its constant-coordinate component. The actual extended cutoff process depends only on the original row and its cutoff. Its independent truncated \(\lambda\)-stable kinetic noise plus finite exterior proposals give its strong Markov realizations and full-phase absolute continuity at each positive deterministic duration, as in HWD's input WAD29. Thus any spacetime-base exceptional set for an interval's reference or its (1) has zero occupation under that actual cutoff process even before invoking (6). The original jump formula, compact-velocity test, true overshoots, local second-order cutoff error, CB2–CB6 hitting/covering chain and NB2 tail iteration now apply exactly by HHC3–5 using (6). A kinetic rescaling carries the mesh to a fixed dilate; its shell mass and BL tests in \(\xi\), the time average, and \(r_j\le H^{1/\sigma}\) are invariant. Each interval may use its own reference without changing the Markov restart of the actual law.

## An example outside both separate reference tests

On each block of small dyadic shells take WAD29's arbitrary sender-dependent Walsh signs times its equal-mass radial half-cell sign, now with \(N_j\) growing fast enough that \(\sum_{j\le0}\omega(C/N_j)<\infty\). For example \(N_j\ge C(1+|j|)^{3/\min(\sigma,1)}\) suffices. This signed perturbation has fixed positive amplitude at every small mark and can be added to any uniformly bounded Hilbert-factor reference lying a fixed positive distance inside the ellipticity interval. Its conditional raw phase occupancy entropy is then (6), which is stronger than a spatial projection alone. The large original mark part is unrestricted within its original two-sided bounds. To see the role of a rough comparison one can choose a phase-dependent scalar reference \(m_0+\eta b(t,z)\) with \(b=\pm1\) on two disjoint fixed sender regions and reserve a smaller fixed amplitude for the perturbation. Every deterministic mark reference then differs by a fixed amount on at least one of these regions in the constant annular BL moment, since the microcell radial means vanish separately there. This rules out a deterministic reference with the summable budget (1). WAD29 allows a small positive persistent slope and the example's gap is not compared here to that separate structural threshold. The signed perturbation need not have any uniformly bounded Hilbert factor, by the Walsh restriction from WAD29. Subtracting the known bounded Hilbert reference from a hypothetical uniform factor for the total would give a bounded Hilbert factor for the perturbation, which the growing Walsh blocks exclude. These norm distinctions do not purport to exclude every other repository sufficient condition.

Inputs: FRA 2f510031b18ab0f23d485fe1b806a6c45185c454; HFA c925537ab77f4b2a0c4c42ca44f89dcf37324e93; HHC and THF at research/legacy-root/notes/2026-10-27a/; SKR28 v2 at research/2026-11-17-evening-continuation/notes/product_stable_kernel_relative_derivatives_and_cell_current.md; WAD29 v1 3ecca6068f6fc43e84c3dbb4e69a2a0af062f23d (matching review 4371de6dfa495d9469393a5988580db95f81806c). The rough reference is applied to the actual comparison law; the signed logarithmic test and summable annular budget are established here.
