# Independent audit of genuine jump escape and Dini packing

**Audit identifier:** COM-JEP30-A2, 18 November 2026.

**Frozen subject:** JEP30 v2, “Genuine jump escape, interval packing, and a Dini graph exclusion,” Git blob **`ee2cc5575d57d705d54e0a8999ab05e560e390d3`**, at `research/2026-11-18-afternoon-continuation/notes/scalar_native_jump_escape_packing_and_dini_graph_exclusion.md`.

**Verdict:** **NO_GAP_FOUND** in the stated scalar and all-dimensional actual-law theorems, their neighborhood refinements, or their critical and logarithmic modulus consequences. The material-modulus hypothesis is essential to the proof and has not been established for the arbitrary measurable MSR/PSH singular graph. No unrestricted absolute-continuity or Hölder conclusion is audited.

The complete frozen v1 proof and the complete frozen v2 proof, including the all-dimensional extension, were fetched and independently reconstructed. The earlier scalar audit is preserved as blob `0e0a5d0397234e3e9607bdab9d4a52cfa7363a80`; this version adds the extension audit and records the horizon wording correction. The companion MSR30 v2, blob `c73d1479cb398b7fe8df555833008096a61c56a4`, and its root audit, blob `32ad1c77041774aabe38559adc0d0198ebae6c36`, were also read to check the intended source interface. No numerical or formal verification is claimed.

## 1. Exact actual-law hypotheses

The law has continuous kinetic position `X'=V`, càdlàg velocity, no continuous velocity martingale characteristic, zero symmetric-truncation drift, and the full predictable even stable compensator with fixed positive lower and upper bounds. The graph set `K` is compact in the **interior** of the deterministic time horizon. The entire occupation restricted to `K` is supported on the one Borel velocity graph `v=b(t,x)`.

The conclusion does not require `K` itself to be Lebesgue-null. When applying MSR, one must first choose a carrier of the singular projected measure on which the full restricted occupation has the monokinetic form. One must not select an arbitrary compact subset of spacetime and silently discard an additional absolutely continuous occupation there. A Lebesgue-null singular carrier gives the required interpretation.

The horizon margin in JEP2.3 ensures that every escape interval starting in `K` lies in `[0,H]`. All events and comparisons below retain the physical clock.

## 2. Post-mark conditional quietness is legitimate

For a bounded stopping time `T`, a positive `F_T`-measurable radius `r`, and a duration `ell` known at `T`, the ordinary stable maximal estimate can be proved conditionally. Split marks at a fixed multiple of `r`, pay the finite outer intensity, and apply conditional Doob to the compensated inner martingale.

Evenness removes the finite-annulus drift for every truncation scale. The inner quadratic-variation bound is proportional to `ell r^{2-sigma}`; the outer count is proportional to `ell r^{-sigma}`. Thus

\[
 P\{\sup_{u\le\ell}|V_{T+u}-V_T|>r/8\mid{\cal F}_T\}
 \le C_\sigma\Lambda\,\ell r^{-\sigma}.
\]

The proof requires no first velocity moment. At an actual mark, its size and hence `h(|Delta V_T|)` are known at `T`. Choosing the structural `c_0` small enough therefore gives the conditional success probability `3/4`.

Version 2 explicitly restricts the post-mark statement to real jumps **from `K`** (or, equivalently for the estimate itself, any jump satisfying `h(r)<=H-T`). This incorporates the wording clarification raised during the v1 audit. The declared horizon buffer supplies the needed duration at every actual use.

The future quiet event is not predictable. The proof never inserts it directly into a predictable compensator. It first uses its conditional probability after the genuine marked history, which is the correct operation.

## 3. Upgrade from ordinary occupation to every actual sending mark

The ordinary-time monokinetic identity gives

\[
 E\int_0^H
 1_K(t,X_t)1_{\{V_{t-}\ne b(t,X_t)\}}\,dt=0.
 \tag{1}
\]

Passing from `V_t` to `V_{t-}` is harmless because a càdlàg path has at most countably many nonzero jumps.

The integrand is predictable. In particular `(t,X_t)` is a continuous adapted, hence predictable, map; composing it with a deterministic Borel indicator or with the Borel extension of `b` preserves predictability. No continuity of `b` is required for this step.

On each annulus bounded away from zero, the original mark intensity is finite and bounded above. Compensation applied to the nonnegative exceptional-sender indicator in (1) gives zero expected number of actual marks on that annulus with a sender in `K` off the graph. Countably exhausting the nonzero mark space gives one full-probability event on which

