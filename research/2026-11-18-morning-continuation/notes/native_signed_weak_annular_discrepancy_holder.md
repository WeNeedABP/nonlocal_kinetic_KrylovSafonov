# Signed weak discrepancies of increment annuli give classical Hölder control

**WAD29 v1, 18 November 2026.** A phase-dependent kernel may have order-one unsigned deviations at every scale and every time. Small signed discrepancies tested against Lipschitz functions on each rescaled annulus still suffice for the exact classical interior Hölder conclusion. The discrepancies may be averaged along time-to-go and taken after a sender-specific shell sum. The proof uses a backward density test and keeps the true exterior arrivals.

## Assumption and statement

Let \(\sigma=2s\in(0,2)\), \(r_j=2^j\) for all \(j\in\mathbb Z\), \(E=\{1\le|\xi|<2\}\), \(d\omega_\sigma=|\xi|^{-d-\sigma}d\xi\) on \(E\). For a finite signed measure \(\eta\) on this annulus set
\[
 \|\eta\|_{\rm BL}
 =\sup_{\|\phi\|_\infty+\operatorname{Lip}_E(\phi)\le1}
                        \left|\int_E\phi\,d\eta\right| .
\]
This bounded-Lipschitz norm also detects total signed mass. By continuous extension to the compact closed annulus and a countable uniformly dense family of tests it is measurable for the kernels below. Write \(q(t,z,w)\) for the original multiplier and choose a deterministic measurable even \(m(t,w)\in[\lambda,\Lambda]\). At each original phase sender \(z=(x,v)\) put
\[
 d_j(t,z)=\|(q(t,z,r_j\xi)-m(t,r_j\xi))\,d\omega_\sigma(\xi)\|_{\rm BL},
 \qquad b(u)=\begin{cases}u^{2-\sigma},&0<u\le1,\\u^{-\sigma},&u>1,\end{cases}
\]
\[
 D(t,h)=\operatorname*{ess\,sup}_{z\in B_1\times B_1}
            \sum_{j\in\mathbb Z} b(r_j/h^{1/\sigma})\,d_j(t,z).
                                                                         \tag{1}
\]
Extend \(D=0\) outside the original time interval. Suppose with both time orientations, all relevant terminal centers \(T\), and \(0<h_0<h_1\), one has
\[
 \int_{h_0}^{h_1}D(T\pm h,h)\,{dh\over h}
       \le M+\epsilon_*\log(h_1/h_0),\qquad M<\infty .                \tag{2}
\]
There is a sufficiently small \(\epsilon_*>0\) depending only on the structural tuple. Under (2) every solution with the full original classical hypotheses and tail satisfies the requested interior Euclidean Hölder estimate, with constants depending only on the original tuple and \(M\). In particular \(\sup_{j,t,z}d_j(t,z)\le\epsilon\) for a sufficiently small structural \(\epsilon\) suffices, since \(\sum_j b(r_j/h^{1/\sigma})\le C_\sigma\). The same proof works for a fixed rescaling of the dyadic grid. The entire original coefficient may remain merely measurable in the sender.

## Signed testing on each original sender

Use the deterministic backward additive test \(P_s(X,V)=p^m_{s,T}(y-X-hV,z_*-V)\), \(h=T-s\), of TLO29 §1, reflecting kinetic signs together when the physical clock is reversed. Under \(D_h=\operatorname{diag}(h^{1+1/\sigma},h^{1/\sigma})\), its normalized first and second spatial derivatives are bounded by \(C\) times its own positive density. Indeed its deterministic law is a positive convolution of the constant-\(\lambda\) isotropic kinetic stable density; the relative estimates and positive compact core used here are exactly TLO29 §1. We will only move the input in its one physical velocity-mark direction, whose normalized length is \(\sqrt2|w|/h^{1/\sigma}\).

Fix \(A>2\). At a sender and on any complete shell with \(r_j\le A h^{1/\sigma}\) define
\[
 H_j(\xi)=P_s(X,V+r_j\xi)+P_s(X,V-r_j\xi)-2P_s(X,V).
\]
Denote its unshifted value of the positive reference test by \(P=P_s(X,V)\), and set \(\rho=r_j/h^{1/\sigma}\). The relative derivative bounds imply
\[
 \|H_j\|_{\infty,E}+\operatorname{Lip}_{E}(H_j)
          \le C_A P \min(1,\rho^2).                                  \tag{3}
\]
For \(\rho\le1\), Taylor pairing gives the supremum bound and differentiation in \(\xi\) gives a factor \(\rho\) times the difference of the two opposite gradients. The Hessian bound along their connecting segment gives a second factor \(\rho\). These bounds apply on the entire radius-two ball in \(\xi\), so Euclidean Lipschitz distance on the annulus causes no domain issue. For \(1\le\rho\le A\) all normalized shifts on this ball have bounded length \(2\sqrt2 A\), the log gradient compares the test there to \(P\), and one bounded normalized first derivative pays the Lipschitz norm with the allowed \(C_A\). In particular (3) bounds the test before taking the norm of a **signed** radial/angular increment measure.

