# Independent audit of the subcritical-growth compatible source law

Date: 2026-11-19 UTC. Auditor: `/root/alternative`.
Candidate: UGL32 v1,
`../notes/native_subcritical_growth_compatible_source_law.md`,
exact Git blob `5c721217102b734b832735f360707121a55f0c78`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by
a separate research agent. The complete candidate and the complete
RAP31/LAP31 proofs were read, and the source margin, receiving moment,
conditional limit and true stopping passages were reconstructed below.
This is not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the stated finite-family, fixed-classical-
stage source-law extension with subcritical nonnegative receiving growth
and an all-contact-safe compact source region. No common occupation,
uniform transition density, native-family existence from target failure,
or unrestricted regularity theorem is certified.

VERDICT: **NO_GAP_FOUND in the stated auxiliary source-law extension.**

## 1. The receiving-tail issue is actually resolved

The candidate assumes `0<p<beta<min(1,sigma)` and the global growth
`h_i<=C_h(1+|y|^p+|v|^p)`. At every center compact, the zero-penalty
competitor and nonnegativity force every contact into one common compact.
That proves attainment, continuity/local Lipschitz regularity of U, and
upper hemicontinuity of the contact set without using a global bound.

For the original curvature A_hi, compact local Hessian bounds pay
|w| small. The complete large-mark integrand is at most
`C(1+|w|^p)`, which is integrable since p<sigma. These same bounds
give local continuity of A_hi by dominated convergence. They also
give bounded continuity of each fixed-annulus A_U after multiplying
by the compact center cutoff. The full A_U at a corner is not
asserted finite pointwise.

The upper-row maximal estimate is valid for a predictable even row.
After splitting at r/2, the event of a larger jump costs
`C T r^(-sigma)`. On its complement, velocity displacement is the
compensated small-jump martingale: every finite-annulus compensator
drift vanishes by evenness. Its expected quadratic variation is
`C T r^(2-sigma)`, so Doob pays the other event by the same tail.
This proves UGL7 and all beta moments below sigma. Integrating velocity
over the slowed time gives the position bound as stated.

The resulting `sup |Z|^beta` moment is uniform over the inner-annulus
approximation and bounded stopping times. Since p<beta, it yields
uniform integrability of the unbounded U receiving value. The
stage-dependent C_h is fixed during this passage; it is not inserted
into the final source budget or declared uniform in the native limit.

## 2. Margin algebra and the selected original reserve

At a true contact write a=delta_w^2 U, b=delta_w^2 h_i and
g=G_w+G_-w=b-a>=0. The unsmoothed selector is lambda/2 for a>=0
and Lambda+lambda/2 for a<0. Therefore

    (k b-q a)/2 >=(lambda/4)|a|+(lambda/2)g.

The smooth selector loses at most `(Lambda epsilon/4)r_0(w)`.
Since |b|<=|a|+g, the surviving terms dominate
`(lambda/8)(|a|+|b|)`. This reconstructs the full original/envelope
curvature reserve and the stated C_epsilon. An inner cutoff deletes
only the original smooth h_i small-mark contribution, of size
`C_K r^(2-sigma)`. No Hessian estimate for the nonsmooth U is used.

Along a finite-annulus free flight, every active branch has the same
directional derivative whenever the locally Lipschitz envelope is
differentiable on that one-dimensional flight. Thus the source
comparison is available for every active contact. Taking the minimum
of the nonnegative contact cost is legitimate. Its lower
semicontinuity follows from compact contact subsequences and
continuity of the original cost.

## 3. Construction and the conditional passage

Multiplying the ENTIRE generator by chi is essential. Where chi=0,
physical time, position and the velocity jump mechanism all freeze.
No unpaid partial-time derivative is left outside the safe source
region. The compact active contact set supplies a uniform original
small-mark Hessian error at this fixed stage.

The finite-annulus free-flight/jump construction is valid with the
literal large receiving values: p<sigma makes their expected size
integrable. Upper-row compact containment and stopping-time increment
estimates give tightness. For smooth compact tests the omitted inner
generator is uniformly O(r^(2-sigma)); the full generator is
continuous by bounded-q dominated convergence. The same vanishing
small-jump bracket excludes an extra continuous martingale part.

For the source inequality, first fix a positive cost cutoff rho and
then send the process cutoff r to zero. The U terms pass by continuity
and the uniform integrability already established, not by a bounded-U
shortcut. The fixed-annulus cost passes by continuity, and the
nonnegative lower-semicontinuous contact cost by Fatou. Sending rho
to zero retains the full envelope curvature. Bounded nonnegative
past-cylinder tests and the absence of fixed deterministic jumps
permit the same passage conditionally; monotone class and right
continuity then give the asserted supermartingale.

Its nonnegative accumulated cost has an integrable terminal value,
and U at bounded stopping times is uniformly integrable. Hence the
process is of class D. The honest exit is taken AFTER this full law
exists. Optional stopping therefore retains the actual unbounded
exit overshoot, without assuming convergence of approximate exit times.

## 4. Full realized gaps and limitations

The identity `G_w+G_-w=delta_w^2 h_J-delta_w^2 U`, with nonnegative
gaps, gives
`int G_w nu<= (A_hJ+A_U)/2` on actual ordinary occupation where
the paid curvatures are finite. Positive compensation with q<=q_+
then gives exactly the factor `4q_+/lambda` in UGL5. This does not
spend a second reserve. The predictable selection is made at the
prejump true contact and is not refitted at a receiver.

The constant-row continuation begins at the literal exit state and
does not purport to keep q_U after the exit. Mixing two entrance
populations retains the one displayed state row on the live region;
it yields neither uniqueness nor overlap. Those limits are correctly
stated in the candidate.

## Source and hypothesis checks

The read dependency hashes matched the candidate's records:

- RAP31 v2: `fb217c8fcd68b05fd27c8e870c62a6fc3f8f8e52`.
- LAP31 v1: `f86919b4500f1b71a0b01f14761f04677d1db563`.
- UFP31 v2: `3c7b0c4feb6bbfe45f813eb5892458b80ad6003f`.

The new work checked here is precisely the subcritical unbounded-tail
and class-D extension. Existing global bounded proofs were not silently
relabelled as covering those tails.
