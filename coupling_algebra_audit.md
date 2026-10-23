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

## Addendum: KP10 selective reflection

CANDIDATE_VERSION: `coupling_probe.md`, Git blob `684abf1b6ebb919ce01d1d12b970b8494467e770`, section KP10 only. The prior KP6/KP8 audit retains its own frozen scope.

VERDICT: NO_GAP_FOUND in the additional marginal/generator algebra. This addendum excludes the new numerical results and every continuum sign claim.

For \(a,w>0\), the removed marginal \(m_a\) equals \(\lambda(a-w)^{-1-\sigma}\) when \(w<a/2\), and \(\lambda w^{-1-\sigma}\) when \(w\ge a/2\). Therefore KP10's remaining common density is exact. It is nonnegative and even, and is dominated by the actual remaining common intensity \(\min(K_1,K_2)-m_a\).

Reflecting this density on the set \(S=\{w:\delta_{2w}\psi(V)<0\}\) preserves both marginal densities because \(S=-S\). The difference generator is
\[
\frac12\int_S\delta_{2w}\psi(V)\,[\lambda\nu(w)-m_a(w)]dw
=\int_0^{a/2}\min(\delta_{2w}\psi(V),0)
\lambda[w^{-1-\sigma}-(a-w)^{-1-\sigma}]dw.
\]
Substitution \(w=au/2\) yields exactly KP10.1, including the factor \(2^\sigma\). The even selected intensity makes each symmetrically truncated first-moment compensation zero. Its second-difference integral near zero is integrable because \(\delta_{2w}\psi(V)=O(w^2)\) and \(\sigma<2\), at the smooth off-origin states under consideration.

For the full baseline, the identical calculation and substitution \(y=2w\) give \(\lambda2^{\sigma-1}\int\min(\delta_y\psi(V),0)|y|^{-1-\sigma}dy\), proving KP10.2. Remaining common intensity is synchronized, and unmatched intensity is retained; no marginal jump rate is discarded. The reflection set is chosen at the fixed base state when evaluating this generator, so its state dependence does not introduce an extra derivative term in the stated algebra.

## Addendum: KP12 interval layers and KP13 finite cycles

CANDIDATE_VERSION: `coupling_probe.md`, Git blob `979524cc04f23c0c8f989e2a86e20eae53a23672`, sections KP12 and KP13 only. This does not enlarge the earlier audit to intervening numerical sign results.

VERDICT: NO_GAP_FOUND in the additional marginal, compensation, rate, and cost-subtraction identities. No global sign or target conclusion is checked.

For KP12, in scaled coordinates,
\(\max(|w/a|,|w/a+1|)=|w/a+1/2|+1/2\). Integrating \((1+\sigma)(b+1/2)^{-2-\sigma}\) from \(b=|w/a+1/2|\) to infinity yields the overlap exactly. For an interval layer centered at \(-1/2\), its reflected translate centered at \(+1/2\) exceeds it on the positive half-line precisely on \([|b-1/2|,b+1/2]\). Thus the layer's reset and compensation in KP12.2 have zero total first moment, since the latter interval has \(2\int u\,du=2b\), including both cases \(b\le1/2\) and \(b\ge1/2\).

Each layer removes on positive increments the indicator of \([\max(0,1/2-b),1/2+b]\). Removing its contribution from selective reflection, and changing variable from positive increment \(w\) to difference increment \(u=2w\), gives exactly the factor \(1/(2a)\) and integration limits in KP12.3. Positive subcollections remain centered and decreasing away from the overlap midpoint; on each half-line the same branch supplies every layer's maximum, so summing layers also sums their removed marginal densities. The finite step weights telescope to \(Q(b_j)\) on each intervening interval and never exceed \(Q(r)\), including \(r<b_1\) and \(r>b_m\). Thus the claimed discretization preserves the marginal bound without relying on quadrature accuracy.

