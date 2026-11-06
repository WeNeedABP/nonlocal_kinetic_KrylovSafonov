# Holder estimates near a time-dependent additive reference

**Status: CHECKED PARTIAL THEOREM.** `time_reference_audit.md` reports NO_GAP_FOUND for TR1–TR4 at frozen proof blob `f84bd652d6ade644085a820c72e7f5bca33668a9`. This post-audit update changes status text only. The proof and its changed interfaces also received a complete root reconstruction. These are written LLM mathematical checks, not formal verification or external expert certification. The exact new input is absolute continuity of each finite-perturbation endpoint law, proved from the last proposed jump. It permits a measurable time-dependent reference without upgrading an almost-everywhere operator inequality by continuity. No unrestricted-contrast target theorem is claimed.

Dependencies: the fixed-reference density and coupling argument AR1–AR4 in `additive_reference_holder.md`, frozen blob `52bca3182baa9a51b2a881753d25ed247f6e2272`; the localized block proof SH3–SH6 in `small_contrast_holder.md`, frozen blob `4962c5331f142199a498714e2e0ec9a2bd78e2bb`. The latter proof has two independent NO_GAP_FOUND reviews. This note supplies every changed interface before invoking its block iteration.

## TR1 — Precise statement and Borel representatives

Let `sigma=2s`, `nu(dw)=|w|^(-d-sigma)dw`, and let k0(t,w) be an increment-even measurable function with

\[
 0<\lambda_0\leq k_0(t,w)\leq\Lambda_0<\infty.
 \tag{TR1.1}
\]

It is independent of x and v, but may depend arbitrarily on t and w. Suppose the target kernel is `K(t,x,v,v+w)=k(t,x,v,w)nu(dw)/dw` and

\[
 |k(t,x,v,w)-k_0(t,w)|\leq\varepsilon\lambda_0,
 \qquad k(t,x,v,-w)=k(t,x,v,w).
 \tag{TR1.2}
\]

Then there is `epsilon_*(d,sigma,Lambda0/lambda0)>0` such that for `epsilon<=epsilon_*` the target Holder estimate holds. Its constants depend only on d,s,lambda0,Lambda0. The classical and essential-norm conventions are exactly those in AR1 and SH1. This is a proper subclass of the target, since the uniformly small perturbation about one additive time-dependent reference is an additional hypothesis.

Normalize lambda0=1 as in AR1 and put R=Lambda0/lambda0. Fix `gamma=min(1,sigma)/2`, the metrics d_* and c from AR1.3, and epsilon<=1/2. Extend the coefficients to all times and phase points needed for unstopped comparison paths, using any admissible additive reference outside the given region.

If the given measurable coefficients are not already Borel, choose Borel representatives. First symmetrize and clip the representative of k0 to [1,R]. Then symmetrize the representative of k in w and clip it at each (t,w) to `[k0(t,w)-epsilon,k0(t,w)+epsilon]`. These operations preserve the coefficients jointly almost everywhere, produce Borel even coefficients with the bounds at every point, and extend in a Borel manner outside the equation region. For every compact classical test G, Fubini preserves its collision operator at almost every base: the second-difference integrand is integrable near zero and at infinity under the uniform stable bounds. Consequently the original equation and all cutoff inequalities below are preserved almost everywhere. We henceforth use these Borel representatives. No claim of pointwise preservation on an exceptional base set is needed.

## TR2 — Time-inhomogeneous additive noise and finite proposals

Set `b(t,w)=k0(t,w)-epsilon`, so `1/2<=b<=R`. A Poisson random measure with deterministic intensity `b(t,w)dt nu(dw)` constructs an additive, time-inhomogeneous symmetric velocity process with independent increments. Its small-jump part is the usual compensated limit; finite-annulus drifts vanish by symmetry. Integrating its velocity gives the kinetic position coordinate.

For either forward or backward physical time, the centered endpoint noise on a deterministic interval of positive length tau has a density. After kinetic scaling, its exponent is of the form

