# SC-FOA30-A1 — Review of opposite killed marks paid by the original fold reserve

**18 November 2026. Reviewer:** `/root/repository_identity`.

**Publication source reviewed:** FOA30 v2, `2ff2424b48115c83ef0f917dedf5d7163c2fe6d8`, intended path `research/2026-11-18-afternoon-continuation/notes/communication_fold_reserve_absorbs_opposite_killed_marks.md`.

**Verdict:** no gap found in the stated same-law absorption. This review checks the stronger original reserve and all receiver/tail qualifications. It does not establish the missing full frozen DFG comparison.

## 1. Source reserve and normalization

I read RHI28 `7b8cb6108da54d0dbe763823c233e2c02f381f58`, DFB28 `7597a8e7aba8a05a98f00ea3113374b22d27cd9e`, and the relevant AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c` formulas. RHI1 and DFB15 retain
\[
 dK\ge \frac{\lambda}{4}
 \left(\int|\delta_w^2W|\nu(dw)+\int R_w\nu(dw)\right)dt
\]
for the **specific original CPB fold selector**. It is not a reserve for an arbitrary even row. The actual multiplier is bounded above by \(q_{\max}=\Lambda+\lambda/2\).

At a lower live sender \(H=W<g\), the single-mark fold remainder is
\[
 r(w)=W'-\min(W',1-W')=(2W'-1)_+.
\]
Consequently \(r(w)\ge1-2g\) on an opposite receipt \(W'>1-g\).
The paired remainder is exactly \(R_w=r(w)+r(-w)\), and
\[
 \int r(w)\nu(dw)=\tfrac12\int R_w\nu(dw).
\]
The factor \(1/2\) in FOA30 (11)--(12) is therefore correct. The upper-color calculation is the exact reflection.

## 2. True receiving height and native sign

The DRE30 complete killed mark is
\[
 bG\tau(H)\left(\frac{m(H'-H)}{g-H}-1\right).
\]
Its negative part is bounded by
\[
 bG[-\tau_H(H)]\left[\frac{g-H}{m}+(H-H')_+\right].
\]
The sending fence gives \(H\ge-\eta_\alpha\), and the **folded actual receiver** obeys \(H'\ge-O(t,z')\). Hence the bracket is at most
\[
 \frac{g+\eta_\alpha}{m}+g+O(t,z').
\]
No raw own-height substitution, clipped receiving height, or omission of a killing jump occurs. The receiving observation kernel \(G'\) cancels algebraically with the true removal before an estimate is made. Therefore an unbounded nonnegative held coefficient \(b(y)\) is harmless at this pointwise comparison.

## 3. Moderate marks and the full far tail

On the fixed polynomial sending fence, the AHB deterministic range estimate gives
\(\eta_\alpha=O(\alpha[1+\log(1/\alpha)])\).
For \(L_\alpha=e^{b_0/\alpha}\), all moderate receivers satisfy
\(O(t,z')\le\delta\) after choosing the fixed \(b_0\) small and then \(\alpha\) small. The constants from the fixed phase strip and gauge are absorbed in that choice; the polynomial sending radius is negligible.

The opposite-mark intensity bound from Section 1 then makes the negative moderate current an arbitrarily small fraction of
\[
 bG[-\tau_H]\frac{\lambda}{4}\int R_w\nu(dw).
\]
The choices are in a valid order: prescribed absorption fraction, then \(\delta\), then \(b_0\), then \(\alpha\). Only \(m\ge2\) is needed for this fraction; no uniform upper bound on \(m\) is hidden.

For \(\alpha<\sigma/2\),
\[
 \int_{L_\alpha}^{\infty}
 \alpha(1+\log r)r^{\alpha-1-\sigma}\,dr
 =
 \alpha L_\alpha^{\alpha-\sigma}
 \left[\frac{1+\log L_\alpha}{\sigma-\alpha}
       +\frac1{(\sigma-\alpha)^2}\right].
\]
This and the constant part of the tail are \(O(e^{-c/\alpha})\). The estimate is over the full original mark tail and uses only the upper multiplier. It is an ordinary **sender source coefficient**, multiplying \(bG[-\tau_H]\), and is not a receiving-posterior estimate.

DFB's precise prelimit input gives approximation on the whole \(2R_j\) phase box and a global bound \(M_j\lesssim R_j^\alpha\). Thus the remaining true tail contributes \(O(R_j^{\alpha-\sigma})\) to the same source coefficient at fixed \(\alpha\). The v2 formula correctly writes this as
\[
 e_{\alpha,j}\,bG[-\tau_H]\,dt,\qquad e_{\alpha,j}\to0,
\]
rather than an unweighted error allegedly uniform for arbitrary \(b\). An integrated vanishing conclusion must use an aggregate source-gradient estimate in the declared order of limits. This is exactly the clarification requested during this audit.

## 4. Scope

The lemma pays the negative part of **actual opposite-color killed marks** with the same original fold clock, up to the stated exponentially small source. Gray crossings are already favorable by DRE30.

It does not pay phase-fence deaths, extra clock-gate deaths, continuous deaths, initial population atoms, or the separately missing physical frozen incoming gain. In particular the true receiving expression \(G'\tau(H')\) cannot be replaced by \(G'\tau(H)\). No conclusion about the unrestricted Hölder target follows from FOA30 alone.