\[
 (T,X_T)\in K,\quad\Delta V_T\ne0
 \quad\Longrightarrow\quad V_{T-}=b(T,X_T)
\]

at every real jump.

This assertion concerns **sending** velocity. It does not claim that the receiving velocity belongs to the occupation graph, which would be an invalid inference.

## 4. The geometric exclusion includes left limits

Take a successful jump from `K` with size `r` and source velocity `v_-=b(T,X_T)`. Throughout its successful interval,

\[
 |V_{T+u}-v_-|\ge7r/8,\qquad
 |X_{T+u}-X_T-v_-u|\le(9/8)ru\le2rh(r).
\]

The same velocity separation holds for `V_{T+u-}`: it is a left limit of velocities in the closed quiet ball around the actual post-mark velocity.

If a later position-time point in that interval belongs to `K`, the material modulus gives

\[
 |b(T+u,X_{T+u})-v_-|\le r/2.
\]

Thus neither its actual velocity nor its left velocity can equal the graph value.

The ordinary-time graph identity then shows that the successful interval has zero ordinary `K`-occupation. More strongly, the all-real-mark sender identity excludes **every later real jump from `K`** inside the interval, of any jump size. This is the step that permits packing across different scales.

Two successful intervals cannot overlap in their interiors: the later starting jump would be a forbidden sender from `K` inside the earlier interval. This argument does not infer the absence of a jump from an ordinary-time null set; it uses the explicit pathwise separation and the separately proved all-mark identity.

The intervals are countable and have positive lengths. Their disjointness gives a pathwise total length at most `H`.

## 5. The order of conditioning and compensation gives the exact constant

For fixed `0<a<=R<=r_0`, the relevant annular jumps can be enumerated as genuine stopping times; their count has finite expectation. The weight

\[
 1_K(T,X_T)1_{\{a\le|\Delta V_T|\le R\}}
                       h(|\Delta V_T|)
\]

is measurable at each marked history. Conditional success probability therefore yields a lower factor `3/4` in the expected sum of successful interval lengths.

Only after the future gate is removed does the argument apply compensation:

\[
 E\sum_T1_Kh(|\Delta V_T|)
             1_{\{a\le|\Delta V_T|\le R\}}
 \ge2\lambda\,\rho(K)
              \int_a^R h(r)r^{-1-\sigma}\,dr.
\]

The factor two is the two scalar mark directions. Combining with `3/4` gives exactly `(3/2)lambda`.

Taking `a downarrow0` uses monotone convergence of nonnegative sums and integrals. No exchange involving a signed infinite quantity occurs. In particular a divergent Dini integral and a positive `rho(K)` would contradict the finite pathwise packing bound.

## 6. The neighborhood refinement is valid

On a successful interval, `|V|<=M+2` because `|b|<=M` and `r<=1`. Its position-time points lie within Euclidean distance at most

\[
 (M+3)h_*(R)
\]

of their starting point in `K`. Its ordinary `K`-occupation is zero. Therefore the disjoint union of these intervals has length at most the path's ordinary occupation of

\[
 K^{(M+3)h_*(R)}\setminus K.
\]

Taking expectations and repeating the same compensated lower bound proves JEP6.3, including its numerical constant.

The condition `h(r)<=c_0r^sigma` gives `h_*(R)->0` even when `h` is not monotone. The compactness of `K` and finiteness of `rho` imply

\[
 \rho(K^{(M+3)h_*(R)}\setminus K)\longrightarrow0.
\]

This is a necessary thickness condition when the Dini integral is finite. It does not by itself provide a rate for that neighborhood mass or force it to dominate a divergent expression.

## 7. Critical and logarithmic modulus checks

For the critical kinetic material modulus, the choice `h(r)=cr^sigma` gives the two terms

\[
 Lc^{1/\sigma}r,\qquad
 L(2c)^{1/(1+\sigma)}r.
\]

A fixed sufficiently small `c` satisfies both the quiet-probability condition and the `r/2` graph-modulus condition. The resulting Dini integral is logarithmically infinite.

For the weakened modulus, put

\[
 p=\max\{\sigma a_t,(1+\sigma)a_x\},\qquad
 h(r)=cr^\sigma\ell(r)^{-p}.
\]

