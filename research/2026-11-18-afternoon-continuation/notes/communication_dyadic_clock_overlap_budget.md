# A simultaneous dyadic clock-overlap budget for genuine marked records

**DCO30 v1, 18 November 2026.** Auxiliary theorem, proved below and submitted for independent review. This is a necessary condition on the exact sharp-anchor populations, not a resolution of the unrestricted target. It strengthens separate bounds on one selected time aperture to a summable budget over all dyadic apertures, using one coupling that maximizes agreement at every nested resolution simultaneously.

## 1. Genuine records and the exact marginal inputs

Use the exact same-time sharp profile, original own-law martingale realizations and separate nonnegative marginal slacks of MAP29:

- `research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`, blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`;
- the complete small-order proof's fixed-order temporal argument in `research/2026-11-18-morning-continuation/notes/root_all_dimension_small_order_original_holder.md`, blob `4cb588b3b00b872aac4c22cea02941683ebfabaa`, section 1;
- its written reconstruction in the corresponding audit, blob `80966dfc690c4407777ee4ef92d834b16dd43209`.

Fix one structural tuple, write the velocity order as `sigma`, and take a fixed admissible sharp exponent `alpha>0`. Let each original margin be stopped at its own honest marked stopping time at most `H<=1`. Retain any positive submeasure of its actual stopped law. The records have physical time `t`, position `x`, and postvelocity `c`, and keep the **full** characteristic label

\[
                    \ell=(b,c)=(x-tc,c).
\]

Assume retained velocities satisfy `|c|>=4` after the normalized compact anchors. This condition makes both opposite-anchor supports at least one. Denote the resulting record measures by `R_i(dt,dell)`, `i=0,1`. They are subprobabilities and may have arbitrary conditional distributions in time. In particular no density in `(t,b,c)` is assumed.

The exact own-stop budgets and the deterministic free-characteristic comparison give structural constants `C_0,A<infinity` such that

\[
 \int R_i^{\rm slack}\,dR_i\le C_0\alpha H,\qquad
 R_0^{\rm slack}(t_0,z_0)+R_1^{\rm slack}(t_1,z_1)
 \ge [1-(A|t_1-t_0|)^{\alpha/\sigma}]_+
 \quad\hbox{when }\ell_0=\ell_1.                         \tag{1}
\]

These are separate marginal statements. The joining used below is allowed to be noncoadapted. Its construction never replaces either actual stopping law or its future mark compensator. The comparison in (1) is a deterministic property at marginal-almost every own record; the rational-time extension in the cited proof permits using the later selected lag. Constants may depend on the fixed tuple; the proof below uses no small-order restriction.

## 2. The observable clock overlaps

Partition `[0,H]` into half-open dyadic intervals `D_n`, assigning the final endpoint to the final interval. Let

\[
 R_{i,I}(E)=R_i(I\times E),\qquad
 M_n=\sum_{I\in D_n}(R_{0,I}\wedge R_{1,I})(\mathcal L),          \tag{2}
\]

where `L=R^d x R^d` is the full label space and the meet is the common part of two finite positive measures. Thus `M_n` is exactly the maximum mass that can be paired with identical label and with both times in the same level-`n` interval. In particular

\[
                    0\le M_{n+1}\le M_n\le1.
\]

All times in (2) are the actual record times. These quantities can be computed from the original finite record measures, with no hypothetical continuation law.

### Simultaneous maximal agreement lemma

For every finite `N` there is a subcoupling `pi_N` of the two genuine record measures, supported on equal labels, for which

\[
 \pi_N\{t_0,t_1\text{ lie in the same }I\in D_n\}=M_n,
                       \qquad 0\le n\le N.                      \tag{3}
\]

Here a subcoupling has each marginal dominated by the corresponding original record measure; it need not have total mass one.

**Proof.** Use `nu=proj_L(R_0+R_1)` as a dominating label measure, and disintegrate the time measures at `nu`-almost every label. Their total masses need not agree. At each leaf `I` of the finite dyadic tree, couple the minimum of the two masses in `I`; normalized products of the restrictions provide a measurable choice. Leave the residual in that leaf entirely on the color with excess mass. At its parent, match residuals from different children as far as possible. Since each child's residual has only one color, the additional parent matching preserves every previously obtained child agreement. The total mass now matched inside that parent is exactly the minimum of its two original masses. Continue upward to the root. This proves (3) fiber by fiber. All operations are minima, restrictions and normalized products of measurable kernels, so integration over `nu` gives a measurable subcoupling. No infinite-tree limit is required. The upper bound implicit in (2) is immediate by restricting any such subcoupling to one cell. QED.

## 3. A single marginal budget pays the entire clock sum

Choose the smallest integer `n_0>=0` for which

\[
                         AH2^{-n_0}\le\tfrac12,
\]

and put `J=floor(sigma/alpha)`, with the exponent ceiling decreased so `alpha<=sigma/2`. Then

\[
                    \boxed{\displaystyle
                    \sum_{n=n_0}^{n_0+J} M_n\le C C_0\sigma H.}
                                                                  \tag{4}
\]

The numerical `C` is absolute. In particular, at each fixed structural tuple the sum is bounded independently of the sharp exponent and of the number of displayed resolutions.

**Proof.** Construct `pi_N` from (3) with `N=n_0+J`. For a pair with identical label, let `k` be the number of levels in `[n_0,n_0+J]` at which its two times occupy the same cell. Because the partitions are nested, these levels form an initial segment. If `k>=1`, its lag is at most `H2^{-(n_0+k-1)}`, whence

\[
 (A|t_1-t_0|)^{\alpha/\sigma}
                  \le 2^{-k\alpha/\sigma}.
\]

For `0<=k<=J+1` and `alpha<=sigma/2`,

\[
 [1-(A|t_1-t_0|)^{\alpha/\sigma}]_+
                       \ge c\frac\alpha\sigma k,
\]

because `k alpha/sigma<=3/2`. The inequality is also true for `k=0`, and on equal times the left side is one. Integrate against `pi_N`, apply (3), and use the two *separate* upper budgets in (1). Nonnegativity of the slacks makes domination by the original marginals sufficient. Cancel `alpha>0`. QED.

This is stronger than deriving `n M_n<=C` separately for each scale: a decreasing sequence comparable to `1/n` meets those separate bounds but violates (4) when the permitted depth tends to infinity. For an `alpha`-dependent sharp family, the sequence in (4) is also `alpha` dependent; one must not exchange that dependence with an infinite sum.

If, along a sharp sequence `alpha_j->0`, the numbers `M_n(alpha_j)` converge for each fixed `n` after a diagonal subsequence, (4) and finite-sum passage imply

\[
                         \sum_{n=n_0}^\infty M_n^*<\infty.       \tag{5}
\]

This numerical consequence requires no assertion that total variation meets are continuous under weak convergence of record measures.

## 4. What genuine short continuations do provide

For a fixed level `n`, write `h=H2^{-n}`. The level-`n` part of (3) has mass `M_n`. Disintegrate each of its two stopped histories, then extend each history using its **own original conditional future law** to the deterministic right endpoint of their common cell. The two extensions may be conditionally independent. The original conditional maximal estimate gives

\[
 P\{\sup_{0\le r\le h}|V_{t+r}-c|>B h^{1/\sigma}
                       \mid\mathcal F_t\}\le C_1 B^{-\sigma}.
\]

Take `B` structural so the sum of the two failure probabilities is at most one half. On the surviving subcoupling, both velocities at the same physical clock differ by at most `2B h^{1/sigma}`, and both positions lie within `B h^{1+1/sigma}` of the same free point `b+t_end c`. Thus at least `M_n/2` of the paired mass has full kinetic phase distance at most `C_B h^{1/sigma}` at an identical physical time.

For each margin, the first-stop time rounded up to that cell's right endpoint, with fallback `H`, is an honest stopping time. The extended submargin is dominated by this true stopped law by conditional expectation and the tower property. This is the precise general synchronization consequence; it yields phase proximity, not an exact common measure of the two phase laws. In particular one must not condition a proposed future jump rate on the other path's later record.

## 5. Actual obstruction and next mathematical test

The complete clock retaining meet is

\[
                    M_\infty=(R_0\wedge R_1)([0,H]\times\mathcal L)
                           =\lim_{n\to\infty}M_n.               \tag{6}
\]

To justify the equality, use a common dominating joint record measure and conditional expectations of the signed density on the increasing sigma fields generated by the full label and level-`n` time cell. Their union generates the Borel sigma field. The conditional expectations converge in `L^1`; the formula `mu wedge nu=(mu+nu-|mu-nu|)/2` gives (6). This elementary martingale-convergence argument is about densities relative to a fixed finite dominating measure, not an assertion of Lebesgue densities.

A positive lower bound for `M_infinity`, uniform in the sharp family, immediately contradicts (4) as `alpha->0`; this recovers the genuine common-clock route. More generally any uniform lower bounds `M_n>=a_n` with divergent `sum a_n`, on arbitrarily deep fixed initial ranges as the sharp exponent decreases, suffice. For example `M_n>=c/(n+1)` would be enough; a positive limiting meet is not logically necessary.

By contrast the inherited QFS29 estimate gives a lower bound of the type `M_n>=c 2^{-n delta}` after fixing its record experiment. Its dyadic sum is finite and by itself does not discharge this new gate. The mixed-product crossing trace MST29 is a different measure: its lag shell mass cannot be inserted as `M_n` without proving domination by a single subcoupling. Reusing one marginal record at many lag shells would lose exactly the single-budget property used in (4).

**Next executable task:** estimate the coarse common measures in (2) for the actual multi-mark cohorts at all nested physical-time resolutions, using one original experiment independent of the resolution. A logarithmically nonsummable lower bound would close this route even without proving an absolute-continuity theorem for the complete marked record law. The current argument does not establish that lower bound, and it does not refute the original classical target.

## Verification and provenance

The new finite-tree construction, pointwise truncated-clock comparison and the resulting sum were written and self-checked by `/root/communication` during the fixed afternoon window. No numerical experiment or external regularity theorem is used. The inherited sharp-profile realization and marginal barriers are inputs with the precise versions above; this note does not re-prove those complete constructions. An independent review of DCO30 is requested before classifying it as independently checked.
