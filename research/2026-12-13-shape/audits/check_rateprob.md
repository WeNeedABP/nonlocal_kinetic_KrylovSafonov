# Independent audit of the logarithmic overlap test

**Verdict — NO_GAP_FOUND**

I checked all of §1–§4 of `rate.tex`, including the claims in the abstract, the two lemmas, the theorem and the implications for the order question. This is a proof audit of the frozen text. I found no mathematical defect requiring a change. The results leave connectedness open.

## Record and scope

I used the original target in the shape audit packet and the interior classical convention of O §1. Exterior receiving values are merely bounded and measurable. The observation in the main estimates is terminal phase at time two. The separate observation in lines 95–97 is time together with position, with uniform time on $[1,2]$. Both launches use the same Borel multiplier, even at each sender.

I read the local texts directly and computed the Git blob IDs of their contents with `git hash-object`. The candidate and all explicitly pinned dependencies match the specified versions. The candidate object was unavailable via `git cat-file` in the local object database, so the matching content hash identifies the copy checked here. I did not rely on any other audit, an aggregate verdict, or an external source. The mathematical checks below are my own. I did not modify the candidate or any dependency.

| Text under `research/` | Git blob |
| --- | --- |
| 2026-12-13-shape/versions/initial_packet.md | 5ebf2c30d4e90fb3f54445287f356c40a3fa1593 |
| 2026-12-13-shape/audit_packet.md | cae7f005336c0b59990d9560db4584eed1e7875f |
| 2026-12-13-shape/proof/rate.tex | c9fcde033af00d43a653f4863350b2696461157e |
| C, 2026-12-13-shape/proof/certificate.tex | 0015b6a658b8df3c19283cf6ecf53b4b3eb2a5e4 |
| O, 2026-12-13-characterization/proof/overlap.tex | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| T, 2026-12-13-thresholds/proof/thresholds.tex | 50b7746bb5cd83f07008a261c2822928fb35a93c |
| M, 2026-12-13-shape/proof/optimal.md | 62410b9bdfd18498ebffd3bb4477208f20a30f89 |
| U, 2026-12-13-shape/proof/limit.md | f27170cce595bb061b140294373cf084a4ee3cdc |
| 2026-12-13-characterization/notes/connected.md | 8d27e035ab4f0f599af9bf7f3f8e66e158a64d56 |

I read both versions of the packet and compared the marked targets byte for byte. They agree. I read the standalone proof and the six mathematical dependencies above in full. I checked the claims and hypotheses used below, including the multiplier conversion in the last note. No estimate on derivatives of its controlled profiles is needed here. This is a result about the uniform estimate over all admissible kernels. The proof requires only the interlaced annular processes and makes no claim of uniqueness of arbitrary forward probability solutions for a fixed unrestricted coefficient. It uses no finite search to decide failure. This verdict does not certify unrelated source results or the algorithms as software.

## Original equation and the observation

O §§1–2, 4–5 use precisely the prescribed launches, velocity symmetry, full lower background and the unrestricted receiving tail. For probabilities, the supremum of signed differences on $[0,1]$ tests is half the total variation norm in O. Taking the supremum over rules therefore gives $1-P_N$. The annuli exhaust O's annular class. For each row, $L^1$ approximation of its acceptance probability along the two original phase occupations bounds the probability of any first discrepancy by the integrated proposal error. This justifies the use of smooth rules for the full supremum. O's binary equivalence also follows by revealing independent cell decisions up to the first repeated time cell and averaging a fixed signed test. The repeat probability tends to zero at fixed proposal rate.

For the implication from goodness, time and position reflection of smooth whole-space payoffs gives homogeneous classical solutions on the cylinder, with the estimate reaching the top by continuity. Nearby launches at time one then have common terminal mass bounded below. Both original starts reach their neighborhood with uniformly positive probability using O's two prescribed background jumps from $e_1$, and no large jumps from zero. Evenness implies a small-jump martingale under conditioning on the larger drivers. This comparison passes to arbitrary annular laws by approximation.

