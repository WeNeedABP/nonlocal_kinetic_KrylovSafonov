# Independent review of the order thresholds manuscript

**Verdict — NO_GAP_FOUND.** 13 December 2026. I read the complete 704-line manuscript and reconstructed its arguments against the marked target and the follow-up in the review packet. This is a written mathematical review by a separate Codex agent. It carries no formal verification or external peer review.

## Scope and versions

I computed the Git blob identifiers from the local file contents. Paths in the table are relative to `research/2026-12-13-thresholds/`.

| File | Git blob | Role |
|---|---|---|
| `audit_packet.md` | `5b8c1bb7b88ac8f1ce2876213610babd44e9538d` | Target and scope |
| `proof/thresholds.tex` | `50b7746bb5cd83f07008a261c2822928fb35a93c` | Complete proof under review |
| `notes/uniform_zero.md` | `e4df0045c02b4c87aa8b1fbf388376201ff881ff` | [L], proposition |
| `notes/nearone_new.md` | `90f7b7ecb58103aae9a898bfe5c0b9bb305315bc` | [U], near-local band |
| `../2026-12-13-order-transition/proof/order_transition.tex` | `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b` | [C], Theorem 1 |

The manuscript SHA-256 is `c77a47721861f4f1bcbdd7812cb7a62958b76284b9f3637e50c1dee098c2262a`. The marked target, including both markers, agrees byte for byte with that in the previous root checkpoint, Git blob `d779c8b0231a980265cfded2359f58b02c23e9ca`. The packet attributes the original to the launch message, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. I checked [L], [U] and [C] as theorem statements for their application here. My verdict on the results using them is conditional on those inputs. I did not independently reconstruct their supporting proofs or earlier manuscripts.

The classical convention in §3 suffices. In particular, local first derivative bounds give finite seminorms on capped interior sets, and continuous second velocity derivatives give continuity of the inner paired integrals. The argument specifies weaker sufficient properties as well. A reading of “classical” requiring only pointwise existence of derivatives and principal values would call for separate justification. No regularity of the multiplier or exterior data enters the proof.

## Target, normalization and test functions

The original kernel becomes the multiplier by the invertible increment change of variables, retaining sender-wise evenness. The affine change in §2 multiplies transport by $\ell$ and the jump measure by $r^{-\sigma}$, so the multiplier changes by $a/b$ and the source by $\ell$. The later point becomes the top center. The position displacement is bounded by $\ell(1/2+r)$ and the velocity displacement in the equation by $r$. The time margin exceeds $\ell$. The inverse has a uniform Lipschitz bound in the centers at fixed scales. Continuity at the mapped interior top and boundedness for larger separations therefore give precisely the Euclidean estimate in both directions.

Pairing the increments gives the factor $1/2$ and the interval in §2. Both extremizing rows are measurable and even. Projection and interpolation realize the pointwise minimum absolute source, including the degenerate case. Domination at zero by $C|w|^2$ and at infinity by a constant gives continuity of the minimum through the closed box and locally in the parameters. Its maximum equals the essential supremum on the original box. This verifies the data norm used in the strict tests.

For a homogeneous solution of the transfer lemma, cutting off with $\chi(v/L)$ leaves the center and transport fixed and changes the integral by at most $R|\mathbb S^{d-1}|L^{-\sigma}/\sigma$. A gap near one at small distance makes the test strict with room for the cutoff and rational points. Bernstein differentiation gives the required derivatives by averaging the corresponding finite differences, including the mixed velocity differences, on the finite box. Perturbing finitely many coefficients and applying the fixed cutoff preserves convergence in these norms. The integrated error follows from the Hessian bound on the unit ball and the uniform error on its complement. Thus every bad pair has a witness for each $m$.

## Weighted rescaling and varying parameters

Failure of a common estimate on every neighborhood supplies unbounded normalized seminorms at each fixed indicated exponent. The pointwise bound in the interior follows from continuity. Clipping the exterior can change the equation on an exceptional set of senders only, by Fubini. The argument uses buffered inequalities after this step.

