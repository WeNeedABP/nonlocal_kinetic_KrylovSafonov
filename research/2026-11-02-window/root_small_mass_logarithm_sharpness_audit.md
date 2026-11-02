# Independent audit of the sharp small-mass logarithm

Date: 2026-11-02. Auditor: /root.
Candidate: current_small_mass_heat_stability.md, SMH8, blob 2e7cbbd86cbbcbc25387c6c4120f467f51bdef6e.
Status: CHECKED; NO_GAP_FOUND in the stated static Gaussian calibration. This supplements root_small_mass_fisher_audit.md, which checked SMH1--7 at its earlier frozen blob.

Write the large separation as D to avoid confusing it with phase dimension. Put B=exp(-D^2/2), zeta=exp(-D^4), mu=delta_(3D)+B delta_D+zeta delta_0, nu=delta_0, beta=B delta_D. All numerator measures have finite ratios against mu, so each individual Fisher quantity is finite.

At an observation x=D+y drawn from b, the ratio of the old 3D atom to the B atom is exp(-3D^2/2+2Dy), at most exp(-D^2) for |y|<=D/4. The ratio of the old zeta atom to the B atom is exp(-D^4-Dy), at most exp(-D^4+D^2/4) there. Hence the relative score of b against m is negligible compared with D on that interval. Globally all posterior mean differences are at most 3D, and the standard Gaussian tail of |y|>D/4 tends to zero exponentially. Thus I(b||m)=o(B D^2).

For p=m+n, n/b=exp(-Dy). At each fixed y the other old atoms are negligible relative to b. The mixing Fisher density, divided by b D^2, tends as D grows to one when y<0 and zero when y>0:
r^2/[(1+r)(2+r)], r=exp(-Dy).
Its exact counterpart is bounded by 9 because the mixing weight is at most b and all latent means lie in [0,3D]. Dominated convergence against the standard Gaussian therefore gives K(p,b)/(B D^2)->1/2.

The exact Fisher increment is I(b||m)-K(p,b). Since log(1/B)=D^2/2, the claimed normalized limit is -1. This verifies sharpness of the B log(1/B) dependence at bounded old/recent masses. It does not realize these priors by the actual kinetic age source, and it does not rule out an improvement using that extra source structure.
