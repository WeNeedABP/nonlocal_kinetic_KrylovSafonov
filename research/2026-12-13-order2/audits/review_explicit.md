# Independent whole-proof audit of weighted decoding

**Verdict — NO_GAP_FOUND**

13 December 2026. Independent review by the Codex reviewer assigned to the weighted argument. I received the target and the pinned sources from the audit packet, no proposed verdict. I checked the proof chain directly by hand, including the deterministic and probabilistic estimates and the transfer to one classical equation. I used no other audit, entropy argument, external result on kinetic regularity or numerical experiment. This is a mathematical review, with no claim of formal verification.

## Inputs and provenance

The following Git blob IDs were verified on the files read. The marked target in the packet and the launch message agreed byte for byte, with the encoded spaces interpreted as directed.

| Source | Git blob |
| --- | --- |
| work/gates/launch_message.txt | 524f80602f92cc3a7529e4dff5a6d3a849de0c50 |
| research/2026-12-13-order2/audit_packet.md | e13d40183536bc9f9255584506da5d1f4c62e11e |
| [W] research/2026-12-13-order2/proof/explicit2.md | 7f9c3cd2ea79e80418011b92aad463e37a73badc |
| [S] research/2026-12-13-order2/proof/startup2.md | d02700501ad960e2e60c42d6264a67a5de4bf81b |
| [Q] research/2026-12-13-order-transition/proof/order_transition.tex | 7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b |
| Precursor research/2026-12-13-order-transition/notes/periodic_resets.md | f7d8490f95f6dac9855a2070d7436ba6f85fa1aa |

The local work/startup2.md cited by [W] has the same blob as [S]. [S] restates the capped pulse and martingale arguments needed from the precursor. I checked these with [W]'s parameters. [W] replaces the loss budgets, list counts and acceptance rule, so the older large-dimension assumptions in [S] and [Q] are not used to prove [W]. I checked the applicable background construction, counting ideas, selection, and §7 of [Q], including scaling.

## Scope and parameter check

For each fixed integer $d\ge4$ and compact interval $I\subset(0,(5d-1)/(6d+10))$ the argument yields one finite ratio threshold depending on $I,d$. For every fixed allowed order and pair at or above that threshold it gives a sequence with the same structural bounds, $h=0$, $0\le f_n\le1$, and a gap at least $1/2$ at two interior points of vanishing separation. This refutes the general estimate. It supplies no classification at smaller ratios or dimensions, or at the excluded endpoint. In particular the upper endpoints for $d=4,8$ are $19/34,39/58$.

With $P=1/(2s)$ the hypothesis is $(5d-1)P>3d+5$. At the limiting values in [W] the excess of $\ell_0$ over $1/d$ for $P\le1$ exceeds $(d-1)(d-3)/(d(5d-1))$. For $P\ge1$ it equals $1-3/d$. The two expressions for $dT_0-(d+1)P$ in [W] follow by substitution. Lowering $\ell_0$ a little more than twice the increase in $\beta$ makes $P-1/2+\ell_0/2>\ell_0+\beta$ strict, with room for $\chi,a,\delta$. The score margin persists. After choosing $\varepsilon$ small,
$$
  1/(dT_0)<\min(1,\beta/T_0,1/C_*).
$$
Choose $\kappa$ inside, $q$ just above one, and $\omega,\rho$ sufficiently small. With $z_*=q\kappa(C_*+\rho)$ an integer $B$ can simultaneously satisfy
$$
 (1-z_*)B>L+5,\qquad 3dT_0/B\le\rho,\qquad
 \varepsilon B/2>(d+1)(a+5).
$$
The conditions on $F,D_*$ work after this choice. The sign and Poisson exponents may be taken arbitrarily large before fixing $b$. For example, with $h=q'\kappa T_0$, take $C_0>2h+\ell_0+3$ and $A_1/2>2hd+\ell_0+3$. For $\operatorname{Pois}(10A_0\log b)$ the lower tail at $\lceil A_0\log b\rceil$ is at most $e b^{-[10(1-e^{-1})-1]A_0}$ by the negative exponential moment. The all-negative probability is at most $b^{-A_0\log 2}$. Thus $A_0$ can realize the chosen $C_0$. All strict margins persist on sufficiently small closed subintervals, so finitely many choices suffice. The order of limits is large fixed $b$, then $n\to\infty$.

## Most fragile step reconstructed

The exit events for different scales share actual jump histories, and the defects can also be correlated with clock lengths. The following checks give the required joint moment without factoring dependent events.

