# Independent audit of the fixed convex-transform interval obstruction

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Identifier: **CTI28-AUDIT**, version 1.
Verdict: **NO_GAP_FOUND** in the stated one-time, fixed-transform scope.

## Frozen source and dependencies

Audited `notes/product_convex_transformed_interval_current_obstruction.md`,
CTI28 v2, git blob `7f07a0a13f5fae3db010d87f0e8ee8cde3207d83`.
The source explicitly preserves its v1 under `versions/`.

The source uses FIO28's exact three-source full-interval construction,
all-mark nonpositive old-decision receiving costs, true KKT tangents,
fixed-contrast material margin and UNWEIGHTED square-increment budget.
I reconstructed those arguments while writing FIO28; its current v2
is `fddcd199f420b58d49f1ab9012341705d14391e5`. The v1 cited by CTI28
has identical mathematics; v2 only declares bounded auxiliary rows
when absolute integrability is claimed.

## 1. The transformed range and true optimizer

The chosen transformed center is ell/2, strictly inside
(ell-D,D). Therefore, for sufficiently small fixed s, every active
template value and each of the three actual decision thresholds
b+s c lies in a compact interior interval where Phi has positive
derivative. Here b=ell/2-s/2. Their sum is ell, and each actual
loss is s times the FIO template loss. Enlarging the admissible
decision interval cannot improve the old convex minimum, since
the same zero-subgradient breakpoint remains feasible.

The source's exact equalities E=s E0, A_j=s A_j0<=0 and t_j=t_j0
therefore hold. Inactive opposite coordinates remain zero; no
positive affine offset is applied to those inactive coordinates.
This distinction is needed for the common two-axis population and
is retained in CTI28.

## 2. Original PDE jet and the sign of the extra birth

Set u=psi(v), psi=Phi^{-1}, and impose the ORIGINAL raw equation
T u=-L_k u. Then T v=Phi'(u)T u and

    T v=-L_k v+B,
    B=(1/2)int k sum_± [
       v_±-v-Phi'(u)(u_±-u)]nu >=0.

This is the correct sign. Convexity of Phi makes B favorable for
the increasing interval loss, so it must be included before
claiming an adverse example; CTI28 includes it.

On the fixed compact active range, psi is C2 and Phi' is bounded
above and below by positive finite constants. Taylor's formula,
or the exact inverse-coordinate remainder, gives

    0<=v_r-v_s-Phi'(u_s)(u_r-u_s)
                                    <=C_Phi (v_r-v_s)^2.

No derivative bound depends on the large Gaussian-score parameter A.
Only the fixed transform and the subsequently fixed small range s
enter the constant. The proof requires C2 regularity, exactly as
v2 now declares; smooth Phi permits smooth raw profiles.

## 3. Quantitative competition with the adverse current

The FIO unweighted square budget, not merely its KKT-weighted
version, gives

    sum m_j int sum_± (Delta v_j)^2 nu
                       <=C s^2[A^{-sigma}+L^2].

Using 0<=t_j<=1 and k<=Lambda yields the actual favorable birth
bound C_Phi Lambda C s^2[A^{-sigma}+L^2].
The retained original adverse material margin is -c0 s A^{-sigma}.
Thus choosing one fixed positive s small enough before taking A
large leaves a negative margin at least -(c0/2)s A^{-sigma}.
The order of choices is correct and does not let s depend on A.

The auxiliary physical part remains nonpositive for every bounded
positive increment-even row, with any finite upper bound, because
every paired old-decision cost curvature is nonpositive separately.
For more general rows the same sign may be interpreted as an
extended nonpositive contribution when the complete current is
defined; no absolute-integrability conclusion is inferred merely
from positivity of q.

## 4. Common field and limitations

Distinct spatial slices permit the active own-coordinate profiles
to be embedded in one bounded C2 raw field. Their interior margin
allows the fixed buffer and central interpolation. The actual
source time jets obey the original raw equation, and the change
of variables retains their genuine Bregman birth.

This verifies a one-time current obstruction. It does NOT verify
a fixed future-strip original-PDE solution, a small native initial
deficit, or a time-integrated counterexample to the target. Fixed
smooth transforms are covered; alpha-dependent transforms need
their constants tracked again.

The post-averaging localized functional [B-C R]_+ is explicitly
excluded and is mathematically different. The last per-particle
identity is correct under the v2 declaration C>=0: when a<=c its
left inner term is nonpositive, and when a>c the two inner
expressions coincide. No post-averaging identity follows.

## Conclusion

All scaling factors, optimizer tangents, original birth signs,
square-budget normalization and parameter orders check. No repair
is requested beyond the two clarifications already incorporated
in v2. The full mathematical target remains unresolved.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
