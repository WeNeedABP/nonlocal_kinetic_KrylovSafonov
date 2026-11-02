# Audit of the reference overlap, shared envelope, and reflected face

Date: 2026-11-02. Auditor: `/root/direct_route`.

Audited exact sources:

- `direct_constant_triple_overlap.md`, blob
  `1510967dea1c6bc38773225580a32f219dab587b`;
- `direct_shared_log_envelope_obstruction.md`, blob
  `98d9b649e634cc3cbcd2447366e693cb1586c7ad`;
- `direct_symmetric_log_meeting_face.md`, blob
  `8a9e10be662ed457f144842186de56843c95644b`.

Verdict: all three stated reference/local results pass. Their explicit
global comparison and inflow qualifications are essential.

For CTO, the two independent center/separation stable clocks have
amplitudes lambda/2, so each endpoint sum or difference has amplitude
lambda. Two separated positive Gaussian-clock atoms give a uniformly
positive definite kinetic Gram matrix. Bounding their sizes and the
remaining total subordinator mass has positive probability. The
conditional Gaussian density therefore has a positive compact lower
bound. This proves the claimed uniform overlap after kinetic scaling.
The signed total-variation identity gives E A<=4(1-theta), and the
bounded deficit 0<=4-A<=8 yields the displayed probability bound.
The pair-log product inequality on the common density part is exact.
No actual rough-row density is involved.

For SLE, the common smooth function can attain opposite endpoint values
at any two distinct phases. Its universal initial envelope is therefore
exactly 2B off the diagonal. The independent reference pair has zero
diagonal mass at each positive time, so a global supersolution majorant
dominating every such initial datum cannot fall below 2B. In contrast,
maximization of the two weighted logarithms is pointwise convex in f;
its endpoint choice gives exactly
(2-theta)B-theta log(2+delta). Smooth approximation is legitimate at
fixed delta under the finite sum of the two density measures.
Positivity of the semigroup proves the claimed SUBsolution sign for
the supremum of the individually evolved data. The zero-jump identity
also has the correct negative sign without a transport/jump commutator
assumption; g=0 gives the stated immediate countertest.

For SLM, at a common-position face the slot/velocity reflection maps
one included branch into another with exactly equal value. Both are
global maximizers only because both branches were included from the
start. Their inward spatial normal derivatives are opposite. Each is
nonpositive, so each is zero. Time-interior or backward-top placement
then supplies the separate time derivative sign. Thus CLO's actual
transport lower bound and receiving residual contradiction apply at
this local face. They do not apply at a temporal vertex with no spatial
inward direction or at an unhandled initial face.

Finally, the reflected branch's inflow debt is real. Along its outward
forward transport, positive T_pair P makes P increase; its backward
characteristic escapes the meeting face and reaches another inflow.
One cannot force that inflow value above the terminal barrier value
by the same positive derivative. This confirms that SLM repairs a
local normal term, not the full comparison geometry.