Fix a time, one label and $k$ prescribed levels. Condition only on phases and offsets. At each level prescribe a cell, coordinate and exit sign. Sum the selected stopped increments divided by $\xi r_j$ with those signs, obtaining $R$. Simultaneous specified exits imply $R_1\ge k$. At a pulse the sign and jitter are fresh, the cap, target, and stop weights are predictable, and the mark is conditionally symmetric. For background marks the simultaneous size selectors are even. For $u=A_1\log b$,
$$
 \mathbb E e^{uR_1-u^2[R]_1/2}\le1 .
$$
Indeed the paired drift is nonpositive by $e^{-x^2/2}\cosh x\le1$. For the compensated background the linear term cancels on symmetric annuli, and the remainder is integrable against the second moment after localization. Nonnegativity allows Fatou. This uses optional jump squares, including overlaps.

For each jump, the sum of eligible weights is bounded by a constant times the largest, since their sizes are geometric. Therefore the jump square is bounded by a constant times the sum of the eligible squared weights times the squared mark size. Remove stopping from this upper bound. Each regular pulse costs at most $r_i^2Y$, where $Y$ uses only its sign array and the deterministic jitter bound. Its mean is $O(\theta)$ by summing $2^{-l}\min(1,4^l\theta^2)$. Entire recovery packets, including the velocity slot, cost at most $C(\log b)^2 r_i^2$. For $i=j+p$ there are $O(1+b^p/H)$ such packets and $O(b^p)$ regular pulses meeting a selected cell. The upper bounds are independent across packets conditional on the design, and independent of the Poisson integral for the background. Each normalized contribution is $O((\log b)^2 b^{2\delta-2P})$, even summed over selected levels for that packet or mark. The total mean per selected level is bounded by
$$
 C(\log b)^2 b^{2\delta+1-2P-\ell_0}
 +C\lambda_0 b^{2\delta+1-2P}.
$$
Here $\ell_0<1$, $a>\ell_0$, $2P>1$, and $2\delta<2P-1+\ell_0$. The background term uses $\tau_j r_{j+1}^{2-\sigma}/r_j^2=b^{1-2P}$. Both the mean and the individual upper bounds vanish by powers up to logarithms. The Poisson exponential formula and the independent packet bounds give $\mathbb E e^{u^2[R]_1/2}\le e^{o_b(1)k}$. Cauchy–Schwarz bounds $\mathbb E e^{uR_1/2}$ accordingly. The prescribed-level failure probability is at most $(6dH)^k b^{-A_1k/2}e^{o_b(1)k}$ after the cell, axis and sign union. Expanding over subsets yields $\mathbb E b^{2hdV}\le e^{o_b(1)n}$. Conditional clock independence similarly gives $\mathbb E b^{2hU}\le e^{o_b(1)n}$. Cauchy–Schwarz handles $U+dV$.

Separately, the five defect terms in [W] are $o(b^{-\beta})$ by the strict margins. Each source's short losses are nested, and its phase-averaged rate is $O(b^i\log b)$. The part with positive largest short length costs at most $C(\log b)b^{\ell_0+2\beta-1}=o(1)$ in the $\beta$ moment even charging a full additional defect. Independence is across source pairs. The independent short background moment at $\beta d$ follows from the bin rate $O(\lambda_0 b^{i+1})$ and age bound $2H\tau_{i+p-1}$. Bin zero merely overcounts a level.

Conditional on phases and sign arrays, short and long regions of the **potential** Poisson processes are disjoint. Conditioning further on short points leaves the long counts Poisson. The peak proposal rate $O((\log b)b^{i+L})$ and the background bin estimate give the conditional log moment of $Z$ at $z_*$ bounded by
$$
 C(n+1)H(\log b)\sum_{p>B} b^{L+2-(1-z_*)p}=o_b(1)(n+1).
$$
No clock-failure event or actual execution status was conditioned on here. Integrating and using $q\kappa T_0<\beta$ handles $M+dW$ with $Z$. Hölder with the high moment for $U+dV$ proves [W] (1).

## Pathwise and scoring checks

