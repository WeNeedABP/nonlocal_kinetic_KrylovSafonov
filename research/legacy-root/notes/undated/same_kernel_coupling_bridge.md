# A same-kernel contraction would suffice at arbitrary contrast

**Status: CONDITIONAL auxiliary theorem; author checked, independent audit pending.** This note removes two unnecessary strengths from a prospective coupling proof: comparison of different kernels and coefficient-perturbation stability. The latter is false uniformly by VRS1–VRS7 in `variable_reference_stability.md`. The same-kernel contraction below remains unproved for the full class. Nothing here claims the target is resolved.

Dependencies are the checked shrinking-block, own-exit argument SH3–SH6 in `small_contrast_holder.md` (mathematical body frozen `4962c5331f142199a498714e2e0ec9a2bd78e2bb`) and the last-proposed-jump argument TR3 in `time_dependent_reference_holder.md` (frozen `f84bd652d6ade644085a820c72e7f5bca33668a9`). This note verifies their changed full-contrast interfaces.

## SK1 — The sole hypothetical coupling estimate

Put `sigma=2s`, `nu(dw)=|w|^{-d-sigma}dw`. For every positive cutoff delta, consider every globally extended Borel coefficient satisfying

\[
k_\delta(t,x,v,w)=k_\delta(t,x,v,-w),\qquad
\lambda\le k_\delta\le\Lambda,
\qquad k_\delta=\lambda\quad (|w|<\delta).
\tag{SK1.1}
\]

Use the actual backward kinetic process from a physical time t, with decreasing physical time, `dX_r=-V_r dr`, and velocity jump coefficient `k_delta(t-r,X_r,V_r,w)`. Assume that there are structural constants

\[
0<\gamma<\min(1,\sigma),\quad A>0,\quad0<\theta<1
\]

such that, for every such single coefficient and every two starts at the same physical time, with

