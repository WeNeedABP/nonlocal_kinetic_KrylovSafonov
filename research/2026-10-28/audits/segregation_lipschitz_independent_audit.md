# Independent audit of Lipschitz classification and color cores

Date: 27 October 2026.

Reviewed `work/segregation_lipschitz.md`, Sections 1–5, against the universal limiting log budget in `work/breakthrough_mixing.md` and the arbitrary-family short-displacement Lemma 3.1 in `work/segregation_analytic.md`.

## Verdict

**No substantive mathematical gap found.** The partial-transport identity, measurable timewise implementation, logarithmic and Dini bounds, quantitative same-time cores, BV-based compact space-time cores, and paired-atom diagnostic are valid under their stated hypotheses. The finite-intensity change-of-law calculation is valid under the inherited evenness of the kinetic kernel and the stated stopping convention.

One wording refinement was sent to the author: suppression approaches free transport **up to the retained exits**. An unstopped free-transport limit or continuity of the first-exit map is not proved by the maximal estimate alone. The note already qualifies its estimate by the retained exit and freezes the path afterward; this is a precision issue, not a defect in its intended obstruction argument.

These conclusions remain auxiliary. Neither the classifier bounds nor the change-of-law calculation proves absence of exact segregation or the full all-order regularity theorem.

## 1. Partial transport and measurability

For a fixed pair of finite measures, the finite-dimensional linear program is the correct partial-transport problem: row and column constraints are inequalities, and both dual potentials are nonnegative. Given dual potentials satisfying

$$

u(x)+v(y)\ge(1-L|x-y|)_+,

$$

the envelope

$$

f(x)=\max\{0,\sup_y[1-v(y)-L|x-y|]\}

$$

has values in $[0,1]$, is $L$-Lipschitz, obeys $f\le u$, and obeys $1-f\le v$ by choosing $y=x$. This proves the reverse inequality, including unequal marginal masses. Finite-net pushforward and disintegration preserve marginal domination, with uniform reward error at most $2L\delta$ because subcoupling mass is at most one. Clipped Lipschitz extension controls the classifier approximation as claimed.

The measurable argument does not require an unjustified interchange of infimum and integration. A countable dense subset of the compact classifier class gives Borel near minimizers by choosing the first admissible index. For the finite transport problem, a fixed finite list of possible bases gives Borel candidate vertices as functions of the two vectors of cell masses. Feasibility and reward comparisons are Borel; choosing the first maximizing feasible candidate is measurable. Normalized cell restrictions lift these choices measurably. Zero-mass cells have zero coupling rows or columns, so the arbitrary probability assigned to a zero denominator is irrelevant. Refining nets with pointwise errors tending to zero proves the integrated identity. The same argument, with the scale in the Borel parameter space, provides the jointly measurable near optimizers needed for the Dini calculation.

An independent equivalent verification is to add one cemetery point, put masses $a(K)$ and $b(K)$ at the opposite cemetery marginals, and use the metric

$$

c(x,y)=2\min\{L|x-y|,1\},\qquad c(x,\partial)=1.

$$

The resulting balanced transport problem has cost $a(K)+b(K)-2\sup_\gamma\int(1-L|x-y|)_+\,d\gamma$. Its Lipschitz dual, normalized to vanish at the cemetery and rescaled by $f=(1-g)/2$, yields exactly the classifier problem.

## 2. The Dini bound genuinely permits unrelated optimizers

The logarithmic bound follows because reward vanishes outside $|x-y|<1/L$, whereas log cost on that set is at least $\log L$.

The stronger Dini assertion uses Lemma 3.1 of `segregation_analytic.md`, not a sum of separate log-cost bounds. I checked that lemma independently. At dyadic scales $r_k=r_*2^{-k}$, one uniformly shifted nested grid with cell sides $4dr_k$ puts any pair of separation at most $2r_k$ in a common cell with probability at least one half. For every fixed shift, the common-cell mass of *any* admissible coupling at level $k$ is bounded by the corresponding marginal-minimum overlap. The hierarchical budget sums those overlaps for that one nested grid. Averaging the shift therefore bounds the sum of the masses of arbitrary couplings chosen at the distinct scales. Integrating the base dyadic phase gives the scale integral with factor $\log2$.