For the reverse implication I checked O's localization and scaling, in particular lines 297–336 and 511–679. Clipping to the essential bound preserves the interior values by continuity and the equation almost everywhere by Fubini. The interval endpoints for a classical extension are continuous by the uniform small paired tail and the integrable exterior tail. Thus the residual inequality passes to every interior sender and admits a Borel even choice on an annulus. At a nearly extremal weighted quotient, scale $r_j$, weight $b_j$, gap $D_j$ and $L_j=b_j/r_j$ satisfy $D_j\gtrsim S_j L_j^{-\gamma}$, with $L_j,S_j\to\infty$. The residual and escape terms are bounded by a constant times $(r_j^b+L_j^{-b})/D_j+1/j=o(1)$ since $\gamma<b$. On a bounded horizon, marginal moments of order strictly below $b$ control the expected excess of the stopped gap over one by $O(\gamma)+o(1)$. Matching time and velocity at a first flag then gives a deterministic pair with equal velocity, bounded nonzero spatial separation and gap $1-O(\gamma)-o(1)$. Pulling back to the prescribed pair preserves annularity for each $j$. A terminal coupling yields $P\le C\gamma$, hence zero upon taking $\gamma\downarrow0$. None of these steps assumes a Markov representation for the original merely measurable equation.

## Repeated use of one annulus, lines 106–206

1. In the common moving frame the two positions and velocities start bounded by one, the first state being zero. Kinetic dilation preserves $dt\,J_b(dw)$, so the excursion estimate of O §2 applies on the fixed normalized horizon with the same intensity bounds. It follows directly by counting jumps larger than $H$ and bounding the remaining martingale variance by $C L H^{2-b}$. The bound $\Pr(\sup|\Delta V|>H)\le C L H^{-b}$ is uniform even when the transformed annulus has a very large proposal rate.

2. The flag probability is at most one by the triangle inequality, and its integrated rate is at most $\Lambda_+|B_1|$. Predictable compensation through the first flag gives exactly the density in lines 139–140. Finite expected count makes this valid with infinitely many background jumps. For a small fixed cutoff $\eta$, the probability of the prescribed large drivers is uniformly positive by the finite Poisson rate and the positive lower intensity near $12e_1$. Conditional on those drivers, the remaining small jumps are centered at every pre-state. Their expected squared maximal size is at most $C\eta^{2-c}$ on $[0,3]$. With the stated $1/10$ tolerance the first position has norm at most $0.3$. For the second, the position norm lies between $11.9(1.5)-1-3-0.3$ and $12.1(2.75)+1+3+0.3$. The velocity norm is at most $13.2$. These are strictly within the restrictions for every $t\in[2,3]$.

3. The large-driver event can be evaluated on the unrestricted run. Subtracting the unconditional probability of an earlier flag leaves probability at least $p_0/2$ in each restricted event on $[2,2+h]$. No conditioning on future large marks occurs in the restart law. The two restricted $(t,u)$ laws dominate the same measure of total mass
   \[
   m_*=\lambda_-31^{-d-c}(p_0/2)h|B_1|>0.
   \]
   Disintegrating positions on this part gives $4\le D\le51$. The future conditional on the flag time and state is the deterministic row run from there with fresh independent Poisson drivers. The bounded stopping-time assertion follows also by approximating the stop from above on dyadic times for the driving Poisson measures and then interlacing the finite proposals.

4. Write $r_1=D^{1/(1+b)}$. Since $1\le r_1\le51$, the two required inequalities are $Mrr_1\le51M\le N$ and $M/(rr_1)\le M/r\le N/C_2$. Thus the pulled-back excess is within $K_N$. Rotation, translation, the common flight and the dilations all act simultaneously on both starts. There is time for the duration $2r_1^b$ after any successful stop for structural $L$, for example $L=105$. For each fixed matched pair of stops, the remaining terminal test after this duration is a common $[0,1]$ test by the Markov property. Its expectation difference is at most $1-P_N$. Integrating this inequality and charging the remaining mass by one proves the deterministic step bound $1-m_*P_N$ on every test. The kernels of the original process are Borel by finite interlacing. No measurable selection of maximizing tests, rotations or conditional optimal couplings is required.

