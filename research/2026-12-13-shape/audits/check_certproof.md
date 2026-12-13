# Independent review of the finite positive certificate

**Verdict — NO_GAP_FOUND**  
**Date — 13 December 2026**  
**Reviewer — Codex, fresh delegated mathematical review, task certproof**

## Provenance and scope

I read the candidate and checked the source texts in the supplied workspace. I recomputed each Git blob identity from the file bytes with `git hash-object`. My review uses the mathematical arguments in those files, independently of any previous audit. This is a human-readable mathematical verification. I did not execute a numerical implementation, use a proof assistant or evaluate a threshold. The normalized problem and the exact target are taken from the supplied packet, with O §1's local classical convention.

| File, with paths relative to research/ | Git blob |
| --- | --- |
| 2026-12-13-shape/proof/certificate.tex (C) | 0015b6a658b8df3c19283cf6ecf53b4b3eb2a5e4 |
| 2026-12-13-shape/audit_packet.md | 5ebf2c30d4e90fb3f54445287f356c40a3fa1593 |
| 2026-12-13-characterization/proof/overlap.tex (O) | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| 2026-12-13-thresholds/proof/thresholds.tex (T) | 50b7746bb5cd83f07008a261c2822928fb35a93c |
| 2026-12-13-shape/proof/optimal.md (M) | 62410b9bdfd18498ebffd3bb4477208f20a30f89 |
| 2026-12-13-shape/proof/limit.md (U) | f27170cce595bb061b140294373cf084a4ee3cdc |

I checked C in full, including its last section, and traced the inputs used from O §§1–2 and §§4–5, T §§2–5, M §§1–2 and the feedback construction in §3, U §4. The target is the uniform Euclidean interior estimate with measurable multipliers, increment symmetry at the sender and all exterior receiving velocities. C computes the infimum of **terminal phase** common mass. Only the positivity criterion transfers to the original estimate. No equality of this number with the optimized time-position overlap is required. Neither the structural rates from M or U nor earlier parameter sectors or counterexamples enter this verification.

## 1. Why the test detects the full kernel class

**O §§1–2.** For two probabilities the supremum over tests in $[0,1]$ of the signed difference is half the variation norm. One minus that supremum is the overlap. For a fixed annular rule, approximate acceptance probabilities in the finite measure formed by summing both time-phase occupations times the proposal measure. A first differing decision in the common-driver coupling occurs along the original path, so the discrepancy probability on each run is bounded by its integrated absolute error times the excess intensity factor. Smooth compact approximation, symmetrized in the mark, suffices. A slightly larger annulus is harmless for the full supremum. For dyadic approximations the randomized cell bits have fresh conditional laws until a repeated time slice, whose probability vanishes as the mesh shrinks at fixed rate. Linearity of a fixed signed test gives one common deterministic choice at least as good as its average. This proves the extremal identity, without asserting that the two rules for two different optimizations coincide. Regularity of finite Borel measures allows smooth compact terminal tests in $[0,1]$ for the full extremum.

Interlacing proposals with additive stable noise constructs each annular evolution. In sheared coordinates phase derivatives commute with the additive translations. The smooth finite-rate perturbation has bounded operator norm in each bounded uniformly continuous derivative space. The iterated simplex bound gives the backward solution in every such space, and two extra derivatives justify differentiating the free propagator. This gives the pointwise equation and the individual derivative bounds used in C. The compensated jump formula applies since the first-order terms cancel by symmetry, the small remainders are quadratic and large jumps have finite rate. The possibly growing ordinary time derivative in the unsheared frame is harmless by localization and bounded transport derivative. Reflection in position and time turns the solution into a classical forward solution with source zero.

**O §4.** From either prescribed start there is a uniformly positive chance of reaching any fixed small phase neighborhood of the origin at time one. The two specified large background jumps from the displaced start have net velocity zero and displacement $-e_1$. The other start requires no such jumps. Excluding every other driver above a fixed small radius has a positive probability uniform in the proposal annulus. Conditional on those large drivers the small marks still have zero predictable drift and second moment bounded by $C\epsilon^{2-\sigma}$. The maximal inequality controls both the velocity and the integrated displacement. A good estimate applied to reflected payoffs for the remaining unit time bounds the difference of nearby terminal expectations by $1/2$ for $[0,1]$ tests. Passage to the top is by continuity. Independent sampling of the two time-one states gives a uniform overlap at least half the product of the two neighborhood probabilities. This argument also works using C's certified spatial modulus alone.

**O §§2 and 5, converse.** This is the essential step in going from all annular tests to all measurable kernels in the question. I checked the following details.

