# Adversarial audit of the kinetic counterexample

**Verdict** — `NO_GAP_FOUND`

**Provenance and scope.** I am the local Codex subagent assigned the stress audit on 2026-12-11 UTC. I received the review assignment and workspace context. I located the target by its headings in the root checkpoint and read the marked block and the complete numbered TeX. I did not open another review, proof sketch, research document, or external source. I reconstructed the argument directly, with particular attention to temporal boundaries, dependence, uniformity in the number of scales and the jump formula. This is a mathematical review by a model within the same run, without machine verification or external peer review.

| Input | SHA-256 |
| --- | --- |
| `research/2026-12-11-kinetic-continuation/proof/counterexample.tex` | `656f4e4f77183204a57343dc7d89477ecfc1b1411f4c3773b2feb407f5ed7ccb` |
| `checkpoint.md` from the opening target marker through the closing marker, inclusive, with final newline | `7d7f139f5f4f69acb958d449f55d5f381259a66e15db5175ce656025c55afa69` |

## Issues investigated

I found no substantive gap. The highest-risk points are the time ordering of subtractions, the reuse of offsets, and the passage from a rare decision error to a single smooth generator. The following checks explain why each works. The diagonal of the kernel can be assigned zero. The endpoint derivative at time one is taken from within the domain. Even if a two-sided derivative is desired, the same backward construction extends a short distance to negative auxiliary time because the smooth extra multiplier is defined on full time. These are harmless conventions.

## Reconstruction

### 1. Which constants remain fixed

The target asks for a bound depending only on the tuple and uniform over kernels. It suffices to exhibit one tuple for which every positive exponent fails. Here $d=64$, $P=10^4$, $2s=1/P$, $B=10^8$. Choose the integer $b$ sufficiently large once, including the large-background tail constraint. Then $\lambda=b^{-512B}>0$ and $\Lambda=\lambda+C(b)<\infty$ are fixed. The scale count $n$ alone goes to infinity. The construction need not work for a prescribed smaller contrast. The estimates on erasures, displacements and wrong-label acceptance are independent of the deterministic starts, so starts depending on $n$ cause no change in the order of quantifiers.

At each pulse time the integer choice has distance below $3/4$ from the current real argument. The two signs and even error give an even density at each sender. Since $T-t\ge(\epsilon-\zeta)\tau_j$ in the first pulse, both types obey $|w|\le2b^4r_j<1$. At a fixed time the number of active pulses per level is bounded by $d$. The errors have density bounded by $C(b)r_j^{-d}$ and the rate per level by $C(b)b^j$. Thus that level contributes at most $C(b)r_j^{-d-\sigma}$ to the jump density. For any nonzero $w$, summation stops at $r_j\ge |w|/(2b^4)$. The resulting geometric sum gives the fixed upper multiplier bound including overlapping pulses. The integrated extra rate is $O_b(b^n)$, while the expected variation is bounded independently of $n$ by summing $O_b((b^j+2)r_j)$ and the truncated background first moment. These estimates hold for every design.

### 2. Endpoint tests and conditional probabilities

Fix a deterministic observation time, including the possibility $t=1$. For $\tau_j\le t$ the latest start $u$ belongs to $[0,t]$. Earlier pulses of this pair ended before $u$. For a retained pair, $t-u>3\tau_{j+1}$ and $\epsilon+\zeta<1/b$, so its two pulses are complete by $t-2\tau_{j+1}$. No incomplete boundary pulse is used for the sign estimate. A long mark affecting $j<e$ has age at most $2\tau_e\le2\tau_{j+1}$, so it occurs after both pulses, even if it changes the state used by later jumps. The ambiguous level $e$ is erased. This timing also rules out subtracting an old mark in $W_j$ that preceded the start.

Uniformity of the phase implies that the averaged ring intensity for each axis and level $i$ equals $80\log(b)/\tau_i$ on the observation interval. Indeed summing over all integer translates and integrating the phase covers the whole real line once for each of the two translated profiles. Restricting this pointwise intensity to $[0,1]$ preserves the identity. No stationary law of the process is assumed.

I obtain the following tail bounds up to factors $\exp(o_b(1)(n+1))$, uniform in deterministic observation time.

