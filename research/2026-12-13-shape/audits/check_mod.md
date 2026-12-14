# Independent audit of the uniform Hölder constant

**Verdict — NO_GAP_FOUND**

The corollary in *A uniform constant as the exponent goes to zero* holds on the stated compact block with the local classical convention of O §1. Its fixed-slack consequence for the full terminal overlap also follows. The constants need no lower bound on the positive overlap. The source of uniformity is a bound on a finite supremum by the maximum of a fixed bound and a strict multiple of itself. This does not require a uniform positive margin of contraction.

## Scope and provenance

I checked the complete note, the marked problem, and the cited arguments in their standalone sources. I computed the following Git blob IDs from the workspace files. The modulus note was assigned separately and the updated packet now lists the same blob. The bytes between the target markers in the packet and in the launch file agree exactly (1,466 bytes). The launch file here is the copy under work/gates.

| File | Git blob |
| --- | --- |
| research/2026-12-13-shape/proof/modulus.md | 99018b0c4c2159150e647cb5eef1102e9601195e |
| research/2026-12-13-shape/audit_packet.md | ee96610d2362a8cb73bc441d85fb50a88efbc0f3 |
| research/2026-12-13-shape/versions/rate_packet.md | cae7f005336c0b59990d9560db4584eed1e7875f |
| work/gates/launch_message.txt | 524f80602f92cc3a7529e4dff5a6d3a849de0c50 |
| B, research/2026-12-13-shape/proof/rate.tex | c9fcde033af00d43a653f4863350b2696461157e |
| O, research/2026-12-13-characterization/proof/overlap.tex | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| C, research/2026-12-13-shape/proof/certificate.tex | 0015b6a658b8df3c19283cf6ecf53b4b3eb2a5e4 |
| Profiles, research/2026-12-13-characterization/notes/connected.md | 8d27e035ab4f0f599af9bf7f3f8e66e158a64d56 |
| T, research/2026-12-13-thresholds/proof/thresholds.tex | 50b7746bb5cd83f07008a261c2822928fb35a93c |
| M, research/2026-12-13-shape/proof/optimal.md | 62410b9bdfd18498ebffd3bb4477208f20a30f89 |
| U, research/2026-12-13-shape/proof/limit.md | f27170cce595bb061b140294373cf084a4ee3cdc |

I read the listed proofs. The audit concerns the implications used by the modulus note, including the input B Lemma 2, the part of O transferring a whole-space bound to the target, and Profiles (13). The corollary uses no numerical optimization, finite algorithm, or convergence rate for the finite overlaps. I give a direct check of the statement about approach to the bad set using U (8) below. I have not audited unrelated theorems or the compiled guide here.

Fix $d$, $0<a\le b=2s\le c<2$, $p=1+b$, and $0<\lambda_-\le\lambda\le\Lambda\le\Lambda_+$. All structural constants below depend at most on these fixed block bounds and $d$. The target uses the Euclidean norm in the open core, essential data norms and the full measurable increment-even class. The comparison process uses a single Borel rule for both launches, with additive background $\lambda J_b$ and bounded-rate extra proposals on some annulus, where $J_b(dw)=|w|^{-d-b}dw$. The law at each start exists by interlacing. The constants must be independent of that proposal rate.

## Reconstruction and source checks

### The meaning and size of the overlap

O lines 103–137 and 171–253, C lines 66–82, and B lines 64–77 use compatible definitions. For two probability laws the supremum of a signed difference over $[0,1]$ tests is half the variation in O. Complementing the test reverses the orientation. Thus $P_N$ is the infimum common mass on the indicated annulus and $P=\inf_N P_N$ covers all annular rules. Attainment of the full infimum is unnecessary.

For a good tuple one needs the implication $P>0$ from O §4, even though the estimates in the note cite mainly §§1–3. For smooth compact excess and smooth compact terminal tests of absolute value at most one, the bounded backward expectations are classical by the sheared linear iteration in O lines 255–295. Reflection $f(t,x,v)=u(2-t,-x,v)$ has the forward sign and zero source. Applying goodness through the top by continuity makes terminal variation at most one for phase starts in a sufficiently small ball at time one. Both prescribed launches reach that ball at time one with probability bounded below uniformly in the rule. Two background jumps near $-2e_1,2e_1$ at times $1/4,3/4$ steer the displaced launch to zero. Excluding other large marks and controlling the remaining conditional martingale gives the lower bound. Independent time-one states therefore give positive terminal overlap. The smooth-to-annular extension follows by approximating acceptance probabilities in the original two occupation measures times mark measure and bounding the first discrepant proposal. The neighborhood size and its probability may depend on goodness. Only positivity is used here.

