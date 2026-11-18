# Independent audit of ULC29 v1

18 November 2026. Frozen proof **34e043d5e0ac6fbd19f3c1dd86db340ebf3990e7**, intended path `notes/receiver_integrated_native_overlap_and_uncolored_log_current.md`. Verdict: **NO_GAP_FOUND** for the integrated native raw overlap and the stated signed comparison using an independent biased-bit reference. The layer-cake bound applies to a core with an integrable honest decoder error. The physical current also uses the matched time-to-go generator subtraction and small-shift comparison, as supplied by TKH29 or LTH29. The rare removal in its final inequality is weighted at its actual receiving time and phase.

## One deficit through the entire finite age range

On the fixed comparison law of NST29/XDE29 the own-color \(d_i(s)\in[0,r_0]\) is the same bounded stopped variable at every observation width. It equals \(r_0\) after true exit and has \(E_i d_i(s)\le C_H\alpha+o_j(1)\), uniform on the stated strip. For fixed \(z_0\le z\le Z\) with \(\alpha Z\le c_f\), if both opposite source deficits were at most \(b\alpha z<r_0\), both sources would be unexited and their deterministic raw clipped values would differ by at least \(1-2b\alpha z\). The same-time sharp modulus at kinetic distance \(C e^{-\gamma z}\) bounds that difference by \(e^{-\alpha(\gamma z-C')}+o_j(1)\), since \((1+C\alpha)C^\alpha\le e^{C'\alpha}\). Choose \(z_0>2C'/\gamma\) and \(c_f\) small; then \(1-e^{-\alpha(\gamma z-C')}\ge c\alpha z\) throughout this finite range. Choose \(2b<c\) with slack and the uniform classical error small compared with \(\alpha z_0\). This supplies the margin for disjoint noise neighborhoods used by the decoder. These choices agree with the fixed-\(\alpha\), fixed-finite-range, then large-\(j\) convention; no single approximation for all unbounded ranges is needed.

For conditional probabilities \(p_i\), pointwise \(p_0p_1/(p_0+p_1)\le\min(p_0,p_1)\); the integrated minimum is bounded by the sum of the two mistakes of any honest decoder. On the supported set such mistakes require noisy displacement above the chosen radius; everywhere else price the true event \(d_i(s)>b\alpha z\). Crucially, Tonelli at a fixed physical time gives
\[
 \int_0^Z P_i(d_i(s)>b\alpha z)\,dz
 = E_i\min\{Z,d_i(s)/(b\alpha)\}
 \le E_i d_i(s)/(b\alpha).
\]
The small initial \(z\)-range costs only a constant, and \(\int e_*(z)dz\) is finite as assumed. This proves (1), including the approximation error divided by the fixed \(\alpha\). For every fixed \(s,z\) the separating sets can be closed with slightly diminished separation; a nearest-set decision is measurable there. The actual \(o(s,z)\) and the probabilities in the integrable majorant are themselves jointly measurable. A special simultaneous choice of classifiers for every \(s,z\) is unnecessary for this numerical estimate.

A horizon moves the physical time with \(z\), so integrating a bound along \(s=T-h(z)\) for each deterministic \(T\) does not follow from (1). For uniform independent \(T\) on an interval \(I\), at fixed \(z\) the substitution \(s=T-h(z)\) has unit Jacobian, and its interval lies in the stipulated physical strip. Enlarge the nonnegative integral to that strip and apply (1) at each \(s\). This gives the asserted averaged integrated bound with the strip-length to \(|I|\) factor. Its constant can be independent of \(Z\) in the specified order.

## Conditional reference on the full physical rows

The dominant tensor \(x=\prod p_{0,d}\) represents a full color conditional on the original bit. The background \(b=\prod p_{\rho,d}\), \(p_\rho=(1-\rho)p_0+\rho p_1\), represents genuinely independent biased bits for its own reference paths. At any fixed physical mark, independence in this reference implies that the mark posterior in axis \(d\) only involves the observed coordinate \(d\). Its difference from the actual full dominant row is exactly \(\pi_d(A_{1,d}^w-A_{0,d}^w)\). This calculation includes the common deterministic subtraction, which cancels. For \(0<\rho\le1/2\),
\[
 0\le\pi_d\le p_{1,d}/(p_{0,d}+p_{1,d}),\qquad
 \int x\pi_d^2\le\int p_{0,d}\pi_d
 \le\min\{o(s,z),\,\rho/(1-\rho)\}.
\]
Using \(2o(s,z)\) in the frozen proof is conservative.