| Discard or count | Check | Upper tail |
| --- | --- | --- |
| Young pairs above $2n$ | Independent phases, probability at most $3/b$, moment $b^{0.8K}$ | $b^{-1.6n}$ |
| Sign or count failures above $n$ | Conditional on phases, full pulse counts have mean $40\log b$. A missed positive sign costs $b^{-20}$, and the upper tail exponent $200\log 5-160$ exceeds 20. Use $b^{2K}$. | $b^{-2n}$ |
| Short pulse erasures above $2n$ | For each $(i,h)$ the union is bounded by its maximum short length. A maximum at least $a$ requires a ring within $2\tau_{i+a}$, costing at most $160(\log b)b^{-a}$. These maxima use independent phases and clocks across pairs. | $b^{-1.6n}$ |
| Short background erasures above $n$ | Bin rate $O(\lambda b^{i+1})$ times length window $2\tau_{i+a-1}$ gives $O(\lambda b^{2-a})$. The moment for $2d\sum m$ costs $O((n+1)\lambda\sum_{a\le B} b^{2+127a})$ in log scale. | $b^{-2n}$ |
| Total long length above $1.1n$ | Conditional peak pulse rate times $2\tau_{i+a}$ gives $O((\log b)b^{2P-a})$. With exponent $0.99$, $2P-0.01B<0$ and $0.99\cdot1.1=1.089$. | $b^{-1.089n}$ |

The background convention at $i=0$ overcounts by one, with the same age formula. Conditional on the phases, the Poisson length counts use disjoint subsets of clock times or background time and mark space. The pulse displacements themselves need no independence. The different discard rules are combined by a union bound.

### 3. Small residuals and congruences

Conditional on phases, the normalized sum $S_*$ uses deterministic weights on clock rings and background marks. A pulse contributes across all levels at most

$$
C b^{9004}\sum_{a\ge1} b^{-Pa}
 + b^{9000-P(B+4)}\sum_{a=0}^B b^{Pa}=O(b^{-996}).
$$

A background mark costs at most $O(b^{9000-P})$, by summing up to the largest eligible level. In a fixed window the expected number of level-$i$ rings is $O((\log b)(1+b^{i-j}))$ even at an adverse phase, by counting periods. Thus the three normalized contributions at level $j$ have means at most $C(\log b)b^{-995}$, $C(\log b)b^{-31000}$, and $C\lambda b^{-995}$ respectively. The last one uses $\tau_j r_{j+1}^{1-\sigma}/r_j=b^{1-P}$. The Poisson exponential bound follows since $b^{200a}-1\le400a\log b$ for each admissible weight $a$. More than $n/d$ bad levels then costs at most $b^{-2n}$ for large $b$, as $200/d=3.125$. This treats shared jumps across levels explicitly. Together the discard probabilities fit below $b^{-1.05n}$ for large $b$ and then large $n$.

For a surviving coordinate, all finer marks are charged in full. Same-level other axes contribute only their small errors. Any coarser short pulse on the same axis would have erased the test, and all other short coarser pulses in the window have $j-i\le B$. Every background mark above $r_{j+1}$ in $[u,t]$ either erases the test or is explicitly corrected. This exhausts the possible remaining effects apart from the two own pulses.

The forecast $X_h+(T-s)V_h$ changes by $(T-s)w_h$ and stays fixed during flight. Starting from the last positive sign resets the corresponding variable modulo one up to the additive noise. A negative sign can at most double the error modulo one. The residual bound $2^{200\log b+2} b^{-9000}$ is $o(b^{-8000})$. The second pulse contributes at most $200(\log b)\zeta$ to the position test, after all first-pulse doublings. Long marks enter linearly with their actual increments after these operations. No earlier state-dependent transformation is inverted.

### 4. Lists and selection of the design

The age and increment cover uses $d+1$ scalar dimensions. Both radius-to-error ratios are bounded by $2000 b^{P(e-i)+8004}$, so dimension constants fit in the claimed extra four powers of $b$. Sorting initial indices, then encoding ordered lengths and types, costs $2^{O(n)}$ even with ties. There is no permutation charge since only sums of corrections are used. For $N\le1.1n/B$, the mesh exponent is at most $65(1.1P+8008\cdot1.1/B)n<72Pn$.

For each long mark, $\sum_{j\le e} r_e/r_j\le2$. Consequently endpoint and excessive rounding-load erasures together cost at most $3dN\le n$ pairs. A retained test has normalized position rounding error at most $5\theta H_j/1000$ and velocity error at most $\theta H_j/1000$. The retained count is at least $64n-64(0.002n+1)-8n>50n$ for large $n$.