Write \(U(s)=\sup_{y,z_*}{\mathbb E}P_s(X_s,V_s)\) for the actual law on one unchanged time orientation. The shell's pair generator contrast at a single sender, with stable scaling \(r_j^{-\sigma}\), has absolute value at most \(C_A P\,b(\rho)d_j(s,X,V)/h\) by (3). Conditional averaging and then summing over small shells therefore cost at most \(C_A U(s)D(s,h)/h\). Boundedness and evenness justify the shell expansion on annuli; the small-shell series converges by the positive second power in (3).

For all remaining complete shells \(r_j>A h^{1/\sigma}\), use only \(|q-m|\le\Lambda\). Each of the shifted reference tests at a **fixed** mark is the same \(P_s\) with a translated deterministic output center. Its original expectation is at most \(U(s)\) after taking the multiplier's absolute bound. The total outer contribution, with all true remote senders and receivers included, is at most \(C\Lambda A^{-\sigma}U(s)/h\). The chosen small shells can reach to \(2A h^{1/\sigma}\); the outer region is still a subset of \(|w|>A h^{1/\sigma}\). There is no cut through an annulus used in (3). The factor \(1/2\) in the paired generator is covered in the constants.

The true stopped test identity and the deterministic backward equation now give the same scalar inequality as TLO29 §2, with integrand \(C_A D(s,h)+C\Lambda A^{-\sigma}\). On positive floors all expectations are bounded; the center supremum may be taken over a countable dense set. Localization and Gronwall yield from any deterministic initial time \(s_0<s<T\)
\[
 U(s)\le C (T-s_0)^{-Q}\exp(C_A M)
          \Big({T-s_0\over T-s}\Big)^\zeta,\qquad
 Q=d(1+2/\sigma),\quad
 \zeta=C_A\epsilon_*+C\Lambda A^{-\sigma}.                           \tag{4}
\]
Choose \(A\) structurally large first and \(\epsilon_*\) structurally small afterwards so \(\sigma\zeta\le1/2\). The reference's uniform positive lower core gives on any buffered strip the full phase rectangle upper mass \(C_a h^{Q-\zeta}\), just as in TLO29. No individual coefficient shell is globally small in absolute value in this implication.

## Occupation, original cutoff, and the classical interface

TLO29 §3 uses only this normalized rectangle mass, the original stable bounds, a deterministic additive reference independent of output centers, and the original sender formula for the Fourier coefficient. They all hold here: the signed per-mark physical record is \(A_{s,w}={\mathbb E}[{\bf1}_{s<\tau_B}(q_s(w)-m(s,w))\delta_{(X_s,V_s)}]\), with total variation bounded by \(\Lambda\mu_s^B\). The damping exponent of the deterministic chain is at least \(c\lambda |\xi|^\sigma(t-s)^{1+\sigma}\) in the spatial trace. Thus SPK29's time-slab Fourier calculation has the same summable shell power \(N^{-(1-\sigma\zeta)/(2(1+\sigma))}\); its stopping term has the reference flow from the actual exiting phase and is subtracted once. In particular the buffered time-and-space occupation bound has exponent \(\sigma/(2\sigma+d-1)>0\); one may use just its vanishing modulus. The constants depend at most polynomially on inverse time buffer. Splitting off a small initial duration also gives the uniform near-start projected modulus required in CB2–CB6. This use does not assert full-phase absolute continuity uniformly over cutoffs.

For the original classical equation, at exceptional base points and outside its local comparison domain extend \(q\) by \(m\). The modification is made on one jointly null Borel base set: each rational \(h>0\) has the bound in the essential supremum (1), and the sum there is continuous in \(h>0\) at a fixed sender by dominated convergence on compact \(h\)-ranges. The essential supremum is automatically locally continuous in \(h\) since \(b\) is uniformly log-Lipschitz and the \(d_j\) are uniformly bounded; the multiplicative estimate on each positive term remains valid after summing and taking the supremum. Fubini and the countable rational set thus suffice. Replace \(q\) by \(m\) on \(|w|<\delta\), where \(\delta\) is one of the dyadic endpoints tending to zero. No partial shell is produced: whole discarded discrepancies in (1) become zero, the others are unchanged, and (2) holds for every such cutoff with the same constants.

