# Independent audit of the terminal bit and the three-order example

**Verdict for the terminal bit — NO_GAP_FOUND.**

**Verdict for the three-order proposition — NO_GAP_FOUND.**

I recomputed each blob identifier from its bytes. The 1,508 bytes from the opening target marker through the closing marker in the checkpoint agree exactly with the corresponding section of the launch message.

| File | Blob | Scope |
| --- | --- | --- |
| `research/2026-12-13-shape/proof/bit.md` | `c61081c6a306fd90ae799bf2ff55e8a850d51cb9` | Entire proof |
| `research/2026-12-13-shape/notes/interpolation.md` | `0af7721a0114b4637caee7c869fb1e6ea022bdab` | Entire proposition and final variant |
| `research/2026-12-13-characterization/proof/overlap.tex` | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` | O, read throughout, checked the inputs from §§1–2, use Theorem 1 for the PDE equivalence |
| `checkpoint.md` | `b9934cda39b2cc2ed593e54d12230708f81da6eb` | Problem and scope |
| `work/gates/launch_message.txt` | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` | Marked target |

O uses the classical kinetic equation with the full velocity exterior, increment symmetry at each sender, essential data bounds and Euclidean interior Hölder norm of the target. The experiments here use O's sign $\dot X=V$ and its shared rule. The terminal overlap $P$ concerns **phase at time two**. Goodness is equivalent to $P>0$ by O. The overlap $A$ for time and position has the same positivity criterion, but its numerical value need not equal $P$. Both new arguments concern the terminal formulation. I took the previously established small-contrast estimates in the checkpoint as given when interpreting the range of the obstruction.

## Common probabilistic checks

For $Y_t=X_t^1+(T-t)V_t^1$, integration by parts leaves just $(T-t)dV_t^1$. Thus even when the velocity has no first moment, the scalar jump formula on $e^{ihnY}$ is available. The small-mark remainder is bounded by $C(hnT)^2|w|^2$ and the large-mark difference by two. Both are integrable on their respective regions for $0<\sigma<2$. Evenness of the row at the current pre-state suffices to eliminate the odd part. The background real multiplier is
$$
 -|h|^\sigma \lambda c_\sigma n^\sigma (T-t)^\sigma
 = |h|^\sigma q'(t).
$$
For an excess bounded by $\lambda\delta$, the corresponding forcing has absolute value at most $\delta |h|^\sigma |q'|$. Integrating against the scalar background decay from $r$ to $t$ gives the stronger error $\delta(1-e^{-|h|^\sigma(q(u)-q(t))})$ when conditioning at $u$. This checks both conditional estimates, with $\lambda=1,\delta=\varepsilon$ in the interpolation note. For the terminal replacement multiply by the conjugate starting phase at $v$, take real parts and use the full upper bound. The squared $L^2$ error is at most $2(\Lambda/\lambda)|h|^\sigma q(v)$. Future decisions can depend on the state.

O's approximation of an annular rule uses the sum of the two marginal occupation measures times the finite mark measure. Common drivers bound mismatch of entire trajectories by the integrated acceptance error times the proposal prefactor. This controls even discontinuous payoffs. For fractional dyadic rules randomization on reflected cells is accurate for each marginal until a repeated time slice, of probability $O(\rho^2T\Delta)$ at fixed rate $\rho$ and mesh $\Delta$. Only linearity of the signed difference in the two marginal laws is used. A deterministic realization gives at least the average for that sign, and one can choose the sign first in the absolute case. This step imposes no regularity on the terminal set or uniform bound on rates across the successive constructions.

## Universal terminal bit

1. Every $n_l$ is integral and the last-occurrence definition gives a periodic Borel set, including a convention for infinitely many occurrences. The next interval starts at $T-n_l^{-2}>T-n_l^{-1}$, so the intervals used are ordered and disjoint. For all sufficiently large $l$ they lie inside the horizon. Writing $c=\lambda c_\sigma/(1+\sigma)$ gives
$$
 Q_l=c n_l^{\sigma-(1+\sigma)/l},\qquad r_l=c/n_l.