* Clip the exterior data to the essential bound. Interior values are unchanged by continuity, and Fubini preserves the equation almost everywhere. The backwards Galilean dilation sends the transport equation to a residual for $\mathcal T+L$, with source cost $r^\sigma\|h\|_\infty/D$. A smooth phase cutoff inside the original classical region keeps an inner receiver buffer of radius $H$. The discarded receiving tail costs $C H^{-\sigma}/D$ for normalized data. The compact extension has continuous extremal operator endpoints by locally uniform paired small-tail convergence, the cutoff product estimate and integrability away from zero. Thus the distance of $-\mathcal T u$ to that interval obeys the same bound everywhere on the closed sender region. Restricting the excess to a large annulus adds arbitrarily little uniformly there. Projection and interpolation of the two sign rules give a single Borel even multiplier. This step avoids evaluating a merely almost-everywhere equation at a random state. A compact classical extension admits the jump formula by mollification, using local first derivative bounds for the transport commutator and uniform paired convergence for the small tail.
* For failure at $\gamma/(1+\sigma)$ the weighted kinetic quotients on capped interior sets diverge because $d_\sigma\le C|\Delta z|^{1/(1+\sigma)}$ on the bounded core. Each supremum is finite by individual local derivative bounds. Near maximizers have $L_j=b_j/r_j\to\infty$ and $D_j\ge(1-o(1))S_j L_j^{-\gamma}$. The backward zoom gives the growth estimate on a small fixed fraction of this expanding box by the quasi-triangle bound on both weights. Since $b_j\le1$ and $\gamma<\sigma$, $(r_j^\sigma+L_j^{-\sigma})/D_j\to0$. This controls both the residual and the exit cost, including overshoots. For bounded launches and horizon the maximal tail yields a bounded moment of the kinetic distance of order $2\gamma_0$ in O's notation. The excess over one of the normalized absolute payoff difference has expectation $O(\gamma)+o_j(1)$ in any coupling, using that moment inside and the exit estimate outside.
* The first-flag compensator on the time window starting at two has density $\lambda(1+|v|)^{-d-\sigma}\mathbf1_{B_1}(u)$ in post-velocity. It has bounded total rate, so on a short initial interval the earlier-flag probability is at most $1/4$. A fixed large bound on position and pre-velocity fails with probability at most $1/4$. The resulting common submeasure of time and post-velocity has positive mass independent of $j,\gamma$. Coupling that mass, applying optional observation separately to each marginal and charging the excess over one on the remainder forces a deterministic simultaneous pair of equal velocities and gap at least $1-C\gamma-o_j(1)$. Only the first three units are needed for these constants.
* A rotation, Galilean shift and kinetic dilation by the position gap to the power $1/(1+\sigma)$ map the prescribed experiment to this pair. The required horizon has a fixed upper bound, and each pulled-back excess is annular even if its annulus depends on the pair. A terminal coupling matching at least the common mass $P$ gives expected difference at most $1-P+C\gamma+o_j(1)$. The preceding lower bound therefore forces $P\le C'\gamma$ after taking $j\to\infty$. A bad tuple permits arbitrarily small $\gamma$, giving $P=0$. No uniform derivative control and no whole-space well-posedness for a general measurable multiplier are used.

These checks support exactly the equivalence C uses. They do not require the separate sharp-modulus assertion in O §3.

## 2. Fixed-annulus computations

For a fixed $K_N$ the extra rate is $H=(\Lambda-\lambda)J_\sigma(K_N)$. Conditioning on the first proposal gives U §4's terminal iteration. With the notation of M §1, testing the resulting payoff $u$ against any common row $k$ gives
$$
 \delta u(0)=(\mu_T^0-\mu_T^1)g + m_k(B_hu-C_ku)
$$
where $m_k$ is the signed phase occupation. Taking the terminal positive-set decision and the sign of $m_k$ makes the correction nonnegative because $B_h$ chooses the appropriate extremum. Conversely every such payoff is realized by its binary feedback. Sign errors on a cell contribute at most $2H$ times the occupation $L^1$ error, as $0\le u\le1$. Decision errors cost at most the terminal $L^1$ error. This works row by row, so even attainment of an optimizer is unnecessary.

For either marginal a final free duration $\eta$ in place of the actual evolution costs at most $2H\eta$ in full variation at a fixed observation time. For time shifts compare to the same distribution at $t-\eta$ and free durations $\eta,\eta+h$ for $0\le h\le\eta$. Integrate the two errors over a time interval of length at most two and charge the omitted initial and boundary strips separately. The free densities entail absolute continuity by variation convergence. The maximal bound in C follows by splitting at the threshold $r$, counting larger marks at rate at most $\Lambda_+|\mathbb S^{d-1}|r^{-\sigma}/a$ and using the $L^2$ maximal inequality for the remaining centered increments with second moment at most $\Lambda_+|\mathbb S^{d-1}|t r^{2-\sigma}/(2-c)$. This controls both the mixing law and outputs uniformly for bounded launches.

