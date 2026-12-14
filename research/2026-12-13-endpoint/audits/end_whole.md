# Independent full review of All finite ellipticity ratios near order two

**Verdict — NO_GAP_FOUND.** I find the implication to the stated interior estimate valid, with the ordinary local classical convention specified in the paper. In particular, at each fixed finite dimension, every finite ratio works at every fixed order in the indicated interval. The proof does not supply a common exponent or estimate constant as the ratio tends to infinity.

## Scope and version

Fresh-context mathematical review on 13 December 2026. I read the entire endpoint source, checked the problem and dependencies against the audit packet, reconstructed the concentration argument, and checked the parts of the earlier proofs needed for the implication. I did not use the construction notes, other reviewers' conclusions or the separate numerical criterion. This is an analytical review, without formal verification. The problem text used here is the one reproduced in the packet. I did not independently compare it with a separate launch file.

The following paths are relative to `research/`. I checked the Git blob IDs on the available files.

| Source | Git blob |
| --- | --- |
| 2026-12-13-endpoint/audit_packet.md | 78b30581b8de24866ca37be19639381cecc2304d |
| 2026-12-13-endpoint/proof/endpoint.tex | 31022e78537ffee9169252b6a9b801e0b66b6ebb |
| [O] 2026-12-13-characterization/proof/overlap.tex | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| [E] 2026-12-13-explicit/proof/directional.tex | 7cd2df06801c74e9c5bf5323f1379fde931e310d |
| [T] 2026-12-13-thresholds/proof/thresholds.tex | 50b7746bb5cd83f07008a261c2822928fb35a93c |

Endpoint SHA-256 verified as `4645cdb93eb6b0b9983cd99028a0a73d64f9ec42b5cadfb3c68a1f2b31104f30`. Line references below are for these versions.

## Claim and dependency boundary

Set $D=2d+1$, $\sigma=2s$, $\Delta=2-\sigma$, $p=1+\sigma$. The range is exactly
$$
  1-\tfrac12 D^{-10^7 D^2}\ \le s < 1 .
$$
It includes the lower endpoint. The result applies for every $0<\lambda\le\Lambda<\infty$ and every measurable multiplier between these bounds even in the jump increment at each sender. Dividing the kernel of the problem by $|w|^{-d-\sigma}$ gives exactly this formulation. The domain, exterior data norm, source norm and Euclidean interior norm agree. Continuous first derivatives in time and position and two velocity derivatives locally suffice. The precise weaker requirements used by [O] are local first derivative bounds, continuity of the transport derivative and locally uniform vanishing of the absolute paired small-mark tails. I read no assertion for a weaker concept defined only by pointwise principal values.

The needed direction of [O], Theorem 1 (lines 68–118, 139–161), is $A>0\Rightarrow$ the estimate. The starts are simultaneous at rest, separated by one spatial unit. The observation **includes** the independent uniform clock on $[1,2]$. Every binary rule in [O] belongs to the larger annular class used here. A uniform bound for this larger class suffices. The annulus is allowed to change with the rule, and only the excess above the full lower background is restricted. The argument never imposes a restriction of this kind on the original PDE.

I checked the chain behind this reduction. In [O] lines 297–336 the reflection and reversal give the backward sign. Clipping exterior values to their essential bound preserves the equation almost everywhere by Fubini. After localization, continuity of both extremal paired integrals and of the transport derivative extends the residual inequality to all interior senders in the closed test region. Truncating the excess and interpolating the two extremal sign choices gives one Borel rule on that region. Thus the argument does not require a process for the original measurable coefficients. In [O] lines 499–679 the weight and near-maximal gap give growth with exponent $\gamma$, while $L_j^{-\sigma}/D_j\to0$ follows from $D_j\gtrsim S_j L_j^{-\gamma}$ and $\gamma<\sigma$. Exits and overshoots are covered. A fixed mass of successful background marks matches clock and post-velocity, extracting a simultaneous spatial pair. Its separation need only be bounded above and positive. Mapping the prescribed starts to this pair leaves a bounded horizon and a valid annular rule even if the separation tends to zero. Failure at exponent $\gamma/p$ therefore implies terminal overlap $P\le C\gamma$. In [O] lines 460–497, the square identity and the lower jump rate on a velocity ball give $A\le C(H^\sigma b_0+H^{-\sigma})$ for terminal overlap $b_0$. The factor $H^\sigma$ accounts for division by ball volume. Optimizing and taking infima gives $A^2\le CP$. The smooth and binary extrema agree by the common-driver approximation and time-slice randomization in [O] lines 215–253. The required direction is independent of that paper's separate sharp-modulus calculation.

