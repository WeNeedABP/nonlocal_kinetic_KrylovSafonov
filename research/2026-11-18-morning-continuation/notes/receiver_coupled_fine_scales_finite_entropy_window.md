# Two observed kinetic scales and a finite-entropy time interval

**MEW29 v1, 18 November 2026.** This is a one-bit endpoint comparison for genuine native path laws. It permits unrelated rough histories and a full-contrast state-dependent coefficient during the interval used for communication. The simpler zero-cost case needs only spatial constancy of each indicated posterior row there.

## Experiment and conclusion

Fix structural stable bounds \(0<\lambda\le q_i\le\Lambda\), order \(0<\sigma<2\), dimension \(d\), and a finite horizon \(H\). Two original colors \(i=0,1\) start in a fixed compact phase set. Both their correctly normalized native coordinates \(u_i\in[0,1]\) are genuine stopped submartingales with the marked Itô structure of FOR29 or MSE29. Write \(E_i(1-u_i(0))\le\varepsilon<1\). Use the fixed terminal free chart
\[
 Z_s=(X_s+(H-s)V_s,V_s),\qquad l_s(w)=((H-s)w,w).
\]
The reflected chart changes only the sign of the first increment. The endpoint is the true physical \((X_H,V_H)\). Assume the two positive-feature supports admit a common honest decision with separate positive position and velocity margins on each chosen fixed compact. For instance the SBR support implications from two disjoint ranges of a common continuous fixed-input classical field have this property. A support condition refers to the true phase whenever \(u_i>0\), including the prescribed continuation of a stopped feature.

Set \(0<\tau\le\min(1,H)\), \(J=[H-\tau,H]\), and \(\gamma=d+2\sigma+2\). There is \(c>0\), depending only on the anchor compact, \(H,d,\sigma,\lambda,\Lambda\), with the following conclusions.

1. For the exponential soft weight \(v=e^{-B(1-u)}\), suppose each color's posterior row \(E[vGq_i]/E[vG]\) during \(J\) is independent of the output base. This is needed for the actual fine experiments below for arbitrarily large \(B\); the deterministic even row may depend on time, mark, color and experiment. Then
\[
                      c\tau^\gamma\le {2\varepsilon\over1-\varepsilon}.       \tag{1}
\]
In particular, a genuine rate independent of the latent phase on \(J\) suffices. The original rates through the prefix may be arbitrarily state-dependent.

2. For the inverse-power weight \(v=[a/(a+1-u)]^p\), \(a,p>0\), choose deterministic even rows \(m_i(s,w)\in[\lambda,\Lambda]\) during \(J\). Use the true posterior and its matched comparison before \(J\); during \(J\) use the genuine latent multiplier \(r_i=m_i/q_i\). Let \(\mathcal E\) bound the following costs for both colors and the required experiments as \(p\to\infty\):
\[
 \int_J\!\int x_i(s,Y)E_{\Pi_{i,Y}}
                 \int q_i(s,w)\Phi(m_i(s,w)/q_i(s,w))\,d\nu(w)\,dY\,ds ,
 \quad \Phi(r)=r\log r-r+1 .
\]
A sufficient condition is \(\int_J F(s)ds\le\mathcal E\), with \(F(s)\) dominating the inner mark integral at every relevant actual latent sender. In particular, a uniform genuine squared mark discrepancy \(\int_J\sup_z\int|q_i(s,z,w)-m_i(s,w)|^2d\nu(w)\,ds\) bounds the cost up to a structural factor. The supremum is taken after mark integration. No smallness is required for this cost at a fixed window. Then
\[
 c\tau^\gamma\le
 {2[\mathcal E+\log(1+\varepsilon/a)]\over
                 \log[(1+a)/(a+\varepsilon)]}.                         \tag{2}
\]
For \(0<\varepsilon<1\), \(a=\sqrt\varepsilon\) makes the denominator exactly \(\frac12\log(1/\varepsilon)\). Thus a family with \(\varepsilon\lesssim1/R\) cannot have these separated terminal features for fixed \(\tau,\mathcal E\) and arbitrarily large \(R\). More generally (2) excludes \(\mathcal E+\sqrt\varepsilon=o(\tau^\gamma\log(1/\varepsilon))\), and (1) excludes \(\varepsilon=o(\tau^\gamma)\). The bounds are for the actual chosen law. An auxiliary selector that changes the physical mark rate must itself satisfy the window premise.

