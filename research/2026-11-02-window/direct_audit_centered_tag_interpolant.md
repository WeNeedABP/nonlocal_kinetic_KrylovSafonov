# Independent audit of centered tagged interpolation compactness

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Frozen source: `current_centered_tag_interpolant_compactness.md`,
blob `aed157edbad581c9531919db1f99688b84bb714a` (CTI).
Verdict: **NO_GAP_FOUND** in the exact posterior and marked weak-limit
scope. The two regular-pressure trace debts remain unresolved.

## 1. Exact pointwise identities

For W=v-v' and c=E V, the interpolant satisfies

    W I_T(c)=T(c-v')-T'(c-v).

Its squared numerator is at most L^2(|v-c|+|v'-c|)^2. Integrating
against rho/(2D) times the independent posterior pair gives the
constant 2 L^2 sigma in CTI3. At W=0 the pressure is zero; excluding
that set only improves this upper estimate, even if the two tags
there differ. The signed identity uses W times this numerator, which
also vanishes at W=0, and expands to exactly sigma E T.

Cauchy--Schwarz first on the pair measure and then over the compact
base gives CTI4 and CTI6 with the displayed sqrt(2) factor. Thus small
PRESSURE mass pays the centered interpolation error; no inverse-speed
moment is hidden in this argument.

## 2. Mean-mark tightness and weak passage

The identity used in CTI8 reconstructs as

 E[W^2(V^2+V'^2)]
   =2 E[(V-c)^2 V^2]+2 Var(V) E[V^2]
   >=2 Var(V)c^2.

Its pressure prefactor therefore yields sigma c^2 bounded by the
second pair-label moment. PWM's H6 scope pays that moment on the
retained charts. Bounded tags need no separate tightness estimate.

I checked that the passage retains c as an additional mark; it does
not infer convergence of that mark from ordinary-rank convergence.
WCP removes diagonal pressure before multiplication by I_T, CTI6
removes the corresponding centered interpolation error, and tightness
removes all remaining mark tails by the same square estimate. Away
from the diagonal on compact mark sets, I_T is continuous, so weak
convergence identifies the signed limit. Local nonnegative base tests
and lower semicontinuity pass the square bound to the disintegration,
which proves CTI11 almost everywhere.

The actual joint-history-label identification requires continuity of
the admitted labels at meetings. The note states that premise instead
of assigning it to arbitrary Borel labels. For the HLS/MDF count
labels it is an actual property of the selected jump source.

## 3. The defect formula is finite but is not a cancellation

On regular pressure, the velocity anchor selects a unique endpoint
u outside the diagonal. Its tag is bounded, and

    T_*=I_T(c)+(u-c)s_T

holds pointwise. Even if s_T alone has no integrable absolute value,
the combined center-shift term is the difference of the bounded tag
and the square-integrable centered interpolant. This proves its
integrability without a zero-times-infinity convention.

Integrating gives exactly CTI13. The quantity b is the weak limit of
sigma_e a_e, not an independently identified ordinary posterior tag
mean. Likewise the extra mark c has not been identified with u.
Their two displayed defects are finite and may cancel, but no such
cancellation is proved here. The note preserves this distinction and
does not claim compactness of the uncentered tagged current.
