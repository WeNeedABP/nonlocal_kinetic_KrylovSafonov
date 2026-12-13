# Whole-proof analytic audit of the finite certification supplement

**Verdict — NO_GAP_FOUND.** Written adversarial review by a separate Codex agent, 13 December 2026. I read the entire supplement and companion source. I checked the equivalence, the contacts at both signs, the change in order through the auxiliary endpoint, the finite search and the limits. This is a mathematical review, without formal verification or implementation of the search.

## Text and scope

I computed the following blob identifiers from the bytes, including the blob length header. The paths in the table are relative to `research/2026-12-13-thresholds/` except the launch message, identified by content.

| Item | Blob |
|---|---|
| Original launch message | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |
| `audit_packet.md` | `5b8c1bb7b88ac8f1ce2876213610babd44e9538d` |
| `supplement_packet.md` | `991d3b883ffe9e6771d2c778758b38d85ba75d19` |
| `proof/finite_tests.tex` [F] | `b6e4425c43ebe364db69937837d009013ee55337` |
| `proof/thresholds.tex` [T] | `50b7746bb5cd83f07008a261c2822928fb35a93c` |
| `notes/uniform_zero.md` [L] | `e4df0045c02b4c87aa8b1fbf388376201ff881ff` |
| `notes/nearone_new.md` [U] | `90f7b7ecb58103aae9a898bfe5c0b9bb305315bc` |

The SHA-256 digests are `4a135ed1b7a646401e27b63c154847db2d6713f79c17c87355009effc68dc8c6` for [F] and `c77a47721861f4f1bcbdd7812cb7a62958b76284b9f3637e50c1dee098c2262a` for [T]. The marked target including delimiters occupies the same 1,508 bytes in the launch message, checkpoint and companion packet, SHA-256 `6471c5b268738d6b7e19b5de5acaef919cb66a382863228ea0baac238ef8ce64`.

I used [T] for its normalization, weighted blowup, polynomial approximation and classical solvability and growth construction. I checked these uses, including the changed comparison with an arbitrary continuous admissible function below. I used [L] Proposition (A) and the anchored local Pucci Liouville conclusion of [U] §§2–3 as inputs. I did not reprove their occupation, diffusion and viscosity transfer estimates or independently audit all the antecedents of [T]. The counterexample in [C] and the full nonlocal band of [U] are unnecessary for [F].

The target has the interior classical meaning detailed in [T] §3. Local first derivative bounds, a continuous transport derivative and continuous inner paired extremals suffice in the rescaling argument, as supplied for example by local continuous first derivatives and continuous second velocity derivatives. The review gives no extension to a weaker interpretation based only on pointwise principal values. No common derivative bound or exterior modulus occurs.

## Failure gives every obstruction

1. For the rectangle in [F] the lower cutoff satisfies $2aR\le 1/8192$, within [L]'s condition $2sR\le 1/4096$. At each fixed $s<1$, [T]'s affine recentering changes the lower bound $b$ to $2-\sigma$ by the factor $\ell r^{-\sigma}=(2-\sigma)/b$ and multiplies the source by $\ell$. Small $r,\ell$ preserve the full velocity strip and the required spatial and temporal margins. The later point is at the transformed cap where continuity from below gives the estimate. This reduction needs no uniform inverse as $s\uparrow1$.
2. With $\sigma$ fixed one can choose $\sigma_-=a$ and $\sigma_+\in(\sigma,2)$ in [T] §3. Every $\gamma_n$ fits below an allowed $\gamma_0$. Failure supplies arbitrarily large seminorms at the required Euclidean exponent at this very pair. The symmetric distance has concatenation error at most $r^{1+\sigma}$ beyond the two individual spatial errors when both legs have distance at most $r$. Its time factor is at most $2^{1/(2a)}$. Thus [F]'s $C_0$ suffices and $(2C_0)^{\gamma_n}/(1-\gamma_n)\le 4C_0$. The rescaled domains exhaust compact subsets of $t\le0$. The anchors are precompact since $|t|,|v|\le1$ and $|x|\le1+|tv|/2$. Diagonal convergence retains the global increment bound and both anchors.
3. Clipping the exterior to the essential bound leaves the equation almost everywhere by Fubini. The source after dilation costs at most $2/S_j$. At a fixed compact set of senders the far tail beyond $c'L_j$ costs $O(D_j^{-1}L_j^{-\sigma})=O(S_j^{-1}L_j^{\gamma_n-\sigma})$. Between $K$ and $c'L_j$ it costs $O(K^{\gamma_n-\sigma})$ for $K\ge1$. The trimmed inner extremals and transport derivative are continuous, so the inequalities with these constant errors extend to all interior test contacts. No pointwise bound on an exceptional representative of $h$ is required.
4. Strict upper contact in a closed neighborhood places the approximating maxima in its interior with a common small velocity ball. The transport derivatives agree and replacing the centered increments there by those of the upper test increases the extremal. The dominating radial power is $r^{1-\sigma}$ at this fixed order. On fixed annuli one has uniform convergence also at moving contact centers. The preceding tails permit removing $K$ last. Adding a small positive quadratic and passing down to zero handles non-strict contacts. Enlarging the radius inside the contact region can only increase the right side. This works for both signs.

