# An exponential source norm and the distribution of unmatched scalar action

**ESR29 v1, 18 November 2026.** The EDH Hölder argument tolerates an unbounded source whose physical phase-time exponential norm is finite. A local scale-weighted version holds as well. Combined with SAP29, this gives an estimate for the original class in terms of the distribution of the actual paired response that a finite-budget scalar row cannot match. It strengthens the essential-supremum obstruction in SAP29. Universal control of this distribution for all original solutions is still missing.

## An occupation estimate for a genuine local source

For a measurable set \(E\) of finite positive measure use
\[
 N_E(F)=\inf\{b>0: |E|^{-1}\int_E\exp(|F|/b)\le2\}.
\]
Extend a source by zero outside the original base region \(Q\) when evaluating this norm. Fix \(0<\beta<\sigma\). In the chosen time orientation let \({\cal Q}_r(\zeta)\) denote a Galilean cylinder with time length \(r^\sigma\), velocity radius \(r\) and spatial radius \(r^{1+\sigma}\), based on a common center characteristic. Its volume is \(c_d r^n\), \(n=\sigma+d(2+\sigma)\). Take the local source size
\[
 {\mathfrak S}_{\beta}(F)=
 \sup_{0<r\le1,\,\zeta}r^{\sigma-\beta}N_{{\cal Q}_r(\zeta)}(F).      \tag{1}
\]
All centers in the ambient spacetime may be used. Time-reversed process paths are tested on the same physical cylinders. A fixed enlargement of their normalized radii or duration only changes structural constants: use a containing cylinder of radius \(Cr\) about the same characteristic, and a bounded covering for radii comparable to one. For example each bounded normalized physical configuration in CB3--4 fits in one such enlarged cylinder after the kinetic translation at the scale of its starting box; constants can depend on the fixed comparison geometry. At unit scale a bounded larger cylinder can be partitioned or finitely covered by unit-scale Galilean cylinders with comparable normalized volumes. These assertions hold also for centers with arbitrary velocity by the Galilean change of variables.

Consider a bounded solution with EDH1.1--1.2's full coefficient range and Hilbert and inner log-square norm bounds, the original exterior convention, and source \(F\), assumed locally bounded or otherwise admissible for the classical jump formula. In particular the sources \(h^\dagger\) built in SAP29 have local essential bounds at individual compact classical regions from the bounded pairings and compact Hessian there. For an actual EDH cutoff law from any compact normalized start, stopped in the fixed interior comparison region, one has, uniformly at scale \(r\),
\[
  {\mathbb E}\int_0^\tau |F(t_s,Z_s)|\,ds
                 \ \le C\,r^\sigma N_{{\cal Q}_{Cr}}(F)
                 \ \le C_\beta{\mathfrak S}_\beta(F)\,r^\beta .       \tag{2}
\]
For \(Cr>1\) read the middle expression as the norm on the bounded fixed enlargement, controlled by a structural multiple of (1). Here \(\tau\) is any stopping time before leaving that region and before its fixed normalized horizon. One may also stop at the first failed stage of a nested comparison.

Indeed the normalized conservative path, including its specified extension after exit, has \(\int\rho\log_+\rho\le C\) on normalized spacetime by EAD/EDH4. Its restriction to the desired compact before exit has a subdensity with the same bound. Write this density as \(p\), with mass \(m\le C\), and let \(b=N_{{\cal Q}_{Cr}}(F)\), with an arbitrarily small enlargement if needed. Entropy against the normalized exponential test on the containing finite box gives
\[
 \int (|F|/b)p
 \le \int p\log p -m\log m
                +m\log \int_{\mathrm{box}}\exp(|F|/b)\,dz\,dt
 \le C.
\]
Here the test is pulled back to normalized coordinates and the normalized box has bounded volume. The zero-mass case is immediate. The subdensity estimate follows from the conservative bound using monotonicity of \(u\log_+u\). Restoring the physical time factor yields (2). The same bound controls all source contributions before exit, including optional intermediate starts.

If \(S=N_Q(F)<\infty\), then \({\mathfrak S}_\beta(F)\le C_{\beta,d,\sigma}S\). For any cylinder of radius \(r\le1\), the average of \(e^{|F|/S}\) is at most \(1+C r^{-n}\) using the zero extension. Jensen applied to a power \(0<\rho\le1\) gives \(N_{{\cal Q}_r}(F)\le C S(1+\log(1/r))\); multiply by \(r^{\sigma-\beta}\). This logarithm accounts for the scaling of an arbitrary physical source concentration.

## Growth with an additive expected source

We record why (2) suffices for the exact one-scale oscillation step despite the use of stopping and of unbounded level heights. Suppose \(g\ge0\), including all actual exterior velocities, and its equation has adverse source \(F\). Use the literal EDH cutoff law. At any fixed pair of compact classical regions and scale, multiplying \(g\) by HHC4's interior velocity cutoff leaves the comparison values unchanged and only improves the supersolution generator. The small-mark replacement contributes \(\epsilon_\delta=O_{g,r}(\delta^{2-\sigma})\) on the chosen comparison region. Base-null residuals have zero occupation by EDH4. The stopped comparison therefore has
\[
        g(z_{\rm start})\ge
        {\mathbb E}[(\chi g)(Z_\tau,t_\tau)]-
        {\mathbb E}\int_0^\tau |F|\,ds-\epsilon_\delta\,{\mathbb E}\tau.
                                                                        \tag{3}
\]
At genuine exits the cutoff test is nonnegative. Passage to \(\delta\downarrow0\) is made only after each fixed comparison and finite chain, as in HHC5. The hitting probabilities of CB2--3 are uniform in the cutoff, so (3) can be used before making this passage; no raw limiting Markov law or density at the hitting time is required.

