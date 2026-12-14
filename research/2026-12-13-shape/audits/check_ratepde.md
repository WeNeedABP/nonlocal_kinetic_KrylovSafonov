# Independent audit of the logarithmic test and order transfer

**Verdict — NO_GAP_FOUND**

I reviewed the complete 321-line source of the logarithmic test, with particular attention to the comparison in Lemma 3, its uniformity under a change of order, and the implications of Theorem 1. The comparison gives a fixed gap at polynomial annulus radius. Lemma 2 then gives the claimed logarithmic bound. Neither the bound nor the proposed zero test determines whether the bad orders form an interval.

## Scope and source record

I read the marked problem in the shape audit packet. The equation is local in the sender cylinder and uses the entire receiving velocity space. I used [O] §1's local classical convention and the Euclidean Hölder norm in the original problem. The full order is \(b=2s\). Terminal overlap \(P_N\) uses the entire phase point at time two, from \(0\) and \((e_1,0)\), under one common Borel increment-even rule. The projection estimate concerns observation of **both** \(U\) and \(X_U\) for independent uniform \(U\) on \([1,2]\).

Git blob identities below were calculated from the files with Git's hash-object command. The candidate matches the assigned frozen hash. The pins in the candidate and [C] match the inspected files. The packet sets the target and predates this candidate. The characterization note is credited for the idea of changing intensity and has no explicit pin in the candidate.

| Input relative to research/ | Git blob |
| --- | --- |
| 2026-12-13-shape/audit_packet.md | 5ebf2c30d4e90fb3f54445287f356c40a3fa1593 |
| 2026-12-13-shape/proof/rate.tex | c9fcde033af00d43a653f4863350b2696461157e |
| [C] 2026-12-13-shape/proof/certificate.tex | 0015b6a658b8df3c19283cf6ecf53b4b3eb2a5e4 |
| [O] 2026-12-13-characterization/proof/overlap.tex | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| [T] 2026-12-13-thresholds/proof/thresholds.tex | 50b7746bb5cd83f07008a261c2822928fb35a93c |
| [M] 2026-12-13-shape/proof/optimal.md | 62410b9bdfd18498ebffd3bb4477208f20a30f89 |
| [U] 2026-12-13-shape/proof/limit.md | f27170cce595bb061b140294373cf084a4ee3cdc |
| 2026-12-13-characterization/notes/connected.md | 8d27e035ab4f0f599af9bf7f3f8e66e158a64d56 |

This is a mathematical source audit. I checked the cited inputs in the roles used here, including the definition of badness, the underlying evolutions, and continuity. I did not assume numerical values of structural constants, run a finite optimization, or assess the computational complexity of [C].

## Points of interpretation