## Every obstruction contradicts goodness when the exponent is small enough

Fix a good pair and choose one $n$ with $\gamma_n<\alpha\min(1,\sigma)$. For each fixed $N$ the dilated $V$ has transport and nonlocal terms scaled by the same $N^{\sigma-\gamma_n}$. The anchor bound gives uniform growth $C'\langle Z\rangle^{\gamma_n}$ by homogeneity. The guide construction in [T] §4 applies to this continuous function through both endpoints. Multiplying the Poisson intensity and the finite nonlinear remainder by $c=2-\sigma>0$ preserves the contraction and continuation bounds at fixed $e$. The resulting smooth-in-phase, once time differentiable $w_e$ has an even multiplier in $[c,cR]$ at every mark. The polynomial comparison barriers still work upon including $c$ in the integral bounds. Their growth constants are independent of $N,e$.

I checked the comparison directly, because [T]'s earlier argument uses differentiable approximants on both sides. Suppose there is positive excess on a compact subset of $t<1$. Choose a small fixed $\delta$ preserving this excess on the diagonal. Use the increasing barrier of power $q\in(\gamma_n,\min(1,\sigma))$ plus $\delta/(1-t)$. It satisfies
$$
 T\Psi\ge\delta+\tfrac{cR}{2}\int|\Delta_w\Psi|J_\sigma(dw).
