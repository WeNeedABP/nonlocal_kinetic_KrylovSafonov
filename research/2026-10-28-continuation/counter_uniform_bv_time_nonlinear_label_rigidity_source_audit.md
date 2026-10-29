# Independent audit of the uniformly BV nonlinear scalar-frame exclusion

Date: 2026-10-28. Auditor: /root/source_geometry.
Source: counter_uniform_bv_time_nonlinear_label_rigidity.md,
Git blob 61754b77f772ba319180722bacb733b94956dc9c.
Outcome: NO_GAP_FOUND in the stated auxiliary theorem. The unrestricted
Borel spatial-label problem is not solved by this result.

The full source was read and the argument reconstructed independently.
The scalar BV image estimate was checked against the previously audited
MBC argument; no new chain rule for a Banach-valued derivative is used.

1. For y(t)=phi(t,x(t)), splitting every partition increment into a
   uniform-norm time increment and a spatial Lipschitz increment gives
   |Dy|<=nu+L|x'|dt on intervals and hence as measures. The canonical
   cadlag representatives ensure both the composition and the endpoint
   jump-gap estimate are the ones being controlled. Taking singular
   parts gives |D^s y|<=nu^s.
2. If the spatial section is nonconstant for a positive set of times,
   a countable compact exhaustion supplies one patch with that same
   property. Lebesgue differentiation can then choose a time in this
   set with finite right variation density and nu^s([s,s+h])=o(h).
   A nonconstant scalar Lipschitz section on a connected ball has a
   differentiability point with nonzero gradient. The finite velocity
   chosen there dominates the entire common time-variation density;
   no differentiability of the Banach-valued time path is assumed.
3. The spatial first-order expansion along h v_* has an o(h) error
   because v_* is fixed before h decreases. Subtracting at most C h
   of time variation leaves the stated positive endpoint gap. The
   uniform spatial Lipschitz constant controls the two endpoint errors
   on each velocity tube. Thus both tags bracket exactly the same
   deterministic interval of length h.
4. TFS supplies positive initial mass for each tag in the shrinking
   spatial ball and fixed velocity ball. The stable conditional maximal
   estimate retains at least half of that mass for small h. It is
   applied before any future tube restriction; no martingale or source
   identity is conditioned on the resulting future event.
5. Pathwise Fubini leaves a valid label identity on almost every retained
   path. Each such path has wrong-label level measure at most
   2 nu^s([s,s+h]) by the scalar BV null-image and skipped-level budgets.
   Existence of one valid retained path for each tag is enough. Adding
   their deterministic bounds yields h<=4nu^s([s,s+h]), contradicting
   the chosen typical time.

The spatially constant almost-everywhere case is also paid: both tagged
laws have positive mass in the patch at every positive deterministic
time, so a deterministic time-only scalar label cannot agree with both
on a dt-full set. The theorem correctly keeps the uniform local spatial
Lipschitz and supremum-norm temporal BV hypotheses explicit.