## Occupation and matrix control, lines 144–305

The occupation has mass one. Subtracting the linear term in each small jump and applying Taylor along the segment gives precisely the matrix measure with weight $1-a$. Compensation cancels on symmetric annuli. The trace integral is bounded by
$\Lambda|\mathbb S^{d-1}|\int_0^1 r^{1-\sigma}dr/2$.
The signed endpoint and large-jump terms are dominated by the stated $B$, which counts both sides of each large jump. A compact test has bounded transport derivative even for unbounded velocity laws. Restricting the segments to $|w|\le a$ inside the receiver set gives the lower matrix bound by the angular identity $\int\omega\omega^\top d\omega=|\mathbb S^{d-1}|I/d$. This also works on the two-point sphere when $d=1$.

For each frozen sequence of shifts the partitions are nested and countable. Conditional averaging of $A_{j+1}$ drops precisely the positive matrix contributions in children of zero occupation. The supermartingale inequality has the correct direction. The initial $KI$ works since $\delta\le1$ and $S(\mathbb R^D)\preceq(\operatorname{tr}S(\mathbb R^D))I$. The harmonic mean lower bound gives $U_j\succeq\delta I$ without a commutation assumption. Congruence by $U_j^{-1/2}$ reduces the step and residual distances to the scalar powers of the same eigenvalues. Telescoping also pays for the first update using $d_*(A_{-1},A_0)$.

For $M=A_j^{-1/2}A_{j+1}A_j^{-1/2}$ move weight $t$ to a maximizing eigenvalue for a positive extremal log and away from it for a negative one. Both choices are admissible for $t<1/(2d)$. The entropy cost is bounded by $(2+2d)t^2$ using $\log x\le x-1$. Conditional mean trace at most $d$ then yields
$$
 \mathbb E\!\left[e^{tV}(\det A_N/\det A_{-1})^{1/(2d)}\right]
 \le e^{(2d+2)t^2(N+1)}.
$$
The determinant factor is at least $\sqrt{\delta/K}$. With the stated $t,u$, $tu=b^{-41D}$ dominates both $2\Delta\log b$ and $2(2d+2)t^2$, including $\Delta=b^{-100D}$. The remaining $\sqrt K$ is bounded by a tuple constant. For the forward distances over $m$ levels the exponential estimate applies separately in each residue class, since the previous distance is known at the next conditioning time. The resulting failure fraction is at most $(1+2m/(1-e^{-1}))b^{-12D}<\epsilon$.

