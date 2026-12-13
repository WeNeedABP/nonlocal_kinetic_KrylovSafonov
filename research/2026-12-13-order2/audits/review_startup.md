# Independent whole-proof audit of the longer-period construction

**Verdict — NO_GAP_FOUND** for the stated sufficient region of failure.

**Provenance.** On 13 December 2026 the delegated reviewer /root/review_startup read the frozen packet, the target, the full candidate, [Q] and the periodic-resets note directly. I checked both order branches, including the transfer, independently of other reviews. I did not consult other audits or the separate entropy construction. This is a mathematical review, without a formal proof checker. The argument in the candidate states its own energy estimates. The earlier note supplies motivation and does not have to establish a further theorem.

## Source checks

I recomputed each Git blob hash locally. All matched. The delimited target in the packet equals the one in the launch copy byte for byte, including the encoded spaces.

| Input | Git blob |
| --- | --- |
| research/2026-12-13-order2/audit_packet.md | 1d7e3f2125be24a1679afc3693b8a008ac48a04e |
| work/gates/launch_message.txt | 524f80602f92cc3a7529e4dff5a6d3a849de0c50 |
| research/2026-12-13-order2/proof/startup2.md | d02700501ad960e2e60c42d6264a67a5de4bf81b |
| research/2026-12-13-order-transition/proof/order_transition.tex [Q] | 7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b |
| research/2026-12-13-order-transition/notes/periodic_resets.md | f7d8490f95f6dac9855a2070d7436ba6f85fa1aa |

**Issue.** A minor cross-reference at startup2.md line 115 calls the three rate and maximal estimates [Q] (3). The equation labeled rate in [Q] is (4). Its hypotheses and the estimates required in the new argument are unambiguous. No mathematical repair is needed.

## Scope and choice of parameters

For each compact interval $I\subset(0,5/6)$, one pair $d_0,R_0$ works for every $s\in I$, every $d\ge d_0$ and every $0<\lambda\le\Lambda$ with $\Lambda/\lambda\ge R_0$. For each such fixed tuple the example is a sequence with zero source, $0\le f_n\le1$, and a fixed positive oscillation at two interior points converging together. It defeats all positive Hölder exponents in the question and indeed every uniform modulus. The general estimate in the launch is therefore false. The construction gives no conclusion at the endpoint or higher orders and gives neither sharp thresholds nor a classification of all individual tuples.

Split at $s=2/3$ and use [Q] on the lower part when nonempty. Whenever the upper part is nonempty, $P=1/(2s)$ lies in $[P_-,3/4]$ with $P_->3/5$. One may take
$\nu<\min(10^{-3},(5P_--3)/98)$. Writing $S=2a+\gamma$ gives $S-P\ge5P_--3-98\nu>0$. Take $\eta$ smaller than $1/100$ and the positive minimum of $(S-P)/(12S+4P)$. The prescribed successive choices of $d,L,B,F$ are finite with $d>\sigma$, where $\sigma=2s$. There is no later upper restriction on $b$. In particular,
\[
 H\asymp b^{a-7\nu},\quad a-7\nu<1/2,\quad
 b^{3\nu}K\xi=O(b^{-7\nu}),\quad
 2\delta+1-\gamma-2P=-18\nu,\quad
 \xi/\theta=b^{-2\nu}.
\]
All strict power margins are uniform on this compact range. Fix the integer $b$ before sending $n$ to infinity. The small background coefficient and multiplier bound are then fixed, uniformly in the order. The last rescaling changes these provisional constants to the requested ones.

## Reconstruction of the most fragile estimate

The same random impulse can affect many selected levels, and a later request depends on earlier signs. The simultaneous estimate at lines 222–299 survives both dependencies.

Fix the design, $k=\lceil\eta n\rceil$ levels and one observation cell, coordinate and exit sign at each. Stop each normalized cell increment at its first two-sided exit or cell end. The signed sum $M$ reaches a terminal value at least $k$ on these prescribed exits. The stopped integrand includes the exiting jump. For a pulse the active status and requested shift are predictable before revealing the fresh sign and jitter. For the background the mark-dependent cutoffs are even. Hence the combined scalar increment is conditionally symmetric, even when more than one summand uses that jump. For $u>0$ the drift of $\exp(uM-u^2[M]/2)$ is nonpositive by $e^{-x^2/2}\cosh x\le1$. On small annuli the linear compensator cancels and the remainder is bounded by a constant times the squared jump after localization. The latter is integrable at each stage since $\sigma<2$. Localization and Fatou yield expectation at most one. The bracket here is the sum of realized squared jumps.

