# COM-JFT30-A1 — Independent audit of smooth velocity-hyperplane exclusion

**Date:** 18 November 2026. **Auditor:** communication branch.  
**Frozen source:** JFT30 v1, `scalar_smooth_velocity_hyperplanes_native_flat_jets_and_escape.md`, Git blob `21e02dd6e70087f3551843d2dbf58c15eef0dfa2`.  
**Verdict:** **NO_GAP_FOUND** in the stated auxiliary theorem. This verdict does not establish the unrestricted Hölder target.

## 1. Audited statement

For the original conservative kinetic law with predictable even jump density
\[
 \lambda |w|^{-d-\sigma}\le q_t(w)|w|^{-d-\sigma}
 \le\Lambda |w|^{-d-\sigma},
\]
no continuous velocity martingale part, and zero drift in the stated symmetric truncation convention, every prescribed local \(C^m\) moving velocity hyperplane has zero ordinary-time occupation. Here
\[
 m=\lceil1/\sigma\rceil\quad(0<\sigma<1),\qquad
 m=1\quad(1\le\sigma<2).
\]
The normal is normalized, and all derivative bounds are local after restricting the base to a compact set and the sending velocity to a bounded set.

## 2. Material-jet step

For \(\sigma<1\), the upper bound makes the sum of small-jump magnitudes integrable on a finite time interval. There are only finitely many larger marks almost surely. Under the expressly assumed absence of an additional continuous drift, evenness identifies the velocity with its pure-jump bounded-variation sum. Its ordinary derivative therefore vanishes almost everywhere.

Writing \(F=n\cdot v-c\) and \(G_j=T_v^jF\), local smoothness gives locally bounded-variation compositions \(G_j(t,X_t,V_t)\). For every \(j\le m-2\), their ordinary derivatives equal \(G_{j+1}(t,X_t,V_t)\) almost everywhere. The zero-set derivative lemma applies to each of these compositions: at almost every point where a BV function is zero, its existing derivative is zero. Finite induction thus gives all jets \(G_0,\ldots,G_{m-1}=0\) on the original graph occupation, up to an ordinary-time null set. This is the exact order needed for an \(O(h^m)\) old-flight error.

The predictable sending indicator explicitly requires all these jets to vanish. Its ordinary-time mass equals the original graph occupation. Consequently no unproved trace passage from an ordinary-time identity to selected marks is used.

## 3. Conditional future and geometry

The post-mark maximal estimate is valid for the original future because the upper row bound is uniform and predictable. Splitting at a fixed multiple of the marked radius gives a large-mark count of order \(\Lambda h r^{-\sigma}\) and a small-mark martingale bracket of order \(\Lambda h r^{2-\sigma}\). Symmetry removes the truncation drift. Conditioning after each real mark, before applying any compensator identity, is legitimate.

At a jet-flat cone sender, the old straight flight satisfies \(|F|\le C h^m\). The actual new flight differs spatially by at most \(9rh/8\), and the normal varies by \(O(h)\). Hence the source inequality
\[
 |F(t+u,X_{t+u},V_{t+u})|
 \ge r/2-r/8-C(u^m+ru)
\]
holds, also with the left velocity. Since \(m\sigma\ge1\), a fixed sufficiently small \(\varepsilon\) makes \(h(r)=\varepsilon r^\sigma\) yield a lower bound \(r/4\) for every \(0<u\le h(r)\). The compact base localization provides both the spatial neighborhood and terminal-time buffer for the complete interval.

## 4. Packing, compensation, and conclusion

A later eligible sender cannot occur during any successful interval: the same actual left-velocity graph value would have to be both zero and at least \(r/4\). This excludes overlap across different mark scales, not only within an annulus.

For each finite annulus, remove the future success indicator by its conditional probability lower bound at the actual mark. Only then apply predictable compensation. The cone has a fixed positive angular fraction and the lower row bound gives
\[
 H\ge \frac34\lambda\kappa_d\,a_{K,M}
       \int_a^R \varepsilon r^\sigma r^{-1-\sigma}\,dr
   =\frac34\lambda\kappa_d\varepsilon\,a_{K,M}\log(R/a).
\]
Letting \(a\downarrow0\) proves zero localized occupation. Compact and velocity exhaustion, then a countable union of graph equations, give the source theorem.

Every use of the actual law, future clock, horizon, and receiving left limit is preserved. In particular, no coadapted joining or frozen continuation is inserted.

## 5. Scope retained

The theorem excludes prescribed \(C^m\) plane fields and any countable family of them. It gives no smooth parametrization of an arbitrary measurable affine conditional support. Ordinary Lusin continuity is insufficient to supply the jet hypotheses. The source accurately states this missing premise, and its conclusion is an auxiliary source-level obstruction rather than projected absolute continuity or the desired Hölder estimate.