A conditional bound only on occupied descendants might have missed singular flux. The signed trace calculation prevents this. For $p_{Q'}>0$, the negative trace of $M_{Q'}-p_{Q'}I$ is bounded by $d p_{Q'}(\eta+\min(1,d_*))$. Its sum is at most $2d\eta$. For $p_{Q'}=0$ there is no negative part. The sum of all signed traces is bounded above by $d(e^\eta-1)$, so the total trace norm is at most $6d\eta$, including every zero-occupation descendant.

## Geometry and removal of the floor, lines 307–404

The matrix at level $j$ is fixed from the parent before the fresh shift. Given a fixed sampled point and earlier shifts, the time and velocity residues are uniform and independent. Given those coordinates the remaining spatial shift gives independent uniform spatial residues. This proves independence across levels for the face distances. The tracking estimate uses the opposite conditioning, first fixing all shifts and sampling the occupation. Both estimates concern the same joint experiment, so combining them only needs a union bound.

From $U_j\preceq e^{j-i}U_i$ one obtains $\|L_i^{-1}L_j\|\le(e/b)^{(j-i)/2}$ by multiplying the matrix by its transpose. If the two tiles contain the sampled point, their velocity centers differ in level $i$ units by at most $\sqrt d(1+\alpha^{j-i})/2$. The time-to-position block thus gives the claimed $4D\alpha^{j-i}$ bound in the sup norm. It applies to the whole affine change of differences, including displacements outside a cut cell. A failed interior ball must encounter an ancestral face. A face at level $i$ can spoil $k$ or more levels with probability at most $8D^2\kappa\alpha^{k-1}$. Summing the geometric tail gives
$$
 \mathbb E e^{Z_i'}\le 1+8D^2\kappa(e-1)/(1-e\alpha)\le1+20D^2\kappa .
$$
Even at $D=3$, $40D^2\kappa<\epsilon/2$, and the inequality improves with $D$.

The stronger minimum margin $b^{-\epsilon N}$ fails with probability at most $2D(N+1)b^{-\epsilon N}$. At any fixed level the combined mass of cells with less than half their mass in the margin set is at most twice its complement mass. This transfers the margin to a substantial part of every sampled ancestor at an exponentially small total cost. A velocity change of size $a_N=b^{-N}\sqrt{h_N\delta}$ then moves every ancestral velocity coordinate by at most $b^{-N}$. The time and selected velocity bins stay fixed, so the sheared position coordinate stays fixed too. Consequently the lower flux bound applies to at least half the cell mass. At a tracked level,
$$
 \delta\|U_j^{-1}\|\ \le C_{d,s,\lambda} e^\eta
 b^{-(4-3/2-2\Delta)\Delta N}\ \longrightarrow 0 .
$$
This limit is taken at fixed positive $\Delta,\lambda$. It can be arbitrarily slow. The bound on $B$ is independent of the annular cutoff and controls all levels $j\ge\epsilon N$ by summing $h_j B(\mathbb R^D)/\eta$.

## Local equation and mass decrement, lines 406–514

Multiplying the chart equation by $h_j/\mu(P_j)$ removes the time scale, cancels the center velocity and gives the diffusion measure $U_j^{-1/2}SU_j^{-1/2}/\mu(P_j)$. Compact support in the chart interior permits extension by zero. Replacing $S$ by $\widehat S$ costs $d\eta$ in $C^3$ units. On a descendant the Hessian varies in operator norm by at most $4dD^2\alpha^m$. Freezing against both measures costs at most that number times $d(e^\eta+1)$, and the frozen error is at most $6d^2\eta$. Adding the remainder $\eta$ gives the displayed bound below $b^{-4D}$, since $\alpha^m=(e/b)^{20D}$.

A full tile has volume $h_j^{1+d}(\det L_j)^2=h_j^D\det U_j$. The enlarged child therefore has volume in parent units at most $2^D e^d b^{-D}$. Its entire support lies within $8D\alpha<\kappa/8$ of the point, even if the parent was clipped by ancestors. For the proposed one-dimensional construction each of the first three derivatives can act on a separate uniform density of total derivative variation $32$, giving derivative bounds $32^k$ for $k\le3$. The smooth final convolution preserves these bounds. The product and linear change of variables give bounds $(64/\kappa)^3$ for the first cutoff and $(128D^2 b^{3/2})^3$ for the second, within the asserted allowances. On the unit chart the potential sees only $0\le l\le1$. Each velocity derivative on the integrand acts by $\partial_v+l\partial_x$. Thus the product rule gives the quoted $C^3$ allowance. Differentiating the forward semigroup in elapsed time and integrating gives $\mathcal L\Psi=-F$ with the required sign.

For the transition kernel the inverse covariance per coordinate is
$$
 G^{-1}=\begin{pmatrix}6/l^3&-3/l^2\\-3/l^2&2/l\end{pmatrix}.
$$
The starting velocity gradient multiplies the Gaussian by a vector of norm at most $\sqrt{2/l}$ times the Mahalanobis distance. The density prefactor is $(\sqrt3/(2\pi))^d l^{-2d}$. Absorbing the distance into half the exponent and using $\|G\|\le3l$ gives the claimed bound with $5l^{-D}$. On the transition region of the cutoff the target is at least $\kappa/8$ away in space-time phase coordinates. For $l\le\kappa/32$ the deterministic flight moves by at most $l/2$ in spatial sup norm, leaving distance at least $\kappa/16$ in the Gaussian variables. The maximum bound $5(3072D/\kappa^2)^D$ and the large-$l$ bound $5(32/\kappa)^D$ both fit $D^{100D}$. Integration gives a factor of the full support volume because $dt'=dl$.

The product rule has only the two stated cutoff errors besides $-F$. Their contribution fits $D^{300D}b^{-D}$. After division by the target mass bound the two errors are bounded by $D^{270}b^{5-3D-1/64}$ and $D^{300D}b^{-1/64}$. The first exponent is below $-4$ even for $D=3$, and $b^{1/64}=D^{1562.5D}$. Their sum is less than one.

## From typical mass to averaging, lines 516–650

For large $N$, the discarded end levels and rounding cost at most $2\epsilon N$, plus at most $\epsilon N$ each for tracking and interiority. The loss $1/64+4D\epsilon<1/20$ suffices. In every chart the intrinsic ball of radius $r_N$ displaces time by at most $b^{-4\epsilon N}$, velocity by $b^{-(2\epsilon-2\Delta)N}$, and position by at most the time bound times the velocity bound plus $\sqrt d$ times the time bound. Here $p=1+\sigma$ is essential. All are smaller than the minimum margin. The ball-mass assertion no longer contains the shifts, so its failure probability under $\mu$ is bounded by the joint error. There is no need to choose a single partition valid for every $N$.

The dimension conversion uses $(\sigma+Q_0)/\sigma=D+d\Delta/\sigma$. The subtraction $1/(4\sigma)\ge1/8$ covers $4D\epsilon=1/250$, the tiny $d\Delta/\sigma$ correction and the loss $1/20$. The radius ratio is fixed, so an exponential error in $N$ becomes a positive power $r^c$. No lower numerical size of $c$ is needed.

The small-jump martingale bound has second moment at most $C u A^{2-\sigma}$. Counting larger jumps yields the stated conditional maximum bound. For any starting state of $P_r(x,v)$ the retained path over the next $c_1r^\sigma$ has position error at most $(1+2c_1)r^p$. The time interval fits $[0,3]$ from all $t\le2$. The estimate for individual slices follows by time integration, with the factor three from the occupation normalization absorbed in the constant. On the good set the slice mass is $O(r^{Q_0-1/4})$. The contribution of the complement to its $(q-1)$-moment is $O(r^c)$, which suffices once $(q-1)Q_0<c$. Writing out one convolution factor and using $2r^p\le(2r)^p$ for the remaining factor gives the claimed $q$-power estimate. The Gaussian decomposition has summable weights even with the factor $2^{jQ_0}$. Larger radii cause no difficulty by unit mass.

In [E] lines 529–636 the first needed exponent is $\sigma\beta=(q-1)/q$, larger than $(q-1)/4$. The transport commutator costs $r^{1-p}=r^{-\sigma}$. Paired small marks cost $r^{-2}\int_0^r t^{1-\sigma}dt$, and larger marks cost $C r^{-\sigma}$ by taking norms of translations first. The resulting derivative bound holds in the time interior. The extension by zero in the averaging argument is applied to the two inputs separately, without differentiating a time jump. The relevant characteristics stay inside $[0,2]$.

The $L^2$ slicing gain is $(r^\sigma|\xi|)^{-1/2}\asymp r^{1/2}$, also in dimension one. Interpolation with $L^1$ gives $r^{1-1/q}$. With the endpoint estimate the net shell gain is $r^{3(q-1)/(4q)}$. Inverting the spatial Gaussian on a fixed rescaled annulus costs a bounded multiplier. Undoing the velocity smoothing gives the second positive power $2-pd(1-1/q)$. A single $q>1$ close enough to one satisfies every condition. The shell sum gives a uniform cutoff bound for arbitrary initial probabilities. For tight starts the maximum estimate gives tightness of both phase coordinates. The low-frequency cutoff and smooth velocity test have bounded transport and paired jump integrals, so their observations are equicontinuous. Local compactness, spatial tightness and removal of the velocity cutoff yield strong $L^1$ precompactness. None of this uses [E]'s ratio-dependent absorption condition.

## Positivity and endpoint conclusion, lines 652–676

I checked the selection in [E] lines 638–724, including its normalization. From bounded pre-states the background dominates a constant times $h^{d+\sigma}$ on marks reaching a ball of absolute velocities of radius $D'/h$, with fixed sufficiently large $D'$. Predictable marking therefore realizes total rate $c h^\sigma$ there. Earlier selection costs at most $c h^\sigma$ in probability. The clock density of first selection is bounded above and below by constant multiples of $h^\sigma$ on $[1,2-2h]$. The post-velocity conditional on this launch and prehistory is uniform. The original process remains unchanged by marking, and future increments are fresh.

With $r=h^{1/\sigma}$ each velocity cube has weight at most $C(hr)^d$. Boosting and scaling by $h,r,hr$ preserves the entire annular class. On the retained event the scaled velocities lie in a fixed ball. Its restricted observation is dominated by a smooth cutoff occupation, so there is no division by the retention probability in the upper bound. Changing position back costs $(hr)^{-d(q-1)}$ in the $q$-power, canceled by $\sum p_j^q\le C(hr)^{d(q-1)}$ since the spatial supports overlap boundedly for $1\le t\le2$. After averaging over the launch clock $l$, the normalized density at $u$ is $\int_1^2 g_{u-ht}(t,x)\,dt$. The change $l=u-ht$ has unit Jacobian at fixed $t$. The actual occupation dominates $c h^{1+\sigma}$ times this normalized measure.

For any positive-measure bounded test set away from the time margins, ideal flights cover its spatial ball with density bounded below. The retention probability is at least half and the position error at most $2Bhr$. Approximate the indicator in $L^1$ and $L^{q/(q-1)}$ first, then choose $h$ small for the resulting continuous test. This order gives a strictly positive uniform mass for the chosen set. Every positive-measure set contains such a bounded subset. Thus each strong limit is positive almost everywhere. If the infimal common mass vanished, simultaneous strong convergence of a minimizing pair would force zero integral of their minimum, a contradiction.

Taking $\lambda=1,\Lambda=R$ for every finite $R$ proves $R_c(d,s)=+\infty$ by [O] lines 692–699 or [T] lines 616–631. This includes $R=1$ with no excess proposals. Very large finite contrast, very small positive lower intensity and $\Delta\downarrow0$ may change the constants and the first usable scale. No step demands a common first scale across these parameters. The proof gives a sufficient interval and leaves its maximal width and behavior at other orders undecided.

**Minor citation issue.** Endpoint lines 674–676 point to [T], Theorem 1 for the terminology. The actual definition of $R_c$ is in [T] §6, “A critical ratio,” lines 616–631. The final paragraph of [O] also states it directly. Updating the locator would improve traceability without changing any conclusion.
