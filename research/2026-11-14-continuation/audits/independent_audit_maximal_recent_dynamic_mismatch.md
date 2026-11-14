# Independent audit of maximal dynamic mismatch on recent descendants

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Outcome: **PASS in the stated scope**. No substantive correction requested.

Exact audited source:

- RDI v1, `notes/maximal_dynamic_mismatch_on_actual_recent_sources.md`,
  Git blob `9fb5f3f16250a8f5f2550ab6a57bdb02332512f2`.

The audit reconstructed the maximal parameter argument, the conditional
potential transfer, the actual descendant chronology, the simultaneous
first-moment fidelity, and the single inverse-horizon-age corollary.
The claims concern values and future occupation. They do not assert a
generator for a state-selected parameter or an instantaneous receiving
transport/curvature trace.

## 1. The maximal work field has a genuine conditional potential bound

At a fixed native stage and on the common buffer t<=T_1-D, the limit
E_delta=Ghat_delta-H_(kappa_ref delta)->0 as delta decreases to zero
uses continuity of the fixed field, its positive velocity approximation,
and stochastic continuity of the unchanged actual law. No uniform
native-index rate at zero is needed. For each positive lower parameter
cutoff, the fundamental theorem of calculus applies to the diagnostic
parameter. Sending that cutoff to zero gives RDI2, including the case
of an initially infinite derivative integral.

The common buffer is essential: every positive delta<=D has the SAME
physical-time domain ending at T_1-D, so DGS14 and the conditional
curvature budget can be integrated in delta. Tonelli gives

    E_(a,z) int B_D <= C D W(a,z) <= C D Psi(a,z)

from every starting phase. If the start is after the buffer, the work is
zero. This is not a supremum of separately bounded potentials: it is
one Borel nonnegative work field, with the supremum paid by its
parameter derivative. A rational-parameter supremum is legitimate by
the positive-parameter continuity. The derivative bound also gives the
required integrability along every actual started law.

## 2. The receiving step preserves the small factor D

RDI uses NCT15 with H_0=W_(B_D), which is pointwise at most C D Psi.
The positive centered convolution estimate then yields

    sup_(0<l<=1) K_l^g W_(B_D) <= C D [Psi+K].

The same native source and the conditional gap/curvature budget pay
the original occupation integral by C D d_j. This is the direct
maximal-gap argument; no general strong L1 convolution maximal theorem
is being used. The factor D remains outside because domination of the
raw potential is pointwise and linear.

The receiver is exactly NCT's full-tail Student channel normalized by
its actual rate kappa_l g_l/g. RDI does not rename this state-dependent
rate a constant, discard a companion branch, or replace the continued
law after the event. Predictable scale choices can be represented on
the retained premark history, as stated in the source.

## 3. The descendant estimate is a positive Fubini calculation

For the actual source cohort in RDI5, integrate physical time first
after each birth. Its nonnegative age density is bounded by C_age/h.
Therefore its B_D occupation is at most

    (C_age/h) int ds N_s K_(l_s)^g W_(B_D)(s,.),

which gives C(D/h)d_j. This is an estimate on the actual receivers and
their actual future paths. No reference future or receiver occupation
density is invoked. The source-age parameter is fixed while this
calculation is made; no zero-age passage is interchanged with a native
limit. A scale selected at a descendant state is allowed only in the
VALUE mismatch, since the single work field B_D dominates all such
values. RDI correctly withholds a corresponding generator statement.

## 4. Simultaneous fidelity and the horizon band

DGW's nonnegative complementary Bellman majorants dominate the entire
dynamic family pointwise. Their actual receiver values have integrated
linear cost by the centered convolution and their own native curvature
work. Supermartingality after each receiver and total age mass at most
one preserve that cost on the cohort. Combining this with the already
maximal B_D estimate gives RDI7 as a strong first-moment, all-delta
statement on the common buffer. It is not inferred from ASM's generic
weak (1,1) event estimate.

The optional scaled jets use established pointwise relative velocity
derivative and smoothed-current bounds. Thus their suprema follow from
the same supremum of binary receiving error. They add no horizontal
transport derivative.

On r<=T-t<=2r, multiplication by 1/(T-t) costs at most 1/r.
The bound C D/(h r)d_j is therefore literal, and D<=c h r pays this
single inverse-age factor. A further fixed bounded horizon integration
adds only its interval length. The claim does not extend to arbitrary
unweighted parameter diagonals outside the common buffer or to a
supremum of |E_delta|/delta.

## Scope retained

RDI supplies a real source/descendant interface with an explicit D/h
price and a valid maximal parameter repair. It does not pay an
instantaneous receiving A_gF or T H_u trace, a free kinetic future,
or the complete current's remaining spatial and source faces. The
original target remains unresolved.

Exact supporting versions read for this audit:

- DGS v1, `a83e01c97a39d8a8b9fe012d2f33c076008c6418`.
- NCT revised v1, `9b23fb066a3b466bf412bba2e0d57dbf05e37aef`.
- DAF, DGW, VSC/VSR/SVS and PSW were previously reconstructed in this
  run; their roles here are the exact roles recorded in RDI's source
  bindings, not additional unproved transition regularity.
