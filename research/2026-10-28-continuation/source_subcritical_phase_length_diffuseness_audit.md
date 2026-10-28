# Independent audit of subcritical phase-length diffuseness

Date: 2026-10-28. Auditor: /root/audit_new.
Verdict: **NO_GAP_FOUND** in PCD at Git blob
`f157ce11569001a447f7e5e9c424b201f3cdbd78`.

Source: `source_subcritical_phase_length_diffuseness.md`, read in full.
Dependencies independently read: MFC at blob
`676e0d3f6f971f02a76327051459da65298e5784`; CDO at corrected blob
`439209e294ce370fee26fb223ebd950653583ec0`; MRE fetched in full from
main `334618b78943dc99502a3a640645c4ce9b95ac32`, file
`research/2026-10-28-window/counterexample_probe_monotone_relations.md`,
blob `a1bfbda233c048c15e137918726e92a04200d9c9`.
The PCD reference to the earlier CDO blob is harmless: its extraction
argument is unchanged by the retained-annulus clarification.

1. For every fixed globally Lipschitz graph v=b(x), its pairs satisfy
   the lower one-sided relation in MRE1, with L=Lip(b). Thus the original
   actual law has zero probability there at every deterministic t>0.
   Integrating in time is legitimate for each fixed Borel graph.

2. A Lipschitz curve gamma=(a,b) has a countable decomposition of its
   noncritical parameter set {a' exists and is nonzero} on which a has
   a Lipschitz inverse. Each resulting b-versus-a function extends
   globally by the scalar Lipschitz extension theorem. The derivative
   zero set has null a-image by the one-dimensional area formula;
   the derivative exceptional parameter-null set also has null a-image
   by Lipschitz continuity. Therefore fixed rectifiable curves are
   covered by the MRE graphs and an x-null set, exactly as claimed.

3. MFC with fixed frame zero gives a SINGLE full-probability event on
   which X-pushforward of dt is absolutely continuous with respect to
   dx. This is a pathwise measure property, valid for every Lebesgue
   null set on each retained path. It therefore legitimately applies
   to the path-dependent null projection in PCD4; no uncountable
   intersection of separately almost-sure statements is being taken.

4. For sigma<1, the compensator bounds imply finite expected total
   variation of the small jumps. The large jumps are finite in number
   almost surely. Increment symmetry cancels the absolutely integrable
   small-jump compensator, while the stated zero drift and absence of
   continuous martingale part leave only this finite-variation jump
   process. Its phase path has finite variation and a compact finite-
   length completion. No expectation bound on the large-jump amplitudes
   is needed.

5. The maximal-countable extraction uses a finite measure H^1 restricted
   to the prescribed E. A maximizing countable union exists by choosing
   near-maximizers and taking their countable union. Its residual
   intersection with EVERY retained completed path has H^1 measure zero.
   Projection and item 3 kill residual residence. Selected path curves
   become fixed deterministic curves and item 2 kills their occupation.
   This avoids measurable selection and does not condition the law on
   the selected paths. Sigma-finite exhaustion then proves the theorem.

6. The dimensional countertest is valid. The binary Cantor construction
   gives 2^n intervals of scale 2^(-n^2), up to a harmless fixed starting
   index. Covering their product with [0,1] costs O(2^n/r_n) squares, so
   every Hausdorff exponent above one has zero measure. Projection gives
   the lower bound one. For a finite-H^1 set, only countably many
   horizontal slices can have positive length, by additivity of H^1 on
   the pairwise disjoint Borel slices. Nonatomicity of the Cantor law
   then gives zero product mass. A nonzero restriction remains carried
   on this dimension-one product and cannot have finite s-energy for
   s>1. The stated local dimension one follows as well from the interval
   factor and the zero local dimension of the Cantor law.

The conclusion concerns time-erased phase occupation, not deterministic
terminal densities or a physical-time-retaining spatial density. The
arbitrary sigma-finite-H^1 exclusion uses finite variation of actual
phase paths and is proved only for sigma<1. No supercritical Riesz-energy
claim, weighted entropy rectifiability theorem, or target resolution is
obtained by this audit.
