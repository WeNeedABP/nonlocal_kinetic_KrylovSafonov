# Independent audit of the stationary puncture-profile extension

**CANDIDATE_VERSION:** Complete SP1 statement and proof in
`stationary_profile_extension.md`, Git blob
`9d28016b82da95f1b612aa1fa9eeccbca9e6bdc5`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate spawned LLM reviewer, not
the author of SP1. The reviewer read the entire candidate. The reviewer had
previously read the project summary, checkpoint with exact full target, and
research procedure, and had independently reconstructed TP1–TP4. That earlier
review is recorded in `temporal_profile_audit.md`; its finite-cutoff support
dependency is therefore familiar to this reviewer, not a fresh independent
review of an unfamiliar dependency. The candidate's stated dependency
`temporal_profile_probe.md`, blob
`b3f822bbc2b38a37beda157ed6cca444e0ae7c24`, was hash-verified unchanged.
Author-status and earlier-audit labels were visible; the mathematical
adaptations below were checked directly. No formal verification or expert
certification is claimed. The reviewer did not edit the proof or root indexes.

**SCOPE_CHECKED_AND_NOT_CHECKED:** For every finite `d >= 1`,
`0 < sigma < 2`, and `0 < lambda <= Lambda`, the attained-global-maximum
statement for bounded continuous profiles on punctured whole phase space,
with the explicit local `C^1_X/C^2_V` regularity and upper extremal inequality.
This includes the degree-zero homogeneous corollary and does not require
the lower extremal inequality. No quantitative Holder estimate, uniform
oscillation contraction, nonhomogeneous no-attainment theorem, or conclusion
about the full target is checked or implied.

**VERDICT: NO_GAP_FOUND.**

**ISSUES:** No material mathematical gap located. The phrase “baseline large
proposals” uses the TP3 construction: their auxiliary uniform marks are chosen
below `lambda/2`, ensuring acceptance for every state. The argument does not
assume that moving a jump time makes the associated discontinuous skeleton
uniformly close to the original skeleton; separation is preserved directly
as reconstructed below.

## Puncture, operator, and stopped defect

Extending `U` by its attained supremum `M` at `(0,0)` makes it a bounded
Borel function on all phase space and preserves `U <= M`. Its second
differences, and thus the TP3 extremizing coefficient, are Borel and even
in the increment. At a base with `X != 0`, a velocity jump cannot receive
the missing point. At a base with `X = 0` and `V != 0`, only the singleton
increments `w = V` or `w = -V` can include that point in the centered
second difference. These sets have zero Lebesgue jump measure. Hence the
assigned value has no effect on any full or cutoff operator off the puncture.

The finite-rate proposal recursion with the explicit flow
`(X,V) -> (X-tV,V)` is globally defined even with this merely Borel extension.
For a state in the annulus `r < |z| < R` and a small increment
`|w| <= delta < r/2`, the entire velocity segment between `V-w` and `V+w`
stays at phase-space distance at least `r/2` from the puncture. A slightly
larger compact annulus controls its velocity Hessian. Thus the deleted
centered integral has absolute value at most
`C_(r,R) delta^(2-sigma)`, uniformly in pre-exit states.

The upper inequality and the selected maximizing coefficient give
`A_delta U >= -C_(r,R) delta^(2-sigma)` before exit. The finite-jump chain
rule can be stopped at the first annulus exit: transport derivatives are
bounded up to the boundary, and jump differences of the globally bounded
extension are integrable for fixed cutoff. The value at an exit overshoot
is defined, although no derivative there is needed. This gives SP1.3 with
the correct sign. Global continuity at the puncture is not used or claimed.

## Most fragile step reconstructed: steering while avoiding the puncture

Fix `0 < t_1 < t_2 < T` and let `r_i = T-t_i`. For initial state
`(X_0,V_0)`, the terminal state after jumps `w_1,w_2` is

\[
(X_T,V_T)
=(X_0-TV_0,V_0)+(-r_1w_1-r_2w_2,w_1+w_2).
\]

The scalar control matrix

\[
\begin{pmatrix}-r_1&-r_2\\1&1\end{pmatrix}
\]

has determinant `r_2-r_1 != 0`. Its tensor product with the `d`-dimensional
identity is therefore invertible. The preimage of the nonempty open target
ball `G` is a nonempty open set of control pairs `(w_1,w_2)`.

The excluded conditions are

\[
w_1=0,\qquad w_2=0,\qquad
V_0+w_1=0,\qquad V_0+w_1+w_2=0.
\]