5. For the supremum argument fix a single pair and time with $1-t>2Lr^b$. This guarantees $r<1$ and leaves more than half the remaining duration after the step. An ordinary maximal coupling at that deterministic endpoint suffices. The normalized relative phase distance is controlled by a constant times one plus the two marginal velocity suprema, using the time integral for position. Hence $\mathbb E W^{a/2}\le C$, and for $0<\gamma\le a/4$,
   \[
   \mathbb E(W^\gamma-1)\le\gamma\mathbb E(W^{a/4}\log W)\le C\gamma.
   \]
   The next denominator divided by $r$ is at most $W$, since $\rho\le r$. The contribution on equality is exactly zero. With $p=P_N$ and $\gamma=\kappa p$, the coefficient of the finite supremum $S$ is at most
   \[
   2^{\kappa p/a}(1-m_*p+C\kappa p)
   \le \exp\{p[-m_*+\kappa(C+\log(2)/a)]\}.
   \]
   Choosing $\kappa$ small gives strict contraction for every $p>0$, with no lower bound on $p$ needed. For $p=0$ boundedness suffices. In the remaining time case the quotient is at most $(2L)^{\gamma/b}$. This establishes the claimed uniform $C_1$. Repetition is encoded by the supremum inequality and needs no independence hypothesis across trials.

## Polynomial cost and order transfer, lines 208–270

C lines 253–310 and 332–341 justify the initial gap. If the proposed whole-space modulus held, then at time one every pair in a sufficiently small neighborhood would have remaining difference at most $1/2$. The steering probabilities from O give $P>0$, a contradiction. This implication holds at every real $l$ and positive exponent in the stated small range. For a smooth payoff violating the modulus, the quotient $S$ is finite by individual derivative bounds. At a pair realizing more than half its supremum, setting $r=d_b/l$ and $L=(2-t)/r^b$ gives $L^{\gamma/b}>Sl^\gamma/2>2$. In C's strip the normalization $S L^{-\gamma/b}$ gives gap $>l^\gamma/2=e^{-1}/2$, equal-time oscillation at most $2d_b^\gamma$, and a uniform growth bound from the zero anchor and the moment of the backward process. In Euclidean phase distance at most one the exponent $\gamma/(1+c)$ follows. The rescaled rule is annular, though this first annulus need have no uniform size.

T §2 changes bounds by the factor $\ell r^{-b}$ in its local affine normalization, with the source multiplied by $\ell$. Small fixed scales place the core around the later point and the map works both ways. Thus the source bounds $\lambda_0=\sqrt{R'/R}$ and $\Lambda_0=\sqrt{RR'}$ are equally bad and belong to $[1,R_{\max}]$. This uses invariance of goodness, without assuming numerical equality of the overlaps at different intensity scales.

I checked C Lemma 2 and its existence input T §4.1. The sheared additive evolution contracts each bounded uniformly continuous phase derivative norm. At fixed cutoff, the finite nonlinear part is locally Lipschitz on these spaces, has linear growth in the zeroth norm and is at most linear in the highest derivative once lower norms are controlled. Induction by Gronwall and differentiation with two spare derivatives give the classical solution. Cutting the finite measure off also at the outer radius preserves this argument. At its current value the solution has an even Borel multiplier in the target bounds. Reflection and O's jump formula give the initial range bound. Neither a uniform derivative bound for the guide nor a rate for its mollification is needed.

At precision $\varepsilon=e^{-1}/16$ the barrier amplitude $\delta$, guide radius and global bound $M_\varepsilon$ can all be fixed uniformly since $\gamma<q/3$ and $q=\min(1,a)/2$. At a positive doubled maximum the growth and penalty first give $|Z-Z'|\le Ck^{-1/2}$. Replacing $Z'$ by $Z$ then controls both the value difference and the penalty by

\[
B C^{\gamma/(1+c)}\exp[-D_0/(2(1+c))],\qquad k=l^{-D_0}.
\]

This is below $\delta/8$ for fixed sufficiently large $D_0$. Thus an excess above $4\delta$ forces positive time and the lower extreme operator, also for the negatives with the switches reversed. The extra flight term costs at most the penalty.