* The time cutoff loses at most $d(\omega n+O(1))$ pairs and guarantees a full left end. On unflagged pairs the latest slot ends before $t-2H\tau_{j+1}$. Each surviving long mark is subsequent to it because its last index exceeds $j$. Thus the actual mark and its flight contribution can be removed without recomputing any own pulse. Finer jumps retain their realized values. The coarser short impulses still present act on other axes, with total jitter including same-level noises $O(H(\log b)^2 b^{-F+PB}r_j)=o(\xi r_j)$.
* Cell controls imply $O(q_0\xi r_j)$ increments over $q_0$ cells and $O(q_0^2\xi\ell_j)$ forecast perturbations by integration by parts. For the initial dyadic pulse the nearest request is bounded by $Kr_j/(2(K-\zeta))$. Each refinement starts after the preceding success, so even after doublings its request is $O(b^{a-\gamma-\chi}K\xi r_j)=o(r_j)$. The last success gives the position anchor. The velocity pulse contributes $O(m\zeta\ell_j)$ relative to the chosen line. The regular request after $l$ negatives is $O(2^l\xi r_j)$, below both cap components by $\xi=o(\theta)$ and $b^{a-\chi}\xi=o(1)$. A success resets the next position error independently of the entering constants. The velocity error after success depends on the entering position bound plus a vanishing pulse displacement, so the two constants close in the order in [S], uniformly over all cells.
* Rounding and terminal-index deletions cost at most $3dN$ for $N$ actual long marks by $\sum_{j\le e}r_e/r_j\le2$. On each remaining level the normalized rounding errors are at most $6\theta/1000$ in position and $\theta/1000$ in velocity. The nearest corrected lattice velocity is unique there. The score loss fits $(C_*+\rho)Z$ since $N\le Z/B$. Even if the true list exceeds the finite cutoff, it scores negatively and the empty list dominates it. This proves the true lower bound and [W] (2).
* Conditional on true data, wrong offsets are untouched. For a fixed list the velocity offset costs $2\theta$ and the independent position offset costs $2\theta/K$ after fixing the nearest velocity. Independence across pairs yields $5^{dn}$ for the false exponential moment before the list penalty. A length $p$ contributes at most $b^{(d+1)(Pp+a+5)}$ meshes per type. The penalty leaves a mass at most $2\sum_{p>B}b^{-\varepsilon p/2}=o_b(1)$ per initial index. Geometric summation over multiplicities suffices as order across different indices is immaterial. The finite maximum defines a Borel rule. Conditional Markov with nonnegative true score, then (2), gives error $b^{-(1+c)n}$ for some fixed $c>0$ since $\kappa dT_0(1-\omega)>1$. The factor $5^{dn}$ is absorbed on fixing $b$ large.

## Transfer and hypothesis checks

With $b$ fixed, summing instantaneous rates gives $M_n=C(b)b^n$. Summing the densities only for $r_i\ge |w|/3$ gives $C(b)|w|^{-d-\sigma}$ and the independent cap $C(b)r_n^{-d-\sigma}$. The maximal velocity second moment is bounded by $C(b)$ since $\sum_i b^{(1-2P)i}<\infty$. The decoder estimate is at deterministic times including one. Tonelli and selection control the sum of the two integrated risks multiplied by $M_n$ and both terminal errors. For $t_0=b^{-\omega n}$ and separation $\sqrt{t_0}$ the early-stop probability is $O(C(b)t_0)$, charged once.

Projection of each predictable extra density against its stopped occupation times mark Lebesgue measure preserves the expected generator integral of every bounded Borel test. Domination, symmetry and the integrated rate bound permit Borel versions with all row bounds everywhere. This suffices to compare the two stopped expectations with a common decoded row at cost at most twice the rate times the integrated error. No path-law comparison is required. The discarded small extra rate is $O(C(b)r_n^{d-\sigma})=o(1)$. Even smooth annular approximation is available in the finite occupation-weighted measure, and the terminal approximation uses the two original terminal laws.

In the sheared variables of [Q] §7, the full constant background acts by translations with increment $(-sw,w)$. Symmetric second differences justify the $C^{m+2}$ to $C^m$ bound for $\sigma<2$, and the large-mark count is finite. The smooth extra operator is bounded in each spatial order at fixed stage. The convergent iterated integral and differentiation with two spare derivatives produce the classical backward solution. The jump formula with finite-rate thinning bounds the payoff in $[0,1]$. The stopped comparison uses bounded transformed derivatives, and the missing large background costs only $\lambda_0|\mathbb S^{d-1}|/\sigma<1/8$ per label. The interval is compact away from zero, so this holds uniformly for large $b$.

The time reversal and spatial reflection give the correct transport sign, with the one-sided derivative at the top face. The full exterior remains in the equation. Principal values exist by evenness and the second difference bound. A continuous initial trace, measurable multiplier satisfying the bounds and sender-wise evenness at every nonzero mark, and zero source meet the target. Continuity moves the gap from time one into $(1/2,1)$. In fixed dimension rescaling $(x,v)$ by $(\lambda_0/\lambda)^{1/\sigma}$ multiplies the row by $\lambda/\lambda_0$ and preserves vanishing separation. Taking the maximum of the finitely many ratio thresholds works. For every fixed positive Hölder exponent the seminorm diverges.

## Issues

No blocking issue found. Two editorial points do not affect the estimates.

* [S] cites [Q] (3) for the rate, density and velocity bounds. In the pinned TeX these are the display labeled “rate” in Lemma 2, numbered (4).
* [W]'s final uniformity sentence is best read as referring to the structural and probability constants. Smooth approximants and their derivative bounds in [Q] §7 may depend on the stage. The comparison never needs those derivative bounds uniformly in $n$.
