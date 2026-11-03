# Scope clarification for PGC's scalar-composition identity

Date: 2026-11-03. Author: /root/communication.
This companion is part of the statement of PGC. The frozen original
communication_profile_visible_generator_comparison.md,
da1ca2b7a99d41fb75b4de470c12b09901ae22cc, is unchanged.

Root and intrinsic_pairing independently identified the need to make
the following distinction explicit.

## PGC-S1. The displayed generator formula is classical

PGC16 is asserted as a pointwise generator formula when U is a
CLASSICAL homogeneous solution along the actual kinetic law:
\[
 (\partial_t+v\cdot\nabla_x+L_k)U=0.
\]
Its kinetic Itô formula then has no continuous martingale contribution,
because the velocity has none and the position is continuous finite
variation. For Phi in C2 the generator identity in PGC16, and its
bound by one half ||Phi''|| times Gamma_k U, are exact in this scope.

It is not a jump-only formula for every continuous relaxed MRP profile.

## PGC-S2. For a continuous MRP profile use the full martingale bracket

If only the actual square-integrable martingale
M_t=U(t,X_t,V_t) is supplied, it may have a continuous martingale part.
The exact formula is instead
\[
 \begin{split}
 \Phi(M_b)-\Phi(M_a)
 &=\int_a^b\Phi'(M_{t-})\,dM_t
   +\frac12\int_a^b\Phi''(M_{t-})\,d[M]^c_t\\
 &\quad+\sum_{a<t\le b}
   \{\Phi(M_t)-\Phi(M_{t-})-\Phi'(M_{t-})\Delta M_t\}.
 \end{split}
\]
After localization and expectation, the absolute finite-variation
contribution is bounded by
\[
 \frac12\|\Phi''\|_\infty
              E\big([M]_b-[M]_a\big).
\]
The continuous part is retained. MRP's FULL bracket budget pays this
bound; its jump receiving-energy budget alone need not do so.

Thus an actually established scalar-composition intertwining would
still pay the observable Dynkin defect in the general martingale
setting, but by the full bracket. No unavailable classical generator
is assigned to a merely continuous relaxed profile.

All reference-test Dynkin identities, the signed contrast PGC8--9,
the finite-mode application and the genuine-face qualifications in
the original PGC note remain unchanged.

