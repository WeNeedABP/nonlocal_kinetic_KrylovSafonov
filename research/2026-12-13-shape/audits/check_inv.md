# Audit of prescribing the orders of failure

**Verdict — NO_GAP_FOUND** · 13 December 2026

## Scope and provenance

I reviewed all 369 lines of the assigned version of *inverse.tex*, including Theorem 1, the converse for both singularity loci and the order example. I reconstructed the proof from the source files, with particular attention to possible failures of the estimate off the prescribed set. I used the target and the local classical convention in the packet. The packet's version table omits this candidate, whose identity was supplied separately. I did not participate in its construction.

I computed the Git blob identities with *git hash-object* on the actual files. The paths below omit the prefix *research/2026-12-13-*.

| File | Git blob |
| --- | --- |
| shape/audit_packet.md | 5ebf2c30d4e90fb3f54445287f356c40a3fa1593 |
| shape/proof/inverse.tex | 2ede363869a0e2fb75ab1b982a2e06ca35f328bc |
| F, shape/proof/fixed.tex | 1a440b1d5b5b031bb5c47538196e085689e5f785 |
| O, characterization/proof/overlap.tex | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| T, thresholds/proof/thresholds.tex | 50b7746bb5cd83f07008a261c2822928fb35a93c |
| L, entropy/proof/linear.tex | 819313c3ddff8651f9e56a24ea11b173268f84e4 |
| entropy/code/linear.py | 47fcebc07a5314531a4aa187a04df14b919a9c03 |
| entropy/proof/angular.tex | 6d688b91de4473423c3cf0d5f9c464cb9b2c4a36 |
| explicit/proof/covariance.tex | ad71c79f6a7d9f51d3033fca6318699820d52a4b |
| explicit/proof/pairing.tex | 68effa225ebdb986dab1d1876d67c7fbceef3fa4 |
| A, order2/proof/recovery.tex | de3a5081e571c9b439b5cd4f9b3faa730e2f5f7c |
| A extension, order2/proof/forecast.md | eefc2b438acb2238cf1b7faf155fd83cbdc564d7 |

## Findings and limits

I found no blocking issue. At a fixed dimension the pattern is selected once for the entire prescribed set. The positive estimate is uniform in the solution at a fixed tuple for that pattern. The proof allows the constant to depend on the pattern through the finitely many earlier stages. Uniformity over arbitrary choices of the prescribed set or across tuples approaching it would be a stronger assertion.

The converse classifies the two singularity sets for patterns smooth away from zero with unique narrowly continuous forward probability solutions. It makes no claim that failure of an arbitrary individual PDE estimate has this complexity. The example concerns one fixed pattern. Connectedness of the full class remains open in this argument.

I checked F throughout, the needed portions of O and T, the hypothesis chain for L, and the use of A solely for the example. I did not independently reprove all inherited Gaussian estimates leading to L, all probability lemmas behind A, or unrelated endpoint and modulus results. I did not compute a particular pattern or a numerical contrast. No gate, past audit verdict or numerical simulation was used as evidence for the logical steps below.

## Selection, sensing and witnesses

**Relative topology, lines 103–128.** T gives joint openness of goodness after normalization to the ratio, and goodness on the diagonal. The continuous map from tuples to order and ratio then gives relative closedness of the bad set. Work in the strictly unequal open space. For fixed $n$ any point of $V_n$ has a first compact exhaustion index containing it. A bad such point belongs to the corresponding closed shell. The larger open shell contains the closed one because $K_{i-2}$ lies in the interior of $K_{i-1}$. A point in $V_n$ eventually belongs to all $K_{i-2}$ and a point outside belongs to no open shell. Decrease the $V_n$ and enumerate all pairs. This proves both required multiplicity assertions pointwise, including points of $S$ that are never interior to $S$. Empty stages can be skipped. The $B_j$ need not be nested or contained in $H_j$.

**Choices within an application, lines 130–193.** For nonempty $B_j$ the distance to the complement of $U_j$ in ambient tuple coordinates is positive. In F, Lemma 4, the covers are selected before gridding. Hence both this distance and the eight Lebesgue numbers can be respected by first choosing a fine grid and then the weight widths. Same-color cubes have positive separation even when a target point lies on a grid face. On a sufficiently accurate estimate the selected weight of one covering cube is exactly one and the other weights of that color vanish. Different colors use disjoint radial layers. The reference experiment for this layer agrees down to its inner radius whenever the detector is correct, after resetting coarser marks. F compares with this perturbed law using derivatives of the reference payoff. Restoring the larger marks changes the loss by at most the square-root bound of F, Lemma 1. In that bound the common proposal count has a finite exponential moment at a fixed radius, and the acceptance and rejection probabilities under both laws have a uniform positive lower bound. Conditioning on proposal marks and the smaller drivers leaves a product of successive coin probabilities for each decision sequence. This remains valid for state-dependent acceptance.