Before any deterministic design selection, condition on the phases, true offsets and inputs generating the true path. The wrong offsets are still independent, one pair of uniforms per distinct tested axis and level. For a fixed list and subset, the right-hand comparisons are fixed modulo one. The cost is $(2\theta)^{100n}$. Searching over all subsets and lists leaves $2^{164n} b^{-70000n}\le b^{-2n}$. Reused offsets across times are harmless because only one deterministic time is tested in this calculation. Joint measurability follows using finitely many pulse clocks for fixed $n$, measurable mark sampling, and the absolutely convergent background sum. Integrating first and adding the endpoint yields expected total weighted risk $O((1+C(b)b^n)b^{-1.02n})=o(1)$. A single good design exists for both laws. There is no conditional independence claim for the chosen design.

### 5. From two laws to a classical equation

For $t\le t_0$ with $t<T_c$, the nearer start is correct. With zero initial velocity the chance of stopping early is at most $3C(b)t_0/\delta_n=O_b(b^{-0.001n})$. This cost is paid once at the stopped payoff. In the stopped occupation measure the decoder mismatch contributes at most twice the rate times the integrated late error. Left and right states differ only on a countable set of path times. The predictable factor $\mathbf 1_{t\le T_c}$ includes the terminal jump and has the same time integral as $\mathbf 1_{t<T_c}$.

The density discarded inside $r_n^2$ has integrated mass $O_b(r_n^{2d}r_n^{-d-\sigma})=o(1)$. On the remaining annulus the product of the summed occupation measure and $J$ is finite and invariant under mark reflection. Regularity, a compact cutoff inside the annulus, clipping and nonnegative mollification give smooth approximation within the stated bounds. Reflection averaging preserves the error estimate. The same finite-measure approximation works for the summed terminal laws, including possible atoms. These choices only compare generators on the original paths.

For fixed $n$ let $X_m$ consist of functions with bounded uniformly continuous spatial derivatives through order $m$. The characteristic transform $Y=X-sV$ turns all jumps into translations by $D_s w=(-sw,w)$. Background increments give strongly continuous contractions on $X_m$. The bound $C\min(|w|,1)\|F\|_{X_{m+1}}$ on translated differences in $X_m$ is integrable against $J$. For $F\in X_{m+1}$, truncation of small jumps gives

$$
P_{s,s+h}F-F=\int_s^{s+h}P_{s,l} A_lF\,dl.
$$

Stochastic continuity and dominated convergence justify the short-time derivative. Commuting independent translations in $P_{s,t}=P_{s,s+h}P_{s+h,t}$ then gives $\partial_s P_{s,t}F=-A_sP_{s,t}F$. The smooth annular perturbation acts boundedly on each $X_m$ and strongly continuously in time. Compact velocity support controls time dependence of its spatial argument. The iterated integral series converges in every $X_m$ by the factorial bound. Its integral equation differentiates from $X_{m+1}$ to $X_m$ with the lower endpoint contributing $-B_sG(s)$. This gives the stated classical backward equation.

A finite annular proposal rate with thinning realizes the smooth extra row. In transformed coordinates the jump formula uses bounded derivatives, integrable small increments and bounded payoff differences for the finite count of large jumps. In particular no expected absolute first moment for large jumps enters. The representation gives $0\le U\le1$. For the auxiliary laws, the same stopped formula uses the conditional pulse density at the pre-state. The integrable absolute error is bounded by the occupation discrepancy plus the omitted large-background rate $\lambda|\mathbb S^{d-1}|/\sigma<1/8$. It follows that both initial values differ from their respective labels by at most this constant plus $o(1)$.

### 6. Target hypotheses and contradiction

The simultaneous reflection of time and position gives $-U_s-v\cdot\nabla_xU=L_sU$. The final kernel is measurable, even in the increment at every sender, and between the fixed bounds for every nonzero increment. Absolute convergence follows from bounded spatial derivatives at each stage and $\sigma<1$ near zero, and bounded payoffs at infinity. The whole-space solution supplies all exterior velocities on restriction to $D$, has norm at most one there, and solves the equation with $h=0$. The gap at the upper face exceeds $1/2$ with strict slack for large $n$. Continuity gives a common interior time for the two points for each $n$. Their Euclidean separation is $\delta_n\to0$ with both positions in $B_{1/2}$ and both velocities zero. Thus the seminorm diverges for every fixed positive exponent and the target uniform estimate is refuted for this tuple.