The diameter calculation is valid: $4d^{3/2}r_*2^{-k}\le2^{-k}$ under the stated restriction on $r_0$. Intersections with compact $K$ give finite Borel partitions, including their boundary convention. No marginal boundary-null condition is needed because the log-budget hierarchy is valid for every finite Borel partition.

Restrict the classifier near-maximizing subcoupling to separation at most $r$. Its reward is unchanged and its mass dominates that reward. An approximation error proportional to a positive power of $r/r_0$ is integrable against $dr/r$, so it can be sent to zero. This proves the exact constant $2B\log2$ in the stated Dini estimate.

## 3. Color cores and BV smoothing

For Theorem 2.1, $L=\exp(1+6U/\epsilon)$ gives $D_L\le\epsilon/6$, including $U=0$. A classifier with extra integrated error $\epsilon/6$ has total cost at most $\epsilon/3$. Thresholds $1/3,2/3$ discard at most three times that cost and separate the two compact spatial sections by $1/(3L)$. The sets are Borel in space-time. This result does not assert time continuity; the note states that limitation explicitly.

For Proposition 2.2, the zero-extended temporal average stays in $[0,1]$, remains $L$-Lipschitz in space, and is at most $1/\eta$-Lipschitz in time. Both color-error test functions can separately be extended by zero at the cemetery. They are $L$-Lipschitz for the bounded metric when $L>1$: their range is at most one, and cemetery distance is one. Thus the use of probability extensions in the $W_1$ comparison is legitimate despite unequal live masses.

The metric-BV translation estimate follows directly from the variation measure. Averaging over time shifts of length at most $\eta$ costs at most $L\eta V$. Integrating the nonnegative original classifier costs over the averaging window never increases their total integral. The endpoint strips have total length $2\eta$ and total cost per time at most two, giving the stated $4\eta$. The choice $\eta=L^{-2}$ is permitted by $L\ge\sqrt{4/T}$, and joint Lipschitz constant at most $2L^2$ gives the stated compact-core separation $1/(6L^2)$.

These estimates yield an exponentially small guaranteed separation at small prescribed error. They do not furnish a uniform separated mass at a fixed positive spatial scale.

## 4. Paired atoms

Every point $x_j$ is separated from every opposite-color point by at least $4^{-j}$. Domination of the first marginal alone therefore bounds the log cost of every subcoupling by the finite series in (3.1).

The diagonal matching of indices $j>N$ earns reward at least $3/4$ at $L=4^N$. Conversely, the finitely many tents around $y_j$, $j\le N$, vanish at **all** the $x_i$: for $i\le N$ use the minimum-distance bound, and for $i>N$ use

$$

y_N-x_{N+1}=2^{-N-1}+4^{-N}>4^{-N}.

$$

They equal one at the selected $y_j$. Hence their classifier error is at most the tail mass, as asserted. The tail is comparable to $N^{-2}$. The lower bound on discarded mass for separated cores follows pair by pair and is independent of compactness of the cores.

This example validly separates the geometric log/Dini information from the exponentially small errors demanded by the particular likelihood bound. It is explicitly a measure-only diagnostic, not a kinetic example.

## 5. Finite-intensity changes

For a jump region bounded away from zero, the stopped compensator has a deterministic finite upper intensity. Bounded positive predictable multipliers bounded away from zero yield a true positive jump likelihood martingale and an equivalent law. The usual drift correction is necessary without symmetry, and the note explicitly retains this issue.

Setting the multiplier to zero outside a ball gives the bounded survival likelihood in (4.2). Its bound is finite for each fixed cutoff, hence expectation one and the one-way absolute continuity are valid. Because the kernel and the removed region are even, the truncated drift correction vanishes. Under the new law, the remaining centered jumps have predictable quadratic variation bounded by $C\Lambda T\epsilon^{2-\sigma}$; Doob's inequality gives the maximal estimate. For spatial comparison the precise expression is

$$

\sup_{t\le T}|X_{t\wedge\tau}-X_0+(t\wedge\tau)V_0|
\le T\sup_{t\le T}|V_{t\wedge\tau}-V_0|,

$$

with the elapsed-time sign convention $dX=-Vdt$.

The precision/cost scaling follows from this estimate and is accurately limited to the elementary suppression construction. Exact color is preserved under each finite change of law. The divergence of the density bound prevents passage of that Borel color assertion to an unproved limiting free-transport law. The note correctly treats this as the remaining gap, not as a contradiction or a counterexample to the target theorem.
