# Audit of the convexified contact-flow ledger calibration

Date: 2026-11-04. Auditor: `/root/kinetic_regularization`.
Source: `challenge_convexified_contact_flow_ledger.md`, frozen
`6ee5dc5a1d3a90cb01fc99c318f3708a74c46e76` (CFL).
Result: **NO_GAP_FOUND in the stated generic-envelope scope**.

The auditor independently obtained the matching-gradient issue
before reading the frozen note. This receipt checks the exact
written example and its limitations.

For `H_M=M(|x|-t)`, both matching active velocities preserve H
along their outgoing rays. The convex hull at x=0 also contains
zero. A path waiting for tau and then taking either ray has
`H_M=-M min(t,tau)` exactly. At horizon T, a loss bound C forces
`tau<=C/M`; its endpoint differs from one of the extremal endpoints
by at most C/M. Thus the uniformly budgeted endpoint sets remain
disconnected in the limit, even though the unrestricted inclusion
also admits every intermediate waiting time.

The smooth field `tanh(x/epsilon)` indeed leaves x=0 stationary,
so graph approximation alone does not restore that budget. For the
parameterized example, direct expansion of
`-Mt+Mxv-B(v-c)^2`, `v=+/-1`, gives precisely
`|Mx+2Bc|-Mt-B(1+c^2)`. Its maximizer is monotone in c, but the
extremal endpoint map still jumps from -T to +T. All initial values
on a compact center interval are independent of M.

The note supplies no original nonlocal classical field or source.
It consequently excludes only an unsupported transfer of topology
from an unconstrained inclusion to the finite-height viable paths.
It does not exclude a native source-controlled coverage theorem.
That restriction is essential and is correctly stated throughout.
