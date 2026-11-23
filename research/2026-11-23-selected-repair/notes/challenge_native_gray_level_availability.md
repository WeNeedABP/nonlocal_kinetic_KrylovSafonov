# Native gray levels occur in a bounded phase region

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **NGL37**.
Status: **checked deterministic consequence of the exact native inputs; independent audit requested**. No actual occupation lower bound or adverse-current claim is made.

## 1. The question tested

The rare-birth diagnostic RBD37 uses own heights of size `L=H/R` on a population of mass `~1/L`. One possible way to exclude such a configuration in the native problem would be a pointwise upper estimate making the gray height grow only logarithmically with phase distance, followed by the actual stable process's positive phase moments.

That inference is unavailable. The logarithmic behaviour of the opposite-anchor **barriers** does not give a logarithmic upper bound for the normalized native **heights**. In fact every sufficiently accurate classical native capped pair has a point where both caps attain H in a fixed bounded phase region at calendar birth, and it has points at every intermediate own-height level between the own entrance and H.

This is a geometric statement about fields, not about how much actual Markov mass reaches those points.

## 2. Exact sources

The complete following sources and matched audits were read:

* ZBU32: `../../2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`, blob `13364903477669cc33c67f721b252a011b191c57`; audit `8cdb95cbcb92dc3cb72bc585b2434829d8358900`.
* NCF35: `../../2026-11-22-rigorous-transfer/notes/challenge_native_cap_uniform_gaussian_fine_face.md`, blob `6e9d78fadc0ca0422e358a267e57f2a5f27a593c`; audit `e86f8b7ccf840c61fc87d7c53d02d7b594bcae86`.

The GCP35 complete cap source `37236ccd745edc8334a58a80269949704ba4821a` and STF source `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43` were also read. Only their declared continuity, normalization and cap formulas enter below.

Use the common normalized phase coordinates with `z_0=0`, `d_0(z_0,z_1)=1`, and

\[
 U(0,z_0)=0,\quad U(0,z_1)=1,
 \quad d_0((x,v),0)=(|v|^8+|x|^{8/(1+\sigma)})^{1/8}.
 \tag{N1}
\]

Both components of `z_1` have Euclidean norm at most one. ZBU's barrier obeys `B_alpha>=exp(-c_0 alpha)`, and its raw exact heights at time zero are

\[
 F_0^{\rm exact}(0,z)=\frac{U(0,z)+B_\alpha(z-z_1)-1}{\alpha},
 \qquad
 F_1^{\rm exact}(0,z)=\frac{B_\alpha(z-z_0)-U(0,z)}{\alpha}.
 \tag{N2}
\]

The classical heights replace U by W_j and add ZBU's nonnegative correction `E_j>=delta_j`, while `|W_j-U|<=delta_j` on the approximation box. All formulas include the literal original receiving fields.

NCF fixes the cap input threshold and plateau as

\[
 K=\frac1{16\alpha},\qquad H=c_\phi K,
 \quad f_i=\phi_K(F_{i,j}+b_{\rm ext}),
 \tag{N3}
\]

where `b_ext>=0`, the cap is the identity on `[0,K/2]`, and it equals H on `[K,infinity)`. The global capped pair has `max(f_0,f_1)=H`.

## 3. A bounded midpoint already lies on the common plateau

Consider the Euclidean line segment `z(theta)=theta z_1`, `0<=theta<=1`. It lies in the fixed box `|x|<=1,|v|<=1`. Continuity and N1 give some `theta_* in (0,1)` with

\[
 U(0,z(\theta_*))=\tfrac12.
 \tag{N4}
\]

At this point both exact heights in N2 are at least

\[
 \frac{e^{-c_0\alpha}-1/2}{\alpha}.
 \tag{N5}
\]

For small alpha, this is much larger than K; for example `exp(-c_0 alpha)>=3/4` gives the lower bound `1/(4alpha)=4K`.

For every sufficiently large classical stage, the whole segment lies in the approximation box. The possible error `-delta_j` in either sign of W_j is cancelled by its own literal `+E_j>=delta_j`. Thus the same lower bound N5 holds for **both classical** heights `F_{i,j}` at this exact point. There is no adverse approximation remainder in this comparison.

Since the exterior barrier is nonnegative, N3 now gives

\[
 f_0(0,z(\theta_*))=f_1(0,z(\theta_*))=H,
 \qquad D(0,z(\theta_*))=H.
 \tag{N6}
\]

The maximizing point may depend on alpha, but its phase region does not. In particular the supremum of D over this fixed bounded region equals H along the native sequence.

## 4. The potentially dangerous level H/R is geometrically available

At the own anchor, ZBU gives

\[
 0\le f_0(0,z_0)\le 2\delta_j/\alpha,
 \tag{N7}
\]

after the legal stage choice and with the exterior barrier zero there. The continuous cap `f_0` takes the value H at N6. Therefore, for every level

\[
 2\delta_j/\alpha<L<H,
\]

there is a point on the same bounded segment where `f_0=L`. Because `f_0<H`, the complementary cap is exactly H at that point, and hence D=L.

For `L=H/R` with R large, the classical stage can be chosen after H,R so that its own entrance in N7 lies below L. Such points then exist at precisely the scale used by the rare-sector diagnostic. If `L<K/2`, the identity part of the cap also implies `F_{0,j}+b_ext=L` there. None of this asserts that an actual path reaches the point with a prescribed probability.

## 5. The exact failed upper-bound inference

On bounded phase sets, the smooth opposite-anchor barrier has `B_alpha-1=O(alpha)`. Substitution into N2 gives schematically

\[
 F_0^{\rm exact}=U/\alpha+O(1),\qquad
 F_1^{\rm exact}=(1-U)/\alpha+O(1),
 \tag{N8}
\]

at birth. The native field U is not itself `O(alpha)` throughout that region. N4 supplies a fixed middle value. Thus one cannot replace N8 by a uniform logarithmic growth estimate for `min(F_0,F_1)`, and capping does not fix this: N6 is a common plateau of height `H~alpha^(-1)`.

Consequently positive moments of phase distance, by themselves, give no exponential tail in D. The event `D>=L` need not imply a remote phase excursion. The native logarithmic estimate in NCF is instead a **lower bound for the sum of opposite low heights in terms of small source separation**. It is not an upper bound for an individual gray height in terms of distance from the anchors.

## 6. What remains a genuine history question

The actual pooled law starts only at the two own-zero anchors, so the presence of N6 does not put initial probability on the common plateau. PGC's expectation and stopped-action budgets still control the mass that can arrive there. The pointwise availability of level L does not prove the sharpness of its `1/L` probability bound on an actual native law.

Likewise, a line segment in phase space is not a physical trajectory: its spatial component cannot be traversed by an instantaneous velocity mark. A useful improvement must exploit the actual velocity receiver geometry, transport chronology, original source relation or selected observer current. The barrier's mild spatial growth alone is insufficient. This observation neither embeds RBD37 into the native problem nor refutes the intended selected-history estimate.
