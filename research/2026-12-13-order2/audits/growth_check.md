# Independent audit of quantitative failure at low orders

**Verdict — NO_GAP_FOUND** for `growth.md` blob `6438a29175ff2f7b02674e24ee1ea77e1c9100e3`. This is a mathematical review of the stated upper bound, with arithmetic checks. It gives no sharp asymptotic, connectedness statement or effective numerical value of the absolute constant.

## Inputs and scope

I compared the target delimited in the audit packet with the launch target byte for byte. They agree. I computed the blob identifiers from the bytes of the following files. The research paths are relative to `research/`.

| Input | Blob |
| --- | --- |
| `work/gates/launch_message.txt` | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |
| `2026-12-13-order2/proof/growth.md` | `6438a29175ff2f7b02674e24ee1ea77e1c9100e3` |
| R, `2026-12-13-order2/proof/restarts.md` | `2b765e1f45662e89b73cc4a68959327d923aedb9` |
| W, `2026-12-13-order2/proof/explicit2.md` | `7f9c3cd2ea79e80418011b92aad463e37a73badc` |
| S, `2026-12-13-order2/proof/startup2.md` | `d02700501ad960e2e60c42d6264a67a5de4bf81b` |
| Q, `2026-12-13-order-transition/proof/order_transition.tex` | `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b` |
| `2026-12-13-order-transition/notes/periodic_resets.md` | `f7d8490f95f6dac9855a2070d7436ba6f85fa1aa` |
| `2026-12-13-thresholds/proof/thresholds.tex` | `50b7746bb5cd83f07008a261c2822928fb35a93c` |

The candidate SHA-256 is `64b08720f8c8e60859dd2796cb4b8c5cd1ac187d7f786d6a85129c098c53746d`. The proof requires R's revised deletion rule for unused long points. I checked the construction with the changed parameters directly. Compact-order existence alone would not control the base as $s$ tends to zero. From the threshold paper one needs only the meaning of $R_c$ and the implication from actual counterexamples to its upper bound. The smooth counterexamples here also give the requisite strict polynomial witnesses by the cutoff and approximation argument of its §2.

## Margins and tests

Work in dimension two with $P=1/(2s)\ge10$. Here $\ell_0-\gamma=0.55>\beta$, $\gamma+\beta=0.58<1$, $\ell_0+\chi=0.61<a$ and $a-\gamma-\chi\ge8.44$. The gap from $\delta$ to its upper bound is $0.10P-0.20\ge0.8$, and $2T_0-3P=0.40P+0.10$. The choices give
$$
 \kappa dT_0(1-\omega)=1.0149,\quad
 q\kappa T_0=0.5151,\quad
 z_*<0.5151\cdot3.04/1.70=0.92112,\quad q'=101 .
$$
In particular $0<\kappa<1$. The doubled exponents required in W's high moments are $206.04$ for levels and $103.02$ for pairs.

For every such real $P$, $L\le1000P+1$, $B\le10^6P+1$, and $B\ge10^6P$. Thus $L>100(P+2)$, $(1-z_*)B>L+5$, $6dT_0/B<\rho$ and $3(a+5)<0.01PB$. The bounds $100(P+2)(B+L+10)<F$ and $200(B+L+P+10)<10^{10}P$ follow even replacing $P+2$ by $1.2P$ and $B+L+P+10$ by $1.002\cdot10^6P$. Further $K\le2b^{0.05}$ and $H\le6b^{0.60}<b$ for one sufficiently large absolute $b$.

As an additional diagnostic I tested the parameter inequalities, moment exponents, suppression estimates below and final exponent ceiling with exact rational arithmetic at 1,302 values. These were $10+i/1000$ for $0\le i\le1000$, $10+i/10^9$ for $1\le i\le249$, $10^k$ for $2\le k\le50$, and $8100,8200,8400$ around the change in array regime. All passed. The bounds for the full interval follow from the inequalities above and below.

## Uniform estimates through the decision step

**Arrays and clocks.** With natural logarithms, $2^{-m}\le b^{-10000\log 2}<b^{-6900}$. If $N$ has mean $10^5\log b$ and Poisson law, then
$\Pr(N<m)\le e^{m-1}\mathbb E e^{-N}\le b^{10000-10^5(1-e^{-1})}<b^{-10000}$.
Whenever a run threshold equals or exceeds $m$, the event of more than that many initial negatives is impossible. Every all-negative array in the current block still causes a loss. On retained pairs every needed pulse ends in a plus, with its actual number of initial negatives within the corresponding bound. No use of the larger array size remains. The first $m$ potential clock points are still inspected for triggers independently of execution.

