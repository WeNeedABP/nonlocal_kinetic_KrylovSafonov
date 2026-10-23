# Independent audit of two finite reset couplings

CANDIDATE_VERSION: `coupling_probe.md`, Git blob `48f63144236cf307ea8970e8517a2f1ea98cabf3`, sections KP6 and KP8, inspected 2026-10-23.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Written reconstruction by the separate `partial_audit` worker, with inherited target context. No formal verification or numerical quadrature is used.

SCOPE_CHECKED_AND_NOT_CHECKED: The two coupling constructions at fixed one-dimensional base points, their removed and residual marginal measures, difference generators, symmetric compensation, and explicit finite rates and first moments. The sufficient angular bounds and exponential comparison in KP6 are also checked algebraically. No existence theorem for the coupled state-dependent process, angular Lyapunov sign, numerical search, oscillation reduction, or target Hölder estimate is certified.

VERDICT: NO_GAP_FOUND within this scope.

## Marginals and compensation reconstructed

Write \(\nu(w)=|w|^{-1-\sigma}\) and \(q_a(w)=\lambda\min(\nu(w),\nu(w+a))\). For \(a>0\),
\[
q_a(w)=\begin{cases}\lambda|w|^{-1-\sigma},&w<-a/2,\\
\lambda|w+a|^{-1-\sigma},&w\ge-a/2.
\end{cases}
\]
Integrating the two tails gives \(R_a=2^{1+\sigma}\lambda a^{-\sigma}/\sigma\). The identities
\(q_a(-w)=q_{-a}(w)\), \(q_a(u-a)=q_{-a}(u)\), and \(q_{-a}(u+a)=q_a(u)\) hold pointwise away from irrelevant singular conventions.

In KP6 the two reset branches each remove half of \(q_a+q_{-a}\) from each marginal. Thus the removed intensity \(m_a\) is even and satisfies \(m_a\le\lambda\nu\le\min(K_1,K_2)\). Synchronizing the remaining common intensity is nonnegative and leaves precisely
\(K_1-\min(K_1,K_2)\) and \(K_2-\min(K_1,K_2)\). These are even, and their sum is \(|K_1-K_2|\). Since the difference jumps are respectively \(-a,+a\), each at rate \(R_a/2\), their generator is exactly the first term of KP6.2. The even unmatched jumps give its second term. Every symmetrically truncated marginal compensation vanishes; the finite difference reset measure also has zero mean.

For KP8, on \(w>0\), \(q_{-a}(w)\ge q_a(w)\), so \(A_a=q_{-a}-q_a\ge0\). The first removed marginal is \(q_{-a}\) on the positive half-line and \(q_a\) on the negative half-line. For the second marginal, the shifted reset gives \(q_{-a}\); the reflection branch adds \(A_a(-u)\) on \(u<0\), converting that half-line to \(q_a\). Both removed marginals are consequently the same even measure \(\max(q_a,q_{-a})\le\lambda\nu\). The synchronized and unmatched remainders are exactly as stated. The two finite difference jumps are \(-a\) and \(+2w\), proving KP8.1, including its signs.

## Rate and first moment reconstructed

At \(a=\lambda=1\), the mass of \(A_1\) is the sum
\[
\frac{2^\sigma-2+(2/3)^\sigma}{\sigma}
+\frac{2^\sigma-(2/3)^\sigma}{\sigma}
=\frac{2^{1+\sigma}-2}{\sigma}.
\]
The first summand integrates the interval \((0,1/2)\), and the second integrates \((1/2,\infty)\). Scaling yields the first identity in KP8.3. The displayed density has size \(O(w)\) near zero and \(O(w^{-2-\sigma})\) at infinity, so its mass and first moment are finite for every \(0<\sigma<2\).

To verify the more delicate first-moment identity without subtracting divergent marginal moments, let \(c_N\) be the clipped identity with Lipschitz constant one. Identical finite removed marginals imply
\[
\int[c_N(w)-c_N(w+a)]q_a(w)dw
+\int_0^\infty[c_N(w)-c_N(-w)]A_a(w)dw=0.
\]
The first integrand is dominated in absolute value by \(a q_a(w)\), and the second by \(2wA_a(w)\), both integrable. Dominated convergence gives
\(-aR_a+2\int_0^\infty wA_a(w)dw=0\). Therefore the uncompensated finite difference generator in KP8.1 has zero mean and is consistent with the zero-drift marginals. This argument works also when the individual stable marginal first moments do not exist. Reflection proves the negative-reset case.

The conditional reset probability is \(R_a/[R_a+R_a(1-2^{-\sigma})]=(2-2^{-\sigma})^{-1}\). The controlled term KP8.4 follows by \(w=|a|u\), retaining \(\lambda|a|^{-\sigma}\). All constants and signs agree.

## Cost and scope checks

For a smooth off-origin cost with velocity growth \(O(|v|^\beta)\), \(0<\beta<\sigma\), the unmatched second-difference integral is absolutely convergent. The KP6 finite branches change the difference by fixed amounts, even though individual marginal reset jumps have heavy tails. The KP8 reflection tail is one power better, so its cost integral converges as well. Hence none of these generator formulas silently requires a stable first moment.

The bound \(|K_1-K_2|\le(\Lambda-\lambda)\nu\), replacement by the positive part, and the optional synchronization control give KP6.3 as a sufficient upper bound. The logarithmic expression is appropriately described as a formal optimized limit: convergence at fixed reset size does not itself justify interchanging the limit with its infimum. The file explicitly leaves that step unresolved. Separately, the exact exponential inequality \(e^r\ge1+r\) proves the one-sided KP6.5 comparison without exchanging any limit and infimum; the same proof applies to KP8's positive finite jump measure.

ISSUES: No material issue in the audited algebra. “Admissible coupling” here certifies a joint Lévy intensity with the prescribed instantaneous marginals; a measurable state-dependent coupled process and its behavior at an accumulation of resets still require separate construction. The file's remaining obligations correctly do not claim such a construction or a target estimate.

MOST_FRAGILE_STEP_RECONSTRUCTED: KP8's finite difference mean is zero despite possibly divergent individual first moments, by the clipped-identity argument above.

SOURCE_AND_HYPOTHESIS_CHECKS: No external theorem is needed for the audited identities. The calculation uses only one-dimensional even jump densities, their stable lower and upper bounds, \(0<\sigma<2\), and the stated test-cost integrability.