\[
 \Psi_{t,\tau}(\xi,\eta)
 =\int_0^1\int
 [1-\cos((\eta\mathbin{\pm}r\xi)\cdot w)]
 a_{t,\tau}(r,w)\nu(dw)\,dr,
 \qquad \tfrac12\leq a_{t,\tau}(r,w)\leq R.
 \tag{TR2.1}
\]

The coefficient a is a rescaled and time-reversed version of b; its precise time parameterization is immaterial to the displayed bounds. The proof of AR2.3 applies with a(r,w) under the r integral: its lower bound gives

\[
 \Psi_{t,\tau}(\xi,\eta)
 \geq c(d,\sigma)|(\xi,\eta)|^\sigma,
\]

the large-mark exponent is uniformly bounded, and derivatives of the bounded-mark exponent have the same uniform polynomial bounds. The large-mark component is again compound Poisson with uniformly bounded c-moment. Therefore the normalized densities p_(t,tau) satisfy

\[
 \int(1+c(z,0))|\nabla p_{t,\tau}(z)|\,dz
 \leq C(d,\sigma,R).
 \tag{TR2.2}
\]

The densities are jointly Borel in absolute starting time, positive duration and endpoint, by Fourier inversion with the uniform exponential dominating function. These statements hold for every starting time, regardless of discontinuities of b.

For delta>0 define

\[
 k_\delta(t,x,v,w)=
 \begin{cases}
 b(t,w),&|w|<\delta,\\
 k(t,x,v,w),&|w|\geq\delta.
 \end{cases}
 \tag{TR2.3}
\]

Construct its process by the additive baseline b and an independent Poisson process of proposals of intensity `2epsilon 1_(|w|>=delta)nu(dw)dt`, with independent uniform marks. A proposal w at a current base is accepted if its uniform mark is at most `(k-b)/(2epsilon)`. When epsilon=0 no proposals are used. The proposal rate is finite for each fixed delta. This explicit interlacing construction yields the Borel full path law and its jump characteristics without requiring base regularity.

The actual/reference error process has predictable symmetric intensity at most `2epsilon nu`. Thus the residual moment estimate AR3.1 and the coupling estimate AR3.2 hold unchanged. TR2.2 replaces the reference estimate in AR2.5. For two initial states at the same physical time and `tau=A d_*(z1,z2)^sigma`, the resulting actual endpoint coupling satisfies

\[
 \mathbb E c(Z_1',Z_2')
 \leq\left[C_0(d,\sigma,R)A^{(\gamma-1)/\sigma}
 +2C_1(d,\sigma)\varepsilon^{\gamma/[\sigma(1+\sigma)]}
                         A^{\gamma/\sigma}\right]
 c(z_1,z_2).
 \tag{TR2.4}
\]

Choose A and then epsilon_* to make the bracket at most 1/2. The full marginal path lifting, uniform stable maximal estimates and Lyapunov bounds also apply exactly as in AR3. The next lemma supplies the a.e comparison interface absent from AR4 for a measurable time-dependent reference.

## TR3 — Absolute continuity from the last proposed jump

Fix delta>0, a deterministic initial physical time and phase point, and a deterministic positive elapsed time r. The full, unstopped k_delta process has an absolutely continuous law in the entire phase space at elapsed time r.

Indeed, condition on the complete proposal configuration up to r: all proposal times, increment marks and uniform marks. This is a finite configuration independent of the additive baseline. Almost surely no proposal occurs exactly at r. Let q<r be its last proposal time, with q=0 if there were no proposals. Conditional on the configuration, q and all proposal data are deterministic. The state immediately after q is a measurable function of the baseline path up to q and of the conditioned proposal data up to q. Acceptance decisions do not use any future baseline increments.

The additive baseline increments after q are independent of its past, also under this conditioning, because the entire proposal configuration is independent of the baseline. There are no further proposals before r. Conditional on the state after q, the endpoint at r is its deterministically transported value plus the full integrated additive endpoint noise over the interval (q,r). That noise has an absolutely continuous density by TR2.1. Hence its convolution with any distribution of the post-q state is absolutely continuous. Integrating over all proposal configurations proves the assertion. This argument uses the last **proposed** jump; replacing it by the last accepted jump would not supply the stated independence.