The selected weights grow geometrically with level. Thus the square of any jump contribution is bounded by a constant times the sum of the individual squared weight bounds. Enlarge each stopped interval to its entire cell. Charge each intersecting pulse or recovery packet once with the sum of its eligible weights squared. Each packet now has a deterministic coefficient. Its energy bound is either deterministic $C(\log b)^2r_i^2$ or $r_i^2Y$ where $Y$ uses only its own sign array, including unused signs. Indeed the probability of reaching index $l$ in that array is $2^{-l}$, giving $\mathbb EY\le C\theta$ by splitting at $2^l\theta=1$. These upper bounds are independent of one another and of the background. No conditioning on success or independence of the realized marks is needed.

Each charge is $O((\log b)^2 b^{2\delta-2P})$ by the geometric sum. In a selected cell, level $i=j+p$ meets at most $C(1+b^p/H)$ recovery packets and $Cb^p$ regular pulses. Per selected level the expected total charge is at most
\[
 C(\log b)^2 b^{2\delta}
 \sum_{p\ge1} b^{-2Pp}(1+b^p/H+\theta b^p)
 + C\lambda b^{2\delta+1-2P}.
\]
The sum term is $O((\log b)^2b^{-18\nu})$. The background term uses $\tau_j r_{j+1}^{2-\sigma}/r_j^2=b^{1-2P}$ and the prescribed $\lambda$. Both bounds vanish by fixed powers even with extra logarithms. With $u=C_0\log b$, independence and the Poisson exponential formula thus give $\mathbb E\exp(u^2[M]/2)\le\exp(o_b(1)k)$. Cauchy–Schwarz applied to $\exp(uM/2)$ gives the stated $b^{-C_0 k/2}$ tail up to this negligible factor. The count $2^n(6dH)^k$ is absorbed with $C_0>100/\eta$. Differences of prefixes then control every subinterval, including random endpoints on the realized path.

## Remaining construction and decoding checks

* The capped sign mixture has an even density. A fixed scaled smooth even bump gives the required noise bound. At level $j$ there are at most $d$ simultaneous clocks, each with rate $O((\log b)b^{L+j})$. Summing the densities over $r_j\ge |w|/3$ gives both pointwise bounds. The second moment sum converges since $2P>1$. These estimates hold at fixed design.
* The flags for bad blocks use only independent drivers across pairs. The factor $H b^{-a+3\nu}=O(b^{-4\nu})$ and the refining run union bound fit the $O(b^{-\nu})$ probability. Full clocks beyond the observation time provide bounds without altering the path. Phase averaging yields the short-proposal maximum tail $C(\log b)H b^{-p}$. For background bin $i$ the mean at length $p$ is at most $C\lambda H b^{2-p}$, including the overcount at $i=0$. The exponent $3d$ for short lengths is absorbed by $\lambda$. For long lengths the peak rates and $\eta B/4>L+3$ give the claimed small exponential cost. The tail follows from $(1-\eta/4)(1+\eta)>1+\eta/2$. Counting potential proposals bounds all actual entries.
* Erasing the last affected level puts every retained long correction after the last useful pulse, since $2H/b<\epsilon$ and $\zeta<\epsilon$. Its subtraction is exact even if later finer marks react to it. Remaining coarser and same-level jitters cost $O(H(\log b)^2 b^{-F+PB}r)=o(\xi r)$. Integrating the increment bound by parts gives $O(q^2\xi\ell)$ for the relevant forecast over $O(q\tau)$.
* At $q=K$ nearest rounding always fits the cap. Each subsequent pulse starts at forecast distance $O(q^2\xi\ell)$, hence needs displacement $O(q\xi r)$ before doubling. The allowance $b^{3\nu}K\xi=o(1)$ leaves the refining caps inactive. The velocity reset and $m\zeta=o(\xi)$ give the first regular bounds. In a regular pulse $2^k\theta\le b^{-3\nu}$ on the good event and $2^k\xi=o(2^k\theta)$. Success resets the next position error independently of the entering constants. The velocity after success differs from the target by the current position error divided by the remaining time, up to jitter. Taking the position constant first and then the velocity constant closes the induction, with $b$ large afterwards. The final incomplete cell only needs the bound through $t$.
* For a list of $N$ entries, endpoint and rounding deletions together cost at most $3N$ levels. The velocity and age meshes bound each position-product error by $6\theta\tau_e r_e/1000$. The geometric sum deletion ensures the total stays within tolerance. The nearest velocity lattice point is unchanged by rounding since the corrected error is below $\theta r<r/2$. Thus the term $(t-T)V_*$ introduces no further amplification. The mesh exponent fits since $1/d<\eta/100$ and $(a+5)/(BP)<\eta/100$. Sorting and compositions cost only $2^{O(n)}$. The total losses fit $12\eta dn$ for large $n$. A fixed false test first has probability $2\theta$ in $D$ and then $2\theta/K$ in $A$, independently across pairs. The margin exceeding $2\eta dP$ absorbs all subset factors. Finite tests with fixed nearest-point ties are Borel. Tonelli and selection control the sum of both integrated and terminal risks for one design per stage.

