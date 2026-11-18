# ROOT-FINAL30 — Exact saved selector correction and age-weighted replacement

18 November 2026, closing research-window audit. Reviewer: `/root`.
The exact unrestricted target remains OPEN.

## 1. Exact selector provenance, and the mathematical repair

I reopened the complete authoritative CPB v2, blob
`9c264371414cff9e6206dfe9c9abb6c36147c00d`, including CPB1 and
the full-mark CPB6 coercivity argument. CPB1 fixes

\[
 \psi(a)=a/\sqrt{1+a^2},\qquad
 \varepsilon(t)=\alpha^2/(1+t)^2.
\]

SFI v2 (`2ee67a41ec2b43a6f49b7941942b8e35a7b66b5f`) and VHC v3
(`1c5835786ec57593809b6c46d7502da8fe4a7962`) instead wrote tanh
while claiming the exact saved CPB selector. That identity claim was
incorrect. The old root reviews inherited that provenance error.
Those frozen versions prove a smooth-selector variant; the corrected
current SFI/VHC sources use the actual displayed psi. This note
explicitly supersedes the old reviews' exact-selector wording.

The repair preserves the substantive estimates, for the following
independently checked reasons:

1. The original smooth field and its scalar coefficient do not use
   the selector. Their source-zero equation is unchanged.
2. Psi is odd, bounded by one, and 1-Lipschitz, with
   \(\psi'(a)=(1+a^2)^{-3/2}>0\). Thus selected-row ellipticity,
   increment evenness, generator continuity and all global column
   Lipschitz bounds remain valid with the same structural form.
3. For x=|a|, the loss
   \(x-x^2/\sqrt{1+x^2}=x/[\sqrt{1+x^2}(\sqrt{1+x^2}+x)]\)
   lies in [0,1]. Hence \(a\psi(a)\ge |a|-1\), giving exactly the
   same full-mark regularizer debit and lambda/4 curvature reserve.
4. Psi tends to plus/minus one at the two infinities. Increasing
   the fixed own-mode amplitude threshold therefore restores every
   robust sign plateau used by SFI. This choice precedes the recursive
   frequencies and depends only on the fixed constants.
5. On the bounded argument interval used by VHC, psi' has the strictly
   positive lower bound \((1+M^2)^{-3/2}\). Its quantitative separation
   and remainder lower bounds therefore survive, with adjusted constants.
6. The actual selected law must be constructed for this corrected row;
   it is not asserted to equal the tanh-law. Full-row interlacing and
   tightness apply to the corrected continuous generator. RSP and PMG
   were proved uniformly for every row in the stated ellipticity class,
   so their target-time and per-time Gram arguments apply to this new
   actual law without a change-of-measure inference.
7. Alpha squared still cancels between the actual second difference
   and epsilon. The corrected row and one selected actual law can
   remain fixed while alpha tends to zero.

Thus the repaired theorem is an exact-CPB, source-zero, whole-future
method obstruction. It still has one near-constant height and lacks
the two-anchor normalization. It is not a target counterexample.

## 2. Fixed power age weights in CFR's paid replacement

CFR v2, blob `845f44e26787c284381c9983307fbe3cd764dceb`, proves for
the actual unbounded Shannon test on the original common folded law
the pointwise full-mark replacement error

\[
 |R_L-R_U|\le C\Delta\epsilon_t L^{-\sigma}r^{-1}
 \zeta^{-\sigma/2}[1+\log(1/\zeta)].
\]

Consequently, for any fixed gamma>0 and fixed T,R, weighting the
retained age integral by r^(-gamma) gives at most

\[
 C\Delta T\epsilon_*L^{-\sigma}\zeta^{-\sigma/2}
 [1+\log(1/\zeta)]
 \frac{r_f^{-\gamma}-R^{-\gamma}}{\gamma}.
\]

After the classical limit FIRST, the actual CPB/FAL fidelity gives
epsilon_*=O(alpha) at fixed T and fixed height constants. Put
A=sqrt(log(1/alpha)), zeta=exp(-BA), and
r_f=exp(-sigma K A), for fixed B,K,gamma. With L bounded below,
the displayed error is bounded by

\[
 C\alpha\exp[(\sigma B/2+\gamma\sigma K)A](1+A)=o(1).
\]

The last limit follows by writing alpha=exp(-A^2). This supplies
the weighted version of the same paid replacement, not a bound on
the remaining signed clipped-field/row covariance. It does not fix
the independent fine-face/native-copy tradeoff, change the actual
law, or identify the Shannon and geometric-risk closure statements.

## 3. Final scope

No complete proof or counterexample to the repository's exact target
has been obtained. The next mathematical obligation remains the
signed field-row covariance together with the true receiving-height,
clock, Gaussian-copy, seed and stopping terms, or the separately
unproved actual normal trace. All earlier frozen versions remain
available so this exact-law correction is visible rather than silent.
