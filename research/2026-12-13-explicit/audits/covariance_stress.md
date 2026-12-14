# Covariance proof stress review

## CANDIDATE_VERSION

Paths are relative to `research/2026-12-13-explicit/` unless specified. I computed the local Git blob IDs and SHA-256 digests.

| Candidate | File | Git blob | SHA-256 |
|---|---|---|---|
| Revised | `proof/covariance.tex` | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` | `9b6b095c90af9c6922182cac02582eb91f85ec3bd200b268c0ef41b660608f24` |
| Original | `versions/covariance_v1.tex` | `713a54ebb319509a93fb8e8014cd27774953f122` | `ec14731611bb239906dcef2cbca5df51d148b859cfb192b21456bbae53cbd02f` |

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

I am the same-session Codex subagent assigned to stress-test the covariance argument. This is a mathematical review with local calculations. I read the original manuscript, reported a cutoff error to the coordinating agent, and then checked the revised source by diff against the preserved original. The only change was the cutoff argument. I ran the supplied arithmetic check and separately computed the polynomial coefficients by direct polynomial multiplication. No external reviewer or formal proof assistant was involved.

## SCOPE_CHECKED_AND_NOT_CHECKED

I checked the whole covariance argument, including the initialization and uniformity in the finite proposal rate, scaling, Gaussian contact and shear, scalar inequalities, the exact polynomial test, projection, compactness, positivity and application of the overlap theorem. I checked the relevant direction of [O] and the statement and parameter conventions of [T]. I did not audit the other sufficient condition, the converse and sharp-modulus claims of [O], the full proof of [T], or the optimality of the proposed region. My reference for the problem was the target block of `audit_packet.md`. The standalone launch file was absent locally, so I did not authenticate that separate file.

## VERDICT

- **NO_GAP_FOUND** for `ad71c79f6a7d9f51d3033fca6318699820d52a4b`. This covers equality in $2s(R-1)\le1$ for each fixed admissible tuple.
- **GAP_FOUND** for `713a54ebb319509a93fb8e8014cd27774953f122`. The issue was local to the projection proof and is resolved in the revision.

## ISSUES

Original lines 591–592 estimate the squared time-weight derivative below $t=r^{\sigma/2}$ by frequency volume and $|\widehat\mu_t|\le1$. The proposed estimate costs
$$
 C r^{2\sigma-d(p+1)}\int_0^{r^{\sigma/2}}t^{2N-2}\,dt
 =C' r^{\sigma(N+3/2)-d(p+1)}.
$$
For $d=4,\sigma=1,p=2,N=8$ the hypothesis $2N>d(p+1)/\sigma+2$ holds, yet this exponent is $-5/2$, insufficient for the required $-\gamma>-1$. This exposes a defect in that bound. The revision uses $r^\sigma$, giving exponent $(2N+1)\sigma-d(p+1)>3\sigma$, while on the complementary interval $r^\sigma/t\le1$. I found no remaining material issue.

## MOST_FRAGILE_STEP_RECONSTRUCTED

**Uniform control across degenerating covariances.** Write $D_L=M_L(\det C)^{-k}$. For finite $L$ a gap of length at least $t/(n+1)$ between proposals smooths any incoming law by the stable phase density. Conditional on the proposal list alone, each later decision costs at most a factor two, since the kept portion translates by the fixed mark. The Poisson average of $2^n(n+1)^{d(p+1)/\sigma}$ is finite for fixed $L$. This gives integrated Plancherel domination for fixed $L$. The small and large determinant bounds force the objective to zero at both extremes, since $0<k<d/2$. For bounded positive determinant and a diverging top eigenvalue, a limiting eigendirection forces the Gaussian weight to vanish outside a linear null set. Thus each fixed rule and initial law has a maximum, with no compactness assumption on the set of rules.

The dyadic time estimate uses $D_a=\operatorname{diag}(a^{p/\sigma},a^{1/\sigma})$ for $a\le1$. The new clock changes the dominating proposal rate to $aL$ or smaller. The full background is invariant since $a(a^{1/\sigma})^{-\sigma}=1$. The rescaled initial law is included in the supremum. The density factor $(\det D_a)^{-d}$ and the covariance determinant correction $(\det D_a)^{2k}$ combine with $a^{2N}$ to give the summable exponent $2N-(d-2k)(p+1)/\sigma$.

For independent copies, the physical flight moves the difference by $(x,v)\mapsto(x+hv,v)$, so its Fourier weight uses $\eta-h\xi$. This fixes the minus sign of the shear derivative. The drift of the Gaussian depends on the difference velocity and is bounded without a velocity moment. Evenness gives the paired jump integral, with identical contributions from the two copies. The positive half-Gaussian gives $\lambda m\le m_w\le\Lambda m$. The matrix inequality
$$
 |\eta|^2\le (C^{-1})_{22}\,\zeta^{\mathsf T}(C\otimes I_d)\zeta
$$
for the phase frequency $\zeta=(\xi,\eta)$ gives the quadratic estimate on $\delta_w m$ using $E(C/2)\le4^kD_L$. Integrating $\min(1,r_v^2|w|^2)$ against $J$ costs a constant times $r_v^\sigma$. This controls the absolute jump term at every shear, including shapes away from the maximum.

At an individual maximizing covariance with $E(C)\ge D_L/2$, the determinant-preserving derivative is zero. The strict scalar dissipation and $e_1\ge0$ then bound $r_v$ uniformly. If $M_L\to\infty$, the Gaussian supremum forces $\det C\to0$, so $r_y\le r_v$ and $r_x r_y=(\det C)^{-1/2}$ imply $r_y/r_x\to0$. For $h=-l r_y/r_x$ with $0\le l\le B$, the new $r_v$ is bounded by $r_v+B r_y$. The shear identity bounds $\partial_h E(C(h))$ **from above** by $C_B D_L$. Integration from negative $h$ to zero gives a lower bound $D_L(1/2-C_B B r_y/r_x)$ throughout that interval.

Discarding $|X|<c$ costs at most $e^{1/2}(1+c^{-2})^{-k}D_L$ by sharpening the first quadratic coefficient. Each of $|X|>A$ and $|Y-lX|>A$ costs at most $2^ke^{-A^2/4}D_L$ by halving its coefficient. Fix $c,A$ so each loss is at most $D_L/12$. For $l_j=3Aj/c$ the remaining sets are disjoint, each carrying at least $D_L/12$. Their common broader weight loses at most the factor $e^{-A^2/2}$ because $|Y|\le A(1+B)$ on all of them. Its determinant cost is $(1+B)^{2k}$ with $B=3An/c$. Choosing $n$ large using $2k<1$, then the sequence index large for this fixed $B$, gives the contradiction. The order of choices prevents any hidden dependence on $L$ or the shear length.

**Scalar sign and exact arithmetic.** Adding $y/r_v^2$ to $C_{22}$ changes the determinant by the factor $1+y$. This proves the Laplace comparison on both sides of zero, including equality of first moments and the upper bound on the second. The Gaussian mixture for marks has factor $r_v^{-2s}$ relative to $J$, hence the original jump integral has factor $r_v^{2s}$. Fourier averaging gives $A=2l-l(4y)/2$. On large marks the Cauchy bound on the set $Y>m$ yields $P\le z-z^2$. Its integrated saving is
$$
 \frac{T^{-s}}s\left(\frac{k}{2(s+k)}-\frac{bs}{(1+s)T}+\frac{s}{16(s+2k)}\right),
$$
which dominates the stated saving. For small marks the angular comparison yields $\operatorname{Var}|Q|\ge(1/2-1/\pi)\operatorname{Var}Q$ because the correlated quadratic values have covariance half their variance and the absolute values have nonnegative covariance. The derivative of the angular minimum for $0<x<1$ is $(2/\pi)(\pi/2-1)x$. Plancherel gives the ratio $1/3$ of the squared mean norm to the second moment for $Q_w$. Thus $\rho_0^2=(2+2/\pi)/3$. The fourth-moment estimate is below $14$, and $(1-\rho_0^2)/(1.5+10^{-4})-28\cdot10^{-4}>0.0779$, sufficient for the quoted $0.07$ saving.

Integrating $1-H$ and $H-1+ky$ gives the opposite moment comparisons required, with the linear terms canceling in the weighted integral of $A$. I checked the Euler-product tail bound, signs of the replacements in the final scalar expression, the four log comparisons by rational series bounds and the positive denominators. The supplied `python3 -B code/verify_scalar.py` output agreed byte-for-byte with `code/scalar_result.txt`. Separately I multiplied the rational polynomial factors directly, obtaining degree 80. For monomial coefficients $a_j$ I recomputed the transformed coefficients by $c_i=\sum_{j\le i}a_j\binom{100-j}{i-j}$. This gave $c_0=0$, all other coefficients positive and the same SHA-256 `920023ef05f4a5cb5eef5e952387b8b06e10247f3c5f2bee978b0fb678622261` as the Newton calculation. Strictness at $k_0$ allows choosing $k<k_0$ at fixed $s$, simultaneously giving $\gamma<1$ and strict dissipation even at the stated contrast boundary.

**Projection, compactness and positivity.** The characteristic exponential cancels transport before taking expectations. For each mark the Fourier energy of $k_w\mu_t$ is bounded using the physical positive half-Gaussian, then Minkowski costs $O(r^{-\sigma})$. With the corrected time cutoff the projected shell gains a factor $r^{-a}/(|\xi|r^\sigma)\lesssim r^{1-a}$ from the length of a line segment inside the velocity-frequency ball. This leaves $r^{1-a-\gamma}=r^a$, summable over dyadic spatial shells. The smooth cutoff Fourier tail absorbs the entire spatial frequency volume since $a>0$. Tightness supplies frequency equicontinuity without first moments. On bounded frequencies the generator of the compact velocity test is uniformly bounded, giving time equicontinuity. Low-frequency compactness and the shell tail yield strong $L^2$ precompactness. Tightness gives $L^1$ compactness after spatial truncation and then removal of the velocity cutoff.

Eligible background marks can be selected with probability $c h^{d+\sigma}|w|^{d+\sigma}/(\lambda|B_D|)$ on $V_{s'-}+w\in B_{D/h}$, for sufficiently small fixed $c$. The selected rate is finite, and requiring survival up to the first mark reduces the eligible probability by at most $ch^\sigma$. The future tail estimate holds after that stopping time. Conditioning on a velocity cube and the prehistory preserves independence of future increments. Scaling by $h,r,hr$ preserves the equation and admissible class. On the retained event the cutoff dominates the restricted occupation. Tube overlap is bounded because centers are separated by at least $hr$ at each $1\le\tau\le2$. The squared norm scales by $(hr)^{-d}$ and $\sum p_j^2\le\max p_j\lesssim(hr)^d$ cancels this exactly. The time change at fixed $\tau$ has unit Jacobian. Comparing to the full occupation instead costs $1/h$ for the conditional observation density, explaining $ch^{1+\sigma}$. The resulting uniform $L^2$ bound permits approximation of a fixed positive-measure set by a continuous test before choosing $h$. Hence every strong limit charges every positive-measure set. Two simultaneous strong limits have positive common mass, which rules out a sequence with overlap tending to zero.

## SOURCE_AND_HYPOTHESIS_CHECKS

- The verifier blob is `b3478e5676c26365263159f274f1f972017784e3`. The cited projection antecedent [G], `2026-12-13-characterization/notes/contrast_new.md`, has blob `34420e0793ba4b2b40ff24903aa62a81cbc1833f`. Its choice of $N$ was stronger. The revised covariance text gives a self-contained projection estimate with its own $N$.
- [O], `2026-12-13-characterization/proof/overlap.tex`, has blob `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c`. The two starts, recorded independent uniform time, whole-space rules and common lower background match. The annular class contains every binary rule in [O]. For the needed implication, smooth excess rules approximate each annular rule in variation via common drivers. The backward square identity gives $A^2\le CP$ by averaging over a velocity ball and optimizing its radius. Failure at exponent $\gamma/p$ yields $P\le C\gamma$ by the normalization, stopped matching and dilation in [O] §5. The local replacement by annular rules uses the continuous paired extremal intervals, a receiver buffer with cost $O(BH^{-\sigma})$ and an arbitrarily small truncation error. In the normalized argument the exit and buffer costs $O(L_j^{-\sigma}/D_j)$ vanish since $\gamma<\sigma$. Matching gives a fixed positive mass with identical time and velocity, and the return dilation preserves evenness and the intensity bounds. These checks account for the transfer to general measurable kernels, the bounded exterior and the essential data norms. The convention on classical solutions is the stated one of [O], including locally uniform small paired tails, as holds for local $C^1$ in time and position and $C^2$ in velocity.
- [T], `2026-12-13-thresholds/proof/thresholds.tex`, has blob `50b7746bb5cd83f07008a261c2822928fb35a93c`. Theorem 1 gives the required relative openness and dependence on $s,R$ at fixed dimension. The strict critical-ratio remark also follows at fixed $s$ from the strict scalar saving, since $(R-1)(2s-\varepsilon_s)<1$ persists for some increase of $R$. No uniform exponent in dimension, order or contrast is asserted.