For an explicit check of effectiveness put $w=(\xi,\zeta)$, $|w|\ge1$, and $0<\eta\le1$. For a duration $u\in[\eta,2]$,
$$
 \int_0^u|\zeta+b\xi|^\sigma\,db
 \ \ge\ (3|w|)^{\sigma-2}\int_0^\eta |\zeta+b\xi|^2\,db
 \ \ge\ \eta^3 |w|^a/144 .
$$
The last inequality follows by scaling to $[0,1]$, where the quadratic form has smallest eigenvalue $(4-\sqrt{13})/6>1/16$. The coefficient $c_{d,\sigma}$ in M §2 is at least $|\mathbb S^{d-1}|/(8d)$ by integration on the unit ball. Hence Fourier inversion has an explicit integrable tail uniform in the block. Near zero and infinity the defining integral of that coefficient has the stated elementary truncations. On finite boxes powers with exponents in $[a,c]$ have effective joint continuity, including at zero by a separate small-radius bound. This verifies the effective free density modulus with launch and time as variables.

Averaging translations costs at most $2^{2d+1}$ on the largest grid. A rational duration permits a mesh dividing the duration exactly. Tails, omitted strips, and cell errors can all be made arbitrarily small in that order. In U's iteration $HF+B_hF$ is $H$-Lipschitz since it takes a rate-weighted average of maxima or minima of two averages. Depth $j$ costs at most $(2H)^j/j!$ in error. At finite depth trim short durations and the last terminal strip in the integral, split at the fixed grid faces in absolute endpoint variables, and enclose annulus boundaries by thin explicit shells. The terminal term has duration bounded below in all required evaluations. Thus continuous moduli of the trimmed free kernel suffice recursively, with no continuity assumption on a maximizing rule. The iteration is valid also at $H=0$ without testing equality or dividing by $H$. These uniform finite approximants yield computability and continuity of $D_N$, and taking the maximum over a rational compact launch box adds only a finite grid approximation.

## 3. Quantitative comparison, C lines 149–251

I get the stated constants. Write $A=|\mathbb S^{d-1}|$. The Hessian bound four gives $|D_y\langle Z\rangle^q|\le2|y|^2$ for small marks, and subadditivity gives $|y|^q$ for large marks. The spatial transport term has modulus at most $q\langle Z\rangle^q$. The chosen $C$ therefore leaves at least $\delta$ of strict excess in the barrier. The bound $5B R^\gamma$ covers a guide formed with a unit-width cutoff around $R$ and arbitrarily fine smoothing. Compact continuity through time endpoints suffices for its existence. Its construction need never be computed.

T §4.1 applies with the baseline intensity $\lambda$, excess intensity $\Lambda-\lambda$, paired half-difference and restricted annulus as in M §3. The sheared free evolution commutes with phase derivatives. The remainder is locally Lipschitz for each finite derivative norm at fixed cutoff. Its order-zero growth is linear and the highest derivative enters linearly once lower derivatives are bounded. Successive continuation by Gronwall and differentiation using two higher orders give a bounded classical $W$ on the required strip. At this $W$ the multiplier is exactly
$$
 \lambda+(\Lambda-\lambda)\mathbf1_{K_N}
 \big[\chi d_0(D_yW/e^{1+\sigma})+(1-\chi)d_0(-D_yW/e^{1+\sigma})\big].
$$
It is even, Borel and admissible. After reflecting time and position the jump formula yields the representation with terminal test $G(0,-x,v)$, and hence both range assertions. No monotonicity of the smoothed operator itself is required.

Boundedness, the growing barrier and the quadratic penalty imply attainment in the doubled phase space. At a positive maximum, writing $\rho=|Z-Z'|$, one has
$$
 \delta\langle Z\rangle^q
 \le 5BR^\gamma+B\langle Z\rangle^\gamma+(1+B)^2
       -(k/2-1/4)\rho^2.
$$
The explicit $R$ makes this impossible for $|Z|\ge R$. Substitution of $Z$ for $Z'$ bounds the penalty by $F(t,Z)-F(t,Z')$. The global growth then yields
$$
 \rho^2\le \frac{2B(1+R)^\gamma+(1+B)^2}{k/2-1/4}.
