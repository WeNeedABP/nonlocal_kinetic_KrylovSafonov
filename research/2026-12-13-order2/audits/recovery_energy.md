# Independent audit of recovery schedules, energy and risk

**Verdict — NO_GAP_FOUND in the probability and scheduling argument.**

On 13 December 2026 I read the standalone candidate and checked lines 99–766 in detail, including the rates and risk required by the transfer at lines 770–829. My verdict covers the auxiliary construction on compact $P$ intervals with $P\ge0.95$, including the endpoint $s=10/19$. It does not certify the separate analytic transfer or give any classification beyond the parameter range claimed here. This is a mathematical review.

I recomputed the blob identifiers from the file bytes. The delimited target in the packet agrees byte for byte with the launch copy.

| File | Blob |
| --- | --- |
| research/2026-12-13-order2/proof/recovery.tex | de3a5081e571c9b439b5cd4f9b3faa730e2f5f7c |
| research/2026-12-13-order2/audit_packet.md | c0739febec93f7a64e7e39f53278dc0860ed5d7b |
| work/gates/launch_message.txt | 524f80602f92cc3a7529e4dff5a6d3a849de0c50 |

## Clocks and schedules

The intervals given by $G_p$ are disjoint and ordered. There are finitely many at fixed $b$, so their possibly enormous maximum rate is $C(b)b^j$. The first-ring indicator uses the clock history just before the ring. The active request is determined from the pre-state and the time, with a fresh fair sign and fresh even noise. Later termination and the end-of-array revelation cannot bias a mark currently being used. The second pulse starts after the revelation, with fresh signs. The potential times for empty windows are only analysis variables. Independent dummy times with the conditional nonempty law keep the vector of potential times independent of the empty indicators given the grids.

Every actual jump has magnitude at most $3r_j$. Summing $C(b)b^j/r_j$ over $j\le n$ with $3r_j\ge |w|$ yields the two required density bounds. The velocity martingale has uniformly bounded expected squared jump sum, since $1-2P\le-0.9$. This gives the claimed maximal estimate for fixed design and any deterministic start.

## Conditional block moments

Fix the clocks, including empty indicators. The crucial trigger is a coarser **first ring even if unused**. This makes scheduling independent of the trajectory and of coarser signs. Each block starts afresh. Since $H<b$, it meets at most two cells on each relevant coarser grid, giving the stated $1+4m(M+1)$ bound. The actual jumps can depend on other blocks. Their bounds $W$ depend only on the fixed clocks and each block's own signs.

After fixing the line arrays, each attempted refinement is selected before its own signs are known. With $p_0=b^{-a+\gamma+\chi}$ the one-step conditional exponential bound for its long-run indicator is $1+(e-1)p_0\le\exp((e-1)p_0)$. There are at most $C\log b$ refinements per initialization. Thus
\[
 N_2-(e-1)p_0 N_0\ge (N_2-D_0-N_1)/2,
 \qquad
 \mathbb E[e^{N_2/2}\mid\text{clocks, line arrays}]\le e^{(D_0+N_1)/2}.
\]
This remains valid when a run threshold exceeds the finite array length. A missing plus is charged separately by the flags.

The line count has bounded fixed exponential moments since $Hb^{-a+\chi}=O(b^{-0.0005})$. Splitting the cap sum at $2^p=b^a$ gives $\mathbb E Y=O(b^{-a})$ and $Y=O(\log b)$. Hence $\mathbb E\exp(\sum Y/\log^2 b)\le2$ for large $b$. To bound $\mathbb E e^{v W}$ at $v=c/\log^2 b$, first integrate the refinements using the preceding conditional estimate, then use Cauchy–Schwarz for $N_1$ and $\sum Y$. Those two quantities use the same arrays. This costs $O(D_0)=O(\log b)$ in log moment. Convexity supplies the stated linear bound for all smaller $v$.

## Simultaneous disturbance exits

Return to the filtration revealing clocks in real time, with only the design fixed. The stopped integrands include the respective exiting jumps. At a common jump the combined increment remains conditionally symmetric, since the active weights are predictable and the background eligibility depends on $|w|$. Pairing signs gives $e^{-x^2/2}\cosh x\le1$ in the drift of the stopped exponential with realized squared jump sum. After localization the small-jump remainder is integrable by $\sigma<2$. Fatou then gives the claimed expectation bound.

For the positive exponential of the squared jump sum one can again fix all clocks. Enlarge the intervals to whole cells and collect each intersecting finer block once, with its full coefficient. Geometric growth of the absolute weights controls cross terms for any subset of active processes. The maximum coefficient is $O(b^{2q-2P})=O(b^{-0.106})$. The sum per selected cell is bounded by
\[
 C b^{2q}\sum_{p\ge1}b^{-2Pp}(2+b^p/H)
 =O(b^{-0.106}+b^{-0.106+1-0.895})=O(b^{-0.001}).
\]
The series after the first term have ratios at most $b^{-0.9}$. Thus $u=C_1\log b$ leaves every block inside the moment range and costs only $O(b^{-0.001}\log^5 b)$ in log moment per selected cell. The separate Poisson bound uses
$\lambda\tau_j r_{j+1}^{2-\sigma} b^{2q}/r_j^2=\lambda b^{2q+1-2P}$ up to a constant, with each mark contributing at most $Cb^{-0.106}$ across all cells. The block bounds are independent of these background inputs.

