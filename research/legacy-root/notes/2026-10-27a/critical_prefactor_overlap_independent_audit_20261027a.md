# Independent audit of the critical-prefactor overlap corollary

Date: 2026-10-27. Reviewer: `/root/final_actual_law`.
Verdict: **NO_GAP_FOUND.** Frozen candidate
`critical_prefactor_reset_overlap_20261027a.md`, Git blob
`b10bc6127c14283656aefe6832aa1d5be36124a1`, was read in full.

FSD's tagged Gaussian-convolved L1 error transfers to binary risk by
the Lipschitz integrand ab/(a+b). Substituting
r=Lq^(-1-1/sigma) gives the bound Cq^(-sigma)+CL^(-sigma).
FRF's fixed positive-time reference overlap gives a free risk floor
c_0>0 uniformly over all added Gaussian variances at most one. Choose
a fixed L with CL^(-sigma)<=c_0/4 and then q large enough that the
remaining term is at most c_0/4. The actual risk is at least c_0/2.
This is positive overlap with a fixed error allowance, not convergence
of the convolved laws at the critical power.

Gaussian-risk monotonicity is valid with physical time retained exactly:
the observation at variance r_2^2 is generated from that at r_1^2 by
adding independent variance r_2^2-r_1^2. The conditional-variance
decomposition gives R_q(r_1)<=R_q(r_2). Hence a radius with risk at
most c_0/4 must be strictly below Lq^(-1-1/sigma), as claimed.

The endpoint trace would contradict this positive lower bound only for
a prefactor above the specified fixed threshold. The candidate retains
that qualification and does not infer the required trace from fixed-q
zero-noise visibility, equivalence, or the reference law. Its conclusion
is an unconditional observed-mixing corollary and a conditional target
criterion; the unrestricted target remains open.