**Weak detectors.** With $c_j=2^{-j}$ the linear map $(\sigma,\lambda,\Lambda)\mapsto(\sigma,\lambda,(1-c_j)\lambda+c_j\Lambda)$ sends $H_j\cup B_j$ into a compact set of strictly unequal bounds. The inverse has finite norm at this stage. An estimator accurate to less than the desired error divided by that norm suffices. On the detector plateau the actual multiplier has exactly the reduced contrast. Outside the plateau the symbol error of F, Lemma 3 is bounded by the original upper bound times the integral of $C\min(|y|^2,1)$ against the rescaled stable measure on $|y|<1/L$ or $|y|>L$. This gives $O(L^{M-2}+L^{-m})$ for $m\le\sigma\le M$ on the stage. The mixed-frequency cosine difference tends uniformly to zero by the same majorant. The lower frequency time derivative costs $O((n'/n)^b)$, with $b\ge m/2$. Integrating the product identity over $[\tau,2]$ costs at most two bounded endpoints divided by $n^\sigma+n^b$ and at most two times the symbol error. No division by $2-\tau$ is involved. The diagonal average costs $O(1/N)$. These estimates are uniform in the deterministic launch time, including short runs, and in every other annular rule on the remaining marks.

For the readout, the first and resonant limiting systems in F exclude $z_1=0$ since it forces $z_2=-1$, $z_3=0$, contradicting the second harmonic. Compactness keeps the required denominators separated from zero at each stage. The separation need not survive as $j$ increases. In the resonant cover the last log frequency grows linearly with the batch index, giving divergent total length. At each fixed true order only two predetermined batches need be good once the later order readout is accurate. A union bound over all batches would require a different budget. The low drive and mesh readout can be chosen afterwards with arbitrarily small integrated errors. Cutting off the detector in phase costs at most twice the probability of leaving the large ball, uniformly for the stated bounded starts by O §2. Coupling only until this exit suffices.

For each of the two applications independently, $\nu_{j,l}$ is finite before specifying its detector, by the positive inner radii and compactness of $H_j$. Thus the required error budget can absorb $4^{-j}/\nu_{j,l}^2$ however large the rates. On $H_j\setminus U_j$ every active weight entails a strict estimation error by the support margin. Crucially the same bound holds on deleting all weighted layers while retaining the detector. There is no change of measure charged at this step.

**Passage to the limit, lines 185–204.** The between-application cutoff can retain the first loss within its budget by choosing the first loss with strict slack, or by allowing the factor two already present in F. The final nested compact exhaustion can include the first $j$ target compacts as well as the usual full blocks. This distinction secures the dense-test bounds on every tuple, including those in no target. F's cutoff for a fixed finite list exists by the uniform bounded second phase derivatives of the sheared backward payoffs and the quadratic small tails. Later stages only change smaller marks. On the punctured mark space one gets local stabilization and hence smoothness.

For each launch, comparing a later prefix to stage $j$ on its dense tests costs at most $2\cdot 2^{-j}$ at any terminal time through two. Tightness follows from the velocity excursion estimate and integration for position. This yields a narrowly continuous probability curve and the forward identity by passage on smooth compact tests. For any other solution the same backward functions can be tested after phase cutoff and compact smoothing. The extra transport term is uniformly bounded since $|v|/R$ stays bounded on the cutoff derivative support. Paired integrals are dominated by the uniform supremum and phase Hessian bounds, and the transport derivative of the uncut payoff is bounded by its equation. Thus no velocity moment of an arbitrary competing probability is required. The same dense-test errors give uniqueness. This is a probability-curve assertion and uses no pathwise uniqueness for the infinite pattern.

For $\theta\in S$ take the infinite subsequence $\theta\in B_j$. Observation losses for the unit separation pass to the limit for each fixed list by time integration and weak convergence. Phase tests at time one exist by Markov contraction from phase to the subsequent observation and compact approximation. The backward residual cutoff passes their gaps to the limit. For the $1/j$ separation the prefix backward payoff reflected by $(t,x,v)\mapsto(1-t,-x,v)$ has source bounded by $2^{-j}$ for the final multiplier. Its range is in $[0,1]$. The gap at time one tends to one and can be moved into the open core by continuity. This violates every common positive exponent.

## Attempts to break the off-target estimate

**Occupation under the correct law, lines 208–233.** Fix one strictly unequal tuple outside $S$. All sufficiently late stages satisfy both $\theta\in H_j\setminus U_j$ and $(\Lambda-\lambda)2^{-j}\le\lambda$. The detector-only comparison $d_J$ has disjoint radial supports, so its multiplier never exceeds $2\lambda$. For $J<j_0$ take the empty sum. All earlier changes have integrated absolute multiplier difference bounded by one finite $C_*$, since only finitely many annuli enter. For later stages and a deterministic step of length $r$ from an allowed start, the generator cost against a test of supremum at most one is at most, in expectation,

$$
\sum_{j=j_0}^J\sum_{l=1}^2
\nu_{j,l}\min\{r,4^{-j}/\nu_{j,l}^2\}
\le 2\sqrt r\sum_{j\ge j_0}2^{-j}.
$$

Indeed $|D_y w|\le2$ for a bounded test of norm one, and twice the integrated multiplier range was used to define $\nu$. The two bounds inside the minimum are elapsed time and the occupation estimate under $d_J$ itself. A stopped integral of the nonnegative cost can only be smaller. Even if every error occurs simultaneously, linearity of expectation still gives the display.

**Exterior values and small marks, lines 235–253.** With the reflected transport sign, $(\mathcal T+L^a)u=-h(1-t,-x,v)$. On the sender box the cutoff equals one and all shifted values agree with the uncut ones for increments smaller than $3/4-2/3=1/12$. The difference on the complement costs at most $2\Lambda\int_{|y|\ge1/12}J_\sigma(dy)$ almost everywhere by Fubini. The compact product is bounded pointwise by one using continuity in the interior and is defined by zero beyond its support. Its local paired tails are uniform by the classical convention. Multiplication by the smooth cutoff also preserves this property on the full compact extension, since the cross terms use a local first derivative bound and are $O(|y|^2)$. Continuity of the integral away from zero, dominated tails and continuity of the transport derivative extend the residual bound over the closed sender box. No continuity of exterior receiver values is needed. If only interior regularity in time is used, the estimate on the open core follows by taking each pair of reflected starts strictly positive and working on the closed strip from the earlier start to $T<1$. The constants are unchanged.

Let $r_J$ be the post-stage cutoff. The change on replacing $a$ by $p_J$ costs at most

$$
(\Lambda-\lambda)\sup_{(t,z)\ \text{in the sender box}}
\int_{|y|<r_J}|D_y w(t,z)|\,J_\sigma(dy),
$$

which tends to zero for this solution. Choosing $J$ to make this at most one costs no factor in the resulting estimate. For a solution of a finite prefix equation one uses its own index with zero tail error. In particular the proof does not require an equicontinuity property of second derivatives across solutions.

**Stopping and removing the stop, lines 255–269.** The starts in the core have phase norm less than four. Over $r\le1/4$, if the change in velocity stays at most $1/6$, then the speed stays below $2/3$ and the positional displacement is less than $1/6$. Exit from the sender box therefore has probability $O(r)$ by O §2. In the stopped jump formula the actual exit, including an arbitrarily large overshoot, evaluates the bounded product, so replacing it by the unrestricted terminal value costs at most twice this probability. Together with the residual and the preceding occupation bound this gives an error of order $\sqrt r$ for all $J$ as above. Every comparison used here is with a finite annular law.

**Two starts and scaling, lines 271–296.** Let $l$ be their Euclidean distance, $t\le t'$, $p=1+\sigma$, $h=l^{\sigma/(2p)}$, $T=t+h$. The step lengths are $h$ and $h-(t'-t)\in[h/2,h]$ for sufficiently small $l$. The terminal function $w(T,\cdot)$ is common, continuous and compactly supported. Its smooth uniform approximants with supremum at most one give classical homogeneous comparison payoffs by O §2. This avoids needing a regularity statement for measurable terminal data.

In the proposed change of variables, the derivative $\partial_s+q\cdot\nabla_y$ applied to the pullback gives $-h(\partial_t+(v+h^{1/\sigma}q)\cdot\nabla_x)$ on the original payoff. Substitution of the mark $h^{1/\sigma}\omega$ gives the same factor $h$ in the rescaled jump integral. Thus the transformed equation has the target sign, unchanged bounds, all receiving velocities and even increments. The two preimages are the top center and

$$
\left(1-\frac{t'-t}{h},\,
\frac{x+(t'-t)v-x'}{h^{p/\sigma}},\,
\frac{v'-v}{h^{1/\sigma}}\right).
$$

Their distance is at most $C l h^{-p/\sigma}=C l^{1/2}$, using $|v|\le1/2$. Top times follow by continuity of smooth payoffs. Goodness at $[\lambda,2\lambda]$ gives a difference $O(l^{\alpha/2})$, uniformly in the prefix and in the approximant. Pass to the uniform limit. The two step errors are $O(\sqrt h)=O(l^{\sigma/(4p)})$. Larger distances use boundedness. This proves precisely the claimed exponent with one constant for the individual equation and for all its finite prefixes at this tuple.

**Uniform positive overlap, lines 298–317.** For a smooth compact phase test in $[0,1]$ at time one, the reflected prefix payoff solves the original prefix equation with zero source and norm at most one. Reflected time $1/4$ corresponds to original time $3/4$ in the open core. Its oscillation in a sufficiently small phase neighborhood about zero is at most $1/2$ uniformly in the test and $J$. A launch from $e_1$ with jumps $-8e_1,8e_1$ at $1/16,3/16$ travels $-e_1$ and ends at rest. Small open mark and time windows and exclusion of all other large drivers give a positive bound independent of $J$ by domination of the excess proposal intensity. Conditional on these drivers, small jumps still have symmetric predictable rates and quadratic variation in expectation at most $C\epsilon^{2-\sigma}$. Taking a small fixed cutoff gives probability at least $1/2$ of sufficiently small fluctuations. From zero the construction uses no large jumps. Both intermediate laws therefore charge the neighborhood by at least some $m>0$.

Independent intermediate states then give terminal test differences at most $1-m^2/2$. Regular approximation gives phase common mass at least $m^2/2$. The common Markov transition to $(U,X_U)$ preserves this lower bound. Pass the inequalities for each continuous bounded test separately to the weak limits. This avoids assuming that the infinite-pattern solution already admits a chosen Markov realization. At equal bounds the unperturbed class is good and F's good-tuple argument applies.

## Converse and sources

**Lines 319–345.** Smooth annular truncations may be chosen to equal the pattern on increasing compact sets away from zero. For converging tuples the same compact block bounds the small and large integrals by $O(r^{2-M})$ and $O(R^{-m})$ for a smooth phase-compact test. The middle parts converge locally uniformly by continuity. The full generators on this test remain bounded globally, including transport since the test has compact phase support. The excursion bounds give tightness uniformly in time. Testwise Lipschitz bounds and diagonal extraction yield a narrowly continuous limit at every time. Tightness, local uniform convergence and dominated time integration pass the identity to the limit. Uniqueness identifies every subsequential limit. The approximation at varying tuples follows by choosing at each tuple a sufficiently accurate truncation in the weak metric for the finite collection of required laws, while making the compact regions increase. Time integration includes the time coordinate in the observation.

At good tuples the positive overlaps of F survive this approximation. For either pair the supremum of signed differences over continuous tests valued in $[0,1]$ equals one minus common mass by regularity. This supremum is lower semicontinuous in the tuple, and its level one is the intersection of the open strict superlevel sets at $1-1/n$. Neither a continuity assertion for total variation nor equality of the two singularity sets for arbitrary patterns is required.

**Source interfaces.** O §§1–2 give the solution convention, stopped formula, excursion bound, smooth approximation and classical backward solutions. O §§4–5 give the steering and the infimum zero at every prescribed separation for bad tuples. In particular the latter uses equality of times and velocities from the flag construction followed by scaling a fixed pair. The energy comparison uses the joint time-position observation. T §§1–5 provide the openness and diagonal facts, including absolute-scale normalization. These agree with the target's local data norm and increment symmetry. F's time-one phase variant of the steering follows by shortening the intervals and rescaling, as also checked directly above.

L, Theorem 1, applies since $s(2R-3)=s<1$ at $R=2$. The referenced angular and covariance statements give exactly the original Euclidean estimate with the full receiver range. I read L and ran *python3 -B research/2026-12-13-entropy/code/linear.py* with Python 3.9.6 and assertions enabled. It exited zero with Bernstein leaf/depth pairs $(3,2),(4,3)$ and minimum squared slacks $0.20095625043346$, $0.05859654983444$, $0.02483098810700$, $0.02052128703201$ on the four ranges. There is also a direct way to dispense with the quantitative contrast input for this theorem. By T at a fixed off-target tuple one can choose some $\epsilon>0$ with $[\lambda,\lambda+\epsilon]$ good, and increase $j_0$ until $(\Lambda-\lambda)2^{-j}\le\epsilon$. All subsequent estimates use only goodness of this comparison class.

**Example, lines 347–360.** The order variable in A is $s$, so the two tuples are $(1/2,1,R)$ and $(11/10,1,R)$ in the manuscript's coordinates. A alone reaches $10/19$ and its forecast extension reaches every compact subinterval of $(0,8/(5+\sqrt{89}))$. The claimed closed interval fits because $11\sqrt{89}<105$. A and the extension give a common finite ratio on it and permit every fixed dimension. The transfer in A §8 retains full velocity tails and the original ellipticity and norm. A finite pair of points is relatively closed and hence a relative $G_\delta$ in the metric tuple space. Likewise the irrational orders on this closed segment are obtained by removing a countable union of closed singleton sets. The full class fails throughout that segment by the very input used to choose the contrast. No interpolation conclusion for the optimized class follows.
