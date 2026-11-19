# Independent audit: current-target mirror capacity transfer

Date: 19 November 2026 UTC. Reviewer: adjoint-duality workstream.
Candidate: notes/mollification_current_target_mirror_capacity_transfer.md,
blob fb3c03d3a34b956635e25dc33abc327007fb1076.
Verdict: NO_GAP_FOUND in C1–C11 under the precise current-target scope.

The complete candidate was read. The complete inverse-Gramian source
f6fc988984a0e66f1d371c4c5d73feb1272dadf9 and exact mirror-current
source 9f6b30714c5459e2fba91c0d312930702b77895d were previously read
and independently reconstructed in this workstream.

## Chronology and carriers

The terminal variable in C1 is the actual post-CURRENT feature.
Consequently its current bridge and its squared root-jump capacity
depend on incoming history and the completed current mark, but not
the strictly future clock. This makes C5 applicable to C6. The same
argument would not permit insertion of a future-target feature without
its separate source window. The note states this distinction correctly.

Conditional Jensen pays the root difference at each fraction in the
unchanged original bridge law, including the bounded original row
factor. The clock-measurable mirror weight is retained. Its exact
fraction integral is (2b)^(-1) log(1+q ell_0). The inverse-Gramian
normalization gives ell_0 distributed as r^(-1/a)L with E L finite;
all mark sizes and both fraction endpoints remain.

## Rearrangement and integrals

For F bounded by C_0 A and integral F dnu=K, split at
q_0=(CA/K)^(1/a). Below q_0 use the total capacity; above it use
log(1+Dq)<=log(1+Dq_0)+log(q/q_0). The latter integral is exactly
q_0^(-a)/a^2. This reconstructs C7 for all A,K>0, with the declared
zero cases obtained by continuity.

The full weighted incoming mass is C A/(br). Cauchy in that same
measure gives C9 with its factor 1/b. Integration of
r^(-1/2) sqrt(log(e+A/(rK))) gives C10; neither clock truncation nor
a change of population carrier is used.

For risk-log, the small-lag reference measure has infinite dr/r mass.
The candidate correctly avoids a single Jensen inequality on that
whole range. On each dyadic band the mass is bounded by C A/b;
bounded Brier first variations and the mass-sensitive logarithmic
continuity modulus apply there. The small x=hK/A bands sum as
sqrt(x) log(e+1/x)^(3/2). If RK/A>1, the large x bands have a
trivial mass bound and number O(log(e+RK/A)), dominated by its square
root. This proves C11 also in that regime.

The result is an actual-current-target replacement only. It does not
identify the physical target t+r with the current target, and does not
complete the original signed source/current rectangle.
