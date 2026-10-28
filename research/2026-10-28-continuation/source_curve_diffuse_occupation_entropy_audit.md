# Independent audit of curve-diffuse actual occupation and source

Date: 2026-10-28. Auditor: `/root/audit_new`.
Verdict: **NO_GAP_FOUND** for the occupation/source theorem and the
explicitly conditional final entropy-rectifiability implication.

Audited source: `source_curve_diffuse_occupation_entropy.md`, Git blob
`439209e294ce370fee26fb223ebd950653583ec0`. The author made the retained
jump-radius condition explicit after the auditor requested that scope
clarification. No other change was needed.

The auditor read CDO and MFC in full, and fetched/read the complete
CHX source `research/2026-10-28-window/label_rigidity_critical_hyperplane.md`
at commit `334618b78943dc99502a3a640645c4ce9b95ac32`, blob
`bb58c0655d632c0699c0adfedfcb3b70d8d68abc`. CHX2's conditional selected
jump escape, its small-jump martingale payment, and the upward
conditional-expectation argument were reconstructed for MFC's
x-independent velocity target. This yields the needed deterministic
AC-graph nonresidence without a terminal density or velocity moment.

1. On the equality set of two AC real functions their derivatives
   agree almost everywhere. Applying this to X-g and using the
   almost-every-time non-equality of V and g' proves zero occupation
   of every fixed deterministic AC graph. The quantifiers are for
   each specified graph, which is exactly what the later countable
   extraction needs.
2. For a finite-H1 Borel set E, its restricted H1 measure is finite.
   Taking a countable union of countable graph families approaching
   the supremal covered mass attains that supremum. Any further
   actual path graph then meets the remaining set in H1 measure
   zero. The 1-Lipschitz time projection bounds that path's residence
   time by this H1 measure. Meanwhile every selected graph is now
   a fixed deterministic Lipschitz function and has zero occupation
   under the original law. This argument uses no conditioning on a
   selected path and no uncountable union of probability-one events.
3. Countable finite-H1 pieces and compact time exhaustion give the
   sigma-finite conclusion. It does not imply Lebesgue AC, since a
   spacetime-null carrier may have non-sigma-finite H1 measure.
4. The annular jump-segment source has finite mass and its spacetime
   projection is bounded above and below by the occupation with the
   stated factor one half from the theta integral. Its positive
   lower coefficient follows from the actual lower jump bound.
   For a bounded-jump application the annulus is now explicitly
   inside the retained radius. The Taylor-remainder identity has
   the correct w-squared and `(1-theta)` factors.
5. Therefore a sigma-finite-H1 carrier for the full positive entropy
   source would also carry the nonzero annular part and contradict
   diffuseness. This implication is valid. CDO does not prove that
   the weighted pressureless system has such a carrier.

The cited scalar comparison was also checked directly in Elio
Marconi's authored manuscript, *The rectifiability of the entropy
defect measure for Burgers equation*, Theorem 1 and Definition 1.1:
https://cvgmt.sns.it/media/doc/paper/4648/Concentration-Burgers.pdf .
Its bounded scalar Burgers and finite-entropy-production hypotheses
are materially different from the rho-weighted pressureless currents.
The source correctly keeps that transfer unproved. This audit does
not import the scalar theorem into the weighted system.

The result is a genuine actual-source exclusion of curve-length
carriers. The missing weighted entropy-rectifiability statement, and
the stronger step from a general spatial tag to its applicable
monokinetic setting, remain open.