For frozen \(\varepsilon>0\), let \(Y=y+\varepsilon b,\ t=y/Y\). The true contrast on axis \(d\) is \(t(A_y^w-A_x^w)+(1-t)\pi_d(A_{1,d}^w-A_{0,d}^w)\). In the small shifted direction the three positive attenuation factors have relative log variations \(O_L(\eta)\), and each centered posterior coefficient has absolute variation \(O_L(R\eta)\). Thus the difference of \(W=PU(A_Y-A_x)\) is bounded by \(C_LR\eta PU[t+(1-t)\pi_d]\). For the outer range, weighted Cauchy–Schwarz uses the square of this same attenuator at both actual endpoints. PBS29's positive square, radial integration and the \(a\)-independent attenuator give (2) with a structural per-axis constant \(c\), absorbing the factor \(1/2\) from the integral of \(u^2(1-u)\). Neither the status mixture \(y\) nor the true stopped \(\xi_1\) is replaced by a product posterior.

One direct full-prior justification uses the frozen signed integrand \(x[F(a+\log(Y/x))-F(a)]\), with \(F\) logistic. Its baseline \(F(a)\int x\) has zero derivative along the physical flow. Its sign at each output is independent of \(a\), and its absolute full-prior integral equals \(x|\log(Y/x)|\). Since \(b\ge(1-\rho)^kx\), \(r=Y/x\ge\varepsilon(1-\rho)^k\), giving
\(x\log^-r\le[-\log(\varepsilon(1-\rho)^k)]_+x\) and \(x\log^+r\le Y\). These mass-based bounds suffice on positive compact floors for endpoint convergence. The rough term integrates to the stated bounded multiple of \(x[t+(1-t)\pi_d]^2\), and the true mark slope integrates to \(x/Y\), bounded by \([\varepsilon(1-\rho)^k]^{-1}\) there. Hence finite-prior inequalities pass to (2) with its finite actual receipt, also when the physical time marginal is singular-continuous.

## Moving floor and the amount that can be paid at a true receipt

Denote \(B=\int x\log(b/x)\). Pointwise domination gives \(B\ge k\log(1-\rho)\); Jensen for the probability \(x\) gives \(B\le0\). The identity \(H_\rho+B=\int x\log(Y/x)-\log\varepsilon\) avoids any need for a separate current formula for \(B\). For \(\varepsilon=\varepsilon_0(h/H)^M\), its explicit differentiated term is \(+M\int xt/h\). Convexity yields \([t+(1-t)\pi_d]^2\le t+(1-t)\pi_d^2\). Therefore \(M\ge ck\) pays the first summand and the endpoint difference \(B_c-B_f\) costs at most \(|k\log(1-\rho)|\). This proves (3) with the exact last term. Since \(ds/h=\sigma\,dz\) along the characteristic, the independently \(T\)-averaged total background mismatch is bounded by \(C k\), or by \(Ck\rho Z/(1-\rho)\) using the elementary bias bound, with the better estimate available. This is an integrated row-mismatch price; it has not priced the terminal Euler factor.

For clarity, the direct background-only estimate can be resolved into actual OTR29 factors at the emission. On a positive qth rare receipt in moving coordinate \(j\), there are \(q-1\) already-failed and \(k-q\) otherwise-good coordinates. If \(a_{\rm fail}\) bounds the individual failure mass, then each previously failed factor integrates \(p_0/p_\rho\) at cost \(\le a_{\rm fail}/(1-\rho)\). Each actual good factor costs \(\le\min\{(1-\rho)^{-1},o(s,z)/\rho\}\), since \(g_1\le p_1\) and \(p_\rho\ge\rho(p_0+p_1)\). The receiving coordinate is evaluated under its true first-failure measure and costs at most \((1-\rho)^{-1}\) times its raw mass. Consequently for identical one-block axes the direct \(x/(\varepsilon b)\) price summed over the native patterns is bounded at that observation by
\[
 \varepsilon^{-1}k\binom{k-1}{q-1}(1-\rho)^{-q}
 a_{\rm fail}^{\,q-1}
 \min\{(1-\rho)^{-1},o(s,z)/\rho\}^{k-q}
 \,d|\xi_{\rm one}^{\rm raw}|(s).
\]
Without resolving factors, the displayed \(\varepsilon^{-1}(1-\rho)^{-k}d|\xi_1|\) in the source is immediate. In particular all such estimates use the recorded phase of the true receiving block and ordinary status laws for the other independent blocks at that same time; they make no ordinary-density assumption for the emitting time. Their \(\varepsilon(h)^{-1}\) and overlap powers remain. The uniform layer cake for \(o(s,z)\) alone makes no assertion that these costs are sufficiently small over an arbitrary intermediate range.

Matching sources: NST29 v2 **a0fbac212c45452d907074e56c23cd70ff49eb03**, XDE29 v2 **4234bb2df5996d237dbf5afa39ab79056f989475**, OSR29 v1 **825c5b088b9cbf7f1a816b08df24c8c3407499ee**, LTH29 v1 **6679b3c62d035ba8a828de4850313dcc88c04ddd**, and SLC29 v1 **a7e35cf7c449da15da7df2239a48882fa4444ec7**. The result applies to this specific classical comparison family and genuine independent background.
