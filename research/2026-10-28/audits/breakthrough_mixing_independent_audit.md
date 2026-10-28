# Independent audit: exact-clock compactness and limiting logarithmic separation

27 October 2026. ## Candidate, provenance, and verdict

Candidate reviewed: `work/breakthrough_mixing.md`, including Sections 1--8, SHA-256

`559ae28dc57c04d7133b6ededf50d7c993902d3f75f147eedd2622d6b9a1853b`.

The reviewer and author worked separately within the same LLM collaboration. The reviewer had independently investigated projected-occupation counterexamples and read several existing project sources before receiving the new candidate. The parent proposed the universal limiting-coupling extension; the author wrote its proof. I read and reconstructed the complete candidate, and fetched/read its two immediate input sources at their exact stated Git blobs:

- CSO, `canonical_same_clock_overlap_reduction_20261027a.md`: `04968ccba7b34aa3f147df2648ad9d970a3085e4`.
- LNM, `logarithmic_near_meeting_budget_20261027a.md`: `984b9a4fe173fcb33546a62e9c9fc709963c1ac1`.

**Verdict: no substantive mathematical gap found in the new arguments, conditional on the stated CSO/LNM inputs.**

I requested two minor precision edits in the first review: every partition level should be finite, and boundary-nullness in the older weak-limit partition argument should mean boundaries relative to the compact state space `K`. Both are present in the reviewed version. Section 7.2 now removes boundary-nullness from the strongest limiting conclusion altogether.

This is a scoped mathematical review, not formal verification or expert certification. I did not independently reconstruct all of the remote dependencies that CSO itself imports, nor does the new candidate prove the unrestricted kinetic Hölder theorem.

## 1. Discount, killing, compact state space, and variation

Take `K` to be a closed compact box containing every pre-exit spatial state. The metric

$$

 d_K(x,y)=\min(1,|x-y|)

$$

is a metric: truncation at one preserves the triangle inequality. Adding an isolated cemetery point at distance one from every point of `K` yields a compact metric space `E`.

The extended measure

$$

 \bar p_{n,t}=p_{n,t}+(1-p_{n,t}(K))\delta_\partial

$$

is the law of the original spatial path killed at the earlier of its actual exit and an independent rate-`q` exponential time. The strict live convention `t < tau` is matched by putting the path at the cemetery at the killing time. Possible deterministic atoms in the original exit time cause no extra jump.

Before killing, its metric variation is at most `V_* T`, because `X` is absolutely continuous and its pre-exit speed is bounded by `V_*`. It has one additional jump to the cemetery of distance exactly one. Hence every path has variation at most `V_* T+1`.

Coupling two time marginals by this same path and summing over any finite time partition gives

$$

 \operatorname{Var}_{W_1}(\bar p_n;[0,T])\le V_*T+1.

$$

No exit-rate bound is needed. In particular, the potentially unbounded total proposal rate as the microscopic cutoff tends to zero is irrelevant to this estimate.

## 2. Strong time compactness

For a time interval `I`, let `bar p_(n,I)` be its measure-valued average. Convexity of transport cost, or equivalently the Kantorovich dual inequality, gives

$$

 \int_I W_1(\bar p_{n,t},\bar p_{n,I})dt
 \le |I|^{-1}\int_I\int_IW_1(\bar p_{n,t},\bar p_{n,s})\,dsdt
 \le |I|\operatorname{Var}_{W_1}(\bar p_n;I).

$$

Summing over a finite partition with maximal interval length `h` bounds the error by `h(V_*T+1)`. For each fixed partition, the finitely many averages lie in compact `P(E)`. A diagonal extraction over partitions with mesh tending to zero gives a Cauchy subsequence in `L^1([0,T];W_1)`. Completeness gives a Borel limit curve after the usual almost-everywhere representative choice.

The extraction can be made simultaneously for both colors. Since `K` is open and closed in `E`, restriction to live mass is compatible with weak convergence. In fact, `1_K` is Lipschitz for `d_E`, so live mass converges in `L^1` directly. The total occupation masses therefore retain their positive lower bounds.

The limit occupations are `dt p_t`, with time marginal bounded by `dt`. There is no concentration at the endpoints of the time interval.

## 3. Common-component lifting at exactly the same time

Let `lambda=nu^0 wedge nu^1` have mass `m>0`. Its time disintegration satisfies `lambda_t <= p_t^i` almost everywhere. Optimal or asymptotically optimal transport plans from each limiting extended curve to its approximating curve can be chosen measurably in time on the compact Polish space `E`.