The dependence on absolute size in modulus lines 5–7 is genuine. For $\lambda=\Lambda$ the free terminal phase noise scales by $\lambda^{1/b}$ in both coordinates for fixed time two, and the starting shift stays $(e_1,0)$. At small $\lambda$ the laws concentrate at different points. At large $\lambda$, after scaling out that noise amplitude, the two translations of the unit density coalesce in $L^1$. The density exists by the integrable free characteristic function in U §3. The two overlap limits are zero and one.

### B Lemma 2 and the contraction as the overlap shrinks

Counting all marks above $R$ and using the martingale maximal inequality on marks at most $R$ give the excursion bound $C_0 t R^{-b}$, with

$$
 C_0=\Lambda_+|\mathbb S^{d-1}|\left(\frac1a+\frac4{2-c}\right).
$$

This follows from the two radial integrals $R^{-b}/b$ and $R^{2-b}/(2-b)$ and evenness at every pre-state. It applies to any bounded horizon, as needed for B’s $L$, by the same argument as O lines 180–191 and C (1).

In B lines 121–179 the first dilation and common flight normalize the starting separation to components at most one. The first flag construction agrees with O §5.2. The displayed flag probability is at most one, the spatial trajectory is continuous, and compensation with the predictable no-earlier-flag indicator gives the stated law. The restriction to separated positions in B is feasible uniformly. On the specified events the first position has norm at most $0.3$. For the other, at $2\le t\le3$ the position norm is at least $1.5(11.9)-1-3-0.3>5$ and at most $2.75(12.1)+1+3+0.3<50$. Both velocities are below 30. For a fixed sufficiently small cutoff $\epsilon$, the total large-driver rate is bounded by $C\epsilon^{-c}$ and the prescribed background window has a positive lower rate. Conditional on those drivers the remaining small drivers retain the predictable even acceptance rule and give a martingale with expected squared maximum at most $C\epsilon^{2-c}$. This gives the claimed $p_0>0$ independent of annulus width.

Subtracting the unconditional preceding-flag probability on a short interval of length $h$ leaves at least $p_0/2$ for each restriction. The successful laws projected to time and post-velocity dominate common mass at least
$\lambda_- h |B_1| p_0/(2\cdot31^{d+c})$. Use this or a smaller positive $m_*$. Disintegrating only the stopped laws and restarting each by the fresh Poisson inputs suffices. Time and velocity match, position separation $D$ lies in $[4,51]$, and $r_1=D^{1/p}$ permits the prescribed unit comparison after rotation and a common flight. For $C_2\ge51$ and $C_2 M/N\le r\le1$,

$$
 M r r_1\le 51M\le N,\qquad M/(r r_1)\le N/C_2 .
$$

Thus the transformed annulus is eligible at the same bounds. A fixed $L\ge3+2\sup r_1^b$ allows the comparison to finish. Markov contraction for the remaining time and integration against any terminal test yield common mass at least $m_*P_N$. No measurable family of optimal couplings is needed.

