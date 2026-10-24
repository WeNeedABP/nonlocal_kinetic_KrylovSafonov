# A small-contrast finite-time coupling candidate

**Status: CHECKED PARTIAL THEOREM.** Separate written reviews in `small_contrast_holder_audit.md` and `small_contrast_independent_audit.md` found NO_GAP_FOUND for SH1–SH6 at frozen proof blob `4962c5331f142199a498714e2e0ec9a2bd78e2bb`. This post-audit update changes status text only. The reviews are LLM mathematical reconstructions, not formal verification or external expert certification. The argument below concerns unrestricted measurable radial dependence but assumes a sufficiently small ellipticity contrast. It is not a resolution of the target at arbitrary contrast. The mechanism is a contraction of a fractional kinetic distance, iterated over shrinking physical-time blocks until the two endpoints meet. A single Wasserstein estimate alone is not used as a total-variation estimate.

Write `sigma=2s`. The classical domain is the same explicit local C1(t,x)/C2(v) domain used in AH1 and RF1, with derivatives continuous on compact interior sets and bounded measurable exterior velocity values. The exact target's essential norms are retained.

## SH1 — Candidate statement and normalization

There is `epsilon_*(d,sigma)>0` such that the target estimate holds for every increment-even measurable kernel satisfying

\[
 (1-\varepsilon)a_0|w|^{-d-\sigma}
 \leq K(z,w)\leq(1+\varepsilon)a_0|w|^{-d-\sigma},
 \qquad 0\leq\varepsilon\leq\varepsilon_*,\quad a_0>0.
 \tag{SH1.1}
\]

There is no restriction on dependence on the base, radius or direction. The Holder constants may depend on d,sigma,a0 and epsilon, equivalently on the structural ellipticity parameters in this restricted regime. The hypothesis applies, for example, if `(Lambda-lambda)/(Lambda+lambda)<=epsilon_*`, with `a0=(lambda+Lambda)/2`.

The transformation `t'=a0 t`, `x'=a0 x`, `v'=v` makes a0=1. It changes only the fixed positive interior time/space margins and multiplies the source by 1/a0. The local proof below works with any such fixed margins, so it suffices to write it at a0=1. All constants after reversing that transformation have the permitted dependence.

Fix once