A direct way to interpret the displayed conditional kernels is to disintegrate the joint finite measure `dt pi_(n,t)^i(dz,dx)` with respect to `dt bar p_t^i(dz)`. This avoids demanding simultaneous pointwise versions at exceptional times. Since `lambda <= dt bar p_t^i`, those exceptional sets are irrelevant to every subsequent integral.

Gluing both plans through the same point `(t,z)` sampled from `lambda` yields a measure of mass `m` whose marginals are dominated by the two extended actual occupations. The common physical time is never transported or changed.

Let `e_n` be the sum of the two integrated transport costs. Because `z` is live, transport to the cemetery costs one; a union bound shows that the gluing places at most `e_n` mass outside `K^2`. On `K^2`, the triangle inequality gives total paired cost at most `e_n`.

Restriction therefore has mass at least `m-e_n` and actual live marginals. For large `n`, multiplication by `(m/2)/mass`, a scalar no larger than one, produces exactly the fixed mass `m/2` without losing marginal domination. Its paired cost tends to zero. This contradicts the fixed-positive-mass lower bound of LNM.

The conclusion `nu^0 perpendicular nu^1` is consequently correct. The use of `L^1` timewise transport, rather than weak convergence of spacetime measures alone, is essential to preserving the clock in this lifting argument.

## 4. Hierarchical agreement is simultaneous, not a sum of incompatible optimizers

For finite nested Borel partitions, match first inside each finest cell. The amount matched there is the smaller of its two original masses, so its leftover mass lies in at most one marginal.

At the next level, any new match connects distinct children, because no child has leftover mass of both colors. Thus it cannot alter finer-level agreement. If `S` is the amount already matched inside a parent `C`, then its two remaining masses are `a(C)-S` and `b(C)-S`. Matching their minimum makes the total matched inside `C`

$$

 S+\min(a(C)-S,b(C)-S)=\min(a(C),b(C)).

$$

Induction up the tree proves the simultaneous equality at every level. An extra root `K` matches any remaining opposite residuals across the coarsest cells and gives total subcoupling mass `min(a(K),b(K))`.

The time-dependent construction is Borel. There are finitely many children at each node; fixed-order greedy matching uses only measurable masses, their minima and differences, and normalized restrictions/product measures. Zero-mass terms are declared zero.

If a pair agrees through level `j`, its distance is at most `2^{-j}`. Therefore its number of agreements through level `N` is bounded by

$$

 1+\frac{\min\{\log_+(1/|x-y|),N\log2\}}{\log2}.

$$

Integrating against the single hierarchical coupling and applying the finite-`n` truncated logarithmic estimate gives the stated sum bound. The additive `T` is legitimate because the integrated subcoupling mass is at most `T`.

The older Corollary 4.3 is also correct with relative boundaries. A shift of a dyadic grid avoids the countably many atoms of the coordinate projections of both spatial occupation marginals; countably many levels and cells remain boundary-null. An almost-everywhere time subsequence of the `L^1 W_1` convergence then permits dominated convergence for each fixed finite partition sum.

## 5. Universal limiting logarithmic budget and its sharp constant

The extension in Section 7 is stronger and correct. Let `gamma(dt,dz_0,dz_1)` be any finite same-time subcoupling of the two limiting occupations. Glue its first and second source coordinates separately through the two timewise transport kernels. Marginal domination bounds the sum of the resulting coordinate displacements by `e_n`. Discarding cemetery coordinates loses at most `e_n` mass and leaves a same-time actual subcoupling `gamma_n`.

For every fixed `L`,

$$

 F_L(x,y)=\min\{\log_+(1/|x-y|),L\}

$$

with value `L` on the diagonal is bounded and continuous on compact `K^2`. Uniform continuity and the vanishing integrated displacement give convergence of its integrals. The discarded mass costs at most `L e_n`, which also tends to zero. No time regularity of `gamma` is used.

For `u >= 0`, concavity on `[0,L]` and monotonicity beyond that interval give

$$

 1-e^{-\alpha_nu/p}
 \ge\frac{1-e^{-\alpha_nL/p}}L\min(u,L).

$$

The left side equals `(1-r^(alpha_n/p))_+` for `u=log_+(1/r)`, including `r=0` by the extended-value convention. Therefore

$$

 \int F_L\,d\gamma_n
 \le\frac{C_0\alpha_n L}{1-e^{-\alpha_nL/p}}
 \longrightarrow pC_0.

$$

First send `n` to infinity with `L` fixed. Then monotone convergence in `L` gives

$$

 \boxed{\int\log_+(1/|x-y|)\,d\gamma\le pC_0.}

