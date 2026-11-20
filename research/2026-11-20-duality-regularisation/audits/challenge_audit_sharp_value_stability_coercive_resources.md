# Independent audit of sharp-value coercive and posterior stability

Date: 20 November 2026. Auditor: `/root/native_challenge`.

Candidate: `notes/mollification_sharp_value_stability_and_coercive_resources.md`,
exact Git blob **0ddfcfc7eb8586835fb960a6539e83c024688fa4** (SHS34).
The complete candidate was read. SHM and NSW were read in full and
independently audited by this auditor; SCV is this auditor's source.

**Verdict: NO_GAP_FOUND in the declared actual feasible near-optimal
native-family scope.** No fixed-test multiplier is needed for S7--12.

The stopped full F occupation splits exactly into live H, stopped P,
and the frozen post-exit H contribution. Thus S3 and its sign in S4
are correct, with a structural original-source constant. Every overshoot
is retained and both pieces of D_extra are nonnegative.

SHM's same-output gap bounds B by alpha H_live/s_alpha plus the full
observer error. Since alpha d tends to zero, this upper bound lies in
the increasing part of B-B^2/T. The denominator correction is
O(alpha^2 d)=o(alpha), uniformly in the stated allowance range. Hence
S6 has an honest O(alpha) error. Comparing the matching lower value
to Q_alpha(y), y=C_actual+C0-D_extra, and using Q'>=alpha/2 proves
(d-C_actual)+D_extra<=C. If y>=d the same inequality follows directly
from y's definition. There is no missing sign case.

The coercive occupation bound and weighted complete exit-height budget
therefore follow on the actual near-optimal law. At an exit by T0<T,
the frozen P contribution is at least (T-T0)c R_j^beta_P, proving S9.
This is correctly not an endpoint live-mass claim.

For the posterior refinement, S1 and the monotonic scalar risk give
B=alpha d+O(alpha). Expanding the square verifies exactly

    int a m^2-B^2/T
      =int a(m-B/T)^2+(B/T)^2(T-int a).

Its left side is (B-B^2/T)-J, so the matching value gives the stated
O(alpha) bound. Replacing B/T by alpha d/T changes the square by only
an O(alpha) error. In fact the same expansion also retains a joint
bound with theta^2(T-int a); no mass loss was hidden. The relative
minority error tends to zero because kappa>1/2.

These statements concern observed populations and actual full stopped
resources. They do not permit subtracting physical rate measures,
replacing a future-prefix receiver by a sender, or discarding the
positive common time level. Those restrictions remain explicit.