**Overlapping disturbance tests.** A selected cell meets at most $2+b^p$ slots per axis at level $j+p$. Their total squared cost per slot is at most $9m r_{j+p}^2$, including any recovery. Across selected levels the absolute weights grow geometrically by $b^P$, so the squared sum of weights is bounded by an absolute constant times the sum of squares. Thus per selected cell the pulse contribution to the bound on optional quadratic variation is at most
$$
 C m b^{2\delta}\sum_{p\ge1}(2+b^p)b^{-2Pp}
 \le C(\log b)b^{1-0.20P}.
$$
The analogous background expectation is bounded by
$C\lambda_0\tau_j r_{j+1}^{2-\sigma} b^{2\delta}/((2-\sigma)r_j^2)
\le C\lambda_0 b^{1-0.20P}$.
Each mark contributes at most $C b^{-0.20P}$ across all chosen cells. These bounds reflect the actual cut $|w|\le r_{j+1}$ and use $2-\sigma\ge1.9$.

With only shifts and offsets fixed, fresh signs and jitter are symmetric and stops include the exit jumps. The even background cutoff allows the same exponential bound of S. For $u=10^4\log b$ the deterministic pulse bound and the Poisson exponential formula cost at most $O((\log b)^3/b)$ in the log moment per cell at parameter $u^2/2$. Cauchy–Schwarz and the cell, sign and coordinate union give $(6dH)^k b^{-5000k}\exp(o_b(1)k)$ for a prescribed subset of $k$ levels. W's subset expansion now works with the doubled exponents above, since even the extra factor $H$ costs only $O(b^{0.6})$. Conditional on the shifts, the slot shortages use independent clocks across pairs. The final Cauchy–Schwarz step needs no independence between shortages and disturbances.

**Defects.** The number of refining slots in all scheduled recovery segments of a block together is at most $H$, since these segments are disjoint. This justifies the stated $C H b^{-a+\gamma+\chi}$ bound even without estimating the number of recoveries. After multiplication by $b^\beta$ its exponent is at most $-7.31$. The no-plus bound is paid separately. Conditional on clocks and shifts, the array defects depend only on own-pair arrays. A recovery schedule may use regular arrays but leaves its refining arrays independent.

The extension of all potential clocks to identical full cells makes the first-segment event independent of the within-cell phase and short proposal charge jointly. Its weighted cost is $O(b^{-0.02})$. The short charge alone uses $\beta+\gamma<1$. For a simultaneous cell-start flag the exponents from R are at most $-1.28$ through $p=3$, then $-1.30-0.47(p-4)$ for $p\ge4$. These bounds hold uniformly even when summing to infinity.

Before multiplication by $\lambda_0$, the two-dimensional stable bin rate is exactly $2\pi P(b^{i+1}-b^i)$. Combining its short time window with $\beta d=1.06$ gives the stated short-background log bound. In powers of $b$,
$$
 2+0.60+0.06 B-10^{10}P<-9\cdot10^9P,\qquad
 L+2+0.60-0.07(B+1)<-68000P .
$$
The second inequality controls the first term of the long series, whose ratio is $b^{-0.07}$. Polynomial prefactors in $P$ and $\log b$ are harmless uniformly. After integrating the conditional sign bound, the long count can be estimated given shifts and short points, since the full Poisson time and size regions are disjoint. This does not condition on execution, schedule, clock success or the path. The remaining short background is independent of grids and proposals. W's Hölder step consequently gives its joint moment with uniform error.

**Tracking.** Every potential long point loses the last four affected levels. At a retained affected $j$, $e\ge j+4$, hence its age is at most $2H\tau_{j+4}$. The grid exclusion and $b^{-L}<2Hb^{-4}$ put it after the current slot. This rules out even an unused long trigger in the preceding segment. Recent short triggers erase the pair and earlier ones force a subsequent recovery. The same logic for excessive regular runs gives a regular current segment and a usable last recovery. Other-axis short coarser jitter, and all same-level jitter, cost at most $C m(B+H)b^{-F+PB}$ in level units. Indeed there are at most two coarser slots per level and axis and $O(H)$ same-level slots. The exponent $-F+PB+\delta+0.60<-9\cdot10^9P^2$ and $m b^{-L}=o_b(b^{-\delta})$ give uniform errors.

In S the first forecast always fits the $2r_j$ cap. Refinement from horizon $2f$ to $f$ has normalized pre-pulse error $O(f\xi)$ in velocity units by integration by parts. Doublings cost at most $K b^{a-\gamma-\chi}\xi\le2 b^{a-\delta}$, where $a-\delta\le-0.5$. The nearest velocity correction is at most $r_j/2$ and the position cost during that slot is $O(m b^{-L})$, covering observation within the first regular cell after its slot. The line request $O(2^k\xi)$ fits both cap branches by $\xi/\theta=b^{a-\delta}$ and $2^k\le b^{a-\chi}$. The induction resets the boundary position error after each success, keeping its constants independent of block length.

**Lists and scores.** Geometric summation gives $\sum_{j\le e}r_e/r_j\le2$. Endpoint and rounding deletions together cost at most $6dZ/B$ pairs. The rounded velocity recovers the exact anchor. The offset translation by $\nu D$ cancels in $X_*-(T-u)V_*$, so a small velocity error is never multiplied by the full block length. The joint age and velocity mesh bound is $b^{3(Pp+a+5)}$ with absolute mesh constants in dimension two. Subtracting $C_*p$ leaves at most $-0.01Pp$. Summing over the two types and then arbitrary ordered multiplicities gives a per-index factor $1+o_b(1)$ uniformly. The wrong offsets remain independent given true data. For a fixed list each pair passes with probability at most $4\theta^2/K$, giving the factor $5^{2n}$. The true score is nonnegative and W's conditional Markov step at $\kappa$ applies. The cutoff error after multiplying by $\kappa$ is bounded because $\kappa T_0=0.51$. Hence one absolute $b$ pays for $2\log 5$ and all uniform log errors from the margin $0.0149\log b$. This yields averaged error $b^{-(1+c)n}$ for some $c>0$, uniformly at each required observation time including time one.

## Multiplier and transfer

Each level contributes at most $C(\log b)b^{2F+L}b^{(1+2P)j}$ to the density, supported on $|w|\le3r_j$. Its geometric sum costs at most twice its largest term. At the last eligible level $b^{(1+2P)j}=r_j^{-2-\sigma}\le(3/|w|)^{2+\sigma}$, with $3^{2+\sigma}\le3^{2.1}$. Thus the multiplier ceiling has an absolute prefactor. The total excess rate is $O((\log b)b^{L+n})$ and the density supremum is at most $C(\log b)b^{2F+L} r_n^{-2-\sigma}$. For each fixed $P,b$ the integrated decision error times that rate tends to zero, as does the terminal error. The first usable stage may depend on $P$.

The velocity maximal estimate follows from the summable $m\sum_j (b^j+2)r_j^2$ and the finite small-background second moment. The early stop then costs $o_n(1)$ at the prescribed separation $b^{-\omega n/2}$. S's stopped occupation projection preserves the expected extra generator integrals, evenness, support and pointwise and integrated bounds. The late error on these measures is at most twice the excess rate times integrated misclassification. Cutting away $|w|\le r_n^2$ costs $O_{P,b}(r_n^{2-\sigma})=o_n(1)$. On the finite annular measure the smooth even approximation can retain the multiplier ceiling by clipping before mollification. Q's shear, bounded annular perturbation and stopped comparison then apply at each fixed stage. Only bounded test increments are needed for the full large tail, costing $2\pi P b^{-10^{10}P}<1/8$ uniformly. Time reversal and spatial reflection restore the required sign, and continuity moves the gap inside the open core. Thus the examples retain the whole velocity exterior, have zero source and range in $[0,1]$, and defeat every fixed positive Hölder exponent at the same tuple.

Finally $2F+L+10^{10}P\le21000000101P^2$ for $P\ge10$. Taking logarithms of the stated ratio and using $P^2=1/(4s^2)$ gives the claimed absolute bound. Q's lift divides both ellipticity bounds by the same passive-coordinate integral. The change of scale of both phase variables then realizes every requested lower bound while the separation still tends to zero. For $[1/20,3/5]$ the dimension-two compact theorem applies because $3/5<9/14$. It suffices to enlarge the absolute constant to at least $(3/5)^2\log R_0$ for its fixed ratio $R_0$. This proves the entire stated interval of failure for sufficiently large fixed contrast, including the left endpoint, without any monotonicity assumption in the order.