Each is a proper affine subspace of the `2d`-dimensional control space.
A finite union of these sets cannot contain a nonempty open set, in any
`d >= 1`. Thus the target can be chosen inside `G` with both jumps nonzero
and with nonzero intermediate and terminal velocities
`V_1=V_0+w_1` and `V_2=V_0+w_1+w_2`.

This ensures actual phase-space separation from the origin:

- If `V_0 != 0`, the initial flight has phase-space norm at least `|V_0|`.
  If `V_0 = 0`, then `X_0 != 0` because the initial maximum is attained off
  the puncture, and the initial flight is the fixed state `(X_0,0)`.
- The intermediate and final flights have phase-space norms at least
  `|V_1|` and `|V_2|`, respectively, regardless of whether their positions
  pass through zero.
- Each jump consists of its left and right endpoint states, not the line
  segment joining its velocities. Both endpoints are already covered by
  the preceding flight bounds. A jump that crosses zero velocity in this
  geometric sense does not visit the intervening states.

Choose bounded mark neighborhoods small enough that the two nonzero jumps
remain away from zero and that all intermediate and final velocities remain
bounded away from zero. The initial segment is unchanged in the two cases
above. Consequently a fixed positive separation persists for all marks in
these neighborhoods and all sufficiently small time perturbations. Terminal
inclusion in `G` is preserved by continuity of the displayed terminal map.
Bounded marks and times in `[0,T]` also give a common finite upper bound on
the skeleton norms. There is therefore a fixed annulus and a positive path
tolerance around every such skeleton, including a positive endpoint margin
inside `G`.

This argument avoids the false premise that nearby jump times necessarily
produce nearby paths in the uniform norm. Only uniform separation and bounded
location of the resulting family of skeletons are needed.

## Conditional support probability and order of choices

Choose a threshold `rho` below the distance of both mark neighborhoods
from zero. In the TP3 proposal representation, require exactly one proposal
in each prescribed time/mark box, both with auxiliary marks below
`lambda/2`, and no other proposals with `|w| > rho` up to time `T`.
This event has positive probability independent of `delta < rho`.
Its two jumps are accepted for every possible preceding small-jump path.

Conditional on the entire large-proposal configuration, the remaining
driver on `delta < |w| <= rho` is independent. Its state-dependent accepted
sum `M_t` has zero conditional compensator by evenness and remains a
square-integrable martingale. The verified TP3 estimate gives

\[
\mathbb E\left[\sup_{t\le T}|M_t|^2\mid N_{\rm big}\right]
\le \frac{4\Lambda T|S^{d-1}|}{2-\sigma}\rho^{2-\sigma}.
\]

On the prescribed large-proposal event, compare with the skeleton having
those actual two large proposal times and marks. The velocity error is
exactly `M_t`, and the position error is `-integral_0^t M_s ds`. Thus

\[
\sup_{t\le T}|Z_t-S_t|
\le (1+T)\sup_{t\le T}|M_t|.
\]

Decreasing the fixed threshold `rho` makes the conditional probability of
exceeding the previously chosen path tolerance at most one half. Although
the large-proposal probability can decrease, it stays strictly positive.
Multiplication by this conditional success probability gives a fixed
`p_0 > 0`, uniformly for all sufficiently small
`delta < min(rho,r/2)`.

The annulus, tolerance, and threshold are fixed before sending `delta` to
zero. On the successful event the process has not exited the annulus and
lands where `U <= M-gamma`. Since `M-U` is nonnegative everywhere for the
chosen extension,

\[
0<\gamma p_0
\le\mathbb E[M-U(Z_{T\wedge\tau_{r,R}})]
\le C_{r,R}T\delta^{2-\sigma}\longrightarrow0.
\]

This proves the claimed contradiction without an infinite-rate process,
an unconditional probability subtraction, or derivative estimates near
the puncture.

## Homogeneous corollary and dependency checks

The surface
`S = {|X|^(2/(1+sigma)) + |V|^2 = 1}` is compact and disjoint from the
origin. For any nonzero state, put

\[
c=|X|^{2/(1+\sigma)}+|V|^2>0,
\qquad r=c^{-1/2}.
\]

Then `(r^(1+sigma)X,rV)` lies on `S`. Degree-zero homogeneity makes its
profile value equal to `U(X,V)`. Continuity on `S` yields an attained
maximum there, which is consequently a global maximum on punctured phase
space. The first part applies. No smoothness of the surface itself is
required.

The only substantive imported argument is the finite-proposal construction,
stopped identity, and conditional small-jump estimate in TP3 at the exact
frozen dependency stated above. The changed drift and annular localization
have been checked here. The proof does not depend on CP8 or any external
support theorem. Its conclusion remains a qualitative obstruction for the
specified stationary profiles; it supplies no uniform modulus and does not
resolve the full target.
