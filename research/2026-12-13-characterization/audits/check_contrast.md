# Independent review of the numerical contrast estimate

**13 December 2026 · NO_GAP_FOUND**

I checked the entire six-section argument against the marked target. At every fixed $d\ge1$, $0<s<1$, $0<\lambda\le\Lambda$ with $\Lambda/\lambda\le257/256$, it gives a uniform Euclidean interior Hölder estimate under the classical convention in the checkpoint. The numerical contrast is independent of order and dimension. The exponent and norm constant may depend on the full tuple. This is a written AI review, without formal verification or external peer review.

## Versions and scope

I computed the following Git blob identifiers directly from the files. The main source has SHA-256 `56dad46b1ca827a5b922b9826ed3122a295cd25a6cf9c3c0103475068a8ecda9`. The text between the target markers agrees byte for byte in the checkpoint and launch file.

| Source or role | Git blob |
|---|---|
| `contrast_new.md`, full argument | `34420e0793ba4b2b40ff24903aa62a81cbc1833f` |
| `checkpoint.md`, target and convention | `7be34229145236b0015dda50a5c66b9a05bd1c58` |
| `launch_message.txt`, marked original | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |
| `2026-12-13-thresholds/proof/thresholds.tex` [T] | `50b7746bb5cd83f07008a261c2822928fb35a93c` |
| `2026-12-13-thresholds/notes/uniform_zero.md` | `e4df0045c02b4c87aa8b1fbf388376201ff881ff` |
| `2026-12-11-kinetic-continuation/notes/kinetic_occupation_compactness.md` | `468ce0fb22a01da028b84de90ea0b6638959d55a` |
| `2026-12-11-kinetic-continuation/notes/broad_flight_original_holder.md` | `c7537e36a06818053277ed0b7b95f4f158860832` |

Dated paths are relative to `research/`. I followed [T] §§2–4 through the construction of the particular approximating rows and checked the use of openness in §5. The other notes provide antecedents. The new proof supplies its own occupation and positivity arguments in the compensated setting, so it does not inherit their small-order hypotheses. I also consulted the earlier reviews `review_main.md` (`71043f3c0e812b803008c2d21b31d0d409e829a4`), `review_threshold_2.md` (`9c868e9ef1cf0a9423cf8679f2ad0f4fd5770245`), `occupation_review.md` (`fe46cd9cd608bbfaca6146b853c499e87d2e0d8d`) and `broad_flight_review.md` (`6724069215800d8d45580c64e2f49f9e5719a826`).

## Law and normalization

The symbol normalization follows by scaling the scalar Gaussian mixture and computing its characteristic exponent. The mixing integral converges at zero by the quadratic difference and at infinity by positive order. All angular and normalization factors are then included in $Q$. The identity at $a=1/r$ is exact in every dimension.

The excess has finite rate at each stage, including its unbounded tail. Conditioning on proposal times and marks leaves the additive background free because no acceptance outcomes are conditioned on. The longest gap gives a density bound of size $C((m+1)/t)^{(p+1)d/\sigma}$ by Fourier inversion. Indeed rescaling the two frequencies costs $t^{-d/\sigma}t^{-d(1+1/\sigma)}$. A proposal splits the incoming measure into submeasures, translating one by a fixed velocity. This costs at most a factor of two even for discontinuous acceptance. The Poisson expectation with $2^m$ times a power of $m+1$ is finite at each rate. This justifies taking the full supremum before absorption. Its eventual bound is independent of that expectation.

To establish (1) after any allowed launch, separate marks above $b$ and count their arrivals. The remaining centered martingale has conditional second moment at most $C h b^{2-\sigma}$. Compensation across the difference between cutoffs $b$ and one vanishes by evenness on that bounded annulus. Thus the maximal bound uses no first moment of the initial state or the unbounded marks. The same calculation works after the observation mark in §5.

## Backward evolution and contrast constant

The shear has determinant one and sends the terminal dual velocity to $\eta-l\xi$ in the transform on the initial phase variables. The two noise contributions add in the exponent, giving (2). Halving the Gaussian variances and using only one noise copy gives the physical probability density $\Gamma_l$ with the positive square root transform. It is centrally symmetric. Conditioning along the free intervals gives (3) by telescoping, since on each interval the bounded backward expectation is a martingale and the two independent proposal clocks have no common jumps. This argument need not differentiate a law with infinite moments.

Convolving one factor against each independent copy gives exactly the pairing of $\Gamma_l*\mu_w$ with $\delta_w m$ after averaging opposite marks. The second copy gives the same expression. The inequality
$$
 \int m\,\delta_w m=-\tfrac12\|\tau_w m-m\|_2^2\le0
