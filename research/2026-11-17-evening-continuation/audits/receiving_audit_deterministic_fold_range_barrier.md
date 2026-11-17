# Independent audit: deterministic raw-fold range barrier

Date: 2026-11-17 UTC. Auditor: `/root/receiving_exit`.
Identifier: **DFB28-A2**, version 2.
Verdict: **NO_GAP_FOUND** in the stated deterministic-barrier, true-cutoff
and fixed-output power-source scope. No full shifted-current estimate
or unrestricted regularity theorem is inferred.

## Exact reviewed candidate and dependencies

- DFB28 v2, `../notes/material_deterministic_fold_range_barrier.md`,
  blob `9c1127952e835436345db351fdbb8f8df5760c76`.
- AHB, `research/2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
- CPB v2, `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`.

All three exact local byte hashes were checked. The full candidate and
AHB source were read; CPB's original-row comparison, native fold algebra,
true-range moments, actual common realization and clipped fidelity were
reread at their use-points.

## Reconstruction

AHB3 provides the deterministic fixed-strip gauge before taking any path
supremum: the time and anchor coordinates are bounded on a prescribed
strip, leaving `R_H<=C_H(1+|v|+|x|^(1/(1+sigma)))`. The proposed Q
therefore dominates R_H squared. The inequality
`alpha(1+log R)R^alpha<=C[alpha+R^(2alpha)-1]` is uniform for R>=2;
writing y=alpha log R separates the two elementary terms alpha e^y and
y e^y. The doubling of the exponent is essential and is retained.

For transport, set p_kin=1+sigma and A=1+(1+|x|^2)^(1/p_kin).
The velocity supremum of `|v|(A+|v|^2)^(alpha-1)` is bounded by
C A^(alpha-1/2). Multiplication by |grad A| produces exponent
`(alpha-sigma/2)/p_kin` in (1+|x|^2), which is nonpositive in the
stated range. Differentiating Q^alpha supplies the remaining alpha.

For the complete velocity generator, the vector `(sqrt(A),v)` has
length R. A perturbation |w|<=R/2 keeps its squared length between
R^2/4 and 9R^2/4, so the stated Hessian bound applies on the entire
Taylor segment. Integrating its |w|^2 majorant gives
C alpha R^(2alpha-sigma). On the complementary mark set the rescaled
logarithmic singularity near y=-e is uniformly locally integrable,
including a tending to zero. The stable weight is bounded near that
point on |y|>1/2. At infinity, the exponent 2alpha is separated from
sigma. Applying the same estimate to both orientations proves the
ABSOLUTE full second-difference estimate, not merely a signed principal
value. Since R>=1 and 2alpha<sigma, the global bound is C alpha.

The first and second barrier moments follow from
`Q^alpha-1<=alpha(log Q)Q^alpha` and the common beta maximal moment.
For the second moment the relevant velocity power is 4alpha, still
strictly below beta because alpha<=beta/8; the logarithms fit in the
remaining fixed gap. No growing raw W_j moment is needed.

The classical correction is legal on both parts of phase space.
Inside the full 2R_j approximation box, H_j differs from the ancient
fold by at most delta_j. Outside it, at least one cutoff equals one,
so 2M_j covers the entire possible negative raw fold. The pre-exit
transport of both cutoffs is zero, and the x cutoff is unaffected by
velocity marks. The absolute stable generator of the velocity cutoff
is C M_j R_j^(-sigma) by bounded smooth-cutoff scaling and the row
upper bound alone. At a true exit, including its actual overshoot,
its expected value is at most C M_j R_j^(-beta). Both vanish at fixed
alpha in the declared order. No stopping value is projected onto the
boundary and no future overshoot is used as a current-time field.

The strengthened fold inequality DFB15 follows directly from CPB's
pointwise algebra. Its terms before simplification are
`-(lambda/4)|delta_w^2 H|-(lambda/2)R_w`; the inequality
`|delta_w^2 W|<=|delta_w^2 H|+R_w` leaves exactly
`-(lambda/4)A_W-(lambda/4)int R_w nu`. The time-independent deterministic
barrier has ordinary absolute generator C alpha plus the explicit
cutoff error. Version 2 adds `D_(alpha,j)(H-t)`, with D dominating that
combined upper bound. Its time derivative is exactly -D and its jump
generator is zero. Thus the COMPLETE barrier drift is nonpositive on
the pre-exit box, including the cutoff term. The addition remains
nonnegative up to H, preserves global positivity at every true receiver,
and costs at most H D=O_H(alpha)+o_j(1) in the native moments. It does
not remove any nonnegative Tanaka loss.

Finally Htilde>=alpha implies its conditional mean m_H>=alpha under
ANY of the declared positive Gaussian observations of the same parent.
Its mean is O(alpha) after the fixed-alpha j limit, using CPB fidelity
and H_j<=|clip W_j-I|. Jensen gives the power correction
O((log L)^(-p)); the barrier now contributes no positive drift.
Testing only the remaining O(alpha^2) native fold error against
`a p m_H^(p-1)` gives the improved rate
`C_H p alpha (log L)^(-p)`. Fixed-alpha
source errors may be multiplied by alpha^(p-1) before they are sent to
zero. The candidate does not exchange this limit with alpha tending
to zero.

## Scope retained

The proof supplies a deterministic adapted positivity barrier and a
native fixed-output source estimate. Htilde may be unbounded above;
only its stated moments and its positive lower bound are used. The
result does not assert a Gaussian current for subtracting its power,
a sign for a shifted receiving commutator, or a favorable positive-part
curvature. Those are explicitly still open in the candidate.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.

Version 2 reread the exact time-correction changes in DFB28 v2 and
verified their source, moment and true-receiver scope. The exact
previous audit is preserved at
`../versions/receiving_audit_deterministic_fold_range_barrier_v1.md`,
blob `ccfad20c76b4415d9ec0a3eb14d2cf122c0bc7c9`.
