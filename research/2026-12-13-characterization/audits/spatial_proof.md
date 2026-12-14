# CANDIDATE_VERSION

I checked the files under `research/2026-12-13-characterization/` against `spatial_packet.md` (Git blob `361809276fa8a3b90b1466a10918de2f7c330ddf`).

| Source | Git blob | SHA-256 |
|---|---|---|
| `proof/spatial.tex` | `4f6464c03da8a5a95592284cbe7a1e3478bbe28e` | `f3f73a61f46a5046e284088f33672bd926c14f4ea945423a7c4d22bb1556e18b` |
| [O] `proof/overlap.tex` | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` | `eb48bfbf1ebc78a008befe467ed94eaffb3d4ab9dd1fb7626cf21820014ee6b9` |

Both pairs of hashes computed from the local sources match the packet.

# REVIEW_MODE_AND_ACTUAL_PROVENANCE

I am a Codex AI subagent assigned an independent mathematical review in the same session. I read the local packet and both TeX sources directly. I did not use other reviews, a remote service, numerical evidence or a proof assistant. This is an AI review of the argument, with no human or external referee attestation.

# SCOPE_CHECKED_AND_NOT_CHECKED

I checked Theorem 1 in `spatial.tex` in full, including the reduction, stochastic switch, smoothing, all offsets, optimal exponent, endpoint and bad-tuple claims. I traced the applications of [O] through its construction, approximation, comparison with the original PDE and implication from badness to zero terminal overlap at all fixed separations and horizons. I also checked how [O] distinguishes observing phase at a terminal time from observing position with its random time. The threshold remark following the proof of [O], the classification of particular parameter values, PDF rendering and weaker possible notions of solution fall outside this review.

# VERDICT

NO_GAP_FOUND

# ISSUES

I found no blocking issue under the interior classical convention in [O] lines 79–83. The qualification matters. Continuous first derivatives in time and position and two continuous velocity derivatives suffice locally. Mere existence of a pointwise principal value would not, by itself, justify the uniform paired-tail limit used by [O]. The packet specifies the classical convention, and the supplement inherits it explicitly. No continuity of the original kernel in the sender variables is needed.

For clarity, the assertion about a bad tuple is a supremum equal to two. No single finite binary rule is required to attain it. Likewise the endpoint claim uses the integrated quantity. The proof supplies no converse from the terminal upper bound alone at the forcing ceiling and does not assert one.

# MOST_FRAGILE_STEP_RECONSTRUCTED

The switch in lines 148–209 must bound a change of dynamics at a single start by a comparison under a common rule. A direct estimate by the exit probability alone would leave a fixed error at every small scale. The restart with the same supremum removes that error.

Fix time \(t\), state \((x,v)\), bounded Borel payoff \(q\) extended by zero after time one, and annular rules \(k,k'\) agreeing from \(t+\tau\). Use \(D=mb\), \(x_0=x\), \(x_1=x+De_1\). Take \(\tilde k=k'\) during the prefix inside the spatial tube of radius \(D/3\) about \(x_1+lv\) at time \(t+l\), and \(k\) elsewhere. The tubes around the two free flights are disjoint. The resulting Borel even rule has excess contained in a single finite annulus covering both original annuli. This uses the enlarged class of [O], not any closure property of dyadic boxes under moving cuts.

From start \(i\), pair the assigned rule \(k_i\) with \(\tilde k\) using identical background, proposals and uniforms on the covering annulus. Before contact with its own tube boundary all proposal decisions are identical by finite interlacing, and the background is additive. The first contact is predictable by increasing the radii to \(D/3\) from below, since the position is continuous and starts strictly inside. Each background mark annulus and the finite proposal process have time-absolutely-continuous compensators, giving zero expected count on this graph. A countable annular cover handles all nonzero marks. Thus the states still agree at contact. Capping by the deterministic prefix end causes no jump there either.

Contact by \(\tau\) requires a velocity excursion at least \(D/(3\tau)\). Using half that threshold if necessary, [O] gives
\[
 p_i\le C\tau^{1+\sigma}D^{-\sigma}\le CK^{-\sigma}\le 1/4,
 \qquad D\ge K\tau^{1/\theta}.
\]
No comparison of the two separate starting trajectories is involved in this estimate. If there is no contact, the paired paths agree throughout since the rules coincide after the prefix. At contact the accrued observations agree. Future Poisson increments are independent of the stopped past, and the deterministic Borel interlacing restarts from the common state with the contact time included. For each realized contact time \(s\ge t\) the rules agree by \(s+\tau\), since they already agree by \(t+\tau\). Hence the *conditional expected* remaining difference is bounded in absolute value by \(B(\tau)\). This does not require a measurable maximizing rule depending on the stopped state. A prefix crossing time one only shortens the payoff.

Inserting the two values for \(\tilde k\) and the shifted value for \(k'\) gives
\[
 |u_k(t,x_0,v)-u_{k'}(t,x_0,v)|
 \le(p_0+p_1)B(\tau)+2mN(b).
\]
Each spatial comparison telescopes over exactly \(m\) segments. Since \(0\le B\le2\), taking the supremum gives \(B\le4mN(b)\). Taking the alternative rule to be the background on the prefix, then the original rule, costs at most another \(\tau\) for the source on the prefix. This proves the claimed bound for \(R_\tau\) with \(m=\lceil K\tau^{1/\theta}/b\rceil\).

# SOURCE_AND_HYPOTHESIS_CHECKS

## Occupations, binary rules and changes of frame

For a fixed annular rule, finite interlacing with a càdlàg additive background gives Borel transition kernels in starting point and times. One can use the same noise paths, their integrals and their measurable evaluations and left limits at the successive proposal times. Thus a countable dense family of continuous tests vanishing at infinity gives Borel full variation by regularity. Choosing the first test within any fixed error at each observation time makes a single Borel space-time test. Before the second launch the constant test one recovers the term \(a\). This establishes precisely the occupation identity of [O] lines 121–137, including the full rather than half variation convention. For \(F\) the supremum over binary rules is countable, so composing it with the spatial scaling is measurable.

In [O] lines 215–253 the approximation measure uses the two original pre-state laws on a common enlarged finite mark annulus. The expected count of differing decisions there bounds the probability of the first discrepancy under common drivers. This handles arbitrary singular pre-state laws. Symmetrization is harmless because the mark measure is even, with null grid faces. The fractional step rule is randomized on reflected cell pairs. Reuse of a revealed bit in a run requires two proposals in the same time slice, of probability tending to zero at fixed rate. Marginal convergence for each start under the same random field suffices, because the signed payoff against one fixed near-optimal test is linear in both laws. A deterministic field achieves at least the mean. This argument applies separately for each pair and horizon, and also when time is observed. If \(\Lambda=\lambda\) no proposals are needed.

For arbitrary start time and velocity use the map
\[
 (l,X,V,W)\mapsto
 (t+l,x+lv+OX,v+OV,OW)
\]
with orthogonal \(Oe_1=e\). It preserves the flight equation, background intensity and mark symmetry. In dimension one \(O=-1\) is permitted, or one can reverse the two starts. Extend the transformed payoff by zero beyond the remaining horizon. The transformed rule need only be annular. Thus the exact-spacing bound applies without assuming the original rule to be translation invariant. For observation at \(t>0\) the dilation of time, velocity and position by \(t,t^{1/\sigma},t^{1/\theta}\) preserves the intensity and takes the spacing to \(bt^{-1/\theta}\) in unit coordinates.

## Free estimates and interpolation

The Gaussian mixture in lines 220–247 has the claimed radial density by substituting \(|w|/z\) in the integral of the Gaussian density against \(cz^{-1-\sigma}dz\). Small scales have integrable squared scales and large ones have finite count. Conditional square summability and symmetry give the stable characteristic exponent with phase impulses \(((1-l)w,w)\), also when the large jumps have no first moment. The two selected directions have determinant of absolute value at least \(1/2\) and bounded lengths. The smaller selected maximum has finite inverse moments of every order by the displayed distribution and a union bound. Thus the Gaussian first and second derivative norms are integrable in \(L^1\) over the mixture. Differentiating a shifted convolution with bounded Borel data is justified by translation continuity of these derivatives in \(L^1\). The shift \(x+rv\) contributes \(r r^{-1/\theta}=r^{-1/\sigma}\) to the velocity derivative. Symmetry of the pair from rest permits a centered second difference for the time estimate. For \(a\le r\) the rescaled displacement is at most \(2r^{-1/\sigma}\sup_{l\le a}|V_l|\). Integration of its truncated square costs \(C(a/r)\int_0^1 y^{-\sigma/2}dy\), finite exactly in the required range.

For a shift \(he\), \(0<h\le b\), write \(U(x)=u(t+r,x,v)\). The segment average of the increment is
\[
 b^{-1}\int_0^h[U(x+(l+b)e)-U(x+le)]\,dl.
\]
This costs at most \((h/b)N(b)\) even in dimension one. Spatial translations commute with the free semigroup. The difference between smoothing and its segment average costs at most \(Cbr^{-1/\theta}J_b\). With \(r=Lb^\theta\le1\), choose fixed \(L\) making this coefficient at most half. The two unsmoothed errors cost \(C_LN(b)\) using the switch and \(b^\theta\lesssim N(b)\). If \(r>1\) the same conclusion follows from \(J_b\le2\) and \(N(b)\gtrsim1/L\). No monotonicity in spacing is assumed.

## Other offsets and exponent

Since \(a\le b\le b^\theta\), the time-prefix replacement costs \(O(N(b))\), including zero cost at \(a=0\). The dyadic telescope leaves exactly \(\mathsf S_{r_n}u(a+r_n)=0\) at the first \(r_n\ge1\). The initial remainder costs at most twice its norm. For \(r\ge b^\theta\) the ceiling in the switch is absorbed by \(Cr^{1/\theta}/b\) and \(r\le r^{1/\theta}b^{\theta-1}\). Each smoothed remainder therefore costs at most
\[
 C(b/r+b/r^{1/\sigma})\,r^{1/\theta}N(b)/b
 =C(r^{1/\sigma}+r)N(b).
\]
Both sums are bounded independently of the number of scales. Together with the spatial estimate and occupation identity this yields \(M(b)\lesssim N(b)\).

Variation decreases under the same Markov rule, giving \(F\le N\le M\). The excursion bound gives probability at least \(3/4\) of remaining within each disjoint spatial ball up to \(cb^\theta\), so full variation is at least one there. Thus \(N\gtrsim b^\theta\). The free terminal law cannot be invariant under a nonzero translation, hence \(F>0\). Scaling bounds \(N\) by the integral of \(F(bt^{-1/\theta})\), with no selection of maximizing rules in time. If \(F(b)=O(b^\beta)\) and \(0<\beta<\theta\), use \(F\le2\) to extend the power bound to all arguments and integrate \(t^{-\beta/\theta}\). For equality, splitting at \(b^\theta\) gives the stated logarithmic upper bound. The two-sided modulus comparison supplies the exact endpoint test. The liminf has the correct direction since \(\log b<0\), including the zero case since \(F\le2\). The excursion lower bound enforces the ceiling.

## Comparison with the exact PDE in [O]

The scaled reflection in [O] lines 297–336 sends transport to minus \(r^\sigma\) times the original transport and scales the jump operator by \(r^\sigma\). Clipping at the essential bound preserves the interior by continuity and the equation almost everywhere by Fubini. Pairing increments uses only sender-wise evenness. For the compact cutoff, the extremal endpoints and transport derivative are continuous, so the residual inequality passes from almost everywhere to every point of the closed interior region. The omitted receiver cost is bounded by \(CBH^{-\sigma}\). Truncating the excess uniformly and interpolating its two Borel sign rules realizes the projected value. This avoids evaluating an arbitrary a.e. residual on singular paths. The compact extension retains the paired small-tail property since product cross terms are locally quadratic. For the smooth whole-space backward construction, shearing gives bounded spatial and velocity derivatives and bounded transport derivative. The jump formula may equivalently be applied in that frame or stopped on growing compact sets, which avoids requiring a globally bounded ordinary time derivative after undoing the shear.

The reflected smooth observation solutions in [O] lines 340–346 have data norm at most two. The pair at distance at most \(\sqrt3 b\) can be moved below time one by a common time shift and a limit. For the reverse inequality the small fixed zoom keeps the cutoff and receiver buffer strictly interior. The exit cost per step from \(B_2^2\) through \(B_4^2\) is \(O(\Delta)\), including overshoots. The cutoff equal to one outside \(B_2^2\) charges the discarded variation at each step. Summing the cutoff inequality including the initial charge bounds accumulated loss by \(Ca+C\sum\Delta_i(D(t_i)+E_i)\), hence by \(C'(a+\sum\Delta_iD(t_i))\) by iteration. The terminal variation is bounded by the time average since \(a<1/8\). Subdividing segments in the convex core removes both fixed changes of argument. This verifies the use of \(\omega\asymp M\) with the exact Euclidean metric and essential data norm.

## Badness at arbitrary fixed separation

In [O] lines 499–690, failure at \(\gamma/p\) yields the diverging weighted quotient on the capped interior, using \(d_\sigma\lesssim |z-z'|^{1/p}\) on the core. Each quotient supremum is finite by the individual first derivative bounds. For near maximizers the growth estimate follows from the quasi-triangle inequality and \(L_j=b_j/r_j\to\infty\). Both localization and exit errors are controlled by \(C L_j^{\gamma-\sigma}/S_j+o(1)\) on any fixed horizon. The coupled excess bound uses only marginal moments of order \(2\gamma_0<\sigma\), hence applies to arbitrary couplings of the stopped observations.

The flag compensator has uniform post-velocity density on the unit ball times the scalar rate factor in [O] line 614. Survival before the first flag is predictable. On a fixed short interval the bounded-position success measures dominate a common positive time-velocity measure by the excursion and flag-rate bounds. Coupling this part and bounding the remainder by the excess estimate yields a deterministic simultaneous equal-velocity pair with signed gap at least \(1-C\gamma-o(1)\). Its separation lies in \((0,2H]\) for small fixed \(\gamma\) and large \(j\). For prescribed \(b,T>0\) the horizon can be fixed above \(3+T(2H/b)^\theta\) because the matching constants use only the first three time units. Pullback preserves admissibility even if the separation tends to zero, since each rule separately has a finite annulus. The terminal coupling then bounds \(P_{b,T}\le C_{b,T}\gamma\) after the sequence limit. At a bad tuple send \(\gamma\downarrow0\) with \(b,T\) fixed. Taking \(T=1\) gives \(F(b)=2(1-P_{b,1})=2\) for every \(b>0\). This last argument does not use an inference from qualitative position overlap to terminal phase overlap.
