# Independent audit of the full terminal optimum

**Verdict — NO_GAP_FOUND**

## Scope and provenance

On 13 December 2026 I reviewed the entire 336-line candidate, including the two rate estimates, joint continuity, the finite computation in §4 and the interpretation of its zero set. I reconstructed the argument from the proof files without using another audit or participating in the construction. This is a mathematical review. I did not implement a quadrature or certify numerical values of any structural constants.

I used the original problem and local classical convention specified in the audit packet. The assignment separately identified the candidate, which is absent from the version table of the packet I read. I checked these Git blob identities on the actual file contents with *git hash-object*. Paths are relative to *research/*.

| File | Git blob |
| --- | --- |
| 2026-12-13-shape/audit_packet.md | 5ebf2c30d4e90fb3f54445287f356c40a3fa1593 |
| 2026-12-13-shape/proof/limit.md | f27170cce595bb061b140294373cf084a4ee3cdc |
| 2026-12-13-shape/proof/optimal.md | 62410b9bdfd18498ebffd3bb4477208f20a30f89 |
| 2026-12-13-characterization/proof/overlap.tex (O) | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| 2026-12-13-thresholds/proof/thresholds.tex (T) | 50b7746bb5cd83f07008a261c2822928fb35a93c |

The relevant inputs are O §§1, 2, 4, 5, the sheared evolution and comparison in T §4, and §§1–3 and Theorem 4 of *optimal.md*. I checked these inputs where used below. The fixed-coefficient experiment and the extra moments are separate candidates. Neither enters this proof.

## Issues and scope limits

No blocking issue or mathematical correction found. Three details worth making explicit in exposition are as follows.

- At lines 166–184 the reflected solution can have unbounded ordinary time derivative as velocity grows. Its transport derivative is bounded. A localization justifying the expectation formula is given below.
- At lines 312–327 the power rate refers to growth of the annulus parameter when the discretization and integration errors are chosen small enough. The count of bit patterns and work per pattern can be very large. There is no complexity estimate in total runtime.
- The infimum $P$ is over the union of finite annular classes. The theorem gives a structural modulus on compact parameter blocks. It gives neither numerical constants for a stopping rule at a particular tuple nor a proof that the zero set is connected. The time-position functional shares the zero set. Its own uniform convergence rate is a separate question.

## Source checks

### O and the connection to the original equation

O lines 68–119 and 169–295 use the same two launches, time two, evenness at the sender, and total variation equal to twice the maximal signed payoff difference for tests in $[0,1]$. Every finite annulus fits in some $K_N$. For a given Borel rule the first disagreement under shared proposals is bounded by the integrated acceptance error on the two original occupations. This justifies smoothing the excess at arbitrary fixed accuracy. For the unrestricted infimum a slight enlargement of the annulus is harmless. The dyadic reduction uses independence of newly revealed time cells except on a collision event of probability tending to zero. A single deterministic field is chosen by optimizing the signed difference for one test, preserving the common rule at both starts. Smooth compact $[0,1]$ tests suffice for finite Borel terminal laws by regularity.

The maximal tail estimate uses evenness to cancel drift on the truncated annuli, second moment $O(hr^{2-b})$ below radius $r$ and a Poisson bound $O(hr^{-b})$ above it. These estimates and fixed moments of order below $a$ are uniform on the stated block. For a smooth compact excess the shear $(x-tv,v)$ leaves a translation evolution and a bounded finite-annulus perturbation in each spatial derivative norm. Iteration on the time simplex, with two extra derivatives to differentiate the baseline evolution, gives the classical backward payoff in line 65.

O §4 gives positivity from regularity by first reaching a common small phase ball at time one. Prescribed large drivers and a conditional small-mark martingale estimate give positive probability independent of the annulus. Smooth payoff comparison from that ball gives terminal overlap and, by averaging end times in $[3/2,2]$, time-position overlap. In the other direction O §5 bounds terminal overlap by $C\gamma$ for a violation sequence at exponent $\gamma/(1+b)$. The finite version of the needed normalization is checked next. The square-payoff identity in O lines 460–497 controls time-position overlap by $C\sqrt{P}$ after infimization. Indeed the velocity average over radius $H$ costs $C H^b$ times the terminal error by the lower intensity, plus the tail $C H^{-b}$. Balancing gives the square root. These facts yield both zero-set identifications. No assumption about arbitrary bounded exterior values beyond O §1 is required.

### Finite regularity input

Only the first estimate of Theorem 4 in *optimal.md* under $P_M>C_0\gamma$ is needed. I checked lines 266–460 and 543–609 against O lines 297–336 and 499–675 and T lines 348–520.

1. Use $M$ for the annulus parameter in this input. A violating core pair after data normalization gives the weighted supremum $S\ge c C_1 M^\gamma$. For a $(1-\gamma)$-maximizer with oscillation $D$ and boundary weight divided by zoom scale $L$, one has $2\ge D\ge(1-\gamma)S L^{-\gamma}$. Choosing $C_1$ structurally large gives $L\ge M2^{1/\gamma}$ and $D^{-1}L^{-b}\le C M^{-a}$. The zoom scale is at most $L^{-1}$. Thus the source, cutoff tail and removal of stopping at an exit all cost $O(M^{-a})$ on the fixed horizon. Clipping to the essential bound preserves the interior values and equation almost everywhere by Fubini. After local cutoff, continuity of both paired extremal integrals extends the residual inequality to every interior sender under the stipulated classical convention. Projection onto the truncated interval selects one even Borel row with any desired additional error. Its initial annulus need have no uniform width bound.
2. The flag in O §5.2 has postvelocity density $\lambda(1+|v|)^{-d-b}$ on the unit ball before the first success. The maximal tail estimate and a sufficiently short interval starting at two minorize common time and postvelocity mass at bounded positions by a structural constant. The stopped signed gap has expectation $1+O(M^{-a})$. The excess of its absolute value over one has expectation $O(\gamma+M^{-a})$ by the prefactor $(1-\gamma)^{-1}$ and the fixed moment bound. The matched part therefore contains a simultaneous equal-velocity pair with gap at least $1-C\gamma$, since $M^{-a}=o(\gamma)$ under the logarithmic condition. Its second zoom scale $r$ obeys $(1-\gamma)(1-C\gamma)\le(Cr)^\gamma$, hence has a structural positive lower bound as well as the upper bound from bounded positions.
3. In *optimal.md* §3 the growth barrier localizes the doubled maximizers to polynomial radius in $1/\gamma$. The expanding box contains this radius and translates by marks up to $M$ because $L/M\ge 2^{1/\gamma}$ and $\log M\ge B\log(1/\gamma)/\gamma$. The penalty $k=\exp(B_1\log(1/\gamma)/\gamma)$ makes the Hölder displacement error $o(\gamma)$ for sufficiently large $B_1$. Taking $B$ larger still makes $kM^{-(2-c)}$, $M^{-1}$, the guide error and the two tail errors $o(\gamma)$. The sign comparison is the one reconstructed below. Finally (11) of that file survives the guide cutoff because each clipped value is a convex combination with the same zero anchor. The expected diameter excess is $O(\gamma)$ in every coupling by a fixed moment below $a$. Matching the terminal common part therefore forces $P_M\le C\gamma$, contradicting the hypothesis for large $C_0$. This proves the needed implication independently of any convergence rate for $P_M$.

## Reconstruction of the main argument

### Trimming, feedback and comparison, lines 39–184

Here $M=N^{\kappa_1}$, $\tau=N^{-\kappa_2}$ and $T=2-\tau$. Substitution in the two candidates for $\xi$ gives
$$
 \frac{\eta[6(1+c)-a]}{16(1+c)^2},
 \qquad \frac{a\eta}{16(1+c)^2}=\kappa_1 .
$$
Thus $\xi=\kappa_1>0$. Under (3) the preceding finite estimate applies to every smooth backward payoff after the map at lines 78–79. The transformed transport derivative is $-r^b$ times the original one and the velocity operator scales by $r^b$. There is no change of the intensity bounds. The data norm is at most one. At equal times the transformed distance is at most $r^{-(1+b)}|Z-Z'|$. Continuity at the top and the trivial range bound outside the half ball give (5) since $r^{-\gamma}=\tau^{-\gamma/b}\le\tau^{-\gamma/a}$. At launch an entire time unit is available. This removes the $\tau$ loss there.

T §4.1 applies after inserting the actual background intensity and restricting the excess to the finite annulus. The switched integrand is smooth at each fixed stage and locally Lipschitz in the sheared derivative norms. Linear growth at order zero and linear dependence on the highest derivative at later orders give continuation by induction. The switch coefficients give precisely one Borel even multiplier between $\lambda$ and $\Lambda$. Constant barriers with arbitrarily small growing corrections give $0\le W\le1$. No uniform bound on guide derivatives is used.

Write $D_y$ for the centered half-difference, $k=N^\eta$ and $\omega=N^{-\theta\gamma}$. At a positive doubled maximum the penalty is at most one. Replacing the second phase by the first improves the bound to
$$
 k|Z-Z'|^2/2\le F(t,Z)-F(t,Z')
 \le C N^{\gamma(\kappa_1+\kappa_2/a-\eta/[2(1+c)])}
 \le C N^{-\xi\gamma}.
$$
This is $o(\omega)$ uniformly along (3). Otherwise a subsequence with bounded $\gamma\log N$ would have $\gamma\to0$ and bounded $\gamma\log M$, contradicting (3). The barrier localizes the first phase inside the guide ball. A maximum above $4\omega$ cannot occur initially and forces $W>G+e$ since $e=o(\omega)$. The lower operator is then active. For the opposite excess one gets $W<G-e$, so negating the active upper operator gives exactly the lower operator for the negated function.

Differentiating along the two flights costs at most the penalty by $2|v-v'||x-x'|\le |Z-Z'|^2$, also at the top using the left derivative. For $|y|<e$, separate shifts give
$$
 \lambda D_yW-\ell D_y F
 \le \Lambda|D_y\Psi|+\Lambda k|y|^2 .
$$
On $K$, write $z=D_yW$. The lower integrand is at most $\min_{\lambda\le q\le\Lambda} qz+(\Lambda-\lambda)e^{1+b}$. Testing this minimum at the other sender's $\ell$ and translating simultaneously gives an upper bound for the difference by $\Lambda|D_y\Psi|+(\Lambda-\lambda)e^{1+b}$. The tail uses only the two ranges. The barrier absorbs all its own increments because the Hessian is bounded spatially up to its scalar time factor and $l<a$. Hence
$$
 \omega\le C(N^{-\xi\gamma}+k e^{2-c}+e^{1+b}e^{-b}+N^{-a}).
$$
Here $k e^{2-c}=O(N^{-\eta})$. Each term is $o(\omega)$ by the choice of $\theta$ and (3), proving (6) on the diagonal.

With $r=(T/2)^{1/b}$, the reflected backward function has excess in $[2/(Nr),N/(2r)]$ in radial coordinates. This lies in $[1/N,N]$ for $1/2\le r\le1$. For an explicit expectation argument, multiply by a smooth cutoff equal to one on twice a large phase ball, stop on exiting the ball, and use O's formula for the compact extension. At interior senders the omitted tail is $O(R^{-b})$ at ball radius $R$. The cost at exit, including overshoots, tends to zero by boundedness and the maximal tail estimate. This proves the representation even when the ordinary time derivative grows at infinity.

The launch at zero has only the comparison error. At $e_1$ the rescaled separation costs at most $C M^\gamma \tau^{\gamma/(1+c)}=C N^{-\kappa_1\gamma}$ since $1-r^{1+b}=O(\tau)$. Both errors are $O(\omega)$. The new terminal payoff is in $[0,1]$ and uses one common row. Taking the supremum over the original tests and rules therefore gives $1-P\le1-P_N+C\omega$ with the stated direction.

### Uniform rates and parameter changes, lines 186–286

For $\gamma=c_4 P_N>0$ monotonicity gives $P_M\ge P_N>C_0\gamma$. If the logarithmic condition fails then $N^{-\zeta P_N}\ge c_4 P_N$ for $\zeta\le\kappa_1 c_4/B$. Otherwise comparison applies. This proves the first rate, including $P_N=0$ by monotonicity. The split at $2\log\log N/(\zeta\log N)$ gives the second uniformly, after enlarging constants for bounded $N$.

For the free transition the unit symbol has a uniform lower bound in magnitude at high frequencies by compactness on the sphere. The linear frequency in the time integral cannot vanish almost everywhere on that sphere. Differentiating the radial factor costs an integrable log at both ends, and the derivative of the power inside the time integral has polynomial growth uniformly since $a>0$. Inverse Fourier integration bounds both the density gradient and parameter derivatives. Changing $b$ in the duration scaling gives the same relative factor in both phase coordinates. With $D=\Delta(1+|\log h|)\le1$ this factor and its inverse are bounded and differ from one by $O(D)$. Integrating on the ball and estimating the tails gives $C(D L^{2d+1}+L^{-a})$, hence $C D^\nu$.

The common proposal intensity dominates both excesses. A single even acceptance fraction parametrizes either class, including the degenerate equal-bounds case. Conditional on the proposal times and marks, the free transitions alternate with acceptance kernels averaged over fresh uniforms. Telescoping these contractions needs comparisons only at common states. The acceptance discrepancy has a bound independent of the state by dropping the common fraction, so integration costs $C\Delta(1+\log N)N^c$. Endpoint windows and ordered close pairs cost $C(1+H)^2\Delta$. On the remaining lists the expected free cost is at most $C(1+H)\Delta^{\nu/2}$. These estimates imply (8) at each launch, for the overlap, and uniformly for its infimum. They require no continuity of the feedback.

For $N=\max(2,\Delta^{-\nu/[4(2c+1)]})$ the finite discrepancy is $O(\Delta^{\nu/4})$. If $m$ exceeds twice this error, both finite optima are at least $m/2$. Otherwise the desired difference is bounded by $m$ itself. Applying (1) on the smaller full-overlap side proves the first part of (2) after decreasing the exponent. The uniform rate of (1) gives the second. On a small relative neighborhood of a point with $P>0$, continuity bounds the exponent away from zero.

## Terminal computation, lines 288–336

The omission of the last $\eta'$ units of proposals changes each terminal law by at most $2H\eta'$ in variation. The remaining free convolution has phase gradient norm at most $C(\eta')^{-1-1/a}$ in $L^1$ by *optimal.md* lines 111–127. The scaled small-jump characteristic function and its derivatives decay faster than polynomially from the full-symbol lower bound after subtracting the finite tail. This gives the asserted gradient by Fourier inversion and integration by parts. Together with the tail estimate this proves strong compactness in phase. Occupations still use the full spacetime bound (4) of that file. There the omitted initial times, truncated shear and small-time free shift have respective costs controlled by $\eta'$, $l^{3/4}(\eta')^{-1-1/a}$ and $l^{1/4}(\eta')^{-1-1/a}$ plus the displayed tails. The chosen power of $l$ handles all of them.

First-proposal conditioning yields the terminal formula at lines 303–305. The factor $m_i D_w[S_{2-t}g]$ is integrable on time, phase and the fixed mark annulus for bounded Borel $g$, so strong occupation convergence and weak-star row convergence identify every terminal limit. The occupation itself is unique by the factorial iteration in *optimal.md* (5). Bounds and symmetry survive weak-star passage and one can choose an even Borel representative. Thus an optimizing row exists. The signed identity becomes the terminal signed decision plus the occupation paired with $B_hu-C_ku$. The decision takes the positive set of the terminal density difference, while $h$ uses the spacetime occupation sign. Cell averaging the two separately gives $C(1+H)^2l^\varepsilon$ error by the same sign mismatch estimate as in *optimal.md* lines 179–191.

In the terminal recursion the proposal part is $H$-Lipschitz and preserves the range after inclusion of the no-proposal term. The factorial iteration error still holds. Trimming short free durations and the region $r>2-\epsilon$ costs at most $H$ times the omitted lengths per step before propagation. At finite depth the tolerances may be chosen successively. All requested previous iterates are then evaluated away from time two. For the no-proposal term integrate in absolute endpoint coordinates and split at terminal grid faces. This handles the discontinuous terminal bit, including $H=0$. The remaining modulus, tail and mark-boundary estimates are those of *optimal.md* lines 215–247. For example, a dyadic mesh with $l^\varepsilon\le N^{-2c-1}$ and evaluation error at most $N^{-1}$ adds only $O(N^{-1})$ to the annular error. This verifies the rate interpretation in the final paragraph without inferring any finite test of connectedness.