For successive increments the error in the centered flight displacement is bounded by half the sum of the two time lengths times the opposite velocity lengths. This gives the uniform quasi-triangle bound, and the time powers are bounded away from both zero and infinity. The core has a positive uniform boundary weight. The comparison of $d_a$ with Euclidean distance therefore forces $S_j\to\infty$ on caps containing the chosen pairs. The cap is deliberately absent from the weight, which works because subsequent comparisons are backward from the later point.

The near-maximizer gives $D_j\ge(1-\gamma)S_j L_j^{-\gamma}$ and $D_j\le2$, so $L_j\to\infty$. Inside the indicated backward balls both original weights are at least $b_j/(2C_0)$. Dividing their seminorm inequality by $D_j$ gives the stated factor $(2C_0)^\gamma/(1-\gamma)$. The source bound follows from
\[
 r_j^a/D_j\le 2 b_j^a L_j^{\gamma-a}/S_j.
\]
The extra dilation contributes $N^{a-\gamma}$ to the source, harmless for fixed $N$. Its spatial growth estimate uses $d_a((t,Z),(1,0))\le C\langle Z\rangle$ on the strip, and the second anchor has time and velocity offsets at most $N^{-a},N^{-1}$ and spatial offset at most $3N^{-1-a}/2$.

For senders in a fixed compact set, the tail from $K$ to $c'L_j/N$ costs at most a constant times $K^{\gamma-\sigma_-}$, uniformly in $K\ge1$ after taking large $j$. Beyond it the global bound costs at most $C N^{a-\gamma} L_j^{\gamma-a}/S_j$. Thus the trimmed errors have the required uniform dependence on the sender set. Fixed inner receivers lie in the classical region for large $j$. Continuity of transport and of the inner extremals extends the inequalities to all relevant points, including the cap. Equicontinuity for each fixed $\gamma,N$ yields compact convergence with the anchor gap preserved. No convergence of the original rows is required.

## Feedback and direct comparison

In the shear, a jump is the translation $(-tj,j)$, so the baseline averages compose by independent increments. The omitted jump variance and the centered generator error are both bounded by $C a^{2-\sigma}$ for cutoff $a$. The former gives convergence on each fixed bounded uniformly continuous derivative. The latter gives the generator identity with loss of two derivatives. Strong continuity in the time parameter on fixed inputs follows by dominated convergence. For each fixed $e$, the remaining measure is finite. The compositions with the smooth switch and $p_\eta$ are locally Lipschitz in each $X^m$, with linear growth in the highest derivative once lower orders are controlled. This proves the claimed continuation and differentiation of the integral equation. No bounds uniform in $e$ on these derivatives are needed.

The displayed row realizes the smoothed equation exactly since $-p_\eta(-r)=r b(-r/\eta)$. Its two weights form a convex combination of numbers in $[0,1]$. Once evaluated on $w_e$ it gives one linear equation, including for affine changes in the solution with the row held fixed. The sign of feedback is correct. The growth barrier uses a bounded Hessian at short jumps, $\int_1^\infty u^{q-1-\sigma}\,du<\infty$ at long jumps and $|v\cdot\nabla_x F_q|\le q F_q$. The constants stay bounded as $q\downarrow0$. The maximum argument on the whole strip is valid for each bounded $w_e$, including the left derivative at the top.

In the doubled maximum the coercive terms dominate $C\langle Z\rangle^\gamma+C|Z-Z'|^\gamma$ independently of $H$ once the strip bound holds there. Replacing $Z'$ by $Z$ first yields $|Z-Z'|=O(k^{-1/2})$, then equicontinuity of $U_j$ gives $k|Z-Z'|^2=o_k(1)$ uniformly for large $j$. This controls the flight cross term and forces a strict guide excess. The initial condition excludes $t=0$. Differentiation along both flights gives the displayed inequality with the lower trimmed extremal, also at $t=1$.

