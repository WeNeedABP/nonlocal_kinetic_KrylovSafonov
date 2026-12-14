# Independent adversarial review of the moving covariance proof

13 December 2026 · Reviewer `gram_stress` · Fresh context

**Revised proof verdict — NO_GAP_FOUND** for Git blob `e91fca66b978161241e1228f316e9fe748ff0010`. This covers (A) including equality, (14) with the **revised** coefficients, and the all-order corollary using the pairing theorem.

**Archived proof verdict — GAP_FOUND** for Git blob `860f9ad4b1a26cf38aeac081788e4a1adf40a758`. A wrong exponent in (7) makes the asserted bound (5) false. I reported this before receiving the revised blob and checked the replacement against the archive. The amended argument establishes the same rounded (A). This review supplies no certificate for the old unrounded region (14).

## Scope and provenance

I used the target in the packet archived as `research/2026-12-13-endpoint/versions/audit_packet_v1.md`. Its source attribution to the original launch text is the packet's. I checked the hypotheses for the original measurable increment-even equation and the interior classical convention in [O] §1. I reviewed the moving covariance argument in full, the relevant estimates and final projection in [D], the application of the recorded time-position criterion in [O], and the use of [P]. The previously stated theorems of [O] and [P] are inputs here. This is not an independent certification of every theorem in their source trees. The separate endpoint theorem, necessity and identification of an exact critical ratio are outside the review.

Files below use paths relative to `research/`. I computed the Git blob IDs by hashing the raw bytes with the Git blob header and computed ordinary SHA-256 separately.

| Reference and path | Git blob |
|---|---|
| Packet, `2026-12-13-endpoint/versions/audit_packet_v1.md` | `78b30581b8de24866ca37be19639381cecc2304d` |
| V1, `2026-12-13-endpoint/versions/gramian_v1.md` | `860f9ad4b1a26cf38aeac081788e4a1adf40a758` |
| V2, `2026-12-13-endpoint/proof/gramian.md` | `e91fca66b978161241e1228f316e9fe748ff0010` |
| [D] `2026-12-13-explicit/proof/directional.tex` | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |
| [O] `2026-12-13-characterization/proof/overlap.tex` | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| [P] `2026-12-13-explicit/proof/pairing.tex` | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| [G] `2026-12-13-explicit/proof/covariance.tex` | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| [T] `2026-12-13-thresholds/proof/thresholds.tex` | `50b7746bb5cd83f07008a261c2822928fb35a93c` |

- V1 SHA-256 `64dde674a76beea0a2bd1f9195664cd648894ed07d67e4d03e3a254c910f6e4e`
- V2 SHA-256 `54a2bd014a7405b1bfe1d2c8fe951db8b9d12d0e65593fdb8ab98e88ff35eb66`

## Material gap in V1 and check of the correction