$$
   The exponent in $Q_l$ eventually exceeds $\sigma/2$. Thus the active band $1\le q_l\le2$ fits. Its time width is of order $n_l^{-\sigma/(1+\sigma)}$ and mark radii are comparable to $n_l^{-1/(1+\sigma)}$. At order $\sigma'$ the proposal cost on that band is bounded by a constant times $n_l^{(\sigma'-\sigma)/(1+\sigma)}$. Each actual implementation uses only finitely many bands, on an annulus separated from zero.

2. The active drift of the cosine from excess alone equals $\delta |q'|p_\sigma(-C)_+$ by scaling the full $d$-dimensional marked shell. Its coefficient is strictly positive for every permitted tuple. For $1\le q\le2$ the first and second conditional modes are bounded by $b=e^{-Q_l+2}+\delta$. The pointwise inequality for the negative part therefore gives $(1-b)/4-b/2=1/4-3b/4$ as a lower bound. Since $\delta\le1/8$ this exceeds $1/8$ for large $l$. The attenuation from a time with $q=z$ to $v_l$ is $e^{-z+r_l}$, so the integrated gain is bounded below by a fixed positive constant after subtracting $e^{-Q_l+r_l}$. With no excess the absolute conditional mean is at most that exponential.

3. Centering the samples at their respective interval starts produces orthogonal differences regardless of any intervening controls. For $j^5$ samples the $L^2$ error in the mean is at most $2j^{-5/2}$. The additional terminal error is bounded by the largest $C\sqrt{r_l}$ in the group using the triangle inequality. This and the inactive conditional means decay faster than every power of $1/j$. Once $1/j$ is less than half the active lower bound, the miss probability in an active group is $O(j^{-5})$. In an inactive group the false alarm probability is $O(j^{-3})$. The sum over all later inactive groups is $O(j^{-2})$. This addresses the infinitely many future tests in the definition of the bit.

4. For any original terminal decision set, regularity under the sum of the two laws gives one smooth compact $f$ with the asserted error for both. At the first interval start $a_j$ all four processes can share the same state. They have no fixed-time jump there. For either old or new continuation and $\tau=T-a_j$, the bound from O is $C\tau r^{-\sigma}$ on a velocity oscillation larger than $r$ relative to the shared state. The position change is at most $\tau\sup |V|$, which tends to zero in probability by tightness uniformly in the changing annuli. The same bounds cover left limits. The fixed mask is uniformly continuous, so, outside probability $8\alpha+o_j(1)$, the threshold decision remains equal to the original terminal bit. This argument controls the path of the **new** rule on which the threshold is tested.

5. Coupling the reference paths by the same proposals makes the path with constant threshold decision coincide with the appropriate reference by induction at each proposal time. The reference error bounds are unconditional. A union bound suffices even though the selected reference depends on the path. The even group erases every earlier last occurrence when the bit is zero, and the next odd group writes one. This construction uses pre-state only and the same measurable rule from both launches. The signed difference loses at most $16\alpha+o_j(1)$. For two probabilities the supremum of the signed difference over sets is half the variation norm, so taking the two limits and then the supremum proves the identity with the right orientation and normalization. The upper bound follows for each rule singly.

## Three-order example

1. For $F_{q_n(t)}$ the derivative of each exponential factor cancels the corresponding background drift. Pairing the extra increments gives a factor $1-\cos y$ times the stated bracket, since $(1-\cos 2y)/(1-\cos y)=2(1+\cos y)$ off the zero set. Integration over the other coordinates gives a multiple of $|y|^{-1-\sigma}dy$, normalized after multiplication by $1-\cos y$. In dimension one this is direct. The pointwise maximizing sign is even in the full increment. Truncating it costs arbitrarily little for each fixed frequency by domination with $C\min(n^2T^2|w|^2,1)$. A finite collection of truncations fits a common annulus.

