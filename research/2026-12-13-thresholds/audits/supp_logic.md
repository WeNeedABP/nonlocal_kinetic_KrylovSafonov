# Independent review of finite certification for good orders

**13 December 2026 · Verdict NO_GAP_FOUND**

I reviewed the complete mathematical source of the supplement from scratch, including the equivalence in Lemma 2 and the effectiveness and exhaustiveness assertions in Theorem 1. I found no material gap under the stated interior classical convention and the identified inputs. This is a written AI review. I did not implement the enumeration, obtain numerical certificates, formally verify the proof or conduct external peer review.

## Versions and scope

I computed the following Git blob IDs from the local file bytes. Paths in the table are relative to `research/2026-12-13-thresholds/`.

| File | Git blob |
|---|---|
| `supplement_packet.md` | `991d3b883ffe9e6771d2c778758b38d85ba75d19` |
| `audit_packet.md` | `5b8c1bb7b88ac8f1ce2876213610babd44e9538d` |
| `proof/finite_tests.tex` | `b6e4425c43ebe364db69937837d009013ee55337` |
| [T] `proof/thresholds.tex` | `50b7746bb5cd83f07008a261c2822928fb35a93c` |
| [L] `notes/uniform_zero.md` | `e4df0045c02b4c87aa8b1fbf388376201ff881ff` |
| [U] `notes/nearone_new.md` | `90f7b7ecb58103aae9a898bfe5c0b9bb305315bc` |