In (6) the first moment integrates the square over one mark. The second squares a radial average. In the latter expand the normal mixed product using two independent radial variables with the **same** normal innovation. For each odd power $2m+1$ the two factors include $z^{2m+1}/z$ and $(z')^{2m+1}/z'$. Thus each integral is $\Delta/(2m+2-\sigma)$. In the first moment the one integral instead gives $\Delta/(4m+2-\sigma)$. V1 (7) used $4m-\sigma$ in the second series.

The error is large enough to invalidate V1 (5). For $d=R=\sigma=1$, which satisfies (A), the correct normalized second sum with $g=2.3$ has first two terms
$$
1/96 + (2.3)^2(3/5)^2/4320 = 0.0108575 > 0.0107.
$$
At initial unit point mass, $k=1$, the conditional Jensen step is equality, the excess vanishes and $C_\omega=\delta$. The innovation under the tilt has variance $1/q$ and is Gaussian. Consequently the bound fails for $q$ arbitrarily close to one. The issue persists at positive clocks near zero for fixed positive remaining time. The sheared free laws converge weakly to the point mass, their Gaussian convolutions converge in $L^1$ with a common supremum bound, and the translated derivative expressions in the numerator converge pointwise by Gaussian smoothness. The integrated numerator has the required lower semicontinuity by Fatou. Thus deleting the initial clock does not salvage that bound.

V2 uses the correct denominator, $g=57/25$, $2g/5=0.912$ and a second constant $0.0109$. I checked both sums by rational arithmetic. At $\sigma=9/10$ the first terms are $1/96$, the second terms are $6137/9100000$ and $346921/780300000$, and the third are $59817339/1834000000000$ and $1127146329/70574000000000$. Each subsequent ratio is below $1/10$ by the factorial ratio. Bounding the tail starting at the third term by $10/9$ times that term gives upper bounds $0.011127303$ and $0.010879012$. The normalized terms decrease weakly with $\sigma$, and $\rho\le6/5$ implies $\sigma\ge10/11>9/10$. Both target bounds are strict.

## Fragile steps checked in the revised argument

### Covariance, normalization and entropy, (1)–(2)

At fixed terminal time the matrix derivative has both the negative $h$ derivative and the two terms from the shear generator with entry $-1$ in position row, velocity column. After the stated congruence the first row is $(2b-(3+\rho)a,(2+\rho)b-c)=(b/3,-c/3)$. The lower Schur complement is $-(1+\rho)c-c^2/(3b)=-(1-\delta)$. At fixed clock the second Schur complement is $(1+\rho)c-(2+\rho)^2 b^2/((3+\rho)a)=(1+3\rho)c/5=\mu$. Both leading entries are positive. The covariance's corresponding scalar is $c-b^2/a=r>0$. These give all of (1), since $S_u^{-1}L_u$ is the velocity injection.

A common phase dilation multiplies the lower intensity coefficient by its $\sigma$ power and preserves free transport and the contrast. With probability angular measure, the lower radial coefficient can therefore be set to $2d\Delta b_0^{-\Delta}$. The factor $t_0^\Delta=b_0^\Delta h^\rho$ gives $Q=2dh^\rho t^{-2}dm\,d\omega$. Also $1+\rho=2/\sigma$ and the covariance in the Gaussian is $2G$, so the standardized mark really has length $\sqrt g\,z$.

For frozen coefficient the heat derivative is exactly the Hessian form of $P^q f(U/P)$ with $U=PC_\omega$. The cross coefficient is $2(q-1)f'$, and minimizing in the score loses at most $5(q-1)/q$ of the last term. This uses $C/C_*\le7/3$ also for small $\delta$, with the center case by continuity. For varying coefficient, the radial primitive is locally Lipschitz away from zero. Its derivative exists almost everywhere for fixed clock and almost every sender and direction by Fubini. The resulting boundary term is controlled by $3/(7e)<0.158$ and $(1/2+\log(14/9))^2/6<0.158$. The sign of this term in (2) is correct. No derivative in the clock of any multiplier enters. Gaussian smoothing, $C\ge\delta$ and the score estimates of [D] §§1–4 justify the weighted integrations by parts away from $h=0$.

### Marks and the tilted law, (3)–(8)

Differentiating the integral in (3) in direction $L_u w$ gives the paired difference. The compensation derivative and the factor $2/t$ in the radial average give the stated divergence. Integration by parts reverses the matrix inequality for $\dot G$ in the contribution to $\dot H$. The residual square coefficient is $B_\omega-1+\delta$, since $d\int\omega\omega^\top d\omega=I$. Completing the square and using Young's inequality gives the two factors in (4).

The conditional law of the sender given the observation is independent of the power tilt. Splitting the numerator into excess and background uses $(a+b)^2/(c+\delta)\le a^2/c+b^2/\delta$ with $c=B_\omega-1$. Conditional Cauchy–Schwarz with weight $k-1$ cancels $c$ and costs at most $R-1$. If $c=0$ the excess vanishes. The background retains the average inside the square. This checks (6), including the factor four. Gaussian translation produces the sign of $J_\gamma$ as written. The mixed normal expectation cancels its linear term. The corrected sums above transfer uniformly by [D] §2 since $J_\gamma/\gamma^3$ has polynomial times exponential control, the radial integrals after division by $z$ remain finite, and the tilt has a uniform exponential moment bound at every fixed argument.

For the large marks the smaller density contributes at worst $(R-1)A^q(t^{q-1}-1)$ before the outer half. The two translated $q$-powers integrate to $2H$, canceling that half. Uniformity as $q\downarrow1$ follows from the $\log(t)/t$ tail. The degree-seven partial sum of $0.279\exp(1.279)$ exceeds $1.0024$. The strict $0.279$ constant and the tail mass $2d\Delta/(\sigma b_0^2h)$ account for $0.558$ in (8). For small marks $h^\rho/t_0^2=1/(b_0^2h)$.

### Triangle, absorption, and numerical claims, (9)–(14)

With $h\ge\varepsilon$, integration at fixed $T$ gives the initial contribution with a minus sign and $+\beta I_\varepsilon$. Integrating $-\partial_h F$ at fixed clock gives a nonpositive upper endpoint, a lower term with factor $\varepsilon^\beta$, and $+\beta\int h^{\beta-1}F$. The free-gap argument of [D] §5 bounds the lower boundary integrals by $C_{\rm rate}\varepsilon^\beta\int_0^{T_0}u^{-d(2+\sigma)(q-1)/\sigma}du$. It is essential to send $\varepsilon$ down at fixed rate. The initial bound is independent of that rate because $\det G=(ac-b^2)^d h^{d(4+2\rho)}$. The factor $q(q-1)/\beta=q^2\sigma$ gives (9).

For $l=1/2$ the entropy coefficient is $0.5925$. The common factor in the two Taylor coefficients is $3g^3/(2\cdot0.912)=19.494$, yielding $0.2183328$ and $0.2124846$. The residual denominators in (10) follow from $\sigma=2/(1+\rho)$. The difference quotient for $A_\rho-A_0$ increases with $\rho$ and at $6/5$ is below $-0.06186$. Thus $A_\rho\le A_0<1.422675<57/40$. Also $(1+\rho/2)(1+\rho)\le (1+2\rho)^2$, so $B_\rho<0.213$.

The stated optimizer lies in $(0,1)$ even at $R=1$, when it is $1/2$. For equality in (A) the strict slack is genuine because $4(0.213)=0.852<(0.925)^2=0.855625$. For (14) write $M=1/(d\Delta)$, $y=B_\rho\Delta$ and $x=A_\rho(R-1)$. The inequality $x<M-2\sqrt{My}$ with $x\ge0$ forces $M>4y$, so squaring is reversible. The choices of $\delta$ and then $q$ may all be fixed before the rule varies.

### Applicability to the original problem

Undoing the shear gives diagonal orders $h^{3+\rho}$ and $h^{1+\rho}$. At $h$ a small multiple of $r_1^\sigma$ these give the correct $r_1^{2(1+\sigma)}$ and $r_1^2$ and a dominated mixed block by positivity. Extra convolution contracts $L^q$. The commutator and paired jump estimates in [D] §6 require only fixed normalization and the same uniform multiplier bounds. One can simultaneously impose $q-1-\sigma\beta=(q-1)^2/q>0$, $2-d(1+\sigma)(1-1/q)>0$ and all preceding smallness conditions. No lower bound on $q-1$ is required in the broad-flight argument. In [D] §7 the cube probabilities $p_j\le C(hr)^d$ cancel the inverse volume power through $\sum p_j^q\le(\max p_j)^{q-1}$. Restart, thinning and strictly positive retention use the full background and the annular rule class preserved by these changes of coordinates. The observation retains time. Both starts are fixed after the common dilation, giving tightness, and overlap is invariant under the common invertible position change. [O] Theorem 1 therefore gives the claimed interior Euclidean estimate. The local classical convention and exterior tails are those of [O]. [T] is only needed for the wider threshold terminology.

The separate [P] theorem applies with the hypotheses of [G] Theorem 1 and includes its boundary. As a cross-check I reran [P]'s rational certificate `2026-12-13-explicit/code/verify_pairing.py` (blob `fdc23f9e5a5b131543c158c281952738aa06b741`). It returned the unique nonpositive coefficient at index zero, first positive coefficient $371831328/25$, and coefficient SHA-256 `582d8bb038c35518ce80af5ac05464cf175615c2476c486aec4ebd33f5a6ec9c`. The two sufficient ratio bounds respectively decrease and increase in $s$, so their maximum is minimized at their crossing. Substitution yields the displayed larger-root equation, with $R=1.7279474791\ldots$ for $d=1$. The trial $x=80/393$ works because $342x-120<0$. These are sufficient all-order ranges only.

**Remaining gaps in V2.** None found within this scope. The one material V1 defect is addressed in V2 throughout (5), (7), (8), (10) and (14).
