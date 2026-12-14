# Adversarial review of the near-two theorem

**Verdict — NO_GAP_FOUND.** The conclusion follows for every fixed finite ellipticity ratio in the stated dimension-dependent interval. I found one loose justification of a dimensional factor at line 422. Recomputing the two adjacent error terms together proves the printed total even with the stated hypotheses of the local lemma. I give that calculation below.

## Version, target and scope

I checked the following file contents by Git blob hash. All line numbers below refer to these copies. Paths beginning with a date are relative to `research/`.

| Source | Git blob |
| --- | --- |
| `2026-12-13-endpoint/proof/endpoint.tex` | `31022e78537ffee9169252b6a9b801e0b66b6ebb` |
| [O] `2026-12-13-characterization/proof/overlap.tex` | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| [E] `2026-12-13-explicit/proof/directional.tex` | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |
| [T] `2026-12-13-thresholds/proof/thresholds.tex` | `50b7746bb5cd83f07008a261c2822928fb35a93c` |
| Original launch, available at `work/gates/launch_message.txt` | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |

The endpoint SHA-256 is `4645cdb93eb6b0b9983cd99028a0a73d64f9ec42b5cadfb3c68a1f2b31104f30`. I compared the delimited target in `2026-12-13-endpoint/audit_packet.md` with the launch copy byte for byte. They agree.

I reviewed the full endpoint proof, checked the implication used from [O] Theorem 1, reconstructed the projection and positivity argument from [E] §§6–7, and checked the interpretation of the critical ratio in [T]. This is a mathematical review. It does not independently certify the remaining assertions of [T], the other sufficient criteria or a classification outside the theorem's range.

The quantifiers matter. With $D=2d+1$, the theorem assumes $0<2-2s\le D^{-10^7D^2}$. The width depends only on $d$. The exponent and constant may depend on $d,s,\lambda,\Lambda$. The classical convention is that of [O] lines 79–89, which includes locally continuous first derivatives in time and position and second derivatives in velocity. A reading of “classical” as merely pointwise existence of the principal value, without the local regularity used there, would need further analysis.

## Occupation and matrix prediction, lines 144–305

For every annular rule the background plus finitely many proposals on bounded intervals gives an adapted process with independent future drivers. For a compact test the jump formula integrates $\mathcal T\phi+L_k\phi$ against $\mu=dt\,\nu_t/3$ on $[0,3]$. The remainder after subtracting the first velocity derivative on $|w|\le1$ is precisely the integral of $ww^T:D_v^2\phi(v+aw)$ with weight $1-a$. The linear term vanishes on symmetric annuli. The remainder and the transport term are bounded in expectation even for an initial distribution without a moment. The endpoint and large-mark terms give the stated $B$. The radial integral for the matrix trace is $1/\Delta$ and the segment weight integrates to $1/2$. Restricting marks to $|w|\le a$ and integrating over the sphere gives the lower eigenvalue $\lambda |\mathbb S^{d-1}|a^\Delta/(2d\Delta)$ times the mass of the buffered subset. No density of $S$ relative to $\mu$ is required.

After fixing all partition shifts, summing over positive-mass child cells gives a matrix supermartingale because the omitted cells carry positive semidefinite matrix mass. The initial bound $KI$ dominates $S(\mathbb R^D)+\delta I$. The congruence update has step length $\min(1,D_j)$ and remaining distance $(D_j-1)_+$ by functional calculus. The harmonic lower bound preserves $\delta I$. Telescoping controls the total step length by the variation $V$.

For the determinant estimate one transfers weight $t$ between $1$ and the eigenvalue attaining the largest absolute log, toward that eigenvalue for a positive log and away for a negative log. The entropy penalty is at most $(2d+2)t^2$. Conditional expectations cost that exponential factor at each transition and the determinants telescope. The final lower bound is $(\delta/K)^{1/2}$. With $u=b^{-20D}$ and $t=b^{-21D}$ the variation tail is exponentially small because $\Delta\le b^{-100D}$, $tu=b^{-41D}$ and $t^2=b^{-42D}$. The bounded $m$-step distances sum to at most $mV$. Iterating the conditional exponential bound in each residue class controls their predictable means. The resulting fraction $(1+2m/(1-e^{-1}))u/\eta$ is less than $\epsilon$ for $D\ge3$. The prefactor involving $K$ can depend on the tuple and is uniform in the rule and start.

## Geometry and removal of the floor, lines 307–404

Comparing the squared matrices in Loewner order gives $\|L_i^{-1}L_j\|^2\le(e/b)^{j-i}$, independent of noncommutativity. In the position block the time shear is $(h_j/h_i)L_i^{-1}(v_j-v_i)$, bounded using a point common to both tiles. This gives the stated $4D\alpha^{j-i}$ sup-norm bound, with $\alpha=\sqrt{e/b}$. The affine maps of the full tiles give the bounds even for cells clipped by ancestors.