\[
r=d_*(z,z')=|v-v'|+|x-x'|^{1/(1+\sigma)},
\quad \tau=Ar^\sigma,
\]

the two endpoint laws admit a coupling satisfying

\[
\mathbb E\,d_*(Z_\tau,Z'_\tau)^\gamma\le\theta r^\gamma.
\tag{SK1.2}
\]

The assertion is needed only on durations and starts used inside fixed comparison boxes, with arbitrary admissible global extensions. It must be uniform in delta. The **same** coefficient is used for both marginals; no comparison between distinct kernels is assumed.

For a fully explicit premise, require a measurable choice of these endpoint couplings as a function of the common starting time and pair of starting states. Equivalently one may assume the Wasserstein bound with a strict contraction margin and use measurable near-optimal endpoint couplings, followed by regular conditional full-path laws, exactly as in SH2. This measurable lifting is part of the premise/interface, not a claim that the within-block pair is coadapted. The finite-proposal marginal path laws below are Borel in the starting parameters.

## SK2 — Actual processes and qualitative absolute continuity for all contrasts

Every (SK1.1) process has the following representation. Use a **full** additive symmetric stable velocity process of intensity `lambda nu(dw)dr`. Independently use finite proposals of intensity

\[
(\Lambda-\lambda)\mathbf1_{\{|w|\ge\delta\}}\nu(dw)dr,
\]

with independent uniform marks; accept a proposal at a current base with probability `(k_delta-lambda)/(Lambda-lambda)`. If `Lambda=lambda`, no proposals are needed. The resulting kernel is exactly (SK1.1), including below delta. This is an alternative splitting of CB7's truncated-small-noise construction; it permits the full additive density lemma without any perturbative restriction. There are finitely many proposals on each finite interval, and the recursion is measurable for arbitrary Borel base dependence.

For a deterministic interval of length h>0, the centered full additive kinetic endpoint has characteristic exponent

\[
\lambda c_{d,\sigma}\int_0^h|\eta\mathbin{\pm}(h-r)\xi|^\sigma\,dr,
\tag{SK2.1}
\]

where `c_{d,sigma}>0` is the normalization of the raw Levy measure. For fixed h this is bounded below by a positive multiple of `|(xi,eta)|^sigma`, by finite-dimensional compactness applied to the affine function under the integral. Its characteristic function is integrable, so Fourier inversion gives an absolutely continuous endpoint law. Only existence of a density is needed, not a uniform bound as h decreases.

Fix any deterministic start and elapsed time h>0. Condition on the entire independent finite proposal configuration up to h, including uniform marks. Its last **proposed** time q is strictly less than h almost surely; take q=0 when there is no proposal. Conditional on this configuration, the state after q depends only on the additive path through q. Its subsequent additive increments are independent of that state, and there are no further proposals. The endpoint is therefore an affine translate of independent additive kinetic noise over the positive interval `(q,h)`, mixed over the state after q. It is absolutely continuous. Mixing over the proposal configuration proves endpoint absolute continuity from every deterministic start.

By Tonelli, each such process has spacetime occupation absolutely continuous with respect to `dt dx dv`. Its occupation before its own exit or any bounded stopping time is dominated by the full occupation and is also absolutely continuous. The conclusion remains valid conditionally at a coupled block start because each full marginal block law, conditional on the pair's preceding block history, is exactly this original law. No density estimate uniform in delta, no within-block joint optional stopping, and no limiting rough process are used.

## SK3 — Actual-kernel comparison with essential norms

Use the same explicit classical domain as SH and CB7: local `C^1` regularity in t,x and `C^2` regularity in v, with compact-continuous derivatives. Put

\[
M=\|f\|_{L^\infty(D)},\qquad H=\|h\|_{L^\infty(Q)}.
\]

Interior continuity gives the pointwise bound M there. Clip exterior values to `[-M,M]`; the equation is unchanged almost everywhere by Fubini, and the interior values are unchanged. If needed choose Borel representatives of the coefficient, symmetrize in w, and clip to `[lambda,Lambda]`. This changes the collision operator only on an almost-everywhere exceptional set of bases, by the stable absolute second-difference bound. No pointwise preservation of the original equation on exceptional bases is asserted.

Choose a smooth velocity cutoff chi, equal to one on a fixed compact comparison region and supported strictly inside B1, and set `G=chi f`. Its values are bounded by M, with all nonzero velocity values inside the classical region. The separated velocity tail contributes at most `C Lambda M` to the equation at comparison bases. Replace the repaired original coefficient below delta by lambda and leave it unchanged above delta, extending it admissibly outside the comparison region. For delta below its fixed velocity margin,

\[
|TG-L_{k_\delta}G|
\le H_0+e_\delta\quad\text{almost everywhere},
\qquad H_0=H+C\Lambda M,
\]

\[
e_\delta\le C_{d,\sigma}(\Lambda-\lambda)
 \|D_v^2G\|_{\infty,\mathrm{compact}}\delta^{2-\sigma}
\longrightarrow0.
\tag{SK3.1}
\]

This expression is Borel and bounded on a fixed comparison compact. SK2 says that its exceptional spacetime-null set is occupied for zero time, from every starting point. The classical stopped jump formula for this actual kernel therefore yields

\[
\left|G(t,z)-\mathbb E G(t-\zeta,Z_\zeta)\right|
\le(H_0+e_\delta)\mathbb E\zeta,
\tag{SK3.2}
\]

where z is any comparison start and `zeta` is that marginal's **own** exit capped by the prescribed block duration. Smooth outer t,x cutoffs justify a global test formula and do not change it before the stop. Both signs use the same actual coefficient. In particular continuous extremal operators and two distinct maximizing/minimizing kernels are unnecessary in this bridge.

## SK4 — Conditional implication to the target-shaped estimate

Lift each coupling in SK1 to full marginal block paths by conditioning the original path laws on their endpoints. Conditional on the complete preceding pair history, each marginal still has the original process law. Run the shrinking blocks from SH3: at an active block start with distance `r_n`, use duration `tau_n=A r_n^sigma`, stopping the iteration on a fixed separation threshold, fixed cumulative-time budget, or either marginal's own ambient exit. All comparisons on an exited block use its own stopped endpoints; on a successful block they are the synchronized endpoints.

The contraction and `0<gamma<sigma` give

\[
\mathbb E[\mathbf1_{\mathrm{active},n}r_n^\gamma]
\le\theta^n r_0^\gamma,
\qquad
\mathbb E\sum_n\mathbf1_{\mathrm{active},n}\tau_n
\le\frac{A\rho^{\sigma-\gamma}}{1-\theta}r_0^\gamma.
\tag{SK4.1}
\]

As in SH3, a possible final unlaunched duration is included in the time-budget estimate. The separation and time-budget failure probabilities are `O(r_0^gamma)`. A bounded smooth nonnegative phase-space cutoff Phi, zero on the initial inner region and at least one on ambient exit, satisfies

\[
|(-v\cdot\nabla_x+L_{k_\delta})\Phi|\le C
\]

before exit, by only the stable upper bound and the fixed geometry. Conditional own-marginal Dynkin, with the two own exit times, yields the SH3 nonnegative-potential telescope. It bounds the ambient-exit probability by `C E sum tau_n`, hence also `O(r_0^gamma)`. Removing nonnegative potentials on all other terminated branches is legitimate. No joint-filtration stopping formula is invoked.

Subtract (SK3.2) for the two starts, and telescope over finitely many active blocks. The accumulated source is bounded by `2(H_0+e_delta) E sum tau_n`; every failed branch costs at most `2M`. On an infinite successful chain, `r_n` tends to zero and the sum of durations is at most the fixed budget. The corresponding physical times and phase points stay in a closed comparison region strictly inside the classical domain. Uniform continuity of G there makes the endpoint differences tend to zero. Thus the finite telescopes and dominated convergence give

\[
|f(t,z)-f(t,z')|
\le C(M+H+e_\delta)d_*(z,z')^\gamma.
\tag{SK4.2}
\]

For this fixed function, let delta decrease to zero. The constants in the assumed contraction and all preceding structural estimates are independent of delta. The only test-dependent term is `e_delta`, which vanishes before the final norm bound is taken. There is no passage to a rough limiting process.

Finally the one-process own-exit comparison (SK3.2), the stable maximal/moment bounds, and (SK4.2) give the SH6 time estimate. Explicitly, over a small duration h inside a comparison box, the velocity cost has expectation `O(h^{gamma/sigma})`, the position cost has expectation `O(h^{gamma/(1+sigma)})`, and the own-exit probability is `O(h)`. Combining these with the source term proves the Euclidean exponent

\[
\alpha=\frac\gamma{1+\sigma}\in(0,1).
\]

A fixed interior covering gives the target-shaped bound with constants depending only on `d,s,lambda,Lambda` and the structural contraction parameters. If SK1 supplied those parameters from `d,s,lambda,Lambda`, this would establish the target in the stated classical domain.

**Remaining premise:** a cutoff-uniform same-kernel contraction (SK1.2). Neither qualitative endpoint absolute continuity nor the failure of coefficient stability proves or disproves it. The endpoint density may concentrate on arbitrarily small receiving sets, so SK2 must not be upgraded to a uniform density or integrability estimate.
