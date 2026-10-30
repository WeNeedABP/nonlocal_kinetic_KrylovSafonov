# Audit of the saturated-selector narrow-cap addendum

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

Reviewed source: `current_saturated_selector_narrow_caps.md`, Git blob
`bf8d3eeedd4af68b9520c275a3cb1a452ccefc33` (SSN). The underlying NCF
source remains `4590b4f1ea7698d90135d2d112aff62c77958577`, reviewed in
`scalar_audit_common_state_narrow_cap.md`.

Verdict: **NO_GAP_FOUND**, conditional on exactly the already audited
NCF hypotheses and constructions. This is a complete check of the changed
selector algebra and the additional expected-symbol statement; it does
not promote that statement to a comparison of laws.

On the active part of cap i, the saturation assumption gives
`S_alpha(U)=e_i` exactly, including either boundary of the central band.
With x=`e_i D_w U`, oddness of H implies

    e_i(q-k)D_w U=(m-k)x-a x H(x/delta),
    delta=alpha eta(t)m0(w).

The stable coefficient interval gives `|m-k| <= (Lambda-lambda)/2`.
The elementary inequality
`x H(x/delta) >= |x|-delta/4` therefore leaves precisely the margin
`lambda |x|/2` and the error `a delta/4`. The paired generator has
factor one half, so the positive cap source is exactly
`(a/8)alpha eta(t) integral m0 nu`. This verifies SSN1.2, with no
factor or threshold loss.

In the central band both cap slopes vanish. Their remaining concavity
gaps have the favorable sign under every permitted row. Thus all steps
of NCF depending on active curvature and cap concavity retain their
original constants apart from this stated source constant: simultaneous
cap compensators, the cap-sum endpoint estimate, its second-moment
bound, exact actual-generator passage, full capped curvature, and the
BV-source difference. In particular the repaired field is unchanged.
Continuity of S and H at each nonzero mark is sufficient for that
generator passage; no continuity uniform in alpha is used.

For the final comparison, the two explicit rows are complementary only
at the same field state and mark. On `Y_I<=kappa` the common row equals
the corresponding tagged row exactly. On the complement the coefficient
difference is at most 2a. The optional NCF estimate implies its
probability is `O(D_alpha(T))`: in fact the repaired clipped tag deficit
is at least 1/2 whenever `Y_I>kappa`. Multiplying the stable plane-wave
symbol bound by this exceptional probability proves SSN3.3 for every
fixed frequency (and simultaneously for all frequencies by the same
pointwise bound). A compact smooth test has a bounded centered-difference
stable integral and gives the analogous expected generator discrepancy.

All these expectations are on the ONE common SSN law. No change of law,
unique martingale problem, scalar generator, or Fourier-contraction
property for the complementary rows has been inferred. The stated
top-order discrepancy is therefore valid at the precise scope claimed.