$$
Choose $k$ before $N$ to put $\rho<1$ and $B\rho^\nu<\delta/8$. Thus both the function difference and penalty are below $\delta/8$. At an excess above $4\delta$, $W-G$ exceeds $4\delta-\delta-\delta/8>e$. This excludes $t=0$ and activates the lower operator. For the opposite comparison the same argument yields $W<G-e$, activating the upper operator.

At the maximum the difference of transport derivatives dominates $\mathcal T\Psi+k(v-v')\cdot(x-x')$, including the left derivative at the top. The cross term costs at most the penalty. With $\ell$ evaluated at the primed sender, I obtain these upper bounds on the integrand of the operator difference after charging $\Lambda_+|D_y\Psi|$.

| Mark range | Remaining upper bound | Reason |
| --- | --- | --- |
| $\lvert y\rvert<e$ | $\Lambda_+ k\lvert y\rvert^2$ | Separate opposite translations of the two velocities each cost $k\lvert y\rvert^2/2$. |
| $e\le \lvert y\rvert\le N$ | $\Lambda_+ e^{1+\sigma}$ | The exact lower operator is at most $\ell D_yW$. Smoothing costs the displayed amount, and simultaneous translations bound $D_yW-D_yF$. |
| $\lvert y\rvert>N$ | $\Lambda_+ B(2(R+2)^\gamma+\lvert y\rvert^\gamma)$ | Write the difference as $\lambda(D_yW-D_yF)+(\lambda-\ell)D_yF$ and use $\lvert Z'\rvert<R+1$. |

Radial integration gives exactly C's four terms, since the middle smoothing cost integrates to at most $\Lambda_+ A e/a$. The barrier leaves $7\delta/8$ on the other side. All four upper bounds tend to zero with $N$ after $k$ is fixed. For the opposite excess use $-B^+W=B^-(-W)$ at that contact. On the diagonal the final error is at most $4\delta+\delta e^{2C}5^{q/2}<\epsilon$. The exponent in $M_\epsilon$ is $\gamma/(q-\gamma)<1$, as needed. If an equation for $F$ is initially understood almost everywhere, the continuous annular extremal endpoints and continuous transport extend the interval inclusion to every contact by O §2. In C's applications $F$ comes from smooth payoffs directly.

## 4. The search and its normalization, C lines 253–322

Put $p=1+\sigma$, $\Delta=d_0(Z,Z')=rl$ and $A_0=|u(t,Z)-u(t,Z')|$. The near maximizer satisfies
$$
 A_0>\tfrac12 S\,\Delta^\gamma(2-t)^{-\gamma/\sigma}
     =\tfrac12 S\,l^\gamma L^{-\gamma/\sigma}.
$$
Since $A_0\le1$ and $Sl^\gamma>4$, this implies $L^{\gamma/\sigma}>2$. Here $\gamma<\sigma$, so the whole unit strip fits. The rescaling factor $D=S L^{-\gamma/\sigma}$ gives a gap greater than $l^\gamma/2$. At $h=1$ the new second point is $((x-x')/r^p,(v'-v)/r)$ with the claimed coordinate bounds. The chain rule gives
$$
 (\partial_h+w\cdot\nabla_y)F
 =-r^\sigma D^{-1}
   (\partial_t+(v+rw)\cdot\nabla_x)u
 =r^\sigma D^{-1}L_{\rm old}u=L_{\rm new}F .
$$
The change of mark sends the old annulus to its dilation by $1/r$. The new row has the same ellipticity constants. At time $h$ the remaining original duration is $r^\sigma(L-1+h)$, so the equal-time bound becomes $(L/(L-1+h))^{\gamma/\sigma}d_0^\gamma\le2d_0^\gamma$. For Euclidean distances at most one, $d_0^\gamma\le |Z-Z'|^\nu$.

For clarity, with the usual forward flight $\dot X=V$ the expectation in lines 289–297 reads
$$
 0=F(1,0)=\mathbb E F(h,-X_{1-h},V_{1-h})
$$
under the reflected backward rule. The reflection drops out of $d_0$ from zero. If $Y$ is the supremum of the velocity norm during the run, $|X|\le Y$ and $d_0\le\max(1,Y)$. Integrating C's tail for thresholds at least one gives the asserted $2(1+C_0\gamma/(a-\gamma))$. Combining this with the equal-time bound gives the displayed $B$. This avoids assuming any uniform time regularity of the rescaled solutions.