The two resulting logarithmic exponents are
`a_t-p/sigma<=0` and `a_x-p/(1+sigma)<=0`. For fixed `c` the ratios
`ell(h(r))/ell(r)` and `ell(2rh(r))/ell(r)` tend to `sigma` and `1+sigma`. Thus one can first choose `c` using structural upper constants and then reduce `r_0` depending on `c`. There is no circular constant choice.

The relevant ordered pairs are sufficiently close for the local modulus when `r_0` is small: `|b|<=M`, the time lag tends to zero, and the material spatial error is at most `2rh(r)`.

Finally,

\[
 \int_0^{r_0}h(r)r^{-1-\sigma}\,dr
 =c\int_0^{r_0}\frac{dr}{r\ell(r)^p}
\]

diverges exactly in the claimed range `p<=1`. The endpoint `p=1` is included. For `p>1` the note correctly retains only the neighborhood constraint.

## 8. All-dimensional affine supports and the bounded-sender cutoff

Section 9 of v2 is also valid under its declared modulus hypothesis.

The graph identity is replaced by

\[
 n(t,X_t)\cdot V_{t-}=c(t,X_t),\qquad |n|=1,
\]

at every real sender from `K`. The proof is the same predictable annular compensation argument, now applied to the Borel scalar violation of the supporting-hyperplane equation. The identity uses the full conditional support on the hyperplane. It does not require bounded velocity moments.

For a fixed sender cutoff `|V_{T-}|<=M`, restrict real marks to

\[
 |n(T,X_T)\cdot w|\ge|w|/2.
\]

This cone is predictable and has the same positive angular measure `kappa_d` at each sender. In polar coordinates its lower weighted intensity is exactly bounded below by

\[
 \lambda\kappa_d\int_a^R h_M(r)r^{-1-\sigma}\,dr.
\]

The source factor is the bounded-velocity occupation `rho_M(K)`. It would be invalid to replace this by the full `rho(K)` before the final exhaustion; the candidate keeps the distinction.

On the genuine successful quiet event, the future velocity, including its left limit, satisfies

\[
 |n(z)\cdot v'-c(z)|\ge3r/8,\qquad |v'|\le M+2.
\]

The actual displacement is within `2rh_M(r)` of the source free characteristic. The modulus `Omega_{K,M}` is defined using every possible source velocity in `H_z cap B_M`, so the **actual** source velocity is an allowed argument. Its weighted plane variation gives

\[
 |(n(z')-n(z))\cdot v'-(c(z')-c(z))|
 \le(M+2)|n(z')-n(z)|+|c(z')-c(z)|
 \le r/4.
\]

Therefore the future velocity remains at least `r/8` away from the future hyperplane equation whenever the future base point is in `K`. This applies even if that future velocity lies outside `B_M`: the modulus tests the source velocity, and its coefficient `M+2` bounds the future one.

Every later real sender from `K` is excluded, not merely a later sender using the same cone or the same size. Thus the successful intervals pack across all directions and scales. Conditional success followed by compensation gives

\[
 \frac34\lambda\kappa_d\,\rho_M(K)
       \int_0^{r_0}h_M(r)r^{-1-\sigma}\,dr\le H.
\]

The neighborhood argument retains the **full** projected occupation on its right side, with the same velocity-based radius `(M+3)h_{M,*}(R)`. This distinction is also correct.

If the Dini condition holds for each finite `M` with possibly different constants and radii, then `rho_M(K)=0` for every such `M`. Monotone convergence in the velocity cutoff gives `rho(K)=0`. No uniform choice in `M` is needed.

The weighted normal/intercept modulus is a genuine additional geometric assumption. Borel selection of an oriented unit normal does not imply continuity of that normal or any such modulus. The stated critical and logarithmic corollaries follow by the same escape-time calculation as in the scalar case, with the threshold `r/4` absorbed into the choice of the structural small constant.

## 9. Audited scope and remaining obligation

JEP30 is a genuine use of the original infinite-activity lower jump intensity. It proves that a compact monokinetic occupation component, or in higher dimension an affine conditional-support component, cannot have the declared material regularity. It avoids both prohibited shortcuts: it neither changes the future law after a selected mark nor identifies a receiving value with an ordinary-time conditional graph.

MSR/PSH supplies a measurable scalar graph or affine supporting hyperplane on singular projected occupation. It does not supply JEP's material modulus, a Dini escape time, or a neighborhood-decay rate strong enough to use the finite-integral refinement. Establishing one of those additional properties on a positive part of every possible singular carrier remains necessary before deducing that the full singular occupation vanishes.
