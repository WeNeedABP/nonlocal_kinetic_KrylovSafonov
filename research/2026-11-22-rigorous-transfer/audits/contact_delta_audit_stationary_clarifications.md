# Delta audit: stationary theorem process and exponent clarifications

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Previous candidate: `944059f472d6a660d6e550d4764b6629761d7a34`, preserved
at `versions/challenge_stationary_944059f.md`.
Current candidate: `notes/challenge_stationary_one_dimensional_nonlocal_holder.md`,
exact `83773246e0a52dbd3f62e4df3f890e8774adc8ad`.
Previous complete audit: `contact_audit_stationary_one_dimensional_holder.md`,
exact `6b3cc4335f153ac23861af0cc9c426b4d9ec9689`.

**Verdict: NO_GAP_FOUND; the previous complete audit applies together
with this inspected delta.**

The exact diff contains only the following clarifications, all already
reconstructed explicitly in the complete audit:

* The finite interlacing row is extended by lambda outside the stopped
  source region, which leaves every pre-exit statement unchanged.
* The parabolic anchor patch is first obtained with the provisional source
  bound at most1; epsilon_* is subsequently chosen below min(1,p/16).
  This makes the noncircular order of structural constant choices explicit.
* The exponent theta used in the final comparison is a Euclidean exponent,
  obtained by reducing the parabolic exponent if necessary.

No mathematical claim, source law, tail estimate, scale induction, or
restricted-class conclusion was otherwise changed. The independent
verification level remains written mathematical reconstruction, with
the primary-source theorem interface checked; no formal certificate or
unrestricted target resolution is asserted.