Two comparisons at precision $l^\gamma/16$ leave a gap greater than $3l^\gamma/8$. Dividing the global range by $2M_\epsilon$ and complementing the test when needed yields a signed gap strictly greater than $l^\gamma/(8M_\epsilon)$. The reflected second point lies in the launch box. Thus the strict finite upper test excludes any violation of the modulus bound. Conversely at a good tuple the original estimate applies at time one by continuity to the reflected smooth payoffs. The supremum for all annular rows follows by O's approximation for each fixed pair, with a uniform bound $C_d l^\alpha$ independent of $N$. Taking rational $\gamma<\min(q/3,\alpha/2)$ makes this smaller than the lower bound of order $l^{2\gamma}$ for the test threshold at sufficiently small dyadic $l$. No exponent or constant from the original estimate is needed by the search.

## 5. Both stopping branches and the order question

The upper approximations $1-D_N(2;0,E)$ are decreasing to $P$ by nesting. Certifying one strictly below the target error justifies output zero even if $P$ is positive. At every bad tuple this branch terminates by O. The second branch succeeds at every good tuple by the preceding argument. A certificate at a single $(\gamma,l)$ bounds terminal tests for arbitrary annular rows by approximation at each fixed pair. The time-one neighborhood argument in §1 above then proves $P>0$.

For $T=2-\tau$ and $r^\sigma=T/2$, the old experiment is the image of the duration-two one by the stated kinetic dilation. The pulled-back second start is $r^{-p}E$. The bound at launch has factor $2^{-\gamma/\sigma}\le1$, yielding C's upper estimate on $D_\infty(T)$. For the other direction a duration-two smooth payoff restricted to $[0,T]$ has remaining duration at least $\tau$. Its reflected forward function has the local modulus with $B=1+S_*\tau^{-\gamma/a}$ because $\sigma\ge a$ and $\tau<1$. The two comparison errors cost $\eta/4$ in total. Reflection returns the launches to $0,E$ and the unit range is preserved. Thus the absolute difference between $D_N(T;0,E)$ at the computed $N$ and $D_\infty(2;0,E)$ is at most $\eta/4$. A further $\eta/4$ in numerical error is safe.

The strict tests are enumerable with slack on rational blocks. Auxiliary integers and constants may be fixed as witnesses on each block satisfying the strict inequalities. All finite tests there have effective continuous approximations as checked above. A finite cover for any compact rational parameter range can be found by enumerating relative rational neighborhoods certifying the same precision. Shrink these also to control the finite output on each neighborhood. This works up to $\Lambda=\lambda$ and at zeros of $P$, where the first branch applies at any positive accuracy. It gives effective compact extrema and integration without a global rate for $D_N\to D_\infty$.

T's normalization transports bounds $[b,bR]$ to $[a,aR]$ by the factor $\ell r^{-\sigma}=a/b$, on a fixed small interior cylinder with the top handled by continuity. At fixed $(d,s)$ the normalized good ratios form a decreasing relatively open set by inclusion and the positivity test. This agrees with T's critical ratio. In T's witness formulation a strict witness persists in the ratio, and the residual is nonincreasing in the ratio. A bad tuple supplies strict witnesses of all orders by T's transfer and polynomial approximation. Equivalently for this use, O's $P=0$ gives smooth homogeneous examples at arbitrarily small separations by its prescribed-pair result and reflection. Truncation in velocity costs a vanishing tail, then the polynomial approximation of T §2 preserves the strict witnesses. At a good tuple some sufficiently large witness order is impossible. Hence a finite critical ratio is bad. The constant multiplier is good also directly from the positive-duration free density, continuity of its translations in $L^1$ and the neighborhood argument. No earlier positive or negative sectors are needed here.

Consequently $1+\int_1^{j+1}\min(1,jP)\,dR$ is computable and continuous in $s$, is nondecreasing in $j$, and converges to $R_c$ by monotone convergence, including $+\infty$. The penalized maxima in C §5 are computable over rational compact polytopes. If their decreasing limit for fixed $k$ is positive, maximizers have outer overlaps of sum at most $1/n$. Compactness gives a feasible limiting triple with middle value at least the limit. Feasible triples give the reverse inequality, including the zero convention for an empty feasible set. Dominated convergence of the weighted sum applies since $0\le H_{k,n}\le1$. Every disconnected failure section supplies a triple in some block with strictly positive middle value, and any such triple forces disconnection. Ties cannot witness it. Absolute errors $1/n$ preserve the limiting criterion.

## Issues and limits

I found no blocking issue. Two bookkeeping conventions are worth making explicit when using the proof. The proposal-deletion error $2H\eta$ is for one marginal at one observation time, and integrated occupation errors carry the length of the time interval. The expectation in the growth argument uses reflected position as written out above. Neither affects the estimates or the algorithm. The result certifies absolute approximations and semidecides positivity. It gives no decision rule for equality to zero, no practical complexity bound and no value of the connectedness limit.
