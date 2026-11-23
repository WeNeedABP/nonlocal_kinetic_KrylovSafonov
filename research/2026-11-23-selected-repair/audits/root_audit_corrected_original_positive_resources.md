# Root audit of the corrected original positive-resource allocation

Date: 23 November 2026 UTC. Auditor: `/root`.
Audited source: OPR37,
`notes/repair_original_selected_positive_resources_and_phase_energy.md`,
exact `4c2294d8faf3ddff1bc3df2a5c7cbf4042d493d3`.
Verdict: **PASS after the recorded correction**.

I read the complete original `677a6f604f7d53f80a58d84d2b5b402ce1f36d07`
version and identified a real inactive-height-tangent overcount in its P7.
That source is preserved in `versions/`. I then checked the corrected
full-floor definitions and their use in P7, P8 and P10. The intermediate
corrected version and subsequent exact-reference correction are also preserved.

The selected dual refinement P4 is valid: insert NCA before applying
the positive-part lower bound, so the coefficient of |d| is the
nonnegative full p_R+lambda_R. Multiplying the capacity lower bound
by this coefficient leaves Ktilde_R exactly as P5 states. This avoids
splitting p_0 into an unnecessary adverse absolute value. The controlled
negative-curvature remainder remains NCA's S.

The independent floor split has a DIFFERENT remainder. Subtracting
the tangents of both exponential height coordinates gives

    S_exp=S+beta ell d_j=S-beta ell|d_j|>=0.

The original version equated this with S while also retaining the
unchanged inactive source p_R,j aJ_j. That would count an inactive
tangent twice. The corrected source uses S_exp in the full constant
floor, keeps S only in the selected down-curvature term, and retains
the original material source without an extra claim. This is an
honest disjoint allocation.

NFR applied to L_(R/2) leaves the declared near-full decision reserve.
The added exponential half supplies (aR/2)s int S_exp. After paying
the single literal a/2 copy and the backprojection-square allocation
at most a/8, P8 retains a/8 of the same-prior decision energy.
No second observer adaptation or reused optimizer gain occurs.

For the phase-energy bound, each full exponential Bregman is at
least beta^2 ell (Delta f_i)^2/2. Pairing with nu/2 gives the
unpaired full stable square energy. Since
|Delta xi|^2<=sum_i|Delta f_i|^2/(2H^2), P10's constant
B^2 ell is correct for S_exp. The receiving energy includes both
cap coordinates and all physical marks, including the plateaus.

The exact future-buffer term (1+ell)(1-s) remains in P11.
The positive-risk clock F_0=F+R Ehat still produces the linear
signed-gray debit. The note does not claim its payment. The
corrected complete-current and phase-energy statements pass.