$$

The order of limits is correct; no error is multiplied by an unbounded logarithmic cutoff before the approximation limit is taken. This recovers diagonal exclusion and improves the finite-`n` constant `p C_0/(1-e^{-1})` to `p C_0` in the limit.

Jensen's inequality for the convex function `exp(-u)` gives, for a subcoupling of mass `m>0`,

$$

 \int\min(1,|x-y|)\,d\gamma\ge m\exp(-pC_0/m).

$$

Finally apply the finite hierarchical construction directly to the limiting curves, separately for each finite depth `N`. The universal logarithmic estimate applies to each resulting subcoupling with the same bound. The agreement sum is determined entirely by the limiting marginals, so taking `N` to infinity yields

$$

 \boxed{
 \sum_{k=0}^\infty\int_0^T\sum_{C\in\mathcal P_k}
 \min\{p_t^0(C),p_t^1(C)\}\,dt
 \le T+\frac{pC_0}{\log2}.}

$$

No boundary-nullness assumption is needed here. There is no contradiction in using a different finite-depth coupling for each `N`: the argument does not integrate bounds for unrelated optimizers across scales. At each depth, one coupling realizes all levels up to that depth simultaneously.

## 6. The common forward-kernel limit

Proposition 8.1 has no identified gap within its stated forward-equation scope.

The phase occupation prestates lie in the fixed compact closure of the killed domain. Their masses are bounded by `T`; live terminal masses are at most one. Each path contributes at most one discounted exit, so exit masses are also at most one.

The exit velocity tail estimate is valid even when small jumps have infinite activity. An exit value of magnitude greater than `R > 2 V_*` cannot arise from a continuous crossing of the boundary; it requires a jump from a pre-exit velocity of magnitude at most `V_*`, hence an increment of magnitude at least `R-V_*`. The bounded compensator gives the stated tail probability. The spatial coordinate is continuous and remains in the closure of the bounded spatial region at exit. Thus the exit measures are tight, and their closed exterior support persists under weak convergence.

On a compact jump annulus, the positive flux measures are bounded above and below by constant multiples of the product reference measures. These reference measures converge weakly with the phase occupations. Consequently the limits preserve both inequalities. The annular boundaries have zero mass: this follows from the same domination and the absolutely continuous jump reference. Thus the nested-annulus diagonal limits are consistent.

Radon--Nikodym densities on the resulting sigma-finite punctured jump space can be chosen Borel, clamped to the same ellipticity interval, and symmetrized in `w`. Reflection invariance of the flux proves that symmetrization changes no integrated equation. Extension off the reference-measure support is arbitrary within those bounds.

For each smooth compact test, weak convergence passes the collision term on a fixed annulus. Its omitted small-jump contribution is uniformly `O(r^(2-sigma))` by the bounded velocity Hessian, and its large-jump contribution is `O(R^(-sigma))` by the global boundedness of the test. This justifies the full collision limit. The drift, discount, initial, terminal, and exit terms pass by the stated compactness and tightness.

The elapsed-time transport orientation is correctly `partial_t - v dot grad_x`. A consistent endpoint convention can put exits at `tau <= T` into the exit measure and survival at `T < tau` into the terminal measure; this avoids double counting a possible atom at `tau=T` and is compatible with the stated live convention.

Finally, the two full occupation measures inherit the disjoint `(t,x)` carriers of their projections. Defining one kernel as `k_0` on one carrier and `k_1` on its complement therefore gives the correct coefficient almost everywhere for both occupations. The common-kernel conclusion is genuine at the level of their two weak forward equations.

It does not establish that either limiting path law is Markov for that disintegrated coefficient. A pathwise martingale identity multiplied by a past event contains more information than a one-time occupation flux. The candidate explicitly retains this distinction, correctly.

## 7. The remaining theorem is still unproved

The candidate proves a strong new necessary consequence of failure: two nonzero limiting projected occupations are mutually singular, every same-time subcoupling satisfies a universal finite logarithmic cost bound, and their coarse agreement is summable along every nested finite partition with the prescribed diameters.

It also puts their weak forward equations under a common even uniformly elliptic coefficient. These statements do not yet contradict the known hypotheses. Full support on open sets does not imply a common measure component; mutually singular full-support measures exist. An exact binary label along two selected occupation laws need not be a classical solution, a global invariant set, or a label preserved from all initial states.

A new argument excluding these specific singularly separated limiting kinetic laws is still required. The compactness bridge eliminates one technical obstacle and strengthens the exact geometric obstruction, but it does not supply that final irreducibility or common-component theorem.
