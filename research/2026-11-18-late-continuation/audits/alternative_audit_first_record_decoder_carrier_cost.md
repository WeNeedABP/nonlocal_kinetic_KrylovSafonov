# Independent audit: first-record raw decoder and carrier costs

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: PRD31 v1,
`../notes/communication_first_record_decoder_and_carrier_cost.md`,
blob `cee7252776e7b42cbc34835c61f67ca0969ac3bf`.
Verdict: **NO_GAP_FOUND at its exact first-point / conditional-native scope**.

The complete source was read. I independently audited PRM31 v2
`ac2aca0e6498f2f6b51f8ab2f83a818033e9d80f` and authored the exact
FGP and RTB inputs; their actual-law and receiving conventions
were retained in this reconstruction.

1. On each frozen-offset segment the original auxiliary position Y
   does not jump at a velocity mark. Actual tag times avoid the
   finite deterministic grid almost surely. Thus g(t,Y) has exactly
   the same receiving and sending-position value, even for a merely
   measurable spatial decoder. Its sending evaluation is a lawful
   predictable positive compensand. The own RN retention probability
   is at most one. This gives accepted error at most k_tag E_i,
   without conditioning the process on a future event.

2. The common mass m=(3/16)r h k_tag gives the exact factor
   16/(3rh). The remote-velocity rate cancels for this observable.
   The nonnegative-field inequality
   h(V+w)<=delta_w^2 h+2h(V)<=(delta_w^2 h)_++2h(V)
   is exact. A bounded receiving-velocity interval has density
   dominated by a fixed multiple of the stable kernel at a bounded
   sender. PRD correctly requires the native raw-decoder comparison
   to be supplied on its actual sender compact; it does not derive
   a uniform global native comparison from the abstract FGP source.

3. From X_1-X_0=c Delta t and
   Y_i=X_i-(theta_i-T_*)d_i-a_i, subtraction of u Delta t gives
   exactly PRD5. The offset terms are paid by PRM's metric bounds
   at a fixed time strip and focus, provided its actual entrance
   budgets remain uniform when the penalties vary. The remaining
   term (c-u)Delta t is not removed by those bounds.

4. For actual high-velocity candidates v_i'=c-d_i, the focused
   intercept cancellation is a different identity and uses a
   different receiving observable. Its available own-field height
   bound retains B_i/m. Moving a bounded raw-decoder interval to
   velocity near c changes the domination constant against the
   stable kernel at a bounded sender; it cannot inherit the former
   fixed constant. The source makes no sharp lower-bound assertion
   for that alternative transfer.

The note correctly distinguishes a real rate cancellation from an
unpaid material/receiving transfer. It neither disproves all such
transfers nor establishes common physical-time occupation or the
target Hölder theorem.
