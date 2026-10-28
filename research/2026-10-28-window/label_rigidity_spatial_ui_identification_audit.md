# Fresh audit of spatial-UI, velocity-continuous identification

Date: 2026-10-28. Reviewer: /root/label_rigidity.
Frozen source: `reset_trace_spatial_ui_velocity_continuity_identification.md`,
blob `de5de1b0c03213aa2b37ec99aae6631e6a9a03d5`.
Dependency read: LAR, frozen `99ad31d83f15277288aac5291f0271171cd9bf5d`.
Conclusion: NO_GAP_FOUND in SVI1--4 as stated.

* Projected uniform integrability identifies the limiting projection as an
  L1 density and includes it in the same uniformly integrable weak closure.
  On a fixed compact velocity ball, joint Borel measurability and continuous
  velocity sections give a strongly measurable C(K)-valued map: evaluations
  on a countable dense set generate its Borel structure. Simple-function
  approximation, continuous approximation of scalar indicators, radial
  extension, and clipping give the claimed uniformly bounded jointly
  continuous approximants in L1(S;C(K)).
* The displayed cutoff estimate with rho_n>L converts that Banach-space
  approximation into a uniform integration error. Velocity tightness pays
  the complement of K. This proves the mixed weak-convergence lemma without
  needing a phase density or a uniform phase entropy bound.
* Under cadlag path convergence, velocity values converge at almost every
  time and remain in a common compact set. Together with uniform position
  convergence this proves convergence of bounded continuous time integrals.
  Cylinder factors at deterministic continuity times pass separately, and
  bounded factors multiply the approximation error only by their sup norm.
  Thus the argument passes conditional martingale identities, not just
  unconditioned occupation integrals.
* Each finite shell has finite Levy mass. Dominated convergence therefore
  makes its generator test continuous in velocity under the stated section
  continuity. The centered second-difference estimate has tail size
  C*m_j^(sigma-2), and geometric shell separation makes the tails summable.
  LAR's strong spatial L1 convergence provides exactly the UI premise;
  fixed heads pass first and the uniform generator tail then tends to zero.
* The almost-everywhere version is also valid: Fubini removes one ds-null
  set on which velocity continuity may fail for a positive increment-measure
  set. Outside it, dominated convergence applies to every velocity sequence.
  A Borel null superset can be used for the modification. All finite and
  limiting occupations ignore that base null set by their spatial absolute
  continuity.

The conclusion identifies the specified infinite coefficient for this
particular LAR construction with velocity-continuous blocks. It does not
identify arbitrary Borel velocity dependence, prove uniqueness of the
infinite problem, or supply spatial UI for an arbitrary stable-comparable
law. These restrictions are correctly retained in SVI4.