## Inherited branch and transfer to the exact PDE

For the lower-order branch I checked [Q] §§2–6 as well. Its $H=\min(P,2P-1)$ exceeds $P/2$ uniformly there. The recurrence follows by using $H\le2P-1$ before saturation and $H\le P$ afterwards. The finite $M$, large $B$ including $\eta B/8>M+2$, and subsequent clock constants can be chosen in that order. The sign product uses disjoint pairs of periods within each parity. The count controls are independent within each residue class. For fixed offsets in [Q] §4.2 the chosen emitting levels are distinct, so the combined stopped exponential uses at most one selected sum at each ring. The small background bins are independent for fixed gap. The geometric loss budgets over gaps converge. In §5 the exceptional periods are bounded by nearby counts, boundary periods and the long-overlap cutoff. On the others the two-period forecast identity adds the previous velocity error, and the four run factors give the required improved square bound. The two latest congruences, net radii and two-torus false tests in §6 then give the same risk conclusion. The enlarged background bins in that proof protect the whole finite iteration.

For the new branch I checked the following adaptation of [Q] §7.

1. The early exit probability is $O(C(b)b^{-\eta n})$ and the nearest-start rule is correct before that stop. The pre-state occupation and the stopped compensator use equivalent time integrals since the stopping graph and jump times have zero time measure.
2. The positive measure of actual excess intensities is dominated by the finite-stage pointwise envelope times $\mu_c\,dw$. Its Radon–Nikodym derivative inherits the rate bound by integration over marks and symmetry by reflection. Clipping, symmetrizing and clearing exceptional rows give Borel representatives obeying the bounds everywhere. For any fixed bounded deterministic phase test the expected stopped excess integral is unchanged. This identity applies also to the eventual smooth solution. Only after this identity does one bound the difference of the selected and projected rows by twice the rate on decoder errors. No Markov assumption on the auxiliary law enters.
3. Removing $|w|\le r_n^2$ costs $O(C(b)r_n^{d-\sigma})$. The remaining occupation times annular stable measure is finite, so compact smooth approximation with clipping and even symmetrization works even for singular state laws. The same argument approximates the terminal payoff for both labels. The full exterior costs $\lambda|\mathbb S^{d-1}|/\sigma<1/8$.
4. Under the free-flight change of variables the constant background acts by independent translations. The second difference gives the bounded map from order $m+2$ to $m$. Large marks have finite rate. The smooth annular term acts boundedly in each spatial norm at a fixed stage. The convergent Duhamel series can be differentiated using the two extra derivatives. The bounded jump formula, applied first to the smooth-row process and then to the stopped auxiliary laws, gives $0\le U\le1$ and error at most $c_\lambda+o(1)$ at each start.
5. Time reversal with position reflection has the required transport sign and the one-sided top derivative. The principal value exists by increment symmetry and $\sigma<2$. The whole-space kernel is measurable and satisfies both pointwise ellipticity inequalities for every nonzero mark. Restriction keeps the full velocity exterior on $D$. Continuity moves the gap of more than $1/2$ at the top to a common time in $(1/2,1)$. Projection in dimension integrates the passive variables against the absolutely integrable centered difference. The factor $1/c_{d,\sigma}$ and common spatial and velocity dilation by $(\lambda_0/(c_{d,\sigma}\lambda))^{1/\sigma}$ give the requested bounds and preserve the vanishing separation. Taking maxima of both branches' thresholds is consequently valid.