For B lines 181–205 set $\rho=C_2M/N$, $\beta=\kappa P_N$. The supremum $S$ there is finite at fixed $N$ since $\rho>0$. Long steps use $r=\max(\rho,d_b)$ and automatically have $r<1$. For the post-step pair in a maximal coupling, $W=\max(1,d_b(Y,Y')/r)$ has bounded $a/2$ moment by the separate normalized tails and the position equation. For $\beta\le a/4$,
$W^\beta-1\le \beta W^{a/4}\log W\le C_a\beta W^{a/2}$.
Matching gives zero payoff difference. Thus for a structural $C_3$,

$$
 S\le\max\left\{(2L)^{\beta/b},
 S\,2^{\beta/a}(1-m_*P_N+C_3\beta)\right\}.
$$

Choose $\kappa<\min(1,a)/4$ with $\kappa(C_3+\log(2)/a)\le m_*/2$. The multiplier of $S$ is at most $\exp(-m_*P_N/2)$, strictly below one for $P_N>0$. Hence $S\le(2L)^{1/4}$ even for arbitrarily small positive $P_N$. For zero finite overlap the trivial test bound suffices. This checks the point most vulnerable to loss of uniformity.

### Passing to arbitrary durations and time lags

For duration $h>0$ rescale velocity by $h^{1/b}$ and position by $h^{p/b}$, then translate time. The product of time and mark measure is invariant. A rule in $K_M$ pulls back into $K_{M\max(h^{1/b},h^{-1/b})}$, still finite at fixed $h$. Fix this rule first. At nonzero normalized distance at most one, take $N$ large enough that the floor $\rho$ is smaller than the distance. The bound weakens on replacing $P_N$ by $P\le P_N$. Above one use the trivial bound, and coincident starts have equal laws. Taking the supremum over terminal tests and restoring the variation factor two proves modulus lines 20–32 with $\gamma=\kappa P$. The constant is independent of the transformed support.

For lag $0<u\le l<1/8$, set $Y=u^{-1/b}\sup_{t\le u}|V_t|$ from the first launch. For $0<q\le a/4$,

$$
 \mathbb E Y^q\le1+\frac{C_0 q}{a-q}.
$$

Now $|X_u|\le u^{1+1/b}Y$ and $(1+1/b)\gamma/p=\gamma/b$. Subadditivity at both powers yields

$$
 \mathbb E d_b(Z_u,(y,w))^\gamma
 \le l^\gamma+l^{\gamma/p}
       +u^{\gamma/b}\mathbb E(Y^\gamma+Y^{\gamma/p})
 \le C l^{\gamma/p}.
$$

The zero lag case uses the two deterministic starts directly. Condition on $Z_u$ and use the same rule for both evolutions. The bound for $t>u$ integrates with cost $(1-u)^{1-\gamma/b}/(1-\gamma/b)\le4/3$. The single time $t=u$ requires no estimate. The unmatched initial occupation mass $u\le l$ is bounded by $l^{\gamma/p}$. This proves lines 34–53 even with the supremum over all annular rules.

### Local measurable equations and the Euclidean norm

For O lines 297–336 and 348–411, normalize the data to at most one. Clip to the essential bound, preserving interior values by continuity and the equation almost everywhere by Fubini. At the later point use

$$
 (t,x,v)\mapsto
 (t_0-r^bt,\ x_0-r^btv_0-r^p x,\ v_0+rv).
$$

The transport derivative changes by $-r^b$ and the jump operator by $r^b$, giving residual $-r^b h$ in the backward equation before cutoff. Take $0<r<1$ with $r^a\le1/8$ and $8r\le1/8$. The unit strip on $B_8^2$ then lies inside the classical domain. A pair at Euclidean separation $l$ has transformed lag, velocity and position differences at most $r^{-b}l,r^{-1}l,(3/2)r^{-p}l$ respectively. Thus $K=2r^{-(1+c)}$ works simultaneously on the block.

Cut off the transformed solution between phase boxes of radii six and eight. Senders of radius four retain every receiver with mark norm at most one. The remaining cost is at most $2\Lambda_+|\mathbb S^{d-1}|/a$. The two extremal integral endpoints vary continuously by the paired absolute small-tail assumption of O §1 and dominated convergence off zero. The residual bound in distance to this interval therefore extends from almost everywhere to the closed sender region. Restrict the excess to a sufficiently broad annulus with endpoint change at most one, project the negative transport derivative to the new interval, and interpolate the two paired sign rules, choosing either in the degenerate case. This produces one Borel even rule with a structural residual bound. The annulus can depend on the solution. There is no representation or uniqueness assumption for the original merely measurable multiplier.

For $G=B_2^2$, a step of length $\Delta<1/4$ from $G$ cannot exit $B_4^2$ unless the velocity excursion exceeds one. For longer steps use $1\le4\Delta$. Stopping at the actual exit and removing the stop therefore cost $O(\Delta)$ including overshoots. O’s jump formula applies to the compact extension by mollification and uniform convergence of paired small tails. A fixed smooth cutoff $q$ vanishing on $B_1^2$ and one off $G$ has bounded transport derivative and generator, uniformly by the radial integrals $1/(2-c)$ and $1/a$ as upper bounds. Consequently $P_i q\le q+C\Delta_i$ and the initial charge is at most $Cu$.

On a partition of $[u,1]$, propagate the retained signed measures and discard the part outside $G$ as in O. Write $D(t)$ for full variation of the difference and $E_i$ for cumulative discarded variation. Contraction bounds retained variation by $D(t_i)+E_i$. The inequality $|\xi_iP_i|\le|\xi_i|P_i$ and $q=1$ on discarded mass give

$$
 E_m\le Cu+C\sum_{i<m}\Delta_i(D(t_i)+E_i).
$$

Iteration costs at most $e^C$. Telescoping the solution pairings costs at most a structural multiple of $u+\sum_i\Delta_iD(t_i)+D(1)$. The common Markov evolution makes $D$ nonincreasing, so left sums converge and $D(1)\le(8/7)\int_u^1D(t)\,dt$. This proves the required upper bound for $\omega(l)$ at $Kl<1/8$ uniformly. The proof already bounds the annular supremum directly, so no quantitative density approximation enters the constant.

Finally $K^{\gamma/p}\le K$ and, when $Kl\ge1/8$, $2l^{-\gamma/p}\le 2(8K)^{\gamma/p}\le16K$. The supremum norm costs at most one. Rescaling the data restores the claimed full norm. Zero data are immediate by interior continuity.

### Approach to the bad set and change of order

At a fixed bad tuple $q_0$ one has $P(q_0)=0$ by O. To see that the exponent actually tends to zero, choose a fixed $N$ with $P_N(q_0)<\epsilon$. By U §3 (8), $P_N(q)<2\epsilon$ nearby, hence so does $P(q)$. For this use of finite continuity one can condition on a common finite list of dominating excess proposals. At fixed positive free durations the densities vary in $L^1$ by the uniform Fourier bound and tails in U. At a common state the acceptance discrepancy is bounded uniformly over the common acceptance function by the discrepancy of the two intensity densities relative to the dominating measure. Telescoping and bounded convergence give continuity uniformly over rules at this fixed $N$, including coincident intensity bounds. No control of $N$ as a function of $\epsilon$ is required.

For the last paragraph of the note use normalized bounds $[1,R']$, with a bad full order $b$ at $[1,R]$, $R'>R$. Profiles §2 uses the simultaneous phase dilation $\lambda_0^{-1/b}$ with $\lambda_0=\sqrt{R'/R}$, so the old multiplier gains the factor $\lambda_0$. At new order $t$ the multiplier on $[r^D,r^{-D}]$ gains the additional factor $|w|^{t-b}$, within the available bounds for either sign when $|t-b|\log(1/r)\le c_2<\log(\lambda_0)/D$. For the exponent $P_{\rm der}$ in Profiles (8), the inner cost is $O(r^{D(2-M')-P_{\rm der}})$ and the outer cost is $O(r^{Dm'})$ on the enlarged compact order range $[m',M']$. The polynomial bound there uses T’s bounded classical feedback solution, comparison of both signs, and restarting its sheared integral equation on a time interval proportional to $e^{M+1}$ in Profiles (10)–(11). The highest derivative coefficient is $O(e^{-M-1})$, so the restart absorbs it and the two successive derivative bounds are polynomial. The fixed gap, data at most two, and Euclidean separation at most $C_*r^{\min(1,m)}$ yield Profiles (13) by taking $r=\exp(-c_2/|t-b|)$.

At a good target order put $\alpha=\kappa P(t,1,R')/(1+t)$. Enlarge $C,C_*$ to at least one. Substitution into (13) gives

$$
 P(t,1,R')\le
 \frac{(1+c)(\log(4C)+\log C_*)}
      {\kappa\min(1,m)c_2}\,|t-b| .
$$

The compact parameters may be enlarged slightly if needed. For fixed positive slack this extends away from the small neighborhood by $P\le1$. Bad targets have zero overlap, including $t=b$ by inclusion. This recovers the stated linear loss for the full optimum. The same conclusion follows independently by applying the common-time estimate above to B Lemma 3 at $l=\exp(-\log(R'/R)/(2D|t-b|))$ in its range of validity.

## Issues and limits

No correction is required for the assigned corollary. The reference to O §§1–3 can be supplemented by O §4 for the positive implication, already included via B’s definition of goodness. The exponent varies with the actual tuple. The estimate holds in particular for each eligible coefficient at a good tuple. Failure of the uniform assertion gives no conclusion here about failure for one preassigned normalized coefficient. The note gives no fixed positive exponent up to a bad point, result at order endpoints, or resolution of connectedness. The final transfer via Profiles concerns the full optimum with positive contrast slack. B’s separate finite-annulus statements require its additional argument.

