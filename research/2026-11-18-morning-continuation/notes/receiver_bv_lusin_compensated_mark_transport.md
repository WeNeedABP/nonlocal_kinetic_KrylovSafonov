# A large-set lower bound for genuine kinetic landings from compensated mark differences

**BVL29 v1, 18 November 2026.** Write \(\sigma=2s\). In every dimension and at every \(0<\sigma<2\), the original classical estimate holds in the following proper class, with constants also depending on the specified uniform chart parameters. The hypothesis concerns potential *changes of mark displacements*. It needs a first/second-moment bound on their synchronous differences, and it allows the budget to concentrate in chart time. The conclusion uses a genuine common positive stopped measure for two original starts. SQT29 establishes a stronger individual power lower on every measurable subset under its higher-moment hypotheses.

## One fixed mark scale and a finite chart budget

Use the interior backward kinetic charts and buffered sending regions in LTM29 (104924dc2669f4edba0bc656a53ce00314bfcb1d). On every sufficiently small admissible chart let the prescribed original physical row be the pushforward of \(\nu(d\xi)=|\xi|^{-d-\sigma}d\xi\) by a measurable odd map \(J(a,z,\xi)\), \(z=(y,v)\), with \(c_0|\xi|\le |J|\le C_0|\xi|\). Keep the original evenness and upper/lower bounds on the physical row. Set
\[
             \Psi(l)=\min(l^2,l).
\]
Assume there is a fixed \(e_0>0\) such that in each such chart one has a symmetric in \(\xi\), sender-independent measurable set \(D\subset[0,1]\times B_{e_0}\), with \((da\,\nu)(D)\le D_0<\infty\), and a deterministic \(b(a)\ge0\) with \(\int_0^1 b(a)da\le B_0<\infty\). For almost every \(a\) and all pairs of distinct senders in the chart's \(7/8\) region assume
\[
 \int_{\{|\xi|\le e_0,\ (a,\xi)\notin D\}}
    \Psi\left({|J(a,z,\xi)-J(a,z',\xi)|\over |z-z'|}\right)\nu(d\xi)
                              \le b(a).                               \tag{1}
\]
The parameters \(e_0,c_0,C_0,D_0,B_0\) and chart margins are uniform. There is no required chart-uniform convergence of the left side on shrinking marks. A single uniformly finite pairwise \(L^p\) displacement Lipschitz budget at fixed scale for any \(1\le p\le2\) suffices, since \(\Psi(l)\le l^p\). SQT29 satisfies (1) by taking its \(p=2\) condition at a fixed admissible cutoff; its \(q>d\) estimates are unused here. No strict nonrepresentability in every alternative SQT29 parametrization is asserted.

## Synchronous dynamics in expected maximal distance

Fix \(e\le e_0\) later. Keep the actual reference bank on \(|\xi|\le e,(a,\xi)\notin D\) as a compensated Poisson integral, with streaming \(dY=-V\,da\); project a global sender onto a closed convex region strictly containing the half box inside the prescribed region. The projection is nonexpanding, and (1) persists by monotonicity of \(\Psi\). The excluded symmetric bank on \(D\cap\{|\xi|\le e\}\) is finite. The other finite physical row, the pushforward of \(|\xi|>e\), is dominated by the original upper stable bound on \(|w|\ge c_0e\) and restores the entire original row on \(|w|>C_0e\). Use uncompensated finite channels. Oddness of each full symmetric annulus identifies the resulting sum with the original physical generator, including when \(\sigma\ge1\). Physical and reference truncations can differ only on origin-avoiding annuli for each positive truncation radius.

For two predictable phase inputs write \(g=J(a,Z,\xi)-J(a,Z',\xi)\) and \(D^*=\sup_I|Z-Z'|\) on an interval \(I\). At coincident senders take both difference pieces to be zero. Split at \(|g|\le |Z-Z'|\), *before* compensation; the split is predictable. The integral of the square on this portion is at most \((D^*)^2\int_I b\) pathwise by (1). The integral of the absolute large portion is at most \(D^*\int_I b\). Lenglart's \(L^1\) maximal inequality for a square-integrable compensated Poisson integral bounds the expected supremum by \(C\,\mathbb E(\int |g|^2da\,d\nu)^{1/2}\). Equivalently use Theorem 3.2 with \(\alpha=2,p=1\) of Marinelli–Röckner, https://arxiv.org/pdf/1308.2648 . For the large portion, compensation and the expectation of its absolute jump sum both cost its expected absolute compensator. Localization gives
\[
 {\mathbb E}\sup_I\left|\int g\,d\widetilde N\right|
          \le C\big(\sqrt{\textstyle\int_I b}+\textstyle\int_I b\big)
                    {\mathbb E}D^*.                                  \tag{2}
\]
Here a square-integrable single integral is always defined, from the deterministic bound \(C_0|\xi|\) and \(\sigma<2\). The movement in a streaming coordinate is bounded by the integral of the velocity, so Picard iteration in the expected velocity supremum norm is a contraction on any sufficiently small \(\int_I b\), for a fixed common initial phase. Partition deterministic time according to its finite \(b\)-integral for construction on an entire chart. Interlace the true finite proposals. This constructs a marginally honest stopped law; no unique solution for an arbitrary unrelated original Borel kernel is invoked.

On a short-budget interval condition on two deterministic proposal times \(a_1<a_2\), their first prephase, and use the same remaining small bank for every first postvelocity \(u\) in a fixed knob cube. Write \(R^u_s=V^u_s-u\), \(\Delta=a_2-a_1\). If \(\int_{a_1}^{a_2}b\le b_*\) is sufficiently small, (2), the common initial position and streaming give
\[
 {\mathbb E}\sup_s|R^u_s-R^{u'}_s|
       \le \kappa\,|u-u'|,\qquad \kappa\le C(\sqrt{b_*}+b_*).
                                                                    \tag{3}
\]
Indeed, the phase distance is at most a constant times \(|u-u'|+\sup|R^u-R^{u'}|\), and the final term is absorbed. Regardless of the time budget, the absolute second-moment maximal estimate gives
\[
          {\mathbb E}\sup_s|R^u_s|
                 \le h_e=C e^{1-\sigma/2}.                           \tag{4}
\]
This last bound applies also to a single preflight over the whole unit strip with all finite proposals suppressed. The coupled family and its stopping gates can be used for \(du\)-almost every \(u\): construct Picard on the product probability space with an independent, uniformly distributed knob, or take measurable parameterized approximating stochastic integrals and their \(L^1(dP\,du)\) limits. Uniqueness and (2) after translation of the knob give (3) for almost every pair of the form \(u,u+\ell e_j\) at each fixed \(\ell\). No continuous modification of the entire random knob family is presupposed.

## A bounded-variation representative gives a large genuine parameter set

Let \(B=B_\eta(u_c)\), \(u_c=-e_1/5\), with \(\eta>0\) fixed small, and construct the preceding family on a cube strictly containing \(\overline B\). Set
\[
 E(u)=-\Delta^{-1}\int_{a_1}^{a_2}R^u_s\,ds,\qquad
 F(u)=y_1-\Delta u+\Delta E(u).
\]
Multiply \(E\) by a fixed smooth knob cutoff equal to one near \(\overline B\) and extend by zero to the whole knob space; denote this field by \(E_0\). For every sufficiently small deterministic \(\ell\ne0\), (3), (4) and Fubini bound the expected integrated first coordinate difference quotient of \(E_0\) by \(C(\kappa+h_e)\). Integration by parts against test functions and passage to the limit along \(\ell_n\downarrow0\) give, pathwise, that the total variation in each coordinate is at most the liminf of these integrated absolute quotients. One may take a countable dense class of smooth compactly supported tests in the variation supremum. Fatou yields
\[
                     {\mathbb E}|DE_0|(\mathbb R^d)
                          \le C(\kappa+h_e).                          \tag{5}
\]
This is a BV statement and does not require reflexivity of \(L^1\). Use the Lebesgue-point version where needed; it agrees almost everywhere with the actual endpoint error.

For a finite positive measure \(\mu\) write \(\mathcal M\mu\) for the centered ball maximal function of its density averages. The ball covering lemma gives \(|\{\mathcal M\mu>s\}|\le C_d\mu(\mathbb R^d)/s\). For the BV derivative of \(E_0\) the estimate
\[
 |E_0(u)-E_0(u')|\le C_d |u-u'|
        [\mathcal M|DE_0|(u)+\mathcal M|DE_0|(u')]                  \tag{6}
\]
holds on all its Lebesgue points. To see this, bound the difference of averages on concentric balls of radii \(r, r/2\) by \(C r |DE_0|(B_r)/|B_r|\) by the BV Poincaré inequality. Sum over radii down to zero. Compare the two radius-\(|u-u'|\) averages using one enclosing ball and the same inequality. The BV ball inequality follows by approximation from the elementary first-order integral Poincaré inequality, using a slightly larger ball if its boundary carries variation.

Fix \(\epsilon>0\) and \(a_*>0\) small compared to the steering margins, independently of the chart. Retain the Lebesgue points in \(B\) where \(\mathcal M|DE_0|\le\epsilon\) and the *actual* maximal velocity error is at most \(a_*\). Also remove the null sets where the path version disagrees with the BV representative or the actual SDE. This defines a random measurable good portion \(G\). Equations (4), (5) give uniformly in the conditioned good first prephase and times
\[
     \mathbb E|B\setminus G|\le
       C\big((\kappa+h_e)/\epsilon +h_e/a_*\big)=:\delta_* .          \tag{7}
\]
For almost every bank \(E|G\) is \(C_d\epsilon\)-Lipschitz by (6) and \(|E|\le a_*\) there. If \(G\ne\varnothing\), extend coordinatewise by the scalar Lipschitz extension formula to obtain \(\bar E\) on \(\overline B\), with \(\operatorname{Lip}(\bar E)\le C_d'\epsilon\) and \(\|\bar E\|_\infty\le a_*+C_d'\epsilon\,2\eta\). The extended map is used only for a deterministic measure bound on this sample; its values on bad knobs never enter the receiving law. Choose \(C_d'\epsilon<1/8\) and the resulting sup error much less than \(\eta\). The map \(\bar F=y_1-\Delta u+\Delta\bar E\) is \(2\Delta\)-Lipschitz and contains a ball strictly inside its nominal affine image, by contraction of the inverse fixed-point equation. If \(Y_*\) is a common such inner ball, then for every measurable target \(A\subset Y_*\)
\[
 |G\cap F^{-1}(A)| \ \ge\ c_d\Delta^{-d}|A|-C_d|B\setminus G| .     \tag{8}
\]
Indeed, \(\bar F(B\setminus G)\) has volume at most \(C_d\Delta^d|B\setminus G|\); every target outside this image is attained by a good knob, and the same Lipschitz volume upper bound applied to those preimages proves (8). The inequality also holds for empty \(G\) by increasing the fixed last constant, since \(|Y_*|\le C\Delta^d|B|\). All expectations can be taken using the actual measurable preimage on the left of (8), without selecting the extensions measurably.

## A common-budget window and the two original receipts

First fix \(\epsilon,a_*,\eta\) as above. Choose \(b_*>0\) so small that the \(\kappa\) term in (7) is an arbitrarily small fixed fraction of \(|B|\); the required fraction depends only on \(d,\eta\) and the normalized ball margins in (8). Partition \([1/4,3/4]\) into \(N\) equal closed-interior-disjoint intervals, taking \(N>B_0/b_*+1\). Some interval \(I\) of length \(L=1/(2N)\) has \(\int_I b\le b_*\). Select it deterministically for this chart, in common for all starting points. Put the two disjoint narrow proposal windows in \(I\), centered at its quarter and three-quarter points, with widths a sufficiently small fixed multiple of \(L\eta\). Then \(\Delta\) is uniformly comparable to \(L\), varies much less than \(L\eta\), and the common nominal steering displacement is \(-(L/2)u_c\). Fix \(Y_*\) as a ball of radius \(c L\eta\) about this displacement, with a small numerical \(c\).

Now take \(e\le e_0\) fixed uniformly small. Ensure \(C_0e\) is below the two prescribed macromark lengths, the \(h_e\) terms in (7) are small, and \(h_e\) is small compared to \(L\eta\) on the preflight. Take the initial inner box radius \(\rho\) accordingly, with \(\rho^\sigma<1/8\). Prescribe the first genuine exterior postvelocity in \(B\) and the second in \(B_\eta(0)\), using the fixed independent constant proposal subchannels of LTM29 at actual sending velocities near \(0,u_c\), respectively. Suppress all other exterior proposals and all exceptional-bank points up to the end of the second time window. This finite event, conditional on its two free times and knobs, has a fixed positive lower subdensity; the potentially tiny factor depends on the chosen \(e,D_0\) and structural constants. It multiplies the positive and subtracted terms of (8) equally. The entire compensated inner dynamics is still present.

By (4), with uniform preflight probability at least \(3/4\) the first velocity and preposition differ from their nominal values by as little as the preceding fixed fractions of \(L\eta\), using the small initial radius as well. For a good first prehistory the two physical gates and all half-box conditions then hold for every retained knob, up to their genuine second mark, by the actual path test defining \(G\). The ball \(Y_*\) fits strictly in the image of every extended map just used. The geometric ratios \(|Y_*|/\Delta^d\ge c_d'|B|\) are independent of \(N\). One first chooses \(b_*\) small enough for this fixed ratio, next \(N\), last \(e,\rho\); the choices do not form a cycle.

Stop at the actual second accepted channel, independently including half-box exit or the end of its window in the stopping rule. Write \(S=I_2\times Y_*\times B_\eta(0)\) in absolute chart age, and \(\lambda_S\) for normalized Lebesgue measure there. Apply (8) to each \(y\)-section of \(A\subset S\), integrate the actual first knob, then (7), the good prehistory and the true proposal times/second knobs. The positive lower subdensity on the finite driver event can be taken constant by thinning that event independently if necessary. With the above choices this gives, for constants \(p_*>0\) uniform in charts and a fixed \(\epsilon_*<1/4\),
\[
                 P_{\rm stop}(A)\ \ge\
                          p_*\,[\lambda_S(A)-\epsilon_*] .           \tag{9}
\]
Use a trivial zero bound whenever the displayed right side is negative. More explicitly, before absorbing constants, the estimate conditional on the genuine finite-driver subevent is a fixed multiple of \(\lambda_S(A)\) minus \(C\delta_*/|B|\), with the same finite-event factor on both; \(\delta_*/|B|\) was made arbitrarily small. For two starts split \(S\) at the order of the two Radon–Nikodym densities relative to their sum: (9) gives their actual common submeasure mass at least \(p_*(1-2\epsilon_*)>0\).

Finally use the compact nonnegative classical tests \(\chi(1\pm U)\), the phase mollification with an independent jitter per original mark, and the full-velocity clipping/iteration of LTM29 §4 and SPR29 §3. Averaging (1) with the same jitter at the two senders preserves its bound exactly, and preserves the exceptional set. Each mollified row is the genuine prescribed averaged physical row, the finite event and stopped overlap above are uniform, and the classical drift error tends to zero for the fixed test on the inner comparison bases, as in those proofs. The two terminal tests sum to two on \(S\), so the positive common receiving mass supplies uniform oscillation decay despite (9) becoming vacuous on extremely small sets. This yields the original Euclidean interior estimate at some positive exponent, with the additional constants listed above. The original unrestricted hypotheses do not presently supply (1).