These cutoff processes are explicit finite-adaptive-proposal extensions of the independent deterministic small driver and admit strong Markov restarts. Their phase law at positive times has a Lebesgue density, which is enough for base-null sets in the classical cutoff comparison. To verify it, use independent exterior proposals at finite constant rate for \(|w|\ge\delta\), accepted with the predictable true multiplier. Conditional on their proposal times and the past through the last such time before the deterministic endpoint, there is a positive interval of independent deterministic small noise. Its constant-\(\lambda\) truncated kinetic part has a bounded density: the Fourier exponent of the truncated part differs from the full isotropic kinetic exponent by a bounded quantity depending on \(\delta\) and duration but independent of frequency. The full isotropic characteristic function is integrable at every positive duration. The deterministic remainder is a positive convolution. The case of no proposals uses the whole positive interval. This argument claims no uniform small-\(\delta\) ceiling.

Use HHC4's actual stopped Dynkin comparison for the compact-velocity cutoff of the normalized nonnegative classical test. Replacing the small marks of the original row by \(m\) costs \(O(\delta^{2-\sigma})\) times the solution's local velocity Hessian bound and preserves the true overshoots and exterior sign. The cutoff exponent is sent to zero within each fixed oscillation step as in HHC4–5. CB2–CB6's hitting and covering argument now uses the uniform projected modulus just obtained and the true explicit path restarts. NB2's velocity-tail iteration gives the target estimate. A kinetic translation/rescaling sends the original dyadic mesh to the single uniformly dilated mesh \(\{r_j/a\}\) and \(h\) to \(h/a^\sigma\). The signed test on \(\xi\in E\), the weights in (1), and the two oriented time integrals (2) are unchanged. The extension and dyadic cutoff can equally be made on that transformed mesh. This verifies the hypotheses at every comparison scale.

## A fixed full-amplitude example

Assume \(\lambda<\Lambda\) and take the deterministic midpoint plus a fixed amplitude \(b_0>0\) staying in the allowed range. Partition \([1,2)\) into \(N\) intervals of equal \(\rho^{-1-\sigma}d\rho\) mass; each has length at most \(C_\sigma/N\). On each interval take opposite signs on its two equal-mass radial halves and denote this measurable sign by \(e_N(\rho)\). Uniformly in every angular ray and every admissible Lipschitz test,
\[
 \left|\int_1^2 e_N(\rho)\phi(\rho\omega)\rho^{-1-\sigma}\,d\rho\right|
                                                            \le C_\sigma/N .
\]
Subtract endpoint or cell-center test values on each cell to see this, with no derivative assumption on the sign. On each shell \(r_j\le|w|<2r_j\) let
\[
 q(t,z,w)=m+b_0 H_j(t,z)e_N(|w|/r_j),
\]
for **arbitrary measurable signs** \(H_j(t,z)\in\{-1,1\}\). All \(d_j\le C_{d,\sigma}b_0/N\). A fixed sufficiently large \(N\) therefore proves the classical estimate with constants uniform over the entire sign family, including unrestricted variation of the row signs between adjacent dyadic scales and sender cells. The unsigned distance from the midpoint is exactly \(b_0\) throughout every increment shell.

For an intrinsic high-rank calibration group disjoint negative shell indices into successive blocks of sizes \(n=2^m\to\infty\), with \(m\) a positive integer indexing the block only here. In each block of \(n\) shells partition the same bounded sender region into \(n\) equal positive-measure cells. On those cells choose the \(n\times n\) Walsh signs, multiplying the first (constant) column by an additional sender sign if desired; it is enough to leave the first column constant and use the other \(n-1\) columns. On the positive radial-sign half of each shell the phase/mark matrix of that full block is exactly the midpoint matrix plus \(b_0 H_n\). HFA4's nuclear norm bound forces any uniform Hilbert coefficient factor to have norm product at least \(b_0\sqrt n-m_{\rm mid}\) there. Base- and mark-null exceptions can be removed simultaneously by Fubini on these finitely many positive-measure rectangles. Also any deterministic reference has, averaged over the common sender region, squared mark discrepancy at least \(b_0^2\) per nonconstant column (up to the fixed log-shell mass), since each column contains equally many positive and negative sender values. Summing the block lower bounds shows that the critical original unsigned square-mark integral over all small radii is infinite for the supremum over senders, for every deterministic reference. These are distinctions between sufficient hypotheses, not endpoint irregularity examples. The actual Hölder estimate for this signed family follows from (1)–(4).

Sources: TLO29 v1 24667c85823f7419e0e5dab392295388832312e9, independent review 749a0a29896270c702b04a5e448ff2036cf6cb61; SPK29 v1 f8a562a19145681079b7d8df9257dab9020c3e22; HHC4–5 in research/legacy-root/notes/2026-10-27a/hilbert_factorization_holder_corollary_20261027a.md; HFA4 at the adjacent hilbert_factorization_adjoint_entropy_20261027a.md; NB2 in the original nonlocal bridge; RKT29 v2 e658cf414df86900256b3e6c967cc0ed38f0e57e for the original cutoff interface. The signed dyadic weak tests, rescaling argument and full-amplitude alternating-shell class are established here.
