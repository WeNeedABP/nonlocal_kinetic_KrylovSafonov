# Root review of the relative harmonic entropy coercivity

Date: 2026-11-15 UTC. Reviewer: `/root`.

Exact source: `../notes/spatial_native_entropy_coercivity_for_relative_harmonic_jump_ratios.md`,
NHC v2, blob `4f7a5da76af683eb3959ffb61adc3c0e83a65302`.

Verdict: **CHECKED / NO_GAP_FOUND in NHC1--9.** The entire note was
read and the scalar inequality, complete jump algebra and law transfer
were checked. The reviewer proposed the improved entropy endpoint
cancellation used in v2; this review is therefore collaborative for
that sublemma. Version 1 is preserved and its weaker mass debit is not
silently attributed to the improved version.

For x outside [1/2,2], x log x-x+1>=|x-1|/4 follows from its convex
slopes and the two endpoint ratios. Inside that interval its second
derivative is at least 1/2, giving (x-1)^2/4. The stated exponential
remainder lower bound follows by integration of
1-exp(-v)>=v/(1+v). The displayed Young inequality consequently has
the claimed explicit constant max(4,2/epsilon_0), including negative
logarithmic ratios. No small-relative-increment restriction is used.

The joint remainder is exactly sum_i d(p_i'|p_i R_i). Expanding it
gives NHC2. Applying the scalar inequality to each cross term yields
NHC3; dropping the remaining positive Bernoulli divergence is safe.
The optional Hellinger estimate follows by inserting sqrt(p_i') in
the difference between sqrt(p_i) and sqrt(p_i R_i), and using the
scalar entropy's Hellinger lower bound for both intermediate terms.

The original natural F process has the same continuous loss K as
QSD. Its regularized negative binary entropy has full jump remainder
D_Bern(p'||p). It never exceeds -h_bin(eta), while its source value
is at least that same number minus L_eta|F_s-I|. Thus the identical
endpoint floor cancels. The native conditional K bound and source
error give NHC5 with 2L_eta H_I, independently of terminal near-bit
error. This uses the ORIGINAL natural law, so no changed-ground
cross term or square-root loss enters this nonnegative estimate.

The receiving-row ratio d/Q is bounded on the fixed auxiliary shear
range, and NRE's complete-path likelihood with its initial rho_e
weight is bounded. The positive entropy jump integral therefore
transfers exactly to the occupation and row of NHC6. All physical
marks and true source/future paths remain present.

Integrating NHC3 gives the stronger retained relative H jump cost
with debit C(1+L_eta)L_eta d_src. Combining it with NRE has the
signs in NHC9. Both L_eta sqrt(alpha) and L_eta^2 alpha vanish for
the stated deterministic logarithmic scale alpha^-p, p<1/2, after
the fixed-alpha classical passage.

This is coercivity on the RAW physical jump pairs of the NRE law.
It supplies no contraction to posterior jump ratios under changed
receiving priors. NPP19 and the signed adjoint gate remain open.
