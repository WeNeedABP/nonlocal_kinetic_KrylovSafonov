# Exponential cost of visible holes in an arbitrary terminal set

**VHC29 v1, 18 November 2026.** For an arbitrary fixed closed phase target, a positive-probability terminal population has a uniform exponential budget for the number of specified time scales on its own past at which a kinetic hole of fixed relative size was visible. If the target has probability at least \(1-\delta\), its successful trajectories have expected total hole count at most \(C\delta\), however many scales are inspected. This is a statement on the original predictable kinetic paths; it requires no uniform porosity of the set.

Use PKE29's terminal free chart \(Y_s=(X_s+(T-s)V_s,V_s)\), reversing the sign for reversed flight, its phase metric \(d_K\), and its two uniform one-step estimates. Fix \(A<\infty,\eta>0\) and a closed Borel target \(F\subset\mathbb R^{2d}\). It may depend on the history at a common initial time before the following scales. Choose \(s_0=T-\rho_0^\sigma\) within the available path, set \(\rho_n=\rho_0L^{-n}\) and \(s_n=T-\rho_n^\sigma\). Here \(L>1\) will be a structural constant depending also on \(A,\eta\). At each \(s_n\), let \(B_n\in\{0,1\}\) be any predictable-at-this-step choice known at \(s_n\), with the following implication. If \(B_n=1\), there is a \(d_K\)-ball of radius \(\eta\rho_n\), with center within \(A\rho_n\) of \(Y_{s_n}\), disjoint from \(F\). One can use the measurable existence test with arbitrary fixed slack, taking a countable dense set of possible relative centers. The steps are at deterministic times; information about paths after \(s_n\) is not used to choose \(B_n\).

There is \(k>0\), structural for these fixed parameters, for which for every \(N\ge1\)
\[
 \mathbb E\!\left[
   {\bf1}_{\{\operatorname{dist}_K(Y_T,F)\le\rho_N\}}
          \exp\{k\textstyle\sum_{n=0}^{N-1}B_n\}
             \,\middle|\,{\cal F}_{s_0}\right]\le1.                 \tag{1}
\]
The forecast endpoints may have any singular law. For any actual whole-path event \(C\subset\{Y_T\in F_{\rho_N}\}\) of probability \(p>0\), conditional Jensen gives
\[
   \mathbb E[{\bf1}_C\textstyle\sum_{n<N} B_n]
                    \le -p\log(p)/k\le(1-p)/k .                    \tag{2}
\]
More generally a probability \(Q\) absolutely continuous on original paths with \(Q(Y_T\in F_{\rho_N})=1\) obeys \(k\,\mathbb E_Q\sum B_n\le D(Q\Vert P)\). This follows by the entropy inequality applied to (1), or directly to the normalized restriction by relative entropy. As \(N\to\infty\), on the event \(Y_T\in F\), the exponential of the complete count is integrable with its unnormalized mass at most one, by monotone convergence restricted to this event. If every step has a hole, (1) reproduces a terminal power bound of the kind in PKE29.

## A terminal majorant with a flat central region

The flat region is important for the exact right side of (1). Take \(0<\gamma<\sigma\), for example \(\gamma=\min(1,\sigma/2)\). For a large fixed \(M\ge2\) define
\[
  f_\rho(y)=1\quad(D\le M),\qquad f_\rho(y)=(M/D)^\gamma\quad(D>M),
                 \qquad D=\operatorname{dist}_K(y,F)/\rho .
\]
The empty target is trivial. The final transition from \(s_N\) to the true terminal time satisfies
\[
    P(Y_T\in F_{\rho_N}\mid{\cal F}_{s_N})\le f_{\rho_N}(Y_{s_N}).
\]
For \(D\le M\) use probability at most one. For \(D>M\), the event requires a displacement at least \((D-1)\rho_N\); PKE29 (2) bounds its probability by \(C D^{-\sigma}\). Choose \(M\) so large that \(C M^{-\sigma}\le1\), including the fixed factor for \(D-1\).

For a step at radius \(\rho\), if \(D>M\) split its displacement at \(D\rho/2\). On the small-displacement event the ratio \(f_{\rho/L}(Y_{\rm next})/f_\rho(y)\) is at most \((2/L)^\gamma\), for \(L>2\). On the complement use the conditional tail in PKE29 (2); its contribution to the expected ratio is at most \(C M^{-\gamma} D^{-\sigma+\gamma}\le C M^{-\sigma}\). Enlarge \(M\) once to make this last bound at most \(1/4\). Choose \(L\) large enough that the far expected ratio is at most \(1/2\), uniformly in the hole observation.

If \(D\le M\), the sender majorant is exactly one, so a step without a detected hole costs nothing. With \(B_n=1\), the genuine two-mark entrance of PKE29 has conditional probability \(p_0>0\) to put the endpoint in the central half of that hole. The normalized target centers here range over the fixed \(d_K\)-ball of radius \(A\); the two prescribed increments in the PKE entrance construction remain uniformly bounded with constants depending on \(A\). On that event the next distance from \(F\) is at least \(\eta\rho/2\). Take \(L^\sigma\ge4\) sufficiently large that \((2M/(\eta L))^\gamma\le1/2\). The entrance probability is uniform over these step lengths. Therefore the near expected ratio on a detected-hole step is at most \(1-p_0/2\). With \(e^{-k}=\max(1/2,1-p_0/2)\), all steps satisfy
\[
     e^{k B_n}\mathbb E[f_{\rho_{n+1}}(Y_{s_{n+1}})
                              \mid{\cal F}_{s_n}]
                      \le f_{\rho_n}(Y_{s_n}).
\]
The corresponding product is a nonnegative supermartingale. The last-leg inequality and \(f_{\rho_0}\le1\) prove (1). The identical proof in the nonkinetic operational clock applies to the Euclidean forecasts of PKE29.

## A necessary condition on both colors in the sharp classical problem

For fixed terminal physical time in the common SBR28/NST29 strip, use the compact starting bit and the genuine smooth native cap \(u_{i,r}\), \(r=R\alpha\) in its permitted range. Conditional on bit \(i\), NST29 (1) and submartingality give \(\Pr_i(u_{i,r}(T)=0)\le (C_H\alpha+o_j(1)+\alpha^2)/(R\alpha)\). On the event \(C_i=\{u_{i,r}(T)>0\}\), its unexited terminal phase belongs to the closed support \(F_i\) of the corresponding deterministic same-time positive native hinge in the true box (or the closure of that positive set). The stopped feature is zero on a true exit. On the full continued law insert this \(C_i,F_i\) into (2). For each fixed \(R,\alpha\), then the stipulated classical limit \(j\to\infty\), the expectation of the total count on successful paths of each bit is bounded by \((C_H+\alpha)/(kR)\), uniformly in \(N\). A hole certified by an open opposite-color patch is one admissible choice, as is any other actual ball avoiding \(F_i\). The test concerns that color's own predictable forecasts at its own deterministic scales, followed by its own true terminal success. It does not substitute a posterior forecast of another particle. To contradict the sharp family one would have to force more such visible holes for at least one bit than this budget allows. Dense disjoint small-scale patterns can have no visible hole at many coarser scales, so separation alone does not supply this lower bound.

Inputs: PKE29 v1 f1b52b0f6dd25d7b7d0eb6d80af70f8f3736e525 and review 5acba5dd0de82895bc54813251eb1e79542c459c, the true physical SBR28 v1 9cebeda3f0951d201b2f6ed53ee7a56c8be97306, and NST29 v2.
