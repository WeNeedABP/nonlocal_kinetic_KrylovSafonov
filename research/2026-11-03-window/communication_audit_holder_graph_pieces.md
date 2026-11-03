# Audit: positive-mass Holder graph pieces

Date: 2026-11-03. Auditor: /root/communication.
Verdict: NO_GAP_FOUND in the corrected regular-piece scope.

Read in full:
pairing_holder_piece_graph_carrier_exclusion.md,
corrected blob 873354fc47879f636f852ff04d460d1189db5bbb.
The earlier 850d6ca442a1beecdee25f1f1557db906d6a45ea version is
superseded by its explicit gamma<=1 restriction and the separate
bounded-piece argument for gamma>1.

The BGS dependency a935b84da29d86a1e3d7c55344cef92f1fe33aad
was independently audited in
communication_audit_burgers_graph_tubes.md,
1c654667c113c3419eb612ed82a242623f896319.

## AHP1. Restricted extensions

For 0<gamma<=1, |x-y|^gamma is a metric. The coordinatewise
infimum in HPG3 is finite even on an unbounded E: comparison
with one y_0 gives a finite lower bound by the metric triangle
inequality, and y_0 gives a finite upper bound. It agrees with
the original values and has the displayed global Holder bound.
The vector norm costs only sqrt(d).

For gamma>1 the corrected note exhausts E by bounded pieces,
where the power estimate is a Lipschitz estimate with constant
H D^(gamma-1). This is the valid reduction; no metric extension
for an exponent greater than one is used.

The terminal restriction is a subset of the extended graph, so
the BGS tube estimate implies its zero mass. Countable unions
then cost no uniform extension constant. No countable regular
decomposition of an arbitrary Borel graph has been asserted.

## AHP2. The critical concave majorant

For h(r)=o(r^gamma_*), the function
p(u)=sup_(u<=s<=D)h(s)/s is nonincreasing and has an integrable
upper bound C u^(gamma_*-1)+C on (0,D).
The primitive rho(r)=int_0^r p(u)du is increasing, concave, and
dominates h(r), since rho(r)>=r p(r)>=h(r).

Given epsilon>0, split the supremum into s<=a and s>=a.
This gives p(u)<=epsilon u^(gamma_*-1)+C_a for u<=a, and hence
rho(r)<=epsilon r^gamma_*/gamma_*+C_a r.
Thus rho(r)/r^gamma_* tends to zero.

Continuing with any nonnegative terminal slope no greater than
the final left slope preserves concavity. An increasing concave
function vanishing at zero is subadditive, so rho(|x-y|) supplies
the same coordinatewise extension argument. If it is not
identically zero it is positive at every positive distance.
Only the uniform small-scale little-Holder modulus is used by
the BGS mollification proof; the linear continuation at large
distances is harmless.

The stated bounded-piece exhaustion retains an explicit
restricted modulus. It is not a Lusin or graph-density theorem.

## AHP3. MFR and the exact remaining gate

On each MFR carrier,
x=A+tA^2+qt+b and v=A^2+q. The derivative of the corresponding
readout is 2A/(1+2tA), bounded by 2a_* on A in [0,a_*].
Each carrier therefore is one Lipschitz graph piece. Outside
MFR's exceptional null time set, their countable union carries
its whole ordinary law. BGS would exclude that union for an
admissible full row, consistently with MFR's explicit predictable
atomic corrections and missing original stable characteristics.

This application is compatible with MFR's unconditional
all-projection Frostman bounds; those bounds alone do not imply
graph-piece nullity. The latter uses the actual transformed
conditional row.

The measure-specific necessary roughness for a positive-mass
Borel decoder follows exactly by applying the restriction
theorem to any proposed regular positive-mass subset. It does
not exclude an arbitrary Borel decoder or resolve the kinetic
Holder target. The missing bridge is still an actual source/row
argument producing such a regular restriction or approximants
whose slope is below the paid BGS decoding scale.
