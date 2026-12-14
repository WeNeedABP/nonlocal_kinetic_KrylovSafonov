## CANDIDATE_VERSION

Theorem 1 in `research/2026-12-13-characterization/proof/scales.tex`, as specified in `scales_packet.md`. I computed the Git blob IDs and SHA-256 digests directly from the three local sources.

| Source | Git blob | SHA-256 |
| --- | --- | --- |
| scales.tex | `cd13e60cd4953a58d0057ed8f2c594f94790869d` | `994538af12cffa6d405b12c5b4c79cec14c9507fc47fca82a283fce30aea09c9` |
| [S] spatial.tex | `4f6464c03da8a5a95592284cbe7a1e3478bbe28e` | `f3f73a61f46a5046e284088f33672bd926c14f4ea945423a7c4d22bb1556e18b` |
| [O] overlap.tex | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` | `eb48bfbf1ebc78a008befe467ed94eaffb3d4ab9dd1fb7626cf21820014ee6b9` |

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Independent mathematical rereading by an AI subagent in the same Codex session. I worked from the local review packet, the three TeX sources, the target in the checkpoint, and the statement and relevant hypotheses of the cited threshold result. I used no external lookup, other review as evidence, numerical certificate or proof assistant. This is a written AI review.

## SCOPE_CHECKED_AND_NOT_CHECKED

I checked the scale inequality, all explicit constants, the three logarithmic limits, the supremum formula and attainment of each certified positive exponent. I read both companion proofs through Theorem 1, including the extra assertions on bad tuples, and checked how their hypotheses enter the scale argument. I checked the applicability of the separate openness theorem to the final remark of [O]. I did not reprove that older theorem, compare PDF renderings, compute any particular tuple's exponent or decide connectedness of the failure set.

## VERDICT

NO_GAP_FOUND

## ISSUES

No blocking issue found under the stated interior classical convention. Two points worth making explicit when using the result follow.

* In [O], lines 291–293 and 469–476, the unsheared solution can have an unbounded ordinary time derivative. The jump formula uses the bounded transport derivative. To justify the application from the bounded-derivative version, stop in expanding phase balls, apply a smooth cutoff equal to one on twice each ball and pay the actual overshoot. The change of generator on the stopped region is bounded by a constant times the cutoff radius to the power $-\sigma$. The exit probability vanishes by the excursion bound. This works for the square as well. Equivalently apply the additive jump formula in the sheared coordinates.
* A certificate at a fixed scale requires an upper bound on the supremum over all rules. The theorem gives no finite truncation error. The logarithmic limit alone also does not establish the estimate at the limiting exponent. Both distinctions are respected by the candidate.

## MOST_FRAGILE_STEP_RECONSTRUCTED

For a common annular rule let $\eta_t$ be the difference of phase laws from separation $ab$. Set $\tau=a^\theta$. The kinetic dilation of a unit experiment to length $h$ multiplies velocity by $h^{1/\sigma}$ and position by $h^{1/\theta}$. It preserves the intensity bounds and maps an annulus to an annulus. Applying its inverse to the first $\tau$ units and using Markov contraction gives

$$
\int_0^\tau\|\eta_t\|_{\rm var}\,dt\le\tau N(b),
\qquad \|\eta_\tau\|_{\rm var}\le N(b).
$$

Conversely compress a unit experiment at spacing $r^{1/\theta}$ to length $\tau/r$ and extend its rule by the background. The spacing becomes $a$. Nonnegativity of the remaining integral gives $N(r^{1/\theta})\le (r/\tau)N(a)$ for $\tau\le r\le1$. Both operations are on annular rules. There is no need for the affine images of dyadic boxes to be dyadic.

The key improvement over bare contraction is a factor $\tau/r$ after free smoothing. Condition on the finite list of excess proposal times and use the background semigroup between them. For bounded Borel $\phi$, the function $\mathsf S_{r+\tau-t}\phi$ has constant mean along each free segment given its starting state and the proposal times. Telescoping leaves only the accepted increments. Removing the conditioning and compensating with the pre-state gives exactly

$$
\eta_\tau(\mathsf S_r\phi)=\eta_0(\mathsf S_{r+\tau}\phi)
+\int_0^\tau\eta_t\big(L_{k(t)-\lambda}\mathsf S_{r+\tau-t}\phi\big)\,dt .
$$

This uses one common rule for the signed integral. At deterministic times the pre-state and state agree almost surely. Finiteness is needed separately for each proposal rate, while the estimate below is uniform. For $\|\phi\|_\infty\le1$ the integral costs at most $C_3\tau N(b)/r$. The initial term costs at most $C_1 b(\tau/r)^{1/\theta}\le(C_1/c_0)(\tau/r)N(b)$ since $\theta<1$ and $N(b)\ge c_0 b^\theta$. The free estimates hold also when $r+\tau-t>1$ by the same dilation.

For the occupation payoff, the prefix costs $\tau N(b)$. The unsmoothed remainder costs $A N(a)N(b)$. Each dyadic term at $r=2^j\tau<1$ costs at most $D_* A(\tau/r)N(b)N(r^{1/\theta})\le D_* A N(a)N(b)$. The finite sum telescopes by the free semigroup law and zero continuation of the payoff after one. There are at most $1+\theta|\log a|/\log 2$ terms. Thus the coefficient before $N(a)N(b)$ is bounded by

$$
c_0^{-1}+A+D_* A(1+\theta|\log a|/\log 2)
\le \mathcal C(1+|\log a|).
$$

Taking the common bounded Borel test supremum recovers exactly the time integral of variation by measurable selection from a countable dense family of continuous tests.

**Constants.** Counting jumps larger than $r$ contributes $\Lambda S_d/\sigma$ to $C_0$. The small martingale has terminal second moment at most $\Lambda S_d t r^{2-\sigma}/(2-\sigma)$, giving the stated factor four by the squared maximal inequality. At time $t=c_0 a^\theta$ the spatial excursion probability at radius $a/3$ is bounded by $C_0 3^\sigma t^{1+\sigma}a^{-\sigma}=C_0 3^\sigma K^{-\sigma}\le1/4$. Disjoint position balls therefore give full variation at least one, hence $N(a)\ge c_0 a^\theta$. The same tail estimate in [S] with $m=\lceil K\rceil$ and spacing $r^{1/\theta}$ yields $4mN(r^{1/\theta})$ for changing the prefix. Paying the omitted source costs at most $r\le c_0^{-1}N(r^{1/\theta})$, giving the stated $A$.

The substitution $z=|w|y$ in the Gaussian mixture gives precisely the displayed $c$. Each quarter maximum has distribution function $\exp[-c z^{-\sigma}/(4\sigma)]$. The inverse $j$th power of the smaller maximum is bounded by the sum of the inverse powers, giving $M_j$. Before tensoring with the identity, the sum of the two outer products has determinant at least $1/4$ and trace at most four, so the covariance dominates $m_*^2 I/16$. Standard normal directional derivatives have integral norms bounded by one and two for unit directions. The scaled velocity derivative at time one uses $(e,e)$ of squared norm two. These facts give $4M_1$ and $64M_2$. The paired Taylor bound below $l^{1/\sigma}$ contributes $\Lambda S_d C_2/[2(2-\sigma)l]$, and the tail contributes $2\Lambda S_d/(\sigma l)$. This verifies $C_3$, $D_*$ and the final $\mathcal C$.

**Limits.** For fixed $a$, writing $h=a^n b$ with $a\le b<1$ gives $N(h)\le2Q(a)^n\le2\max(1,a^{-\delta(a)})h^{\delta(a)}$, also at exact powers. The lower bound forces $\delta(a)\le\theta$. A positive value gives a Hölder bound at that exponent by [S]. Division by the negative $\log h$ gives the claimed lower bound on the liminf, and the logarithmic correction divided by $\log h$ vanishes, yielding the reverse limsup bound. The comparison with $\omega$ transfers the limit. For $G$, contraction gives $G\le N/c_0$. The ceiling case follows from $G\ge a^\theta$. Below the ceiling the discarded prefix divided by $N(a^L)$ is $a^{(L-1)(\theta-\beta_*)+o(1)}$ for each fixed $L>1$. The remaining variation is bounded by $F(a)$, yielding the opposite logarithmic bound on sending $L$ down to one, including when $\beta_*=0$.

## SOURCE_AND_HYPOTHESIS_CHECKS

The marked problem in the packet agrees exactly with the marked problem in the local checkpoint. I did not independently access the original launch file. The proof uses $\sigma=2s\in(0,2)$, positive lower multiplier, sender-wise increment symmetry, the stated essential data norm and the Euclidean open core. The individual local regularity and paired-tail convention in [O] are essential to this review. No uniform derivative bound or regularity of the measurable coefficients is used.

* **[O], approximation and realization.** Expected discrepancy counts along the original path control the first differing thinning decision for both starts. The approximation measure is finite on the enlarged annulus. Literal reflection affects only null mark faces. Independent bits in refined time slices give the desired fractional marginal laws up to the vanishing probability of a repeat within each run. The two runs can share a deterministic rule after averaging a fixed signed test. The equal-bounds case just uses the background. Shearing converts the smooth excess into a bounded operator at every spatial derivative order. The simplex estimate and two extra derivatives justify the backward equation. Time reversal with position reflection gives the correct target sign.
* **[O], localization.** By Fubini, clipping leaves the equation unchanged almost everywhere. The continuous paired extremal endpoints extend the residual bound to every sender in the closed region. Truncation and interpolation select one common Borel annular rule. The boundary estimate follows by propagating signed mass, then restricting to the inner region. The smooth test equal to one outside charges the full discarded variation, and the resulting discrete Gronwall factor is bounded by an exponential over unit time. Decreasing variation controls the final term. Subdivision in the convex core removes the fixed spacing factors in both directions.
* **[O], overlap consequences.** Steering uses only two prescribed large background jumps and a small conditional martingale. The squared backward equation controls the velocity average with cost $O(H^\sigma b_0+H^{-\sigma})$ after test approximation, which yields the square-root overlap comparison. For normalized violating pairs the tail and residual errors are $o(1)$ because $\gamma<\sigma$ and $D_j\gtrsim S_jL_j^{-\gamma}$. The excess estimate uses $2\gamma_0<\sigma$. Compensation for the first flag gives a fixed positive common time and post-velocity mass with bounded positions. The subsequent dilation over any fixed prescribed spacing and horizon is bounded above even if the selected spacing shrinks. This gives the claimed linear bound on terminal overlap under failure at $\gamma/p$, and hence the conclusions for every bad tuple.
* **[S].** The two spatial tubes are disjoint. At exit the compared states agree by continuity of position and absence of jumps at predictable boundary contact. Restart bounds the combined error by half the supremum of the prefix change. Translation back and subdivision give the factor four. Averaging the short spatial difference along a segment leaves two end intervals separated by exactly $b$, including in dimension one. Free differentiation then absorbs the remaining small-displacement supremum. For the time and velocity offsets the centered free difference uses the integrable power $y^{-\sigma/2}$, and the two dyadic sums have powers $1/\sigma$ and one. This proves $M\lesssim N$. The terminal integral comparison is integrable for exponents strictly below $\theta$, leaving the occupation test at equality.
* **Threshold remark.** The local `thresholds.tex` has Git blob `50b7746bb5cd83f07008a261c2822928fb35a93c`. Its Theorem 1 states relative openness with the same parameter normalization and solution convention. Together with nesting of annular classes this suffices for membership of a finite critical ratio in the failure set. The limits in the scale theorem do not require that remark.