For fixed $z$, conditional on past shifts, the new time and velocity coordinates are uniform modulo one. Having determined their bin centers, the independent position shift gives the remaining uniform coordinates. Thus the face distances have the claimed independent laws for that fixed $z$. The geometric series for $\mathbb E e^{Z_i'}-1$ is bounded by $8(e-1)D^2\kappa/(1-e\alpha)$. The bounds $40D^2\kappa<\epsilon/2$ and $\Delta<\epsilon/2$ hold already at $D=3$ and improve thereafter. Fubini combines this estimate with the matrix estimate made for fixed shifts.

The all-level margin event fails with joint probability at most $2D(N+1)b^{-\epsilon N}$. For fixed shifts, cells with less than half their mass on that event have total mass at most twice its complement at each level. On the buffered subset, changing only the velocity by $a_N$ changes every normalized velocity by at most $b^{-N}$ and preserves the velocity bins, hence their position shears. The matrix lower bound applies. Along the retained paths at good levels it in fact gives
$$
\delta\|U_j^{-1}\|\le C_{d,s,\lambda} e^\eta
 b^{-(5/2-2\Delta)\Delta N}.
$$
This tends to zero uniformly in the rule for each fixed tuple, however small $\Delta>0$ is. The $B$-exception sums to at most $B(\mathbb R^D)\eta^{-1}\sum_{j\ge\epsilon N} b^{-j}$. This deals also with cells meeting the endpoint measures.

## Local equation and dimensional factor, lines 406–432

For $P=P_j$ and a smooth test compactly supported in the interior of its chart, the zero extension composed with the affine chart is an admissible global test. On multiplying by $h_j/\mu(P)$ the shear cancels the center velocity, the transport is exactly $\partial_t+v\cdot\nabla_x$, and the Hessian pairs with $U_j^{-1/2}S U_j^{-1/2}/\mu(P)$. This is a pushforward of a measure, so there is no additional volume factor. The right hand side costs $\eta$ for a unit $C^3$ test.

Here is a direct estimate of the two error terms affected by the norm convention. Write $H=D_v^2\phi$ with $\|\phi\|_{C^3}\le1$. Then $\|H\|_{\rm op}\le d$. Removing the artificial matrix $\delta U_j^{-1}$ costs at most $d^2\eta$ from the stated operator bound. The isolated $d\eta$ in line 422 would follow on the retained paths by using the stronger $\eta/d$ floor bound, available from the preceding display. For the local argument with only its stated hypotheses, one can instead keep $d^2\eta$ and retain a little precision in lines 294–304.

Specifically, for all descendants including null cells put $E_Q=M_Q-p_Q I$. For $p_Q>0$, each normalized eigenvalue is at least $e^{-\eta-d_*(A_j,A_{j+m})}$. The negative parts thus have summed trace at most $2d\eta$, with zero from null cells. The sum of the signed traces is at most $d(e^\eta-1)\le d(\eta+\eta^2)$. Hence
$$
\sum_Q\|E_Q\|_{\rm tr}\le d(5\eta+\eta^2).
$$
After freezing the Hessian these errors together cost at most
$$
d^2\eta+d^2(5\eta+\eta^2)\le 6d^2\eta+d\eta
$$
since $d\eta\le1$. This verifies the total in line 429. A simpler editorial fix is to use $d^2\eta$ in both lines 422 and 429, which also leaves the strict final bound unchanged.

The variation of $H$ within a descendant is at most $4dD^2\alpha^m$ in operator norm, including for points outside the test support. Multiplying by the two total traces gives $4d^2D^2(e^\eta+1)\alpha^m$. This is a finite-scale test estimate, with no weak convergence assumption or limiting interchange over cells. The bound remains valid for a singular matrix measure and a discontinuous partition. Since $\alpha^m=e^{20D}b^{-20D}$ and $\eta=b^{-8D}$, the total is less than $b^{-4D}$.

## Backward potential and child mass, lines 434–514

The chart Jacobian for a full tile in physical coordinates is $h_j^D\det U_j$. The next tile has relative volume at most $e^d b^{-D}$. Doubling its side lengths costs $2^D$. Its enlarged support is within $8D\alpha<\kappa/8$ of the sampled point, where $\chi=1$. Thus the child cutoff can cover the whole child independently of the clipping. The one-dimensional convolution construction gives derivative bounds at most $32^k$ for $k\le3$ by differentiating distinct uniform densities as signed measures. The product and affine chain rules give the stated bounds on the cutoffs, using $\|L_{j+1}^{-1}L_j\|\le\sqrt{eb}$.

For $W$ of covariance $2lI$ and $Y_l=\int_0^l W_a\,da$, the space-time semigroup has generator $\mathcal L=\partial_t+v\cdot\nabla_x+\Delta_v$. Integrating its derivative from zero to infinity gives $\mathcal L\Psi=-F$. The upper endpoint vanishes by time support. On the support of $\chi$ only $l\le1$ occurs. Velocity differentiation of the shifted test acts by $l\partial_x+\partial_v$ in each coordinate, so differentiating up to order three and using the product rule costs at most $64D^{250}b^5\le D^{270}b^5$.

The covariance inverse in each coordinate is
$$
G^{-1}=\begin{pmatrix}6/l^3&-3/l^2\\-3/l^2&2/l\end{pmatrix}.
$$
The density prefactor is $(\sqrt3/(2\pi))^d l^{-2d}$. The gradient in the starting velocity introduces at most $\sqrt{2/l}$ times the whitened distance, from $(l,1)G^{-1}(l,1)^T=2/l$. Absorbing this factor in half the Gaussian exponent gives the claimed $5l^{-D}$ envelope since $\lambda_{\max}(G)\le3l$. At a derivative of $\chi$ the support separation is at least $\kappa/8$. For $l\le\kappa/32$, flight from $|v|_\infty\le1/2$ leaves at least $\kappa/16$ of phase separation. For larger $l$ use the prefactor alone. Both bounds fit $D^{100D}$ since $\kappa=D^{-16}$. Integrating over $l,x',v'$ then costs the full space-time volume of the support of $F$.

Applying the local equation to $\chi\Psi$ gives $-F$ plus $\Psi\mathcal L\chi+2\nabla_v\chi\cdot\nabla_v\Psi$. The latter terms are bounded by $D^{300D}b^{-D}$ after the volume estimate. The test error is $D^{270} b^{5-4D}$. Dividing by $b^{-D}$, the first bound is a factor $D^{300D}$ and the second is at most $D^{270}b^{-4}$ even at $D=3$. Their sum is less than $b^{1/64}=D^{1562.5D}$. This proves the child estimate with room to spare.

## From typical mass to the smoothed phase law, lines 516–618

Removing the initial levels, the fixed last $m$ levels and the two fractions of failures leaves at least $(1-4\epsilon)N$ useful transitions for large $N$. The resulting exponent is at least $D-1/20$. At $r_N=b^{-(1+4\epsilon)N/\sigma}$ the intrinsic ball has normalized time and velocity displacements at most $b^{-4\epsilon N}$ and $b^{-(2\epsilon-2\Delta)N}$ in every ancestral chart. The position displacement is bounded by the time bound times the velocity bound plus $\sqrt d$ times the time bound. These are within the margins. The resulting ball-mass event depends only on $z$, so the joint bound descends to $\mu$ without selecting a common partition for all $N$.

Writing $Q_0=d(2+\sigma)$, the target exponent divided by $\sigma$ is $D+d\Delta/\sigma-1/(4\sigma)$. The $4\epsilon$ inflation still leaves it below $D-1/20$ because $4\epsilon D=0.004$, $1/(4\sigma)\ge1/8$ and $d\Delta/\sigma$ is negligible. Monotonicity and the fixed consecutive scale ratio then yield a power bound for the exceptional mass at every radius.

The conditional maximal estimate follows from counting marks larger than $A$ and the small-jump second moment $Cu A^{2-\sigma}$, with zero annular drift. Starting in $P_r(x,v)$, the next $c_1r^\sigma$ units stay in the requisite flight tube with conditional probability at least $1/2$. Thus its occupation is at least $(c_1/6)r^\sigma\nu_t(P_r)$, including near $t=2$ because the occupation extends to time three. Integrating over $dt\,\nu_t$ and using the unit bound on exceptional points gives the printed self-mass inequality for $(q-1)Q_0<c$. Writing out one factor of the normalized box convolution and interchanging integrations bounds the other $q-1$ factors by the mass of $P_{2r}$. The Gaussian majorization on dyadic shells is summable in norm. This yields $\|m_r\|_q^q\le C r^{-(q-1)/4}$ uniformly for arbitrary initial probabilities.

## Projection, positivity and return to the target

**[E] lines 529–636 and endpoint lines 620–650.** The commutator of transport with phase convolution has kernel $v\cdot\nabla_x\phi_r$, bounded by $Cr^{-\sigma}\phi_{2r}$. Pairing opposite small marks before convolution costs $C|w|^2r^{-2}\phi_{2r}$ per mark. For larger jumps one takes the norm before integrating shifted kernels, using $k\nu_t\le\Lambda\nu_t$. This gives $\|\mathcal T m_r\|_q\le Cr^{-\sigma-(q-1)/(4q)}$. These estimates suffice for both inequalities of [E] (10) since $1/4<1/q$. No earlier entropy absorption condition is used.

On the shell $|\xi|\asymp r^{-p}$, the time average over $h=r^\sigma$ has weight bounded by $C/(1+h|\tau+v\cdot\xi|)$ for each of the two time weights. Its square integrates over the compact velocity support to at most $C/(h|\xi|)\le Cr$. The bounded $L^1$ norm and $O(r^{1/2})$ $L^2$ norm interpolate to $O(r^{1-1/q})$. The fundamental theorem along flights uses $m_r$ and $h\mathcal T m_r$ on $[0,2]$ to recover the shell on $[1,2]$. The inputs are extended after computing the derivative. With the endpoint bound the net power is $3(q-1)/(4q)>0$. Undoing spatial smoothing uses a smooth bounded shell multiplier. The velocity test error costs $Cr^{2-pd(1-1/q)}$, positive in exponent by the choice of $q$. Thus the dyadic tail is summable in $L^q$.

Low spatial frequencies with a smooth compact velocity cutoff are equicontinuous by the jump formula for translated spatial kernels. The compactness argument uses high-frequency control locally in $L^1$, then position tightness of the cutoff occupations, then velocity tightness to remove the cutoff. Only this compactness assertion requires tight starting laws. The uniform cutoff $L^q$ estimate applies to every starting distribution, as required after a boost and rescaling.

**[E] lines 638–724 and endpoint lines 652–664.** The marked jump changes no trajectories. From a bounded pre-state a density of order $h^{d+\sigma}$ is available throughout the ball of post-velocities of radius $D'/h$ for a fixed large $D'$. This supplies rate $ch^\sigma$ and a uniform absolute post-velocity. The probability of earlier selection is at most $ch^\sigma$, leaving a launch density bounded below by $ch^\sigma/4$. Conditional future independence and the maximal estimate give retention at least $1/2$ in the prescribed tube. There is at most one launch and the observation time has density $1/h$ on its window, so the original occupation dominates $c h^{1+\sigma}\zeta_h$.

For $r=h^{1/\sigma}$ a velocity cube carries probability $p_j\le C(hr)^d$. After subtracting its central flight and scaling by $h,r,hr$ the restricted occupation is dominated by a fixed velocity cutoff of an unrestricted annular process. The scaled estimate is uniform. Returning to physical position costs $(hr)^{-d(q-1)}$ in $q$-power. At each scaled time $1<t<2$ the tubes have bounded overlap because their centers are separated on a grid of mesh $htr$. The sum of $p_j^q$ cancels the scaling cost. Averaging over prehistory, then changing launch time to observation time by $l=u-ht$, gives a uniform $L^q$ bound for $\zeta_h$ without a factor $1/h$.

The ideal landing position has a uniform density lower bound on any prescribed bounded target ball by choice of $D'$. For a nonnegative continuous test with time margins, the retained actual flight differs by at most $2Bhr$ in position. Approximate a positive-measure target set in $L^1$ and $L^{q/(q-1)}$ first, then choose $h$ small. This order yields a positive lower bound depending on the set but uniform over the sequence. Every strong $L^1$ limit is therefore positive almost everywhere. The two fixed starts are tight. Simultaneous strong convergence would preserve an integrated minimum tending to zero, impossible for two such limits.

**[O] lines 79–161, 169–253, 297–336 and 460–679.** This proves $A>0$ for the exact time-position observation, under a class containing every binary test. The lower background and even annular excess agree with [O]. Its terminal-to-position comparison uses the square identity for the backward classifier and a velocity truncation $H$, costing $CH^\sigma$ times terminal error plus $CH^{-\sigma}$. Optimizing and approximating annular rules yields $P\ge cA^2$. The converse blow-up step needed here is failure at exponent $\gamma/p$ implying $P\le C\gamma$. The backward coordinates reverse time and position, so the small residual has the correct sign for $\mathcal T+L_k$. Clipping exterior data at its essential bound changes the equation only almost everywhere. Continuity of the extremal paired operators on an interior cutoff extends the residual bound everywhere there, allowing one common measurable annular rule. At normalized distance $L_j$ the exit and missing-tail error $O(L_j^{-\sigma}/D_j)$ vanishes by the near-maximal gap bound and $\gamma<\sigma$. The flagged background jump matches time and velocity on a fixed positive mass. The stopped excess estimate uses $2\gamma_0<\sigma$ and marginal maximal tails. The remaining pair of bounded positions admits the common rotated kinetic scaling back to the fixed test with a uniformly bounded time horizon. This gives the contradiction for sufficiently small positive $\gamma$. There is no representation assumption for the original measurable kernel, and no derivative bound enters the final constant.

Consequently the estimate is the Euclidean one on the requested core with the two essential data norms on the original domains. The critical-ratio interpretation follows from [O] lines 692–701 or [T] lines 601–631. Every finite ratio is good at each order in the stated interval, so the critical ratio is infinite there. No uniformity of the exponent as the ratio diverges is inferred.