\[
 0<\gamma<\min(1,\sigma),
 \qquad d_*(z,z')=|v-v'|+|x-x'|^{1/(1+\sigma)},
 \qquad c(z,z')=d_*(z,z')^\gamma.
 \tag{SH1.2}
\]

For example take gamma=min(1,sigma)/2. Both d_* and c are metrics: the spatial exponent and the final exponent are at most one. The arguments use two points at the same physical time. The backward spatial drift is -V; reflection of x makes its estimates identical to those for +V.

## SH2 — Actual finite-cutoff processes and the one-block coupling

Consider any two globally extended Borel even coefficient fields k_1,k_2 in `[1-epsilon,1+epsilon]`, each equal to `ell=1-epsilon` for `|w|<delta`, with delta>0. Different coefficient fields are allowed. From any initial state and absolute starting time, construct each process by an additive full stable velocity process of intensity `ell nu(dw)`, plus independent finite-rate proposals of intensity `2epsilon 1_(|w|>=delta)nu(dw)` accepted with current-state probability `(k_i-ell)/(2epsilon)`. At epsilon=0 the residual is absent. Here `nu(dw)=|w|^(-d-sigma)dw`.

The residual has even predictable intensity at most `2epsilon nu`. Its finite-annulus compensated drift vanishes. There are finitely many residual proposals on compact time intervals, so arbitrary Borel base dependence is handled by literal interlacing with the additive stable path. This supplies a measurable path law, the precise stable characteristics, strong Markov restart, and the usual stopped jump formula for classical compact-velocity tests. The construction is uniform in delta; no limiting rough process is asserted.

Let P_i^tau(z_i) denote the endpoint law of one of these processes over duration tau, and let P_0^tau(z_i) denote the free additive process with coefficient ell and the same starting state. Sharing the baseline noise gives an actual path coupling with residual velocity R and position error `int R`. The standard large-/small-jump split yields, for every `0<p<sigma`,

\[
 \mathbb P\{\sup_{r\leq\tau}|R_r|>u\}
 \leq\min(1,C\varepsilon\tau u^{-\sigma}),
 \qquad
 \mathbb E\sup_{r\leq\tau}|R_r|^p
 \leq C_p(\varepsilon\tau)^{p/\sigma}.
 \tag{SH2.1}
\]

Small jumps are a square-integrable compensated martingale; large jumps are counted before the first one. No first moment of the large tail is used. Consequently, for `q=gamma/[sigma(1+sigma)]` and epsilon<=1/2,

\[
 W_c(P_i^\tau(z_i),P_0^\tau(z_i))
 \leq C\varepsilon^q\tau^{\gamma/\sigma}.
 \tag{SH2.2}
\]

The velocity term uses p=gamma in SH2.1. The position term uses p=gamma/(1+sigma) and `sup|int_0^r R|<=tau sup|R|`.

For the free process the endpoint density at unit time has the weighted derivative estimate

\[
 \int_{\mathbb R^{2d}}(1+d_*(z,0)^\gamma)|\nabla p_\ell(z)|\,dz\leq C,
 \qquad 1/2\leq\ell\leq1.
 \tag{SH2.3}
\]

Here is the needed justification, beyond bare symbol comparability. Split the driving stable marks at size one. The small-mark endpoint exponent differs by a uniformly bounded quantity from the full kinetic exponent `c_(d,sigma) ell int_0^1 |eta+r xi|^sigma dr`, where `c_(d,sigma)>0` is the Fourier normalization constant of the raw measure nu, which is bounded below by `c|(xi,eta)|^sigma`. Every derivative of the bounded-mark exponent grows at most polynomially: the first derivative uses sine cancellation near a zero mark, and derivatives of order at least two use the finite bounded-mark moments. Thus the small-mark characteristic function and every derivative are rapidly decreasing; its density and its derivatives are Schwartz. The remaining endpoint noise is compound Poisson. Each of its marks has the form `(r w,w)` with r in [0,1] and has a finite d_*^gamma moment, since gamma<sigma. The compound-Poisson law also has that moment. Convolution of the Schwartz derivative with this probability law proves SH2.3 by the triangle inequality for c. All estimates are uniform for ell in [1/2,1].

A maximal coupling of p_ell and a small translation a has weighted residual cost at most C|a|. Indeed couple the common minimum density identically and couple the two residual densities independently. Its c-cost is bounded by the integral of `C(1+d_*^gamma)` against their absolute difference. Integrating the density derivative along the translation and using SH2.3 bounds this by C|a|. This construction is measurable in the translation and parameters.

Now put `r=d_*(z_1,z_2)>0` and `tau=A r^sigma`, with A>=1. Under the free scaling `(x,v)=(tau^(1+1/sigma)X,tau^(1/sigma)V)`, the two translated endpoint densities differ by

\[
 \left(\frac{x_1-x_2\pm\tau(v_1-v_2)}{\tau^{1+1/\sigma}},
       \frac{v_1-v_2}{\tau^{1/\sigma}}\right),
\]

whose Euclidean magnitude is at most `C A^(-1/sigma)`. The sign is determined by forward/backward drift. The cost scales by `tau^(gamma/sigma)`. Therefore

\[
 W_c(P_0^\tau(z_1),P_0^\tau(z_2))
 \leq C A^{(\gamma-1)/\sigma}r^\gamma.
 \tag{SH2.4}
\]

Combine SH2.2–SH2.4 by gluing to obtain a coupling of the two actual endpoint laws with

\[
 \mathbb E c(Z_1',Z_2')
 \leq\left[C A^{(\gamma-1)/\sigma}
      +C\varepsilon^q A^{\gamma/\sigma}\right]r^\gamma.
 \tag{SH2.5}
\]

Choose A first so that the first term is at most 1/4, then choose epsilon_*<=1/2 so that the second is at most 1/4. This gives a fixed contraction theta<=1/2, uniform in the two kernels, the starting time/states and delta.

### Full marginal block paths, without a coadaptedness assertion

The gluing can retain actual paths. For each actual/free common-noise construction disintegrate the joint block path law with respect to its free endpoint. Couple the free endpoints by the preceding explicit maximal coupling, then sample the two actual block paths from those conditional laws. Each marginal block path has exactly its original process law. Borel measurability in initial states, absolute time and duration follows from the explicit process construction and standard Borel conditional kernels; alternatively such kernels are obtained from refining finite partitions of endpoint space and the conditional-expectation martingale limit on a countable generator of path space.

This path coupling need not be coadapted inside a block. The proof uses only conditional marginal path laws given the **block-start** history, and each marginal's own exit functional. It never asserts an optional-stopping theorem for an arbitrary stopping time in the combined within-block filtration.

## SH3 — Shrinking blocks and localization estimates

Fix an ambient space-velocity product box strictly inside the original equation region, a smaller concentric starting box, and a backward time allowance T0>0 with its whole time interval strictly above the original initial time. All margins are fixed structural numbers after normalization. Let Phi>=0 be a bounded smooth phase-space function, zero on the smaller starting box and at least one on the complement of the ambient box. Its derivatives can be chosen bounded, and

\[
 |(-v\cdot\nabla_x+L_k)\Phi|\leq C_\Phi
\]

at all pre-exit ambient bases, uniformly over the kernels. The spatial transport is bounded there; the velocity jump estimate uses the bounded Hessian, bounded function and stable upper bound. Phi is defined at every possible velocity overshoot.

Choose `rho>0` small enough that `A rho^sigma<T0/2`. Start a pair in the smaller box with r0<rho. At block n, both endpoints have the same physical time `t-s_n`, and distance r_n. Terminate unsuccessfully if r_n>=rho, or if the planned duration `tau_n=A r_n^sigma` would make `s_n+tau_n>=T0`. If r_n=0, terminate successfully. Otherwise draw the coupled block paths of SH2 for duration tau_n. If either marginal leaves the ambient box during its block, declare failure. If neither leaves, take their synchronized endpoints as the next pair and set `s_(n+1)=s_n+tau_n`.

Only block-start histories enter these choices. Write A_n for the event that block n has been reached before any termination; put its planned duration to zero when termination is caused by r_n>=rho, and retain tau_n when termination is caused by the time test. The contraction and removal of nonnegative failed branches give

\[
 \mathbb E[1_{A_n}r_n^\gamma]\leq\vartheta^n r_0^\gamma.
 \tag{SH3.1}
\]

In particular the expected sum of planned durations is bounded by

\[
 \mathbb E\sum_n1_{A_n}\tau_n
 \leq\frac{A\rho^{\sigma-\gamma}}{1-\vartheta}r_0^\gamma
 =:C_T r_0^\gamma.
 \tag{SH3.2}
\]

The probability of distance termination is at most `C r0^gamma/rho^gamma`, by Markov's inequality and summing SH3.1. Time termination implies that the accumulated planned durations are at least T0, so its probability is at most `C_T r0^gamma/T0`.

### Ambient exits charged by marginal own stops

In a launched block, let sigma_i be its duration capped by **that marginal's own** first exit from the ambient box. Its conditional path law is the actual one, so its stopped Dynkin formula gives

\[
 \mathbb E[\Phi(Z_i(\sigma_i))\mid\hbox{block start}]
 \leq\Phi(z_i)+C_\Phi\tau_n.
\]

If either exits, the sum of these two stopped Phi values is at least one. If neither exits, it equals the sum at the next synchronized endpoints. Consequently

\[
 \mathbb P(\hbox{ambient failure in block}\mid\hbox{start})
 +\mathbb E[1_{\rm no\ ambient\ failure}
            (\Phi(z_1')+\Phi(z_2'))\mid\hbox{start}]
 \leq\Phi(z_1)+\Phi(z_2)+2C_\Phi\tau_n.
 \tag{SH3.3}
\]

Telescoping at block starts, dropping nonnegative potential on other terminated branches, and using Phi=0 at both initial states proves

\[
 \mathbb P(\hbox{any ambient failure})
 \leq 2C_\Phi C_T r_0^\gamma.
 \tag{SH3.4}
\]

Combining the three kinds of failure gives `P(failure)<=C r0^gamma`. This argument does not stop one marginal at the other marginal's exit, and uses no unproved joint-filtration martingale property.

### Convergence on an infinite successful chain

SH3.1 and Tonelli give `sum 1_(A_n) r_n^gamma<infinity` almost surely. On an infinite nonfailed chain, r_n tends to zero and `sum tau_n<=T0`. For either actual marginal block, the uniform stable maximal estimate gives

\[
 \mathbb E\left[\sup_{0\leq u\leq\tau_n}|V_i(u)-v_i|^\gamma
       \mid\hbox{block start}\right]
 \leq C\tau_n^{\gamma/\sigma}=C A^{\gamma/\sigma}r_n^\gamma.
 \tag{SH3.5}
\]

This holds for the full coefficient class under consideration and uses only its stable upper bound and evenness. Summing expectations shows that the sum of these fractional block suprema is finite almost surely on the infinite chain. Since gamma<1, this implies that the sum of the block velocity suprema themselves is finite (all but finitely many are at most one). Both velocity endpoint sequences therefore converge. Positions converge because the whole nonfailed path stays in the bounded ambient velocity box and the total block time is finite. Their endpoint distance tends to zero, so the two limiting phase points agree at the common limiting physical time. The limit lies in the compact closure of the ambient box, still strictly inside the equation region and above the initial time.

No martingale problem is claimed at the accumulation time. The pathwise endpoint convergence and the already valid finite-block comparisons are sufficient below.

## SH4 — Essential norms and pointwise extremal comparisons

Let `M=||f||_(L infinity(D))` and `H=||h||_(L infinity(Q))`. First clip the exterior-velocity values of f to [-M,M]. Interior continuity leaves every interior value and derivative unchanged. Fubini preserves the collision equation almost everywhere; altered receiving velocities are separated from each fixed compact interior base region. This is the essential-norm repair already verified in CB7. If M=0 the conclusion is immediate.

Take a smooth velocity cutoff chi, equal to one near every ambient comparison velocity and supported strictly inside B1, and put `G=chi f`. Its absolute value is at most M at all velocities. For bases in the comparison region, the tail difference between L_kG and L_kf is bounded by `C Lambda M`, because altered receiving velocities are a fixed distance away. Hence almost everywhere

\[
 TG-\mathcal M^+G\leq H_0,
 \qquad TG-\mathcal M^-G\geq-H_0,
 \qquad H_0=H+C\Lambda M.
 \tag{SH4.1}
\]

Here M^+ and M^- are the upper and lower translation-invariant stable extremal operators for this small ellipticity interval. Both are continuous on the compact classical comparison region, by dominated second differences and the compact velocity cutoff; TG is continuous too. Thus SH4.1 holds **everywhere**, with no representative convention for h needed.

Select the exact maximizing and minimizing even Borel coefficients for the second differences of G: the upper coefficient uses the upper ellipticity value on positive second differences and the lower value on negative ones; the lower coefficient reverses these assignments. Extend them outside the comparison region by ell. Replace both by ell for increments below delta. Their operators differ from M^+G and M^-G by at most

\[
 e_\delta=C_G\delta^{2-\sigma}\longrightarrow0
\]

uniformly on the compact comparison bases. The individual classical Hessian bound may enter C_G; it will be removed by taking delta to zero for this fixed function.

Use the maximizing cutoff process for the first point and the minimizing cutoff process for the second. At every relevant base,

\[
 TG-L_{+,\delta}G\leq H_0+e_\delta,
 \qquad TG-L_{-,\delta}G\geq-(H_0+e_\delta).
 \tag{SH4.2}
\]

These are two potentially different kernels, which SH2 explicitly permits. Both actual processes are in the exact finite-cutoff class. Spatial and time test cutoffs can be added outside the stopping region to justify the jump formula without changing any relevant derivative or collision value.

## SH5 — Optional telescoping at synchronized block endpoints

For a launched block, apply the two one-sided comparisons to G along each marginal up to its own exit capped by the block duration. Given the block-start history they yield

\[
 G(t-s_n,z_{1,n})-G(t-s_n,z_{2,n})
 \leq\mathbb E[G_1(\sigma_1)-G_2(\sigma_2)\mid\hbox{start}]
       +2(H_0+e_\delta)\tau_n.
\]

On an ambient-failure branch the difference of these two, possibly unequal-time, stopped values is at most 2M. On a nonfailed block they are at the next synchronized endpoints. Distance/time termination also costs at most 2M. Iterating this finite-block inequality therefore gives

\[
 G(t,z_1)-G(t,z_2)
 \leq \mathbb E[1_{A_N}(G(t-s_N,z_{1,N})-G(t-s_N,z_{2,N}))]
       +2M\,\mathbb P(\hbox{failure before stage }N)
       +2(H_0+e_\delta)\mathbb E\sum_{n<N}1_{A_n}\tau_n.
 \tag{SH5.1}
\]

The harmless convention is that a successful meeting contributes zero thereafter. On an infinite nonfailed chain the first difference tends to zero by SH3 endpoint convergence and uniform continuity of the fixed classical G on the compact closure of the comparison region. On a terminated chain its indicator eventually vanishes. Its absolute value is at most 2M, so dominated convergence applies. Let N tend to infinity and use SH3 to obtain

\[
 G(t,z_1)-G(t,z_2)
 \leq C(M+H+e_\delta)\,d_*(z_1,z_2)^\gamma.
\]

Interchange the points and their extremal roles for the reverse inequality. On the smaller starting box G=f. Finally let delta decrease to zero, **after fixing this function and comparison geometry**, to get the uniform equal-time modulus

\[
 |f(t,x,v)-f(t,x',v')|
 \leq C(M+H)
       (|v-v'|+|x-x'|^{1/(1+\sigma)})^\gamma.
 \tag{SH5.2}
\]

The constants never contain C_G, delta, radial complexity, or derivatives of the original coefficient. Pairs with distance above the fixed small starting threshold are covered by the bound 2M. Covering the target interior by the fixed-margin comparison boxes makes SH5.2 uniform there and on a slightly larger compact interior region needed for the time comparison.

## SH6 — Time continuity and the claimed Euclidean norm

To compare `(t,x,v)` and `(t-h,x,v)` in the final interior, use either extremal cutoff process backward for duration h, capped by its own ambient exit. The exit probability is at most C h by the same smooth Lyapunov argument. Up to exit its velocity is bounded. The stable maximal estimate and position integration give, with `a=gamma/(1+sigma)`,

\[
 \mathbb E|V_h-v|^\gamma\leq C h^{\gamma/\sigma},
 \qquad
 \mathbb E|X_h-x|^{a}
 \leq C h^{a}+C h^{\gamma/\sigma}.
\]

The first term in the second bound is the bounded initial transport velocity. On the no-exit event apply the equal-time estimate SH5.2 at time t-h; on exits charge 2M. The one-sided source comparison costs `(H_0+e_delta)h`. Use both extremal inequalities and let delta decrease to zero to conclude

\[
 |f(t,x,v)-f(t-h,x,v)|
 \leq C(M+H)h^{\gamma/(1+\sigma)}
\]

for h below a fixed margin. Larger time differences use the boundedness estimate. Combining this with SH5.2 yields the Euclidean Holder exponent

\[
 \alpha=\frac\gamma{1+\sigma}\in(0,1)
\]

and the exact target-shaped norm bound under the small-contrast hypothesis SH1.1. The proof works in every dimension d>=1. Its stated partial scope, including full marginal-block construction and telescoping bookkeeping, has received the two separate written reviews recorded above. It establishes no estimate at unrestricted ellipticity contrast.