No density bound uniform in delta, q or the proposal configuration is claimed or required. Only absolute continuity is used.

It follows that the spacetime occupation measure of this process is absolutely continuous with respect to `dt dx dv` on every finite interval. If N is a spacetime null set, its phase-space section is null for almost every physical time. Apply endpoint absolute continuity at the corresponding elapsed times and integrate by Tonelli. The same conclusion holds when occupation is stopped at the process's own exit or any bounded stopping time, since the stopped occupation is bounded by the full occupation measure.

All these conclusions hold from every deterministic starting time and state. Thus they also hold conditionally at a block start in the noncoadapted coupled construction: conditional on the joint block-start history, each marginal has precisely its prescribed original path law. No within-block joint-filtration martingale assertion is involved.

## TR4 — A.e source bounds, block comparison and the conclusion

Let `M=ess sup_D|f|`, `H=ess sup_Q|h|`. Clip exterior f to [-M,M], leaving interior f unchanged by continuity and preserving the equation almost everywhere by Fubini. With a smooth velocity cutoff chi equal to one on the comparison velocities and supported inside B1, put G=chi f. The separated tail cutoff costs at most `C(R+1)M` on compact comparison bases. The Borel representative repair in TR1 preserves the a.e equation. Therefore, with k_delta from TR2.3,

\[
 |TG-L_{k_\delta}G|
 \leq H_0+e_\delta\quad\text{a.e. on comparison bases},
 \qquad H_0=H+C(R+1)M,
 \tag{TR4.1}
\]

where

\[
 e_\delta
 \leq C\varepsilon\|D_v^2G\|_{\infty,\mathrm{compact}}
                 \delta^{2-\sigma}\longrightarrow0.
 \tag{TR4.2}
\]

The expression on the left of TR4.1 is a bounded Borel function on each fixed compact comparison region: the classical test has uniformly bounded derivatives there and bounded tails, and the coefficients satisfy the stable bound. Its possible exceptional base set has zero spacetime occupation by TR3. The classical stopped jump formula thus yields, from **every** comparison starting point, for the backward process stopped at its own exit capped by any allowed deterministic duration tau,

\[
 |G(t,z)-\mathbb E G(t-\zeta,Z_\zeta)|
 \leq(H_0+e_\delta)\mathbb E\zeta
 \leq(H_0+e_\delta)\tau.
 \tag{TR4.3}
\]

Smooth space and time cutoffs outside the comparison region justify the global test formula, without changing it up to this stop. This step uses the actual coefficient k_delta for both signs; no continuous extremal operator or selected extremal kernel is needed.

Use two copies of this same k_delta process, coupled in blocks by TR2.4. Their full marginal paths satisfy the hypotheses of SH3. The three failure probabilities and total expected planned duration are therefore bounded by `C d_*(z1,z2)^gamma`. Subtract the two one-sided consequences of TR4.3. At each block start the endpoint difference is bounded by the expected next difference on the nonfailed branch, plus 2M on failed branches and `2(H0+e_delta)tau` for the source. Each comparison uses only its marginal's own exit. Consequently SH5's finite-block telescoping and its infinite-successful-chain limit give

\[
 |f(t,z_1)-f(t,z_2)|
 \leq C(M+H+e_\delta)d_*(z_1,z_2)^\gamma.
\]

For this fixed classical function and comparison geometry, let delta decrease to zero. No uniform absolute-continuity estimate or limiting rough process is required: each delta gave the same modulus constant, and the test-dependent error alone tends to zero. The equal-time estimate is uniform on fixed interior compacts. The own-exit one-process time comparison in SH6 uses TR4.3 and the already verified stable maximal and Lyapunov bounds, so it gives the time exponent `gamma/(1+sigma)`. Together these yield the target Euclidean Holder norm with

\[
 \alpha=\frac{\gamma}{1+\sigma}\in(0,1).
\]

Undoing the lambda0 normalization proves TR1. This argument is uniform over all measurable time-dependent references in TR1.1 and all perturbations in TR1.2, subject to the single additional small-perturbation condition.