The supplement SHA-256 is `4a135ed1b7a646401e27b63c154847db2d6713f79c17c87355009effc68dc8c6`. The [T] SHA-256 is `c77a47721861f4f1bcbdd7812cb7a62958b76284b9f3637e50c1dee098c2262a`. Both match the packets. The marked target in the companion packet, including the two markers, agrees byte for byte with that in the root checkpoint at Git blob `d779c8b0231a980265cfded2359f58b02c23e9ca`. The packet identifies the launch blob as `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. I did not independently fetch the launch file.

I read [T], [L] and [U] and checked the applications here. I used the rescaling, polynomial approximation and classical existence and growth arguments of [T], the proposition of [L] and the anchored local Pucci Liouville result of [U] as inputs. I did not independently reconstruct all the proofs of those papers or their earlier dependencies. In particular this review does not require [C], the full upper band of [U], or an effective numerical value of the Liouville exponent.

## From failure to obstructions

The multiplier form of [T] matches the full velocity integral and pointwise sender-wise increment symmetry of the target. Its normalization uses a positive dilation in time, space and velocity, so goodness transfers to the bounds $2-\sigma,(2-\sigma)R$ at each fixed $0<\sigma<2$. No uniform inverse dilation at $2$ is required. The target uses the Euclidean norm and essential data bounds. The clipping and trimmed inequalities of [T] use Fubini and continuity of interior extremal integrals to allow evaluation at test contacts. This uses the interior classical hypotheses in [T] §3, with no common bounds on individual derivatives and no continuity of the exterior or kernel.

At fixed $s<1$ choose $\sigma_-<\sigma<\sigma_+$ as in [T], with $\sigma_-\ge a$. Each $\gamma_n=a/(8n)$ fits its small-exponent hypotheses. For two distances bounded by $r$, the concatenated time term is at most $2^{1/(2a)}r$, the velocity term at most $2r$, and the unpowered spatial term at most $4r^{1+\sigma}$. Thus the stated $C_0$ works, and $(2C_0)^{\gamma_n}/(1-\gamma_n)\le 4C_0$. The first rescaling of [T] gives compactness on every bounded backward set up to time zero by a diagonal subsequence. The second anchor stays in the specified box because $|t|,|v|\le1$ and $|x-tv/2|\le1$ there. Both the unit distance and the unit gap survive.

At any strict upper contact at negative time the approximating maxima are interior. Local replacement by the test increases the upper extremal because the paired increments increase. An additive constant aligns the values and does not change increments. The test contributes an integrable quadratic bound, while convergence on each fixed annulus is uniform. In [T]'s notation the far-tail cost before the second dilation is at most a constant times $D_j^{-1}L_j^{-\sigma}\le 2L_j^{\gamma_n-\sigma}/S_j$. The intermediate tail past $K$ costs $O(K^{\gamma_n-\sigma})$, and the source tends to zero. This proves the patched inequality after the two limits. Adding then removing a small quadratic covers non-strict contacts. Applying the same argument to the negative function gives the other inequality.

## The auxiliary endpoint and the converse

At $s=1$, maximizing the weighted angular quadratic form gives the displayed local operator. Each matrix lies between $lI$ and $RlI$ with $l=|\mathbb S^{d-1}|/(2d)$ by the integral of $\omega\omega^\top$. The angular upper extremal is bounded above by the full upper Pucci extremal, and the lower one is bounded below by the full lower extremal. Reflecting time and position reverses transport and preserves the velocity Hessian. In particular a lower test after reflection satisfies $Tp+P^-(D_v^2p)\le0$, as required by [U], and both signs apply. On the boxes of radii $r^2,r^3,r$, including after shifting the initial time a fixed amount inside the reflected half-space, the kinetic distance to the origin is $O(1+r)$. The growth exponent eventually lies below the positive exponent in [U] §§2–3. The resulting constancy extends to the cap by continuity, contrary to the unit gap. This needs no equation in the original problem at $s=1$.

For the converse suppose the target holds at the normalized pair with exponent $\alpha$. Take $n$ with $\gamma=\gamma_n<\alpha\min(1,\sigma)$. The dilation to $V$ respects both patched inequalities by changing variables in the two integrals and scaling their common radius. The anchored bound gives $|V|\le C'\langle Z\rangle^\gamma$ uniformly in $N$ since the distance scales by $N$. The smooth guides and the sheared evolution of [T] §4.1 apply with the baseline Poisson intensity and the finite nonlinear term both multiplied by $2-\sigma$. At fixed order this is a positive constant. The allowed multiplier and barrier bounds scale accordingly.

I checked the modification for a continuous limit. The positive phase penalty and barrier with exponent $q>\gamma$ localize both phases independently of $e$ and $k\ge1$. The term $\delta/(1-t)$ keeps time below one. Replacing $Z'$ by $Z$ bounds $k|Z-Z'|^2/2$ by $V(t,Z)-V(t,Z')$. Compact continuity therefore makes this penalty as small as needed at fixed large $k$. For small $e$ the positive gap excludes time zero and activates the lower operator. For the specified lower test at the primed point,

$$
 T'p=T(w_e-\Psi)-k(v-v')\cdot(x-x').
$$

The inequality for $-V$ therefore bounds $T\Psi+k(v-v')\cdot(x-x')$ from above by the difference of the smoothed lower operator on $w_e$ and the patched lower extremal on $V$. On $|w|\le e$ the lower test increment is $-k|w|^2$, and the unprimed increment is at most $\Delta_w\Psi+k|w|^2$. This costs $O(k e^{2-\sigma})$ beyond the barrier. On the complement simultaneous translation cancels the penalty. Monotonicity and the $R$-Lipschitz bound on $y^+-Ry^-$ pay only the barrier and the smoothing cost $O(e^{1+\sigma}e^{-\sigma})$. The resulting inequality is impossible with the fixed choice of $k$ and $e\downarrow0$. Reversing signs activates the upper operator at a negative gap larger than $e$. Thus convergence holds locally through time zero on $t<1$.

The velocity cutoff leaves the transport and small increments unchanged in $Q$. Its exterior error is uniformly bounded because $\gamma<\sigma$ and the uniform polynomial growth estimate applies everywhere. This realizes bounded classical solutions on the original strip with a bounded source, respecting pointwise symmetry and the full principal value. The target estimate passes to every pair in the open core. Two fixed strictly negative-time points pull back into that core with Euclidean separation $O(N^{-\min(1,\sigma)})$. Multiplication by $N^\gamma$ still gives a vanishing gap. Continuity again extends constancy to the cap. Thus for each common parameter pair the existence of an obstruction for every $n$ is equivalent to failure in the allowed order range.

## Effectiveness of the finite tests

1. **Compact coding.** The coordinate bounds can be chosen by rational overestimates of the endpoint powers in each distance term. The possibly enormous $C_0$ is an explicit integer. The common parameter coordinates enforce the same pair for every $n$. On bounded sets the kinetic distance goes to zero for Euclideanly close points, and is continuous also at zero bases uniformly over the allowed exponents. The pairwise constraints on rational samples therefore give unique continuous extensions. Approaching $P_n$ by rational points enforces the prescribed sign and value. Every obstruction gives such a code. Any failed elementary constraint has a strict violation detectable on a sufficiently small relative rational cylinder by interval bounds.

2. **Contact tests.** The strict maximum comparison puts a maximizer inside $Q'$, with a full contact neighborhood in $Q_0$ including its closed velocity ball. Shifting the polynomial by the maximum is harmless. Conversely, decreasing the test radius at an actual failure can only decrease the patched upper operator. A small positive quadratic at the contact gives strict contact while preserving strict differential failure. For fixed sufficiently small rational radius the patched expression is continuous in the sender by local continuity and the uniform tail bound. Rational boxes can surround the contact with the required buffer. Strict contact on the larger compact box gives a positive gap against the complement of the smaller interior. Rational polynomial approximation in the indicated derivatives preserves both margins by the second-difference bound. This also works at order two, where the operator is local.

3. **Conditional cylinders.** The grid estimates using the sample modulus need only hold for codes satisfying all the elementary constraints. If an inconsistent code belongs to one of these open cylinders it cannot represent an obstruction anyway. For a consistent code with a failed differential test, the two strict margins persist within the enclosures for finitely many sample and parameter coordinates. The enumeration need never decide whether a cylinder contains any consistent code. This justifies treating the entire open cylinder as forbidden.

4. **Integral bounds.** At fixed sender the two velocity differences are bounded by $2C|w|^{\gamma_n}$ in sum. The normalized tail past $M$ is thus bounded by the stated expression with exponent $\gamma_n-2a<0$. For the inner ball the Taylor remainder costs at most

   $$
   B C_p |\mathbb S^{d-1}|\frac{2-\sigma}{2(3-\sigma)}\epsilon^{3-\sigma}
   \le B C_p |\mathbb S^{d-1}|\epsilon
   $$

   for $\sigma<2$. The retained angular term has the factor $\epsilon^{2-\sigma}/2$, continuous up to $2$ for fixed positive $\epsilon$. At $2$ this term is exact and the other finite annuli have prefactor zero. The shell conversion follows by integrating $r^{d-1}$ from one to two and includes the two directions in dimension one. Thus no discontinuous test for equality to $2$ is needed.

5. **Finite arithmetic.** At fixed cutoffs the annuli lie away from zero. Grid cells touching their boundaries can be charged to shells of vanishing volume using a computable uniform integrand bound. Rational sample grids can be enlarged to cover all translated velocity cells. The sample modulus bounds the variation on each such cell and tends to zero with its diameter. Grid evaluations bound the two maxima and the differential minimum, including the closed faces of the box complement. All powers at rational interval endpoints admit rational bounds by root bisection, using reciprocals only away from zero. One can first make the tail and Taylor errors small, then the mesh errors, then the finitely many interval and arithmetic errors. The resulting finite data are included in the enumeration. No value or derivative of an unknown function has to be computed.

## Exhaustion, sections and limits

The union of the certified forbidden cylinders is open in the compact product. Its complement consists exactly of obstruction codes by the preceding two implications. The parameter projection of this complement is compact. Each point outside the projection has a relative rational rectangle with closure disjoint from it, including at the boundary $s=1$. The full product above this closure has a finite subcover by forbidden cylinders. Projection to the finitely many used coordinates is enough because all remaining coordinates are unrestricted. After splitting finitely many sign assignments, an open cover of a compact rational box admits a mesh fine enough that every closed cell lies in one member. Containment is a finite rational comparison. This includes degenerate coordinate intervals, in particular $B=R=1$.

The finite-description search specifies the entire proposed proof, including all cutoffs, grids, precisions and coverage data. An inconclusive comparison rejects that description. Hence no finite stage waits on a false claim, and every valid finite proof of the indicated kind eventually appears. The compactness argument supplies existence of such proofs without a bound on their length.

For $R\le B$, [L] gives goodness up to $1/(8192R)$, which covers $a=1/(16384B)$ and all smaller positive orders. For rational $R$ take $B=R$. For real $R$ the input is understood to supply rational enclosures of arbitrarily small width. Choose a fixed rational $B$ strictly larger than an initial upper bound, and test containment of the enclosures intersected with $[1,B]$ in relative open contrast intervals. Successful subtractions are cumulative. Equivalently one may intersect successive enclosures before rechecking old certificates. This needs no equality test at $R=1$ or any rational endpoint. Relative openness ensures eventual certification of each rectangle containing the true ratio.

Subtracting finitely many relative open order intervals leaves a compact finite union with rational endpoints, allowing singletons and the empty set. Every bad order remains and every other point of the starting interval is eventually removed. For nonempty intersection, monotonicity of extrema and compactness place their limits at its extrema. Empty intersection forces a finite empty stage. The same proof after intersection with any closed rational order interval in $(0,1)$ yields the claimed one-sided confirmation of validity. No effective convergence rate, finite certification of failure, connectedness of the bad set or sharp numerical transition follows from this argument.