* In lines 303–313 the equivalence uses all admissible choices with room to increase the ratio. For a given \(R\), take **any** ceiling \(R_{\max}>R\). Testing only \(R=R_{\max}\) at a preassigned ceiling would give an empty family of \(R'\). The theorem allows the ceiling to be enlarged. An explicit strict inequality at this last use would remove any ambiguity.
* Lines 95–104 concern the infimum over rules, including for the time-position test. They give no decay bound for the overlap under every individual rule. All comparisons of optimizers at different orders are comparisons of values. The guide equation may choose a different rule at each order.
* The replacement of rational and dyadic parameters of the search in [C] by real parameters is valid in this existence argument. The strict finite-search implementation plays no role in producing a gap at a real scale.

## 1. The bridge to the marked problem

The class in [O] §§1–2 gives the same infimal common mass as the union of the annular Borel classes. For a given row, \(L^1\) approximation of acceptance probabilities against the two original phase occupations times the mark measure controls the first discrepant proposal under common drivers. This uses the finite excess intensity. Evenness is preserved by symmetrization. The binary approximation in [O] averages over a shared field of independent decisions on pairs of reflected cells. The repeat-time-slice probability vanishes for each run. Linearity for a fixed test suffices to select a deterministic field. Smooth compact tests suffice for differences of finite Borel laws by regularity. Thus \(1-D_\infty=P\) for the \(D_\infty\) of [C]. At fixed \(N\) the estimates below require only the infimum. Attainment, if “smallest” is read literally, follows from [M] §1 with [U] §4. Omitting proposals on the last \(\eta\) gives terminal variation error at most \(2H\eta\) and free smoothing. This yields terminal \(L^1\) precompactness along with the phase occupations by tail and translation bounds. Passing the identities for both occupations and terminal expectations to the limit pairs strong densities with weak-star rows on the finite annulus. The simplex estimate gives occupation uniqueness. The limiting row can be chosen Borel, clipped and symmetrized.

I checked the two directions in [O] §§4–5 that are used to identify \(P=0\). Goodness bounds smooth reflected payoffs at duration one on a common small phase neighborhood, by continuity up to the top. From either prescribed launch the neighborhood has uniformly positive probability. The two compensating background marks from the displaced launch can be prescribed at times near \(1/4,3/4\). On excluding other large drivers the conditional small-mark martingale has arbitrarily small second moment. Independent averaging of the intermediate laws yields positive common mass. Conversely, [O] normalizes a violating sequence at exponent \(\gamma/(1+b)\) by a near-maximal weighted kinetic quotient. The weight-to-scale ratios \(L_j\) diverge, with \(D_j^{-1}L_j^{-b}\to0\) for the value gaps \(D_j\), since \(\gamma<b\). Clipping exterior values changes the equation only on a null set of senders by Fubini. The compact cutoff, paired extremal interval, and continuity inside the classical domain upgrade the residual bound to a pointwise bound on the smaller box. The cost for omitted receivers and for removing the exit stop is \(O(D_j^{-1}L_j^{-b})\). Thus no regularity of the exterior or stochastic well-posedness for the original arbitrary kernel enters. For a bounded horizon, the normalized excess of a stopped gap above one has expected value \(O(\gamma)+o_j(1)\) by a moment of order below \(b\). Matching a positive mass of flag times and post-velocities gives a deterministic spatial pair of gap \(1-O(\gamma)-o_j(1)\). Rescaling the fixed experiment to that pair preserves the annular class and needs only an upper bound on the separation at this stage. Coupling the terminal common part and using the same excess estimate gives \(P\le C\gamma\) on failure of this exponent. Sending \(\gamma\) down to zero at a bad tuple proves the required implication.

The dependence on intensity normalization is as in [T] lines 127–142. To transfer an estimate from bounds \(\mu,\mu R\) to \(\lambda,\lambda R\), the local change around the later point with velocity scale \(r\), time scale \(\ell=(\mu/\lambda)r^b\) and position scale \(\ell r\) multiplies the row by \(\mu/\lambda\) and the source by \(\ell\). Taking both scales small places the smaller cylinder in the problem domain. The inverse map is Lipschitz for each fixed tuple. Interchanging intensities gives the converse. This transfers the **zero set** of \(P\), without requiring numerical invariance of \(P\). The critical-ratio statement of [T] follows from nesting, openness and the constant-multiplier case. A direct continuity check for the openness used here is given below.

## 2. Reusing a terminal overlap, lines 106–206

In coordinates moving with the first launch, the scale change \((r^b,r^{1+b},r)\) preserves \(dt\,J_b(dw)\). The second launch starts with position and velocity norms at most one, even when the first launch velocity is unbounded in the original frame. There is no dependence on that velocity in the normalized bounds.

For the second launch, the prescribed mark yields for \(2\le t\le3\) a deterministic position norm at least \(11.9(2-1/2)-4>13\) and at most \(12.1(3-1/4)+4<38\). The unperturbed first flight is stationary. Small velocity errors at most \(1/10\) change positions by at most \(3/10\). The stated restrictions and the velocity bound of 30 therefore have margin. With cutoff \(\epsilon\), the small-jump conditional second moment is bounded by \(C\epsilon^{2-c}\) after conditioning on the large drivers. State-dependent thinning is still predictable in the enlarged filtration and even at the pre-state. The probability of the prescribed large events is bounded below using \(\lambda_-\) on a fixed ball and an upper bound from \(\Lambda_+\) on the total rate above the fixed cutoff, independently of the annulus.

The flag probability is at most one by the triangle inequality. Compensation with the survival indicator and continuous position gives the successful law in lines 138–141. Subtracting the unconditional prior-flag probability from the spatial and velocity event leaves probability at least \(p_0/2\) on the short interval. Each restricted \((t,u)\) marginal there dominates
\[
 \lambda_- (p_0/2)31^{-d-c}\,dt\,1_{B_1}(u)\,du.
\]
One can take its total mass for \(m_*\). Only the stopped states need be disintegrated. Independent future increments of the marked drivers after a flag give the transition from each state, and a pointwise test bound integrates over the joint stopped states. This avoids any measurability requirement on an optimizing choice of couplings.

Here a **lower** separation is important too. For \(4\le D\le51\) and \(r_1=D^{1/(1+b)}\), the two cutoff conditions are \(Mrr_1\le N\) and \(M/(rr_1)\le N\). They follow from \(C_2\ge51,\ C_2 M/N\le r\le1,\ 1\le r_1\le51\). The common affine change after the stop and the duration \(2r_1^b\) therefore allow the use of the prescribed \(P_N\). The remaining common kernel contracts variation. On the matched stopped submass the terminal difference of a test between zero and one is bounded by \(1-P_N\), and on the remainder by one. This gives the desired overlap lower bound \(m_*P_N\) for the entire step.

For the weighted supremum \(S\), the case \(1-t>2Lr^b\) guarantees \(r<1\) and a remaining-time ratio at most two. The normalized tail \(Ch^{-b}\) for excursions past \(h\ge1\) on this fixed horizon bounds \(\mathbb E W^{a/2}\) uniformly over couplings, since both components of phase are controlled by the velocity suprema and bounded starts. For \(\gamma\le a/4\), \(W^\gamma-1\le C_a\gamma W^{a/2}\). Thus for \(p=P_N>0\) and \(\gamma=\kappa p\) the long-time coefficient is at most
\[
 2^{\kappa p/a}(1-m_*p+C\kappa p)
 \le \exp\{p[(C+\log(2)/a)\kappa-m_*]\}<1
\]
for one structural choice of \(\kappa\). Finiteness of \(S\) follows from the positive floor. Taking the supremum gives the short-time bound even when \(p\) is very small. The case \(p=0\) is trivial. This confirms that the exponent is proportional to \(P_N\), with no extra power of this small quantity.

## 3. Uniform gap before comparison, lines 210–237

Write \(u_*=\log(1/l)\), \(\gamma=1/u_*\), \(q=\min(1,a)/2\), and take \(l\) small enough that \(\gamma<q/3\). If [C]'s bound \(S(u)\le4l^{-\gamma}\) held for all smooth compact data and excesses at time two, then at time one all such payoffs would differ by at most \(1/2\) for any two states in a sufficiently small neighborhood of zero. The steering argument of [O] §4, followed by [O] Lemma 2, would give \(P>0\). The neighborhood may depend on \(l\) here. The contradiction at a bad tuple requires only positive probability.

For a violating smooth payoff, \(S=S(u)<\infty\) by the individual smoothness bounds of [O] §2. Choose a pair with quotient above \(S/2\). For \(r=d_b(Z,Z')/l\), \(L=(2-t)/r^b\), and \(A=S L^{-\gamma/b}\), the gap at this pair exceeds \(Al^\gamma/2\). Since the payoff lies in \([0,1]\), \(L^{\gamma/b}>S l^\gamma/2>2\), hence \(L>2\). Dividing by \(A\) in the reflected moving coordinates of [C] lines 274–279 gives \(\mathcal T F=L_{b,k_F}F\). In fact the time and position terms combine to \(-r^b(\partial_t+(v+rw)\cdot\nabla_x)u/A\), and the mark \(ry\) supplies the same factor \(r^b/A\) on the jump side. The time-one anchors have distance exactly \(l\) and gap above \(e^{-1}/2\).

At every time the equal-time oscillation is bounded by \((L/(L-1))^{\gamma/b}d_b^\gamma\le2d_b^\gamma\). This gives Euclidean exponent \(\nu=\gamma/(1+c)\) for separations at most one. Starting the reflected evolution at the zero anchor gives mean zero at each earlier time. For duration at most one, distance from zero is bounded by the maximum of one and the velocity supremum. Integration of the excursion estimate of [O] thus gives \(|F(h,0)|\le2(1+C_0\gamma/(a-\gamma))\). Combining with the oscillation estimate yields \(|F(h,Z)|\le B\langle Z\rangle^\gamma\) for a structural \(B\), although the individual global sup norm could be much larger.

In the changed-order case set \(\lambda_0=\sqrt{R'/R}\). By the normalization already checked the initial tuple \((b,\lambda_0,\lambda_0R)\) is bad. Both bounds are in \([1,R_{\max}]\). Enlarge the working intensity block once to contain this interval. The construction of \(F\) and all its uniform bounds now hold independently of \(R'-R\).

## 4. Comparison and change of order, lines 238–270

Use \(\epsilon_0=e^{-1}/16\) for the target accuracy. To distinguish the comparison radius from the contrast, write \(H\) for the \(R\) of [C] Lemma 2. The barrier
\[
 \Psi=\delta e^{Ct}\langle Z\rangle^q,\qquad
 \mathcal T\Psi\ge\delta+\Lambda_+\int |D_y\Psi|J_{b'}(dy)
\]
can be taken uniform on the block. The Hessian bound at small marks and \(q\)-power increment bound at large marks cost constants times \(1/(2-c)\) and \(1/(a-q)\). The transport contribution apart from time differentiation is at most \(q\Psi\). Take \(\delta=\epsilon_0 e^{-2C}/32\). Then \(H=(100(1+B)^2/\delta)^{1/(q-\gamma)}\) and \(M=5B H^\gamma\) are bounded above uniformly since \(q-\gamma>2q/3\). Denote an upper bound for \(M\) by \(\overline M\).

Use the smooth compact-in-phase guide \(G\) of [C] within \(\delta\) on \(|Z|\le H\), bounded by \(M\) everywhere. Endpoint extension, a spatial cutoff and a nonnegative mollifier suffice for each \(F\). No quantitative derivative bound or smoothing scale of this guide is needed. The separate switch and positive-part smoothing parameters in the equation are \(e_l=l^D\) and \(e_l^{1+b'}\). I checked solvability against [T] §4.1. After shear the background acts by averages of translations along \((-ty,y)\), and the excess is a finite integral of smooth compositions. It is locally Lipschitz in bounded uniformly continuous phase derivative norms, has at most linear growth in the sup norm, and the highest derivative enters linearly with bounded lower norms. Contraction on short intervals and successive Gronwall bounds yield a classical solution for each fixed stage. The switch yields an even Borel row in the target bounds with excess confined to the stated annulus. The reflected linear equation and [O]'s jump identity give \(|W|\le M\). The constants for existence of derivatives may vary with the stage without entering the approximation error.

At a positive maximum of
\[
 W(t,Z)-F(t,Z')-\Psi(t,Z)-k|Z-Z'|^2/2
\]
the barrier and quadratic penalty imply \(|Z|<H\) for \(k\ge1\). For \(s=|Z-Z'|\), use \(Bs^\gamma\le s^2/4+(1+B)^2\) and the growth bound of \(F\). Comparing with \(Z'=Z\) now gives \(s\le C_* k^{-1/2}\) with a structural \(C_*\). Once \(s<1\) the penalty and the difference of the two \(F\) values are bounded by
\[
 B(C_*k^{-1/2})^\nu
 = B C_*^\nu \exp[-D_0/(2(1+c))]\quad\text{for } k=l^{-D_0}.
\]
Choose \(D_0\) large enough to make this below \(\delta/8\) for all small \(l\), since \(C_*^\nu\to1\). This order of choices is essential. A maximum exceeding \(4\delta\) forces \(t>0\) and \(W>G+e_l\) for \(e_l<\delta\), so the lower operator is active. The flight derivative at the maximum, using a left derivative at time one, incurs a transport error at most \(ks^2/2\).

Let \(K=\{e_l\le |y|\le e_l^{-1}\}\). On \(K\), the multiplier
\[
 \widetilde k_F(y)=k_F(t,Z',y)|y|^{b'-b}
\]
satisfies \(\widetilde k_FJ_{b'}=k_FJ_b\). The window implies
\[
 |b'-b|\,|\log|y||\le D|b'-b|\log(1/l)
 \le\tfrac12\log(R'/R)=\log\lambda_0 .
\]
Hence \(1\le\widetilde k_F\le\lambda_0^2R=R'\), including both endpoint signs. At the same order use \(k_F\) itself with the original bounds. The smoothed lower operator applied to \(D_y W\) is bounded above by the chosen multiplier times \(D_yW\) plus at most the intensity width times \(e_l^{1+b'}\) per mark. Its integrated smoothing error is \(O(e_l)\). Simultaneously translating \(Z,Z'\) in velocity gives \(D_yW-D_yF\le D_y\Psi\), so the remaining annular difference is absorbed by the barrier at the **target** order.

For \(|y|<e_l\), separate contacts give \(D_y W\le D_y\Psi+k|y|^2/2\) and \(D_yF\ge-k|y|^2/2\). The barrier is again integrated at the target order, and the sum of the two quadratic costs is at most
\[
 Ck\left(\frac{e_l^{2-b}}{2-b}+\frac{e_l^{2-b'}}{2-b'}\right)
 \le C k e_l^{2-c}.
\]
For \(|y|>e_l^{-1}\), boundedness of \(W\) and growth of \(F\) at the uniformly bounded senders give cost \(C(e_l^{b'}+e_l^{b-\gamma})\le C e_l^{a-\gamma}\). In particular no comparison of the two densities outside \(K\) is needed. The resulting contradiction would read
\[
 7\delta/8\le C\left(l^{D(2-c)-D_0}+l^D+l^{D(a-\gamma)}\right).
\]
A fixed \(D>\max(1,D_0/(2-c))\) makes the right side vanish uniformly. For the opposite excess the active operator is the upper one at \(W<G-e_l\), whose negative is the lower operator on \(-W\). The same calculation therefore controls both signs. The tilt agrees with the argument of the characterization note lines 397–426. Its separate high-derivative estimates for common profiles are unnecessary here.

On the diagonal \(|Z|\le2\) the error is at most \(4\delta+\delta e^{2C}5^{q/2}<\epsilon_0\). After time and position reflection and normalization to \([0,1]\), a permissible gap is \(g=3e^{-1}/(16\overline M)>0\). One can complement the test to orient the gap. The anchor velocity remains at most \(l\), and the position norm is at most \(l^{1+b}\). Consequently the target distance is bounded by
\[
 l\max(1,l^{(b-b')/(1+b')})\le
 l\,R_{\max}^{1/(2D(1+a))}.
\]
This verifies the compact uniformity, with no hidden dependence on the inverse contrast increment.

## 5. The estimates and shape statements

For the \(u\) in lines 273–276, \(N\ge\exp(2(D+1)u)\), so \(C_2 l^{-D}/N\le l\) for all large structural \(u\). The gap experiment qualifies for Lemma 2 at the target order and intensities. Taking logarithms gives
\[
 P_N\le\frac{\log(C_1/g)}{\kappa(u-\log C)}
\]
when \(u>\log C\). For bounded \(u\) use \(P_N\le1\). The reciprocal of \(u\) is the maximum of \(2(D+1)/\log N\) and, when applicable, \(2D|b'-b|/\log(R'/R)\). This yields both estimates including \(b'=b\), and the full limit follows by monotonicity in the annulus.

For the time-position result I checked [O] lines 460–497 and [M] lines 462–468. A nearly optimal terminal test and its complement have summed expected terminal error at most the overlap plus arbitrarily small error. The squared backward payoff identity controls the integral of squared jump differences. Averaging squared payoffs over \(B_H\) costs at most \(C H^b\) times the terminal error and \(CH^{-b}\) for escaped velocities. The averaged complementary squares sum to at least \(1/2\). Choosing \(H\) to balance the terms gives the square-root bound. Approximate an arbitrary fixed annular row inside the same annulus by trimming the two faces before smoothing in the occupation measure. The removed faces have vanishing mark mass. Thus this projection bound retains the same \(N\).

For the parameter assertion, [U] §3 gives \(|P_N(q)-P_N(q')|\le C N^{2c+1}\delta^{\nu_0/2}\) for \(\nu_0=a/(a+2d+1)\). The free unit density and its parameter derivatives are uniformly bounded by Fourier inversion with exponential high-frequency decay on the block. Relative scaling at duration \(h\) introduces the factor \(1+|\log h|\). Balancing the integrated ball error \(C\delta(1+|\log h|)L^{2d+1}\) with the tails \(CL^{-a}\) yields the exponent \(\nu_0\). Common proposals of rate \(O(N^c)\) suffice for both rows with the same acceptance function. Close proposal times or endpoints cost \(O((1+N^c)^2\delta)\), and summing the free-interval and acceptance discrepancies gives the displayed bound. This argument requires no continuity of the acceptance function and includes equal intensities. Taking \(N=\max(2,\lceil\delta^{-\nu_0/(4(2c+1))}\rceil)\) gives an error \(O(\delta^{\nu_0/4})\) and the claimed \(C/\log(1/\delta)\) bound from a bad tuple.

For continuity used in the rational supremum, one can verify [C] §§3–4 directly without the algorithm. At a bad tuple \(P=0\) and \(P\) is an infimum of continuous \(P_N\). At a good tuple the estimate on smooth reflected payoffs and [O] approximation give [C]'s strict finite test at some \(\gamma<\alpha/2\) and small \(l\), since its threshold is bounded below by a positive constant times \(l^{2\gamma}\). The finite test persists nearby using the same block parameters, \(N,\gamma,l\) and bounds. The finite transition argument of [U] works uniformly over the common starting state and for any fixed duration in \([1,2]\), so it also controls the supremum over the fixed launch box. This gives a common bound \(S_*\) for smooth payoffs nearby by [C]'s comparison. Trimming at \(T=2-\tau\), dilation \(r=(T/2)^{1/b}\) moves the displaced start by \(O(\tau)\) uniformly, costing at most \(C S_*\tau^{\gamma/(1+c)}\). In the other direction the reflected payoff on the shorter strip has the equal-time modulus with \(B=1+S_*\tau^{-\gamma/a}\). At fixed \(\tau\), [C] Lemma 2 gives uniform finite-annulus approximation on the two launch points. Taking \(\tau\) small, then \(N\) large, locally approximates \(P\) to arbitrary accuracy by the continuous \(1-D_N(T;0,E)\). This checks continuity and also implies openness of goodness. The constant-multiplier argument of [T] §5 is consistent with this check, since free noise at positive time has an \(L^1\) density and its translates are continuous in \(L^1\).

Finally, when \(R_c(d,t/2)<R\), it is finite and bad, so the slack estimate from that ratio to \(R\) gives the asserted cone upon rearranging. If the threshold is larger or infinite, the bound holds immediately. For any rational \(R>1\) strictly below the clipped threshold at \(t\), continuity supplies a uniform positive lower bound on \(P(b,R)\) for rational \(b\) tending to \(t\) within the nondegenerate block, including one-sided approximation at endpoints. The cone values then approach \(\log R\). Taking the supremum and including zero proves the clipped formula. The two outer bad orders give the minimum of the two distance bounds for the middle overlap. If the middle is good, openness allows a slightly larger ratio below any ceiling strictly above \(R\), yielding a positive product. If the middle is bad, monotonicity in the upper intensity keeps it bad for every larger ratio. This proves the stated equivalence under the quantifiers above. A strictly positive distance between orders leaves room for a positive product, so the interval question remains open.