For $N=\lceil\eta n\rceil$, Cauchy–Schwarz applied to $e^{u Z_1/2}$ now gives the prescribed-exit bound $b^{-C_1 N/2}\exp(o_b(1)N)$. The union over $2^n(2H)^N$ choices leaves the stated $b^{-3n}$ exceptional probability. Two prefixes suffice for all subintervals, including random pulse endpoints. No conditioning on tracking success enters this argument.

## Tracking and charges

* A second-pulse initialization can start with arbitrary errors from its failed first pulse. Nearest rounding still fits the cap since $f_0\ge K$. At a refinement $f$, the entering forecast error is $O(f^2 b^{-q}\ell_j)$, so doubling up to the allowed run costs $O(b^{a-q-\chi})r_j$ or less. For a line pulse the corresponding request is $O(2^p b^{-q})r_j$, below both caps. A plus fixes the next position error independently of the incoming constants. Its velocity error depends on the current position error divided by the remaining time, with the slot change bounded by $O((m+1)\zeta)\ell_j$. These estimates close with fixed constants because $q-a=0.001$.
* Before grid conditioning, current cell ages and block indices are independent. Potential times in the current cell have the same translated law for every block index. Thus $(m_i,E_i)$ are independent across levels and of the indices. Counting the $2m+1$ time types in the indicated lookback intervals proves the joint bound even at the cap $m_i=n$. Separation can be imposed by dividing by its probability after bounding the numerical moments.
* An observation inside its own slot loses that level. For a short endpoint $j=i+m_i$ with $m_j>0$, $d_i>4\tau_{j+1}$ and $d_j\le4\tau_{j+1}+\zeta\tau_j$. Separation forces the source slot strictly before the current start since $\zeta\tau_i\le b^{-100}\tau_j$. At $i+m_i+1$ a relevant short-source ring is in trigger range and precedes the cell. Without $E_i$ it is older than $4K$ cells. Longer sources erase this extra endpoint. These checks also cover unused rings. Block initialization and recent same-cell restarts have separate charges.
* In a retained long band all old windows predate the block. The recent cluster has age at most $5b^{-A_0 g/2}\tau_i$. For $l\le M$ separation puts it after the slot, and for $l>M$ the surviving-age bound does so. The common rounded velocity suffices because the neglected position cost is at most $30m b^{-A_0g/2}\ell_i$. The errors sum geometrically since $g\ge j-i$. For long background entries the final $M+6$ deletions enforce the same timing. Summing $r_e/r_j$ over $j\le e$ costs less than two per entry, which justifies the extra deletions. Corrections use realized jumps. Finer disturbances remain exactly as realized even if their requests reacted to the corrected jumps.
* In recovery the next target is within $2K$ boundaries, including targets outside the block. After reset the common lattice identity follows from $v_0-u\in K\tau_j\mathbb Z$. The regular test uses the exact nearest anchor after rounding, avoiding multiplication of a velocity error by the block age.

## Joint risk

Fix the trajectory, true inputs and grids. Every fixed competing list is independent of the other offsets. The two passing probabilities are bounded by $4\theta^2/K$ and $4K^2\theta$. The list weights sum geometrically per source and per background bin. Restriction to price $nT$ keeps the decision finite and cannot invalidate a lower bound from a costlier list since skipping earns zero.

For full intervals every source already covered forces a distinct double count at its successor. This gives $S_f-U_f\ge U_f+N_f-n$. If $U_f>n/(1+1/(2M))$, then $S_f-U_f\ge U_f/(2M)$, enough to absorb $zU_f$. Otherwise $zU_f\le z'n$. Other short lengths save at least $kT_1-zM>0$ each. Long lengths save at least $0.05m_i/A_0^3$ after pricing, using $g\ge\lfloor m_i/A_0^3\rfloor$ and $M=10^5A_0^4$. Each $E_i$ costs less than $0.65$ against the joint age exponent $0.89$.

The initial-index factor has excess $O(b^{-0.135})$. The recent-run factor has excess $O(b^{-0.0255})$ or smaller. Charging both losses on a flag covers their dependence. Given grids and potential times these bounds use independent arrays and empty indicators across levels. Background counts depend only on the independent Poisson input, with the strictly positive uniform margin $1-k(2P+0.001)$ absorbing the long tail after choosing $B$. The small-disturbance exception is paid separately.

Consequently the exponent after multiplying by $b^n$ is at most $-(z-z')+2\eta(1+z)+o_b(1)$, strictly negative for the prescribed order of choices. The design can be fixed by averaging the sum of both integrated and terminal risks. This supplies the rate-weighted error needed for the stopped occupation comparison.