## Fine scales and the actual terminal test

Write \(v_* =v(0)\). At each fixed experiment choose a large compact on which the raw positive-feature decision has margins \(d_x,d_v>0\). Discard at most \(v_*/3\) in original probability outside it for both colors. This uses only tightness of the two fixed original endpoint laws. Let \(G\) be an independent product Gaussian in physical forecast and velocity with standard deviations at most
\[
 \min(1,c_d d_x/\sqrt{1+\log(1/v_*)}),\qquad
 \min(1,c_d d_v/\sqrt{1+\log(1/v_*)}).
\]
Taking \(c_d>0\) sufficiently small bounds the combined Gaussian margin failure by \(v_*/3\). Periodize this actual observation in a box large enough that the chosen compact and its margin-neighborhood sit inside one fundamental cell; also include the fixed anchor and compact sets used below. Define the common decoder there, with an arbitrary measurable extension off the separated neighborhoods. Hence the unconditional error contribution when \(u_i>0\) is at most \(v_*\), with no independence assumption between the latent rate and its feature. At \(u_i=0\) its actual weight is \(v_*\), and the probability of that event is at most \(\varepsilon\) by the genuine submartingale. The true unnormalized observed soft law \(y_i\) therefore puts at most \((1+\varepsilon)v_*\) on its wrong set \(A_i\), with \(A_0,A_1\) complementary. The torus, compact and both blur widths may depend on these fixed inputs. Only the constants in (1)–(2) need to be independent of them.

For comparison, at these same observed marginal variances \(a_x^2,a_v^2\) a fixed full Gaussian inverse-covariance cost has
\[
 \|\Gamma^{-1/2}l_s\|_{\rm op}\ge
           \max((H-s)/a_x,1/a_v).
\]
This is the dual Cauchy–Schwarz bound from separately testing the two coordinate functionals, valid for any cross-covariance with these isotropic marginal blocks. Independent blocks achieve \(\|\Gamma^{-1/2}l_s\|_{\rm op}^\sigma\le ((H-s)/a_x)^\sigma+a_v^{-\sigma}\). Thus varying the cross-covariance only changes this integrated certificate by a fixed factor. Here the propagation uses the exact posterior entropy, so the two fine scales have no such integrated inverse-width cost.

## A common actual mass for the synthetic processes

Start each synthetic law at its own \(x_{i,0}=y_{i,0}/|y_{i,0}|\). This samples a reweighted original compact anchor followed by independent \(G\); a possibly small normalization does not spread the anchor. Before \(J\) use the matched posterior rate. At the beginning of \(J\) at least half each synthetic law lies in the periodic image of one fixed compact, uniformly in both blur widths, the period and all native-weight parameters. To see this, lift the finite-cutoff comparator using its actual displacements \(l_s(w)\). Splitting the marks at \(L/(1+H)\) bounds the probability of a large mark by \(C_H L^{-\sigma}\); the squared maximal estimate for the compensated small marks gives the same tail bound. Take \(L\) large after the fixed compact anchor and its Gaussian with both standard deviations at most one. This estimate also passes to the limiting compact-output law.

Throughout \(J\) the actual synthetic row is deterministic in the output. In the controlled case this follows identically from \(E_{\Pi}(q_i r_i)=m_i\). The independent additive increment over \(J\), in the scaling \(S_\tau=(\tau^{1+1/\sigma}I_d,\tau^{1/\sigma}I_d)\) acting diagonally on the two blocks, has a uniform normalized density lower
\[
                         c(1+|x|+|v|)^{-2(d+\sigma)}.                  \tag{3}
\]
Here is a direct two-packet proof. In normalized time split out a fixed finite-rate smooth mark density proportional to \((1+|w|^2)^{-(d+\sigma)/2}\), once during the first quarter and independently during the last quarter. A sufficiently small structural prefactor makes each channel dominated by the common lower stable measure. With fixed positive probability exactly one packet lands in each of these disjoint bins. The independent remaining even process is in a fixed scaled compact with probability at least one half by the same stable maximal estimate. At any two actual timestamps in those bins the map from their marks to the two phase blocks is \((w_1,w_2)\mapsto(c_1w_1+c_2w_2,w_1+w_2)\), where \(c_j\in[0,1]\) and \(|c_1-c_2|\ge1/2\). Its inverse is uniformly bounded and its determinant is bounded above and below. Integrating the two packet densities over the remaining compact and both timestamps proves (3).