For KP13, the \(i\)-th increment interval is \([(i-k/2)a,(i+1-k/2)a)\); these partition \([-ka/2,ka/2)\). At every fixed \(w\), the cycle is a permutation of the same \(k\) increments in both marginals, so the marginals are identical before any integration. Their density is at most the stable baseline because \(|w_i|\le |w|+(k-1)a/2\). Reflection \((w,i)\mapsto(-w,k-1-i)\) gives evenness up to null interval endpoints.

Direct integration yields
\[
\int_{-a/2}^{a/2}\lambda(|w|+(k-1)a/2)^{-1-\sigma}dw
=\frac{\lambda2^{1+\sigma}}{\sigma}a^{-\sigma}
[(k-1)^{-\sigma}-k^{-\sigma}],
\]
which is KP13.2. The first \(k-1\) pairs change the difference by \(-a\), and the last changes it by \((k-1)a\); their sum is zero at each \(w\). This proves KP13.3 with no omitted drift. All these measures have finite mass and bounded increment support for each fixed \(k,a\), so no moment subtraction issue occurs. The mean value theorem gives \(R_{k,a}\asymp\lambda a^{-\sigma}k^{-1-\sigma}\) as \(k\to\infty\), hence the stated \(k^{-\sigma}\) decay of the total desired-reset rate.

Finally, the even removed density \(m_{k,a}\) contributes \(\int_0^{ka/2}m_{k,a}(w)\min(\delta_{2w}\psi,0)dw\) to the original selective-reflection generator. Replacing exactly that mass by the cycle proves the subtraction KP13.4. The unused common mass and the unmatched \(|K_1-K_2|\) intensity remain accounted for.

## Addendum: KP15 universal difference-tail constraint

CANDIDATE_VERSION: `coupling_probe.md`, Git blob
`d717f627f40b554eb76c7bc6947971efed6eaae9`, section KP15 only.
VERDICT: NO_GAP_FOUND in the difference-tail lower bound and the
necessary angular-minimum inequalities. This audit makes no global
cost-existence, cost-impossibility, process-construction or target claim.

Let \(\Pi\) have the specified one-dimensional stable marginals,
including permitted zero-coordinate jumps. For \(R>r\), split its
finite-mass set \(\{|w_2|>R\}\) according to whether
\(|w_1-w_2|>r\). On the complementary part the triangle inequality
forces \(|w_1|>R-r\). Therefore
\[
N(|y|>r)\ge\frac2\sigma
 [\Lambda R^{-\sigma}-\lambda(R-r)^{-\sigma}].
\]
Both marginal sets have finite mass. Put
\(q=(\lambda/\Lambda)^{1/(1+\sigma)}\). Differentiation shows that
the bracket has its maximum at \(R=r/(1-q)\). Substitution gives
\(r^{-\sigma}(\Lambda^{1/(1+\sigma)}-
\lambda^{1/(1+\sigma)})^{1+\sigma}\), proving the exact constant
in KP15.1. In particular the estimate does not require independent
unmatched jumps or an even difference measure.

At a global minimum \(z_*\) of the smooth proper positive profile,
\(\psi'=0\) and every jump increment of \(\psi=f^\beta\) is
nonnegative. Any drift compensation therefore vanishes at this point.
Restricting the integral to \(|y|>r\) gives the product of KP15.1
with \(M_*(r)\). The homogeneous transport term at the normalized
position is \(p\beta z_*\psi(z_*)\); the derivative-dependent
angular transport term vanishes. Properness makes \(M_*(r)>0\)
for large \(r\). A nonpositive total generator must consequently
have \(z_*<0\), and taking the supremum in \(r\) gives KP15.2.
The strict sign uses \(\lambda<\Lambda\), as assumed in the section.

For the narrower common-baseline coupling, the specified constant
marginals leave exactly \((\Lambda-\lambda)\nu\) as the
one-coordinate unmatched measure. Its cost is the integral in KP15.3,
and the remaining controlled cost is nonnegative at the global
minimum. This proves that additional necessary condition within its
stated restricted construction. Neither condition bounds all possible
angular profiles, so the final limitations in KP15 are essential and
correct.
