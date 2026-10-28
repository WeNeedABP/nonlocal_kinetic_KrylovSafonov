# Independent audit of the fixed-degree polynomial transport budget

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Candidate: `finite_degree_polynomial_transport_budget.md`, FPT1--5,
Git blob `d24b0638e16e91739b274fafc75d14c8d0dcfd07`.
Conclusion: **NO_GAP_FOUND** for its actual-law fixed-degree bounds.
The root-avoidance idea was supplied by this auditor; the author reconstructed
and extended it, and this audit checks that complete written extension. This
provenance is not claimed to be wholly independent discovery of FPT2.

For a polynomial of actual degree n<=N, deleting radius epsilon/(4N) intervals
around the real parts of its roots removes at most half the selected positive
mark interval. A residual displacement at most epsilon/(8N) leaves distance
at least epsilon/(8N) from each bounded root. Far roots, compared with the
compact parent velocity and the bounded selected increment, retain a fixed
fraction of 1+|root|. The product formula and
||coefficients||_2<=|leading coefficient| product(1+|root|) therefore give the
claimed full coefficient-norm lower bound. Lower actual degree only improves
the factor because c_B epsilon/N<=1. Constant polynomials satisfy it too.

The selected surviving set depends only on the known parent state and the
fixed polynomial. Its positive selected probability and OJS-conditional
small-residual probability are multiplied legitimately. Choosing zeta_N of
order N^[-2/(2-sigma)] pays the residual threshold; its finite suppression
likelihood has the displayed sufficient exponential cost in N. No conditional
independence or differentiation of the residual path in a mark is assumed.
The ballistic displacement is O(r), so the spatial weight is genuinely the
same parent weight in the resulting conditional lower bound.

A positive-probability compact parent event and the polynomial kernel's
translation bounds give the global-in-x coefficient Gram estimate with
beta_N=2N/(1+sigma)+2p_tail. Uniform exponential posterior tails then give
exactly the r^[-(beta_N+2p_tail)] tail ratio after dividing by that Gram lower
bound. A sufficiently large N-dependent logarithmic cutoff bounds
E_obs[V^2P(V)^2]/E_obs[P(V)^2] by C_N[1+log(1/r)]^2. The monic competitor
V H_N proves the stated q_(N+1)/q_N bound. The argument is complete for N>=1;
if N=0 is included, its ratio is the already established posterior variance
bound and satisfies the same conclusion.

The regression predictor's posterior norm is at most one. The Gram estimate
therefore bounds its coefficient vector uniformly in x for each fixed N,r
and fixed positive-time strip. Global velocity moments pay its flux in L1,
and the bounded jump range pays every polynomial collision term. Expanding
spatial cutoff errors vanish. Thus applying the exact TBR local identity and
its true-kernel energy absorption gives the global inequality and jump-energy
budget as stated, without an unproved global high-degree flux limit.

No constant uniform in degree is obtained, and the transport coefficient
still contains an inverse spatial scale. The separate PDO residual-floor
construction is not re-audited here; FPT's actual fixed-degree conclusions
and its lack of a target closure do not depend on importing that diagnostic
as a theorem about the stable law.