The physical density between any two fixed compact phase points is consequently at least
\[
 c_K\tau^{-d(1+2/\sigma)}\,
           \tau^{2(d+\sigma)(1+1/\sigma)}
                      =c_K\tau^{d+2\sigma+2}.
\]
A periodized transition retains that full unwrapped contribution. Integrating over the tight pre-window states gives both \(x_{i,H}\) a common fixed compact submeasure of total mass at least \(c\tau^\gamma\); explicitly one can use \(c'\tau^\gamma{\bf1}_{B_1^{2d}}\,dY\) with its ordinary \(2d\)-dimensional volume. In particular \(x_{0,H}(A_0)+x_{1,H}(A_1)\ge c\tau^\gamma\).

For each fixed torus, positive smooth observation and native-weight parameters, the comparison is realized by the symmetric finite-annulus construction of the matching FOR29 audit, first with the smooth posterior row and then with the deterministic row during \(J\). Constants and energy norms in that construction may depend on the fixed experiment. With the inverse-power weight, the true small-mark Taylor error is again bounded by a constant times \(|w|^2+|\Delta u|^2+|w|\,|\Delta u|\), since the fixed positive weight has bounded derivatives. The annular MSE inequality therefore passes on the same torus. For an integrated latent budget, the potential \(E_\Pi\int q\Phi(m/q)d\nu\) is nonnegative. The cutoff comparison densities are bounded by a common fixed constant, their limit is bounded below by a positive fixed constant, and they converge strongly in space and time along a subsequence. Finiteness of the limiting integrated cost supplies ordinary integrability of the potential there, permitting dominated convergence including its truncated marks. A deterministic integrable \(F\) supplies it directly. Thus this particular controlled construction does not presume arbitrary solvability for non-even steering.

## Entropy transfer

The normalized binary inequality \(D(P\Vert Q)\ge P(A)\log(1/Q(A))-\log2\) follows from grouping \(A,A^c\). For the exponential, \(|y_{i,H}|\ge |y_{i,0}|\ge e^{-B\varepsilon}\) by Jensen and submartingality. From FOR29, \(D(x_{i,H}\Vert y_{i,H}/|y_{i,H}|)\le B\varepsilon\). Hence
\[
 x_{i,H}(A_i)\le
 \frac{B\varepsilon+\log2}{B(1-\varepsilon)-\log(1+\varepsilon)}
\]
when the denominator is positive. Sum over the genuine complementary decisions and let \(B\to\infty\) to obtain (1).

For the inverse-power weight, \(|y_{i,H}|\ge |y_{i,0}|\ge(1+\varepsilon/a)^{-p}\) by Jensen. The normalized wrong mass is at most \((1+\varepsilon)[(a+\varepsilon)/(1+a)]^p\). MSE29 bounds the terminal normalized entropy by \(p\log(1+\varepsilon/a)+(p+1)\mathcal E\). Sum the binary estimates and let \(p\to\infty\) at fixed \(a,\varepsilon\). This yields (2).

These hypotheses allow order-one arbitrary phase variation on any finite stable-mass mark band during \(J\), and on infinitely many mark/time bands with a finite cumulative squared discrepancy. Arbitrary phase dependence throughout the prefix costs nothing in this argument. No finite such window or separated native support follows solely from the target's increment evenness.

Inputs: FOR29 v1 5fd74571aa2c7606d6ac028bfcae5f589a7cf183, matching detailed compact-limit audit efeddb62d6f8b9cf20d6861cfbc1cd7d59c5f84c. MSE29 v1 0f83f2cdf129b3623345080bbadf53f3dff3da05, audit ea87d71bd808db3d9dc98836b731d4578bb38489. SBR28 v1 9cebeda3f0951d201b2f6ed53ee7a56c8be97306 supplies native examples and states which actual row was used.