$$
makes removal of $\varepsilon m/2$ an upper bound. The absolute value of the remaining first factor is at most $\varepsilon m/2$ by physical positivity. This cancels the factor of two from the copies. There is no symmetry assumption exchanging the sender and receiver.

Subtract $D_0(r)/4$ from $D_l(r)$, then minimize over $P$. This gives $k(b)|H|^2$ with $k\ge5/28$ and also works for the smaller subtraction $D_0(r/2)$. For Gaussian marks the squared multiplier has mean $(3-4B+B^4)/2$. Factoring out $(1-B)^2$ leaves at most three. The comparison of $1-B$ to its value at $|H|=1$ follows from monotonicity and concavity in $|H|^2$. For paths with a large endpoint, division by the maximum endpoint norm gives an affine path in the unit ball with one endpoint of norm one. Its squared norm integrates to at least $1/4$, also a lower bound for the original $\sigma$-power integral after scaling to unit duration. Thus the square root transform gives $e^{-b/4}$ when needed for large $|H|$. Plancherel followed by the scalar mixing identity gives (4) with $\sqrt3\varepsilon$ and no extra factor depending on $d,\sigma$. The Gaussian mark average is applied after controlling the row, so no independence between the multiplier and the mark is assumed.

For the secant bound, the second derivative of $\log(12+16\beta^2)$ is $(384-512\beta^2)/(12+16\beta^2)^2\ge-8/9$. The second derivative of $-\log(9-4\beta^2)$ is at least $8/9$. Thus the exponential times $1/k$ is convex, as is its maximum with one. The three values before the maximum are $16/(3e)$, $8e^{-9/4}$ and $(112/5)e^{-7/2}$, bounded by $2,1,1$. The two secants integrate to $25/2$ or less.

At $l=h$ a large endpoint gives $e^{-5}$ in the full transform. In the other case the $\sigma$-power dominates the square. After subtracting the indicated larger Gaussian form, the leading diagonal entry is positive and the determinant in each coordinate is $2608243/196608>0$. Since $p<3$, this suffices for (5). The Gaussian bound on the omitted early times costs $O_*(r^{(N+1/2)\sigma-(p+1)d})$. On the remainder, $l/t\le5r^{\sigma/2}$, allowing the weight ratio $1.001$ at small radii depending only on the fixed tuple. The displayed roundings in §3 give the rigorous upper bound $0.99257079796875$ on the coefficient of $M$ at $\varepsilon=1/256$. No projection, tightness or flight constants enter this coefficient.

## Projection and positive overlap

The moving dual velocity $\eta+(t-u)\xi$ at clock $u$ cancels free flight pathwise. The remaining compensated integrand has finite small-jump second moment and the paired drift uses the cosine difference. For fixed marks the weighted transform in (7) is controlled in squared integral by the physical Gaussian pairing with both factors dominated by $(1+\varepsilon)\mu_t$. A pointwise comparison of transforms would be unjustified. The early differentiated-weight term including $r^{2\sigma}$ costs at most $C_*r^{(N+3/2)\sigma-(p+1)d}$. The extension at zero adds no source.

Averaging the backward identity over durations up to $r^\sigma$ stays within the enlarged velocity frequency ball. At a translated frequency, admissible durations have length at most $4a r^{-1/16}$, so division by $r^\sigma$ gives a gain $40 r^{15/16}$. This is one direction of gain at every $d$. Inserting (6) leaves a squared shell bound $C_*r^{1/16}$. Cauchy–Schwarz against the fixed cutoff transform costs a fixed norm. For a Fourier tail bounded in $L^1$ by $C_M R^{-M}$, taking $M>8pd+1$ offsets the spatial volume $O(r^{-pd})$ at $R=r^{-1/16}$. The resulting bounds sum over dyadic $a$. Low frequencies have uniform time continuity from the compact velocity cutoff and paired generator. Tight starts and (1) give spatial frequency equicontinuity. The Fourier tail and Plancherel now give strong $L^2$ compactness for fixed cutoffs, and tightness gives strong $L^1$ compactness first with cutoffs and then without them. Only the cutoff bound is needed uniformly in the launch piece of the flight argument.

Marking the full background for observation leaves its compensator and the physical path unchanged. The pre-state eligibility and absence of earlier selections are predictable. The selected mark has uniform absolute postvelocity, and future drivers after selection have independent increments. Omitting tiny marks from selection costs $O(h^{d+\sigma}\delta^d)$ in probability without omitting them from the actual path. This justifies the first-selection law also at infinite background variation. Averaging at a time with density $1/h$ on one retained window gives precisely the lower domination by $c h^{1+\sigma}\zeta_h$.