Put $e_0=l^D$. On $K_{1/e_0}$ the factor $|y|^{b'-b}$ lies in $[\lambda_0^{-1},\lambda_0]$ by the window condition. Multiplying the original row by this factor puts it in $[1,R']$ and gives exact equality of weighted measures. Simultaneous velocity translations at the maximum therefore cost only the barrier integral at $b'$ and the smoothing error $C e_0^{1+b'}J_{b'}(K_{1/e_0})\le C e_0$. On the inner ball the separate contact inequalities bound the two penalty integrals by $C k e_0^{2-c}$ and leave the barrier at $b'$ alone. On the exterior the bound on $W$ and growth of $F$ at bounded senders cost at most $C e_0^{a-\gamma}$. The strict barrier at $b'$ absorbs its own integral. All remaining errors tend uniformly to zero for $D>\max(1,D_0/(2-c))$. The argument allows either sign of $b'-b$ and equality at a window endpoint.

After the two approximation errors and range normalization the gap is at least $3e^{-1}/(16M_\varepsilon)$. Reflection preserves the phase coordinate bounds. The distance increase is bounded by the factor $\exp(|b'-b|\log(1/l)/(1+b'))\le R_{\max}^{1/(2D(1+a))}$. This establishes both versions with constants independent of the amount of slack.

## Numerical deductions and scope, lines 52–104 and 272–313

For the proposed minimum $u$, $C_2 l^{-(D+1)}/N\le C_2 N^{-1/2}$. For large $u$ this is at most one. Taking logarithms yields $\kappa P_N(u-\log C)\le\log(C_1/g)$, hence $P_N\le C/u$. The reciprocal minimum is the maximum of the two required quantities up to structural constants. Bounded $u$ is covered by $P_N\le1$. This proves both rates, including $b'=b$. Nested annuli give the full-overlap conclusion. M Theorem 3 records the previous $\log\log N$ loss.

For the time-position statement O §4 gives $C(H^b p+H^{-b})$ for a row of terminal overlap $p$, by the square-payoff identity and the jump lower bound to the velocity ball of radius $H$. Take $H=p^{-1/(2b)}$ for $p>0$ and pass to the limit for zero. M lines 462–469 correctly keep the original annulus by trimming both boundary spheres of zero mark measure before smoothing. Taking infima proves the asserted square-root rate, uniformly on the compact block.

For U (8) I checked lines 204–273. Free unit-time Fourier inversion gives uniformly bounded parameter derivatives and phase gradients, with tails $O(L^{-a})$. At duration $h$ the normalized scale changes by a relative $O(\Delta(1+|\log h|))$ when that quantity is small. Balancing the ball and tail errors gives exponent $\nu=a/(a+2d+1)$. Conditioning on common proposals of rate $O(N^c)$, the short-interval probability is $O((1+N^c)^2\Delta)$ and the integrated thinning error is $O(N^c(1+\log N)\Delta)$. Summing the other free errors yields the claimed $C N^{2c+1}\Delta^{\nu/2}$, uniformly over the same acceptance function at both tuples. This parametrization still covers equal intensity bounds. Choosing $N=\max(2,\delta^{-\nu/(4(2c+1))})$ leaves $O(\delta^{\nu/4})$ and proves the asserted logarithmic modulus from the bad set.

T §§3–5 give openness via the varying-parameter blowup and fixed-target guide comparison. The uniform growth exponent is strictly below the orders, the trimmed tails decay, and at fixed inner and outer cutoffs the changed measures converge uniformly there. The normalized gaps at a bad limit contradict goodness. Together with inclusion in $R$ this puts a finite critical ratio in the bad set. C's continuity input is also verifiable locally. At good parameters the local uniform estimate of T gives a uniform equal-time modulus for smooth payoffs on a neighborhood. C lines 343–364 shorten the duration by $\tau$, with uniformly vanishing launch displacement error, and apply the comparison lemma at fixed $\tau$ to approximate the full optimum there by one finite optimum to arbitrary precision. U's finite continuity proof applies unchanged at duration $2-\tau\in[1,2]$. At bad parameters finite upper approximations and nonnegativity already give continuity. This verifies the needed continuity without any complexity assertion.

Finally the cone follows by applying the slack bound with source $R_c(d,t/2)$ when it is smaller than $R$. Rational ratios strictly below the clipped threshold and rational orders tending to $t$ give the reverse supremum bound by positivity and continuity, also at the block endpoints by one-sided approximation. For the interval equivalence the ceiling can be chosen strictly above the fixed $R$. A good middle order persists at some larger ratio below that ceiling, whereas badness persists upward by inclusion. This checks the quantifiers of the equivalence. A ceiling equal to the fixed ratio alone would give no such comparisons. For a fixed distinct triple the upper bound is positive, so these results supply no vanishing conclusion at the middle order.