2. The Lipschitz bound on the positive-part integrand is at most $(1+8a)e^{-r}$ in the circle variable. Parseval for its averaged weak derivative and Cauchy–Schwarz give absolute summability of the nonconstant modes with this scale. Conditional mixing then costs at most
$$
 C\varepsilon\int_q^Q e^{-r}(e^{-Q+r}+\varepsilon)\,dr
 \le C\varepsilon Q e^{-Q}+C\varepsilon^2.
$$
   The initial term is bounded by $(1+a)e^{-Q}$. The omitted Haar integrals from $0$ to $q$ and from $Q$ to infinity in the lower bound cost $C\varepsilon(q+e^{-Q})$. These account for all errors in (2). The conditional estimate is uniform in the launch state, prehistory and allowed continuation.

3. For small $z$ the two zeroes of $-\cos x-z\cos2x$ stay simple and all remaining arcs away from them preserve sign. The derivative at zero of the circle mean of its positive part vanishes. Boundary motion contributes $2/(2\pi)$ to the second derivative. The cubic remainder is uniform for $|z|\le4a$ at small $a$. Weighting the squared perturbation with $e^{-r}$ integrates to $1/(2\cdot2^\sigma-1)$. Independently expanding gives
$$
 (1-\cos y)M^2=-(1-\cos y)+2(1-\cos 2y)+(1-\cos 3y).
$$
   The normalized moment is consequently $-1+2\cdot2^\sigma+3^\sigma$. The second-order coefficient in (3) follows. The derivative of $3^\sigma/(2^{1+\sigma}-1)$ has sign $2^{1+\sigma}\log(3/2)-\log3$, with unique root $0.43803265928\ldots$. The two outer orders are fixed before taking $a$ small, ensuring a strictly positive gap $\Delta$. Then $\varepsilon$ can be fixed sufficiently small before taking $N\to\infty$.

4. For each start time less than $T$, increasing the next frequency sends all three initial $Q$ values to infinity. Taking its end time close to $T$ then makes all three final $q$ values small. Shared endpoints can be assigned to either interval since deterministic times carry zero jump probability. Four errors of size at most $\eta/16$ suffice for the active lower bound. The two relevant conditional mean bounds are separated from the smooth cutoff thresholds by at least $\eta/12$. The inactive mean is also below the lower threshold. At fixed $\eta>0$, the $O(N^{-1/2})$ centered average and $O(N^{-2})$ terminal replacement imply vanishing errors in all decisions by Chebyshev. No independence of the two groups is needed.

5. The near-optimal phase masks are fixed before shortening the terminal interval. For each such smooth compact mask both the transport and the paired generator are uniformly bounded in the rule, so comparing expectations at the two ends of the short interval costs $O_f(\tau)$. The convex weights in the combined mask sum to at most one. Missing weight on the desired component is at most $1-A_i+A_{4-i}$, which controls the absolute deviation since all mask values lie in $[0,1]$. At the middle order the entire mask is bounded by $A_1+A_3$. These estimates give the claimed diagonal sequence. Nonzero translation cannot preserve a probability law on Euclidean space, so both outer optima are positive under the background alone.

## Scope and minor clarifications

For the optional position-only variant at the end of the note, the phase-mask transport bound in §3 requires a small adjustment. For $f=f(x)$, $v\cdot\nabla f$ can be unbounded. Instead, uniformly in the rules and the two starts, for fixed $r>0$,
$$
 \Pr(|X_T-X_{T-\tau}|>r)
 \le \Pr(\sup_{t\le T}|V_t|>r/\tau)
 \le CT(\tau/r)^\sigma
$$
by O and the zero initial velocities. Uniform continuity of $f$ gives vanishing error, which suffices. In fact regular approximation of the universal bit under each pair of laws also identifies the smooth position-only optimum with the phase optimum at positive contrast.

The interpolation obstruction concerns an arbitrarily prescribed sequence of common near optimizers. The universal bit supplies a particular fixed Borel test by a different construction. These conclusions coexist. The obstruction does not rule out special choices, address the case of outer optima equal to one, or settle connectedness. Neither argument requires a classical solution with a discontinuous prescribed terminal trace. This is a written mathematical audit, without formal verification.