On a launch cube the scaled future has the same class of deterministic rows with cutoff $e/r$. The retained path lies in a fixed velocity ball. The unrestricted occupation with a cutoff dominates its submeasure, avoiding an application to a future-conditioned law. Returning to physical space costs $(hr)^{-d}$ in the squared norm. Bounded overlap of the translated tubes and $\sum p_j^2\le\max p_j\le C(hr)^d$ cancel this cost. Averaging prehistory and changing $(s,\tau)$ to $(t,\tau)$ with determinant one require no fixed-time density trace. The ideal endpoint is uniform on the ball of radius $\tau D$ about $X_s$, covering the desired testing box. Conditional retention with probability at least half and the displacement bound give the test lower bound. First approximate the trimmed set in both norms, then choose $h$ small, then hold it fixed through the sequence limit. Any positive-measure zero set of a limit would contradict this bound. Simultaneous strong limits therefore have positive overlap.

## Original classical solutions and the martingale argument

In [T] the affine normalization changes the multiplier by $\ell r^{-\sigma}$ and the source by $\ell$. The core estimates extend to the mapped top by interior continuity. The bounded centers give a uniform inverse Lipschitz constant at fixed scales. In the transfer, clipping the exterior leaves the equation a.e. by Fubini. The capped seminorm and continuity of trimmed paired operators use individual interior regularity as specified in the checkpoint. The far-tail bound vanishes by $D_j L_j^\gamma\ge(1-\gamma)S_j$ and $a_j>\gamma$. The intermediate tail is bounded by $C K^{\gamma-\sigma_-}$. Thus no receiving data are silently discarded.

The sheared free evolution in [T] uses centered jumps $(-tj,j)$, with finite variance at small sizes. At each fixed cutoff the remaining nonlinearity is locally Lipschitz on bounded uniformly continuous phase derivative spaces and the top derivative enters linearly once the lower derivative norms are bounded above. The resulting solutions have the bounded phase derivatives needed here. In the doubled comparison one fixes the quadratic penalty by equicontinuity, takes the translation ball sufficiently large for the chosen annulus, and passes in the input index with the small cutoff fixed. The independent variations cost $O(k e^{2-\sigma_+})$, and the common translations leave the quadratic penalty unchanged. With $q>\gamma_0$ the localization radius for the guide is uniform as $\gamma$ decreases. This permits the oscillation bound on a fixed ball and $\gamma^\gamma\to1$ before the final choice of cutoff. The scaled and translated functions retain the frozen linear multiplier. In particular (10) in [T] and its following formula give exactly a full lower background with even excess zero below a positive cutoff. This stronger property follows from the construction.

Evaluating both phase variables at $c_{d,\sigma}^{-1/\sigma}$ times their arguments multiplies the row by $c_{d,\sigma}$ and changes the cutoff by the inverse phase factor. The anchors remain interior eventually. With $X'=V$ and position argument $-X$ the drift of the sampled solution is $-\mathcal T w_n+L w_n=0$. Localization is harmless because the solutions are globally bounded and the trajectories on the finite interval are a.s. bounded. The quadratic variation includes every jump through any localizing stop, using the true postjump value. Removal of the stops gives
$$
 \mathbb E\int\!\int |\Delta_{\rm jump} w_n|^2(1+q)\,Q(dw)\,d\tau
 \le w_n(\text{anchor})[1-w_n(\text{anchor})].
$$
Indeed the martingale has no continuous noise and its terminal square is bounded by its terminal value. No killed process or boundary replacement is involved.

After the deterministic synchronization, (1) gives tight starting laws. At $|V|\le D_0$ the receiver ball has density bounded below as stated. The squared error of its uniform average is at most twice the squared sender error plus $2(1+D_0)^{d+\sigma}/(c_{d,\sigma}|B_1|)$ times the jump energy density. The omitted velocities cost only their occupation probability. First let the approximation index tend to infinity at fixed $D_0$, then send $D_0$ to infinity. Both laws now use the same profile at the same physical time. Their minimum density integrates to at most twice the sum of these errors, contradicting positivity.

This excludes failure at the closed numerical bound. By the transfer implication in [T], goodness is relatively open and monotone in the ratio, so $R_c(d,s)>257/256$ pointwise. This does not assert a uniform extra margin from openness alone, an explicit Hölder exponent, or sharpness of the numerical threshold.
