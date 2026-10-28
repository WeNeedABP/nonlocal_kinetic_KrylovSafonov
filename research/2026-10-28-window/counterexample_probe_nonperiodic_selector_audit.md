# Audit of the nonperiodic smooth-selector obstruction

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in NPS1--NPS5 and its exact diagnostic scope.
Frozen source: `reset_trace_nonperiodic_selector_obstruction.md`,
`335e95aff72b01207c6b91e9dc5b0d4520d09d76`.

The flat factor exp(-1/r^2) dominates every derivative of
sin(log(log(1/r))) on the cutoff's small-radius domain. Extending by zero
outside that cutoff gives a smooth bounded f flat at zero, and g=1+f
is strictly positive. At the origin the centered difference is exactly
twice f. In t=log(1/r), its selector therefore alternates lambda and
Lambda on intervals (exp(n pi),exp((n+1)pi)), whose lengths diverge.

For any fixed L>4P0, a sufficiently late boundary has adjacent constant
blocks of length at least L/2. On the centered length-L window, each
half contains floor(L/(2P)) full periods of any P-periodic reference;
the full-period integral is independent of the starting phase. Adding
the two half-costs and using

    (lambda-A)^2+(Lambda-A)^2 >= (Lambda-lambda)^2/2

gives the precise lower bound
contrast^2 (L-2P0)/4 per angular direction, uniformly over 0<P<=P0.
The P=0 angular case gives the stronger contrast^2 L/4 bound. No boundedness
of the competitor is needed for this lower estimate; infinite costs
are harmless. Reversing t to q=log r preserves periods and lengths.

The a.e.-base upgrade is also valid. On a fixed finite window, the
origin second difference vanishes only on a null sphere. Continuous
dependence on the base and dominated convergence give L2 convergence
of the selectors to the origin row. Distance to the UNION of all
bounded-period reference classes is 1-Lipschitz even if that union
is not closed. A strict optimized-distance violation consequently
persists on an open positive-measure base neighborhood.

For NPS4, the added nonnegative quadratic patch is disjoint from every
small receiver used near zero. In its own interior it gives the EXACT
second difference 2|w|^2, hence the constant-lambda row. Subtracting
the two alleged decompositions cancels an arbitrary shared deterministic
D. The difference of their references is still periodic with the same
P, while the difference of two residuals of squared norm at most B
has norm at most 2 sqrt(B). The strict lower bound above 4B therefore
contradicts such a decomposition. The open-base argument allows both
rows to be chosen from any a.e. good set at a fixed good time; it is
not a single-exceptional-base argument.

The conclusion is correctly limited to failure of a fixed B on
arbitrarily LONG windows. It does not identify or contradict the
qualitative theorem's chosen sufficient L_*(P0,B). The test is not
asserted to solve the kinetic PDE with controlled source, and its tiny
increment contributions are extremely small. Thus this is an exact
obstruction to automatic unweighted reference-class membership, not
to accurate test-weighted operator approximation or to the target
Holder estimate itself.