In a normalized macroscopic box let \(B\) bound the expectation of the entire adverse source before exiting the enlarged ambient comparison box and before the total fixed horizon, from any starting point used below. The same \(B\) bounds the comparisons on its subcylinders as long as they remain inside this box, by (2) at the containing scale (or by its finer-scale estimates). For the high-density set \(\{g>A\}\) the CB3 stack-to-hit event has probability \(\kappa_m\), depending only on the established projected occupation modulus and support constants. Stop on hitting the set or failure. Formula (3), then the cutoff passage, yields
\[
          g\ge \kappa_m A-B\quad\hbox{on the forward stack}.          \tag{4}
\]
The CB4 expansion chain gives, in the same way,
\[
                    \inf_{Q^+}g\ge c A r^p-B.                        \tag{5}
\]
In (5) the error occurs once. From each late start run one backward cutoff path through the successive deterministic macro and doubling times, stop if any of the required open-box connections fails or the path exits, and stop on the final high-set hit or the end of its window. Success probability is at least \(c r^p\) by the original conditional Markov support and high-set estimates. Every stage uses one and the same row and the chronological path remains inside the ambient comparison box until the above stopping time. The whole stopped path has total physical duration bounded by that macro horizon. Therefore (3) applies directly on this composite experiment without summing separate source budgets for the growing number of doublings. The fixed-size constants in (4)--(5) allow every radius within CB's comparison range.

For \(B\le1\) in these normalized inequalities and \(\inf_{Q^+}g\le1\), (5) gives \(r\le C A^{-1/p}\). Take \(M> \max(2,3/\kappa_m)\). Then (4) maps high level \(M^{k+1}\) into strictly above \(M^k\) for \(k\ge0\). These are the two actual hypotheses of the CB5 geometric recurrence, with only its structural constants changed. Thus there is a fixed \(k_0\) and \(c_*=(2M^{k_0})^{-1}>0\) giving the same half-measure-to-point conclusion for unscaled \(g\) whenever its adverse expectation is at most \(c_*\): apply the just established recurrence to \(g/c_*\) in the contradiction argument. At one normalized oscillation step choose \(g=1\pm u\) with the sign whose high set has half of the early cylinder. Its nonnegative full velocity strip follows from \(|u|\le1\); adverse source is bounded in (3) by the same absolute expectation. Taking that expectation at most \(c_*\) proves a structural one-scale contraction.

## Scaling, clipping, and the physical conclusion

The EDH class is invariant under every kinetic scaling and tail clipping used in NB2. In the nested-cylinder iteration pick an exponent \(\gamma>0\) below \(\beta\), below the structural oscillation exponent, and below NB2's allowed tail threshold (in particular \(\gamma<\min(1,\sigma)\)). Dividing by the current amplitude \(r^\gamma\) multiplies the actual stopped source expectation in (2) by \(r^{-\gamma}\). Thus it is at most \(C{\mathfrak S}_\beta(F)r^{\beta-\gamma}\), uniformly over all scales after the initial physical normalization. NB2's deterministic exterior clipping adds its same small \(L^\infty\) source in the normalized interior; it is integrated over a bounded normalized duration in (3). Choose the initial amplitude in terms of \(\|f\|_\infty+{\mathfrak S}_\beta(F)\) and shrink the structural \(\gamma\) as in NB2 so the two adverse contributions fit inside \(c_*\). First send each fixed-step \(\delta\) to zero, then continue the iteration. NB2's final kinetic-to-Euclidean conversion and interior covering now give
\[
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
   \le C\big(\|f\|_{L^\infty(D)}+{\mathfrak S}_\beta(F)\big),
          \qquad \alpha=\gamma/(1+\sigma)>0 .                         \tag{6}
\]
The constants depend on those in EDH, on \(\beta,d,\sigma\), and the original interior geometry. The global term \(N_Q(F)\) may be used in its place.

Return to the arbitrary original row and bounded actual source \(h\). By SAP29, a single classical \(f\) with unchanged exterior values satisfies an EDH equation with \(|h^\dagger|\le |h|+{\cal E}_A\). The convexity of the exponential gives the triangle inequality for the Luxemburg norm above, including its zero extension. Thus (6) gives
\[
 \|f\|_{C^\alpha(\mathrm{interior})}\le
 C_{A,\beta}\big(\|f\|_\infty+\|h\|_\infty+
                             {\mathfrak S}_\beta({\cal E}_A)\big).     \tag{7}
\]
One may replace the last term by the global exponential norm, or by the corresponding norm of \((\Lambda-\lambda){\cal T}_L/2\) restricted to the balanced region where SAP29 (6) fails, with \(A=(\Lambda-\lambda)\sqrt L\). Therefore an unrestricted failure forces, for every fixed \(L\), a family in which the *global exponential norm* of that two-sided residual divided by the bounded data tends to infinity, and likewise its scale-weighted local norm in (1). No isolated single-sender failure is sufficient for this necessary condition. The actual full source, exterior jumps, total chronological path and the EDH proper-class dependence are retained in (7).

Sources: SAP29 v1 856ed11cf1282d0fa1c7410c39f5c7ede6e22a2e; EDH1--4 and EAD in `research/2026-10-28-window/entropy_approximation_square_dini_holder.md` and `entropy_approximation_square_dini.md`; HHC4--5 in `research/legacy-root/notes/2026-10-27a/hilbert_factorization_holder_corollary_20261027a.md`; CB3--6 in `research/legacy-root/notes/undated/conditional_holder_bridge.md`; NB2 in `research/legacy-root/notes/undated/nonlocal_bridge.md`.