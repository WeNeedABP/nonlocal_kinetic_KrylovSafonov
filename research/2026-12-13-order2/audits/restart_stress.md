# Adversarial review of aligned restarts

**Verdict for revision 2 — NO_GAP_FOUND within the stated scope.**

I checked the aligned-restart construction, the joint loss estimate, the weighted decoder and its use of the stopped occupation argument. The result is failure for each fixed integer $d\ge2$ and each compact interval $I\subset (0,(5d-1)/(6d+2))$ at sufficiently large fixed contrast depending on $d,I$. This leaves the endpoint, sharp contrast and remaining orders undecided.

I computed the following blob identifiers directly from the input bytes. The first four files are under research/2026-12-13-order2.

| Input | Blob |
| --- | --- |
| proof/restarts.md, revision 2 | `2b765e1f45662e89b73cc4a68959327d923aedb9` |
| versions/restarts_v1.md | `6893481e67b82f64da089d8b5e6f60a5be580240` |
| [S] proof/startup2.md | `d02700501ad960e2e60c42d6264a67a5de4bf81b` |
| [W] proof/explicit2.md | `7f9c3cd2ea79e80418011b92aad463e37a73badc` |
| [Q] research/2026-12-13-order-transition/proof/order_transition.tex | `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b` |
| work/gates/launch_message.txt | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |

## Unused clock points in revision 1

Revision 1 has a gap in §5, lines 242–260. Take $j=i+B$ and $n\ge j+2$. Let the observation fall $(3,4)H\tau_{j+2}$ time units into the second segment at $j$, on the axis in question. Place a first potential ring at level $i$ in an inactive cell, with age in $(5,6)H\tau_{j+2}$. An inactive cell exists between the first two dyadic forecast pulses for large $K$. Independent shifts and the full Poisson clock give positive probability to this placement. The intervals are open, and the coarser slot can start inside the specified age interval.

This point occurred in the preceding segment because $6H/b^2<K$. Its last affected level is $e=j+1$ and its length is $B+1$. It is long and unused. The observation is outside event 2 because $3H\tau_{j+2}>4H\tau_{j+4}$. The point forces a recovery despite producing no actual long jump to list. Other interfering clock points can be absent near the observation, signs can all succeed and the finer disturbances can be small. Thus the inference that the surviving current segment must be regular does not follow from the original deletions. This objection concerns a step in the proof, without implying that the theorem fails.

**Resolution.** Revision 2 deletes the last four levels of every long point, including this one. Write $N_p$ for the number of full long points, including background, and $N_a$ for the actual long marks. Then $N_a\le N_p\le Z/B$. Endpoint losses cost at most $4dN_p$ and rounding losses at most $2dN_a$, hence at most $6dZ/B$ jointly. The price $\rho Z$ covers them. Only actual marks need a mesh entry. No increase in the score price or change of exponents is required.

## Parameter pressure

Put $m_0=\min(2P-1,1)$, $C=(d+1)P$, $z=d(2P-1+2m_0)-C-1$. At $P=(3d+1)/(5d-1)$ the difference $2P-1-1/d$ is $(d-1)^2/(d(5d-1))$. Inside the proposed region $m_0>1/d$ and $z>0$, including $P=1$. An explicit perturbation that checks the simultaneous constraints is
$$
\begin{aligned}
h&=\min\{(m_0-1/d)/10,(11/20-1/d)/2,z/(16d),1/100\},\\
\ell_0&=m_0-h,\quad\beta=1/d+h,\quad\gamma=\ell_0-\beta-h,\quad\chi=h/10,\\
u&=P-1/2+\ell_0/2,\quad a=u-h/4,\quad\delta=u-h/8.
\end{aligned}
$$
Then $a-\ell_0-\chi\ge3h/20$, $a-\gamma-\chi>\beta$, $\beta<11/20$ and $dT_0-C=z-9dh/2>0$. With $g=\min(dT_0/C-1,d\beta-1,dT_0-1,1)/100$, take $\varepsilon=\rho=gC$, $q=1+g$, $\kappa=q/(dT_0)$ and $\omega=g/2$. The comparisons $(1+g)^2(1+2g)<1+100g$ and $(1+g)(1-g/2)>1$ give all three strict moment inequalities. The construction permits the later choice of large $B$, then $F$, background exponent and clock constants, before taking $b$ large and fixed. Continuity and a finite cover give uniform constants on $I$.

As a check I ran exact rational inequalities for $d=2,3,4,5,8,12,50,1000$ and each of $P=P_*+10^{-9},(1+P_*)/2,1-10^{-9},1,1+10^{-9},2,1000$, where $P_*=(3d+1)/(5d-1)$. All 56 passed the margin, normalized energy and cell-start intersection inequalities.

## Predictability and the cost of hidden restarts

The next segment's mode uses potential points up to rank $m$ per slot and regular sign arrays, both from the preceding segment and accessible by its end. A regular array can be completed with unused signs then. An executed ring uses a fresh symmetric sign and even jitter conditional on the pre-state. This holds with the first-plus stopping rule, since executing ring $k$ depends only on earlier signs. Clocks for inactive cells cannot alter conditional mark symmetry.

A block at $i$ meets at most two slots per coarser level on its axis, because $H\tau_i<\tau_{i-1}$. Even if the first $m$ points from one slot hit different segments, at most $2Bm$ recoveries arise from coarse clocks. One recovery has $1+\log_2 K$ forecast pulses and at most one following velocity reset, each with at most $m$ bounded marks. Including the initial recovery gives a deterministic bound $C(\log b)^3r_i^2$ per block for this part.

Every other recovery can be assigned to one triggering regular array from the preceding segment. A single array can trigger only the next segment. Counting the possible reset in the same charge covers consecutive recoveries, an overwritten anchor, a missing reset at the end of a block and a block cut by time one. In units $r_i^2$, combine the array's line-pulse cap sum and its $C(\log b)^2$ restart surcharge before taking moments. These two terms can be strongly dependent. Their sum is bounded by $C(\log b)^2$ and has mean at most $C(\log b)^2 b^{-a+\chi}$ by the geometric initial-run tail. These combined variables are independent across full regular arrays. Even charging all $H$ of them costs $o(1)$ in mean, since $a-\chi>\ell_0$.

For a selected cell at $j$, every intersecting finer block is charged in full. This includes a trigger outside the cell whose recovery or reset is inside. The mean normalized squared pulse bound is at most
$$
 C(\log b)^3 b^{2\delta}\sum_{p\ge1}b^{-2Pp}(2+b^p/H)
 \le C(\log b)^3 b^{2\delta+1-2P-\ell_0}=o(1).
$$
For simultaneous failures, select one cell and signed axis per distinct level and stop each normalized prefix at its first absolute exit. Even if one jump belongs to all these cells, its absolute weights sum geometrically, so the square of the sum is bounded by a constant times the sum of squares. The coefficient of a single array after combining all intersecting levels therefore yields a total contribution $O((\log b)^2 b^{2\delta-2P})$. It vanishes since $\delta<P$. Background marks obey the same geometric bound without logarithms, with mean $O(\lambda_0 b^{2\delta+1-2P})$ per selected level.

Conditional on design alone the signed stopped sum $M$ has the exponential bound $\mathbb E\exp(uM-u^2[M]/2)\le1$ by symmetry and the compensated jump formula of [S]. Revealing the arrays first would spoil this step. The independent upper bounds for $[M]$ are used separately. Their maximum times $u^2$ tends to zero for $u=A\log b$ with any fixed $A$, and the deterministic contribution is small in total per selected level. Thus $\mathbb E\exp(u^2[M]/2)\le\exp(o_b(1)k)$ for $k$ selected levels. Cauchy–Schwarz bounds simultaneous crossings by $b^{-Ak/2}\exp(o_b(1)k)$ before the $(6dH)^k$ choices. The subset expansion works with twice the required exponent. Combining it with the corresponding doubled Poisson lower-tail moment for $U$ costs one further Cauchy–Schwarz. This avoids independence assumptions on the realized high-cost losses.

## Intersections of defects

For a source pair the shift splits into an independent uniform cell index and phase within a cell. Given the latter, clocks on the complete periodic extension have the same absolute-time law for every index. This proves independence of the first-segment flag from the joint pair consisting of the short proposal length $L'$ and the near-start flag. Restricting potential points to an active schedule here would invalidate this argument.

The tail $C(\log b)b^{\gamma-p}$ for $L'\ge p$ follows by averaging the intensity in the last $2K\tau_{i+p}$ time units. $L'$ charges all affected recent levels on the source axis by nesting. Its moment at $\beta$ costs $1+o_b(1)$ since $\beta+\gamma<1$. The near-start flag and $L'$ depend on the same within-cell phase. For $p=0,1,2,3$, using its own probability bounds the exponent by $\ell_0-4+4\beta<0$. For $p\ge4$ the tail of $L'$ gives $\gamma-p+(p+1)\beta\le\gamma-4+5\beta<0$ with decreasing slope. The first flag has probability $K/H=O(b^{-\ell_0+\gamma})=o(b^{-\beta})$. Source data across levels and axes are independent, giving the $M_0$ moment.

Condition now on all shifts, full clocks and background points. The recovery count conditional on these data has expectation at most $1+2Bm+C H b^{-a+\chi}$. The recovery schedule is determined upon additionally revealing only the regular arrays. The remaining recovery arrays are independent of that schedule. Union bounds for all-negative arrays, recent regular runs and refining runs cost
$$
 C H2^{-m}+C K b^{-a+\chi}+C(\log b)^2 b^{-a+\gamma+\chi}=o_b(b^{-\beta})
$$
per pair. A common coarse clock can cause many recoveries at other levels. Its occurrence is already fixed in this conditioning, and no other pair's sign is consulted. The conditional product bound on $M_1$ follows.

Integrate out $M_1$ first. Conditional on shifts and all short points, long lengths are disjoint Poisson regions of the full clocks and background. Their log moment at $z_*$ is bounded by
$C(n+1)H(\log b)\sum_{p>B} b^{L+2-(1-z_*)p}=o_b(1)(n+1)$.
This bound is uniform in the shifts. The short background is independent of $M_0$ and has the [W] moment at $d\beta$ by the small lower multiplier. Finally $q\kappa T_0<\beta$ and Hölder with the $U+dV$ bound give [W] (1). This order of integration prevents the selected recovery schedule or clock-count failures from conditioning the long-point Poisson estimate.

## Pathwise history, precision and weighted decoding

At a surviving level $j$, revision 2 gives $e\ge j+4$ for every long point affecting $j$. Its age is at most $2H\tau_{j+4}$. The latest cell has elapsed more than $4H\tau_{j+4}$, and its slot length is $b^{-L}\tau_j<2H\tau_{j+4}$. Thus even an unused long point cannot trigger the current segment. A same-axis short point in the current or preceding segment has age at most $2K\tau_j$ and would erase the pair. A preceding regular run would also erase it. The current segment is consequently regular. Earlier triggers, even in a recovery, force a subsequent recovery. Starting at the last recovery, the remaining history up to observation has no disruptive short same-axis jump or long regular run.

I enumerated histories of two through seven segments, with one bit for a short same-axis trigger and one bit for a regular run per segment. The first mode was recovery and each later mode was recovery exactly when either preceding bit was set. Long triggers in completed segments are excluded by the preceding time bound. Of 21,840 histories, 1,365 passed the exclusions on the last two segments. Each surviving history ended regular with a trigger-free suffix starting at its last recovery. The number of recoveries in every history was bounded by one plus the total number of set bits.

Subtract actual long jumps using their realized velocities and ages after the latest slot. This leaves all earlier resets unchanged. Finer marks are controlled on the realized path, including any response to the subtracted jumps. Same-level jitter and off-axis short coarse noise cost $O(H(\log b)^2 b^{-F+PB})r_j=o(\xi r_j)$. The [S] prefix bounds and integration by parts give forecast errors $O(f^2\xi\ell_j)$ over $f$ cells. After the full nearest correction, a refining run amplifies the required velocity by at most a factor $b^{a-\gamma-\chi}$, harmless since $K b^{a-\gamma-\chi}\xi=o(1)$. In the line pulses $\xi/\theta=o(1)$ and $b^{a-\chi}\xi=o(1)$ handle both cap branches. The velocity reset itself leaves $O(\xi)$ normalized errors after its slot, including the $O(m\zeta)$ position change. This covers observation in its first cell.

For mesh rounding, retain only levels where $\sum_{e\ge j}r_e/r_j\le1$ over actual long entries. Summing the geometric series gives at most $2N_a$ discarded levels. The mesh of [S] changes corrected velocity by at most $\theta r_j/1000$ and corrected position by at most $6\theta\ell_j/1000$. The index interval is fixed before rounding. The corrected nearest velocity is therefore exactly $V_*$. With $T-u=\nu K\tau_j$, $X_*\in K\ell_j(A+\nu D+\mathbb Z)$ and $V_*\in r_j(D+\mathbb Z)$, one has $X_*-(T-u)V_*\in K\ell_j(A+\mathbb Z)$. There is no multiplication of a velocity approximation error by the elapsed block length. Hidden recoveries need no list entry.

The empty list can replace any negative score, so the finite cutoff in [W] preserves the actual-list lower bound. The loss terms and $6dT_0/B<\rho$ give [W] (2). For any fixed list and wrong label, the velocity test uses independent uniform $D$ and passes with probability $2\theta$. After fixing its nearest velocity, the position test uses independent $A$ and passes with probability $2\theta/K$. Thus the conditional expected exponential of the unpriced score is at most $5^{dn}$. The list mesh exponent per length $p$ is at most $(d+1)(Pp+a+5)$, making the priced sum per start index bounded by $2\sum_{p>B}b^{-\varepsilon p/2}$. Arbitrary multiplicities have a convergent geometric sum. Conditional Markov and [W] (2) give error $b^{-(1+c)n}$ since $\kappa dT_0(1-\omega)>1$.

The rate and density bounds survive the extra potential cells because at most one slot per pair is active at a time. The averaged decoding error times $C(b)b^n$ tends to zero, allowing selection of a deterministic design. Predictable even excess densities project against stopped occupation as in [S], preserving integrated generator tests. Here $d>2s$ and $2P>1$ ensure the small-mark truncation and velocity square bounds in [Q]. Its smooth-row transfer, full exterior tail cost, time reversal and absolute rescaling yield the claimed bounded classical counterexamples with zero source. I found no remaining gap in the revised argument under these dependencies.
