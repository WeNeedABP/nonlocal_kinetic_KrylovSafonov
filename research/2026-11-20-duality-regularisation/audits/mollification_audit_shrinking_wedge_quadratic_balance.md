# Audit of the shrinking quadratic age wedge

Date: 20 November 2026. Reviewer: `/root/kinetic_mollification`.

Candidate: `notes/challenge_shrinking_wedge_quadratic_balance.md`,
exact Git blob **3cdaf5671739f34a4c31858ff7b01737618599a9**.

Verdict: **NO_GAP_FOUND in the same-carrier finite-wedge and native
face scope.** This is a written review, not formal verification or a
proof of the residual tail estimate.

The complete candidate was read. The full exact TQB, DPW, QFF and
TNF inputs had also been read, and TDP/TNF were authored by this
reviewer. The following calculations were independently rebuilt.

For `F(t)=int_e^(H-zeta t) w M dh`, differentiation gives
`F'=int w partial_t M-zeta w(H_t)M(t,H_t)`. Since F is zero at
the closing corner, the physical derivative integrates to
`-Initial+zeta Sloping`. The negative age derivative integrates to
`Fine-Sloping-delta Bulk`. Their sum is exactly W4, including
the sign and coefficient `1-zeta`. There is no terminal segment
at the corner and no time-weight derivative.

At each fixed physical time,
`w(h)=w(H_t)(H_t/h)^delta`, with H_t a number during the age
comparison. DPW therefore gives W5 exactly. This remains valid in
the short final time strip where e>H_t/2, because DPW's finite
identity permits the oriented-interval cancellation. The genuine
Young allocations and a sufficiently small structural kappa give
W7 with its displayed fractions. No R-profile derivative belongs
to this particular entropy, as R only splits the physical generator
algebraically.

The conservative original law gives Source=0, while the live
height and literal exit estimates enter the QFF approximation of
the fine face. Their j-first order is unchanged. The wedge never
extends physical time beyond 1/4 under W1. The two fixed positive
anchor masses and continuity/positivity of K_h on the compact range
h in [H/2,H] give W8. Its positive initial face is independent of
the later flow and of the shrinking fine cutoff.

Consequently W9 is a legitimate necessary tail debit on the same
native sequence. It is an alternative to TNF's fixed-time discounted
rectangle, not an extra gain to add to that rectangle. The full signed
tail, its coefficient-information term, and any change of observer
remain separate obligations. The source makes none of those
unproved transfers.
