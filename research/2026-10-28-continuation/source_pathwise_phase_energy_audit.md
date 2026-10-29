# Independent audit of pathwise supercritical phase energy

Date: 2026-10-28. Reviewer: `/root/l1_countertest`.
Source: `source_pathwise_phase_energy.md`, Git blob
`248a3fc24e4a16f9a8409bb05019a94e3b0f12ec`.
Verdict: **NO_GAP_FOUND**.

The complete source was read after independently reconstructing SPE in
`source_supercritical_phase_energy_audit.md`, blob
`1dc4102ef6e257901be4670d6d95be8c4f7f2d74`. This audit checks the new
conditional restart and dependent pair-time interfaces; it imports
the precise actual-source hypotheses and bounds audited there.

1. The SPE maximal-increment and convex-generator arguments are
   conditional on the current stopping-time sigma field and have
   constants independent of the current position and velocity. A
   restart at s therefore requires no Markov property or conditional
   law uniqueness. The excursion count also holds conditionally on
   F_s: its clipped total length is bounded pathwise by T+h_0, and
   tower property sums the conditional lower duration bounds.

2. An F_s-measurable spatial threshold is known at each excursion
   stopping time. Subtracting it from the continuous adapted X on
   [s,T] gives the same stopping-time hitting construction. For an
   F_s-measurable velocity center, all first- and second-derivative
   bounds for the convex test are uniform in that center. A simple
   parameter approximation, followed by dominated convergence for
   endpoint differences and the globally bounded generator, proves
   conditional Ito for that test. Alternatively the stochastic
   formula follows directly by a predictable parameter fixed at s.
   Thus PPE2.1 holds for the ACTUAL conditional future with a center
   known at s. No future center or future conditioning is substituted.

3. In PPE3 the chosen center (X_s,V_s) is F_s-measurable. Multiplication
   by 1_{c<=V_s<=C} is therefore legitimate before taking expectation.
   Tonelli applies to the nonnegative pair-time integrand; the time
   diagonal has zero planar Lebesgue measure even when the kernel is
   assigned infinity there. Exchanging the two time variables gives
   exactly the factor two. The bound 2AT r^alpha follows, with no
   independence assumption between the two times on this single path.

4. Layer cake for |z-z'|^(-q) is valid for extended nonnegative
   integrals. Its r<=1 part integrates the proved r^alpha estimate,
   and its r>1 part is bounded using the pathwise total mass T. This
   proves the stated finite EXPECTED energy for q<alpha, hence finite
   energy almost surely. The zero-velocity occupation is zero almost
   surely by nonnegativity and the internal SPE3 shrinking-ball bound.
   Taking one fixed 1<q<alpha and countably many velocity bands and
   compact spatial boxes gives a single full-probability event on
   which the energy decomposition holds. Finite-energy measures kill
   all sets of dimension below q as a measure property; no uncountable
   intersection of set-specific probability-one events is taken.

The pathwise dimension-at-most-one exclusion, including a carrier
selected from the path itself, is therefore supported. The source
correctly distinguishes it from fixed-time phase regularity and from
the time-retaining spatial-label question. It neither excludes all
Borel monokinetic graphs nor licenses the free straight-line crossing
map for actual kinetic paths. The conclusion is restricted to d=1
and 1<sigma<2, exactly as in SPE.