* On $|w|\le e$ separate comparisons control $\Delta_w w_e$ from above and $\Delta_w U_j$ from below. Integrating the two quadratic errors with their own measures costs at most $Ck e^{2-\sigma_+}$ since $R_j$ is bounded and $\sigma_+<2$.
* On $e<|w|\le K$ the weight converges in $L^1$ and $R_j\to R$. The increments are bounded uniformly in $j$ there. Simultaneous translation is admissible when $H>K+C_\delta$. Monotonicity and the $R$-Lipschitz bound of $r^+-Rr^-$ leave at most the barrier integral and smoothing error $C\eta e^{-\sigma}=Ce$ in the limit.
* Outside $K$ the growth and trimmed errors together cost $C_\delta K^{\gamma-\sigma_-}$. Their constants use only the localized sender ball.

The barrier absorbs the integral. One can fix $k$, take $K$ large, $H>K+C_\delta$ sufficiently large, and $e$ sufficiently small on the alleged excess sequence, then let $j\to\infty$ for these fixed choices. This contradicts the positive residual $3\delta/4$. In the opposite direction the excess exceeds $e$ for small $e$ and $-P_e^+ w_e=P_e^-(-w_e)$. The comparison never requires uniform convergence of the varying measures near the singularity.

For the large-gap conclusion, $q>\gamma_0$ fixes the localization radius for a given $\rho$ uniformly in $\gamma$. Only the guide on that fixed radius is used. Cutting off before mollification keeps the guide in the range interval on the slightly larger box because zero belongs to that interval. Strict growing barriers added to constants preserve the interval for the solutions. The two-point bound on this fixed box tends to one, while $N=1/\gamma$ gives gap $\gamma^\gamma\to1$. Choose $\gamma$ before $e$. After normalization and moving the times inside the core the gap is at least $(1-3\rho)/(1+\rho)-\rho$. The dilation of position and velocity by $\lambda^{-1/\sigma}$ multiplies the row by $\lambda$ and preserves convergence of the anchors to the top center.

## Order and contrast

The transfer lemma contradicts goodness at its own pair whenever local uniformity fails. Strict witnesses persist, while a common estimate excludes them for all large $m$ since $1/m$ is then below its exponent. This proves the intersection formula, including irrational orders. On each eventual compact trim the closures of the decreasing rational sets have precisely the claimed intersection. Nested compactness gives the extreme limits and eventual emptiness for empty intersection. The integration errors for finite certificates follow from the centered Taylor bound and the tail bound $|\Delta_w\phi|/2\le2\|\phi\|_\infty$. The quadrature and maximum approximations need only compact Lipschitz bounds after truncation. The real parameter needs enclosing intervals. No effective rate follows.

At ratio one the characteristic exponent of the baseline translation is strictly positive on the unit sphere by the nonconstant flight directions, so the characteristic function is integrable. Translation continuity of its density and stochastic continuity of later increments give the common modulus through the top. Projection to higher dimension gives the factor $c$ by radial integration in passive coordinates. Absolute integrability of paired differences justifies Fubini. Thus the monotonicities are in the stated directions.

For fixed order the strict rational-ratio tests detect every $R>R_c$ by monotonicity of the data norm and miss some $m$ for $R<R_c$ by persistence. Openness puts finite equality on the bad side and gives lower semicontinuity. [L] includes equality at $1/(8192R)$ and [U] excludes approach to one for each fixed $d,R$. These give compactness, hence the strict lower endpoint bound and the attained minimum of the critical ratio on any nonempty finite sublevel. The latter exceeds one by the constant case. Nested compact sublevels prove right continuity of the extrema. The rational suprema in the component formula follow from lower semicontinuity on nondegenerate intervals. The three-order inequality is equivalent to interval sublevels, and remains open.

Finally [C] allows the same dimension and bounds throughout $[1/4,2/3]$. Together with the two good sectors this rules out a universal single transition or one depending on the fixed dimension and ellipticity bounds, in either orientation. The formulas describe the extreme orders and central component without asserting connectedness, sharpness at $3/4$, or one common exponent down to zero.
