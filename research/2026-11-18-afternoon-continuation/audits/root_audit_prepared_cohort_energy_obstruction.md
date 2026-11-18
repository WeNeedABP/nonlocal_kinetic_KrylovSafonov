# Independent review of prepared-cohort energy obstruction

**PFE30 root audit, 18 November 2026.**

- **CANDIDATE_VERSION:** PFE30 reconstructed v2, Git blob `59697f6828ba9cda8c8942e902b29096195926ca`.
- **REVIEW_MODE_AND_ACTUAL_PROVENANCE:** complete candidate and complete HFP29/HFL29 source read through GitHub; direct reconstruction by `/root`, separate from the author. No formal verification is claimed.
- **VERDICT:** **NO_GAP_FOUND** in the stated reduction from the HFP/HFL genuine focusing construction.
- **SCOPE:** an obstruction to a whole-cohort spatial Riesz-energy extension at suitable fixed high contrast. This is not a counterexample to the original classical Hölder estimate.

## Input scope checked

HFP29's stage lemma is uniform over the unit phase box, although its headline theorem starts from the origin. This uniform stage statement, its deterministic state row, its nested blocks and its compact successful paths are the exact input needed by PFE30. HFL29 explicitly retains the full interval from a block entrance to the focal time and a single maximal-event bound on the entire interval. Thus PFE's ordinary-time concentration is supported by more than one exceptional endpoint.

For each prescribed small \(\beta>0\), the positive lower ellipticity constant is chosen once, before the infinitely many focusing scales. The high contrast is essential. No limit sending that lower bound to zero inside one structural tuple is used.

## Actual preparation and fixed future row

Before the deterministic switch \(t_0\), use a constant stable row. Genuine tag time and mark restrictions of positive mass, together with one compact prehistory bin and a small post-tag constant-row increment event, place a positive submass in a fixed small phase box at \(t_0\). Constant-row stable increments have positive probability to remain in any fixed velocity neighborhood over a finite duration: exclude marks above a sufficiently small positive cutoff and use the small-mark maximal bound, with independence of the two Poisson regions. No density for the pre-tag position is needed.

The fixed Galilean center and kinetic dilation in PFE6 turn that phase box into the HFP input box. The coefficient after \(t_0\) is one deterministic function of the current \((t,x,v,w)\), including outside the selected box. It does not retain the hidden tag time or select a separate row for each particle. Uniform input-box success therefore gives PFE7 on the actual conditional law.

The complete quiet restriction is compatible with the focusing compact because the fixed large first-tag velocity \(Uu_*\) dominates every centered excursion. A constant-row continuation after the focal time supplies a further fixed positive fraction. On pre-focal layers the successful event is the full compact history through the focal time, which is the necessary stronger event.

## Divergence calculation

If a measure assigns mass \(M\) to a radius-\(R\) ball, its Riesz self-energy is at least \(M^2(2R)^{-\gamma}\). The selected cohort has \(M\ge cmr_n^\beta\) throughout a layer of length \(ca^\sigma r_n^\sigma\), and radius \(Ca^{1+\sigma}r_n^{1+\sigma}\). Hence
\[
 \int I_\gamma(\mu_t)\,dt
 \ge c m^2 a^{\sigma-\gamma(1+\sigma)}
       r_n^{\sigma+2\beta-\gamma(1+\sigma)}.
\]
A single fixed time interval contains all sufficiently late layers. Disjointness is unnecessary: this lower bound holds for every \(n\) for the same nonnegative integral. If its exponent is negative, that integral is infinite. The endpoint calculation omits the positive layer-length factor and is also divergent.

For \(d\ge2\) and \(d-1<\gamma<d\), one has \(\gamma(1+\sigma)>\sigma\), so a positive \(\beta\) satisfying the required strict inequality exists. The more general threshold \(\gamma>\sigma/(1+\sigma)\) is also correctly stated.

## Limitations retained

The selected submass \(m\) can be very small. This obstruction therefore says nothing against deleting a small unfavorable component and estimating a large retained component. It also does not construct a native sharp-failure field, a classical solution counterexample, or failure at every positive Hölder exponent. The candidate expressly distinguishes its reconstructed v2 bytes from the unavailable local v1, and this audit covers only v2.

Inputs: HFP29 `2dc370a92b11b428d032105262af5e03e1411552`; HFL29 `3a2b98e3a872ad0347223c5d0ca1443ca5ed1035`.
