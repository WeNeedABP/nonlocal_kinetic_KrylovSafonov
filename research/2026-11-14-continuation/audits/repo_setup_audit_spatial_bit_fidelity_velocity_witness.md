# Audit of spatial fidelity and the bounded old-bit velocity witness

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Source: `notes/spatial_bit_fidelity_limits_the_old_bit_velocity_witness.md`,
BFL version 1, exact Git blob
`d258e3a9df8caf59c19e32f5b3c97e7d40e7610a`.

Verdict: **PASS.** No correction requested.

The auditor read BFL in full and checked the bounded witness directly
against OBV3 in exact source
`7eb7c0076c86f11f6b91a934af295938340e5815`.

On a normalized nonzero exact spatial fiber, both truncated velocity
means belong to the closed radius-R ball, so their difference has norm
at most 2R. For a common spatial theta in [0,1], the truncated binary
loss is pi_0^R theta+pi_1^R(1-theta), a convex combination bounded below
by min(pi_0^R,pi_1^R). Multiplication by a_R proves BFL2 exactly.
The zero-mass and absent-color conventions also satisfy the inequality.

No velocity moment assumption is used: all means in the proof are
inside the bounded ball. The original law retains its complete tails.
Integrating against the SAME actual spatial marginal gives BFL3 with
no density or derivative assumption and with the displayed coefficient
2R. If the same weighted population has fidelity O(d_j), a fixed-R
positive covariance lower bound on a set of mass bounded below is
therefore incompatible with d_j tending to zero.

The conclusion concerns only OBV's particular old-bit witness. It
does not bound the optimized unmarked median dispersion, transfer
fidelity to another weight, or prove small exact-fiber velocity spread.
It supplies no native derivative trace or target conclusion. These
scope restrictions are stated correctly in the source.
