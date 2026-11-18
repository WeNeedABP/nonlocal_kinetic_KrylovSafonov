# SC-CFP30-A1 — Independent audit of the common folded stop and label error

**18 November 2026.** Source CFP30 version 1,
`b923f61c8a0734e8bbc783a749243e33ec46aaaf`,
`communication_common_fold_stop_and_fine_label_error.md`.
The actual global folded clock and receiving range are inherited from CPB v2, RHI1, and LAB. I checked the relevant LAB, REF v2, and EPR statements against their published source files.

**Verdict: NO_GAP_FOUND in the stated stopping, immutable-label, and fine-price conclusions.** No native Fisher or horizon coercivity theorem follows from these conclusions alone.

## 1. Common stopping uses the global folded law

The Tanaka ledger for \(H=\min(W,1-W)\) is global across both branches. Its sign selection is determined by the current \(W\), not by the immutable initial label. Consequently it remains valid up to the common stop
\[
 S=\tau_{\rm box}\wedge\inf\{\widehat H\ge g\},\qquad
 \widehat H=H+B_\alpha-E,\qquad g=\alpha A.
\]
Liveness gives \(H<g+E(T_*)=:\kappa<1/4\). LAB's global comparison directly confines live phases to the polynomial region, without identifying the current branch with the initial bit. The same comparison makes every sufficiently distant true box receiver gray. Continuous first entry has the actual gray trace, and a stopping jump retains its full receiving overshoot.

The source-free supermartingale with global lower bound \(-C\alpha\), together with the \(O(\alpha)\) initial mean, gives
\[
 E\widehat K_{t\wedge S}+E(\widehat H_{t\wedge S})_+
 \le C\alpha+o_j(1).
\]
This is valid under each initial color and in the required fixed-alpha classical limit order. It yields gray removal probability \(O(1/A)\).

## 2. Actual first live mislabeling

The initial incorrect probability is \(O(\alpha)+o_j(1)\), since incorrect \(W\)-branch requires \(|W-I|\ge1/2\). Starting correct, a continuous branch change cannot remain live: it passes through \(H=1/2\), where \(\widehat H\ge1/2-E>g\). Cadlag continuity at an accumulation of small jumps is covered by the same statement; a branch change avoiding the middle must be an actual nonzero jump.

At the first wrong live receiver, the correct sender has \(Y_I=H<\kappa\), whereas the receiver has \(Y_I'>1-\kappa\). The one-mark folded concavity remainder is exactly
\[
 r(w)=H+(1-2I)(W'-W)-H'=2Y_I'-1\ge1-2\kappa.
\]
The paired identity \(r(w)+r(-w)=R(w)\) and the even original row imply
\[
 \int_{\rm crossing}q(w)\nu(dw)
 \le {q_{\max}\over2(1-2\kappa)}\int R(w)\nu(dw).
\]
Use the predictable pre-jump condition of no earlier crossing and the original terminal sending trace. The compensator therefore bounds the probability of any first live crossing by a constant times \(E\widehat K\), hence by \(C\alpha+o_j(1)\). No receiving phase is moved, no surviving opposite jump is removed, and no label is reassigned.

## 3. Fine purity and the actual bad subpopulation

Outside the event of ever having the wrong live label, the two original colors obey the same-time contrast
\[
 W(z_1)-W(z_0)>1-2\kappa.
\]
The global sharp modulus excludes their simultaneous presence in a good fine output once
\(\rho_f^\alpha+2\delta_j<1-2\kappa\).
For \(r_f=e^{-\sigma KA}\), polynomial good-noise radius, and fixed sufficiently large \(K\), the logarithm of \(\rho_f\) is \(-KA+O(\log A)\). With \(A\to\infty\), \(\alpha A\to0\), this gives the required strict margin; the approximation error is removed first at fixed alpha.

The incorrectly labeled paths are retained as a genuine bad subpopulation. The LAB exponential weight is globally bounded by a fixed \(M_c\), so its bad weighted mass is \(O(\alpha)+o_j(1)\). The raw two-slot geometric or three-slot power risk then has bad-population error \(O(\alpha^p)+o_j(1)\) by its positive-population Hölder bound.

For TPG, LAB gives
\(\omega(h)(1+h_-^m)\le2\) on every live record. Thus the bad coefficient moment is \(O(\alpha)\). REF's proof only uses independence to establish its particular noise-flag moment identity. The variational proof itself applies to any positive added subpopulation with moment \(W_{\rm bad}\). It bounds the increment by
\[
 C[\delta W_{\rm full}+\delta^{-m(1-p)/p}W_{\rm bad}+W_{\rm bad}].
\]
Putting \(W_{\rm full}\le C\), \(W_{\rm bad}\le C\alpha\), and optimizing proves the stated exponent
\[
 \vartheta={p\over m(1-p)+p}.
\]
No conditional independence of the label error and the observation is needed.

Finally,
\(e^{\gamma\sigma KA}\alpha^\vartheta\to0\)
for every fixed positive \(\vartheta\) when \(A=o(\log(1/\alpha))\).
The same applies with exponent \(p\). This prices only the bad-label contribution, as the source explicitly says.

## 4. Deaths, full inverse row, and coarse supply

Every common-stop death is gray. TPG therefore has literal zero actual receiving loss. Its sender-only killed current and full even-row inverse satisfy
\[
 {\cal J}^{\rm kill}+{\cal I}
 \ge[(\ell-1)-(q-1)]GL=(\ell-q)GL\ge0.
\]
This does not delete any marked row or condition the compensator on survival.

For the exponential experiment, a gray receiver has weight at most \(e^{-A/c}\), while EPR's live-mass floor and global likelihood-ratio estimate bound its ACTUAL optimized first variation at every receiving phase. The common stop has fewer death categories than the old own-color stop; EPR's gray/box proof therefore applies. Initial and deterministic-time population atoms retain their finite secants. The common stop does not add an initial opposite exclusion.

The \(O(1/A)\) conditional color removal probabilities preserve the nontrivial original color masses. LAB's \(O(\alpha)\) initial height mean gives the same TPG coarse factor and a fixed positive exponential Jensen lower bound. These conclusions concern the actual common experiment, with its original labels and original future law.