$$
The growth bounds and the squared penalty confine maximizing pairs to a common compact set away from time one for $k\ge1$. Replacing $Z'$ by $Z$ gives $k|Z-Z'|^2/2\le V(t,Z)-V(t,Z')$. First the separation tends uniformly to zero, then the penalized square tends uniformly to zero by continuity on that compact set. Fix large $k$, then take $e$ small. Local guide convergence and initial equality exclude time zero and force the lower operator. For the reversed excess the guide gap exceeds $e$, so the original upper operator becomes the lower one after negation.

At the maximum, freezing $Z$ and allowing the common time to vary gives exactly the lower test in [F] for $V$. It has the stated derivatives and contact at all primed velocities, so radius $e$ is legitimate. The unprimed spatial gradient of $w_e-\Psi$ equals $k(x-x')$. Hence the primed transport of the test is $T(w_e-\Psi)-k(v-v')\cdot(x-x')$. On the inner ball the primed lower integrand is $-Rk|w|^2$ and the unprimed baseline increment is at most $\Delta_w\Psi+k|w|^2$. The remaining cost after paying for the barrier is $O(ke^{2-\sigma})$. On the outer region simultaneous shifts and monotonicity of $y^+-Ry^-$ leave at most the barrier cost and $O(e^{1+\sigma}e^{-\sigma})$. This proves the asserted contradiction by first fixing $k$ and then decreasing $e$ at fixed $\sigma$. No comparison at the time-one trace or uniform convergence rate in $N$ is needed.

Freeze the realized kernel before applying the velocity cutoff $\chi$. On $Q$ the transport is unchanged and the new source is the original operator on $(1-\chi)w_e$. Only marks of length greater than one contribute. The stated bound is finite because $\gamma_n<\sigma$. This furnishes actual bounded classical data on $D$ with uniform norms, including the full receiving tail. For each $N$ passing the estimate to any two points of the open core uses only local convergence. Fixed strictly negative-time points map there for large $N$ with Euclidean separation $O(N^{-\min(1,\sigma)})$. Undoing the amplitude forces equal values, and continuity then contradicts the cap anchors.

## The auxiliary endpoint and the finite tests

At $\sigma=2$ the angular supremum has matrices $\frac12\int k(\omega)\omega\omega^\top d\omega$ in $[lI,RlI]$, $l=|\mathbb S^{d-1}|/(2d)$. Upper contacts give $Tp\le P^+$ and lower contacts give $Tp\ge P^-$. Reflecting time and position changes the latter to $Tp+P^-\le0$ as in [U]. On the boxes of [U] with fixed positive starting time the kinetic distance to zero is $O(1+r)$, including the correction $tv/2$. The Liouville exponent there is positive for each fixed pair of matrix bounds. Some $\gamma_n$ is strictly smaller, and the continuous cap trace precludes an exceptional anchor. Only an auxiliary test has been imposed at this endpoint.

I also checked the following potential failures of the finite search.

* The elementary sample bounds extend to the half-space by uniform continuity on each compact box. The anchor inequalities determine the value at an irrational anchor by density. Differential exclusions conditional on these bounds are sound because every true obstruction satisfies the bounds.
* A failure persists on shrinking the patch radius. Strictification changes the operator by at most a constant times the quadratic coefficient. A smaller closed rational box about the contact gives a uniform strict differential margin, and strict contact gives a positive gap against the compact outer portion. Polynomial approximation of the indicated derivatives controls both margins. Conversely the gap forces an interior maximizer and an additive constant turns the polynomial into a test.
* For fixed $n$, $2a-\gamma_n>0$ gives the stated uniform tail by $|\Delta_wu|\le2C|w|^{\gamma_n}$. The Taylor error in the inner integral is bounded by
$$
 BC_p|\mathbb S^{d-1}|\,\frac{2-\sigma}{2(3-\sigma)}
 \epsilon^{3-\sigma}\le BC_p|\mathbb S^{d-1}|\epsilon .
$$
  The leading factor $\epsilon^{2-\sigma}/2$ extends continuously to $1/2$ for fixed positive $\epsilon$. On the fixed annuli the normalized weights tend to zero at order two. This order of choices avoids any uniform smallness assumption on $\epsilon^{2-\sigma}$. The shell conversion for angular integration has factor $d/(2^d-1)$ also in dimension one. A crude bound $|\mathbb S^{d-1}|\le d2^d$ from the containing cube suffices for boundary errors before refining volume enclosures.
* For each strict violation only finitely many grid samples are needed after choosing the cutoffs. The common kinetic modulus controls errors throughout cells even with varying order, since the powers on each fixed test range over compact positive intervals. Narrowing these sample and parameter intervals and refining rational arithmetic eventually certifies the margins. No uniform mesh over all $n$ is needed.
* The surviving product is closed and compact. Projecting it yields exactly the bad pairs. Every other point has a relative rational neighborhood with closure disjoint from this projection. Compactness supplies a finite cylinder cover over that closure, and a finite grid certifies it by the Lebesgue number property after projecting to the coordinates used. Relative openness works for $B=1$ and for a real ratio supplied by arbitrarily fine, even nonnested, enclosures. Subtractions already proved remain valid. Nested compactness yields the two directed limits and eventual emptiness, also after restricting to a closed rational order interval.

The result certifies validity and gives one-sided endpoint limits. It supplies neither a rate for endpoint error nor a finite certificate of failure from mere survival at a given stage.
