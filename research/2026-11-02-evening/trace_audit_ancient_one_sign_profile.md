# Supplemental audit: no one-sign positive OU eigenprofile

Date: 3 November 2026. Auditor: `/root/trace_geometry`.

Source: AHO7 in `copy_ancient_homogeneous_ornstein_uhlenbeck_gap.md`,
blob `deac493c48f58a4eedffa7ce84dcab077b2ead56`.
AHO1--6 are unchanged from the independently audited source
`55b09fc9941a71545449124c5e140a7fb097cc11`.

Verdict: **NO_GAP_FOUND** in AHO7 and its strengthening of the ancient
classical homogeneous degree floor from sign-changing profiles to all
nonzero profiles.

The assertion used is precise: if F>=0 is globally classical, has
integrable sub-stable receiving growth, and satisfies

    M^-F-BF+cF<=0,       c>0,

then F vanishes identically. The confining drift B and the anisotropic
rho are exactly those of AHO1--2.

For every delta>0, `F+delta rho^beta` is proper because F>=0 and
rho tends to infinity. This does not require the growth exponent of
F to be below beta. At a global minimizing point outside the fixed
Lyapunov compact, the lower test is a constant minus delta rho^beta.
The complete receiving comparison and the matching drift derivative
give

    M^-F-BF+cF
       >=-delta(M^+rho^beta-B rho^beta)+cF>0.

The sign is correct, and the growth of the test is integrable because
beta<sigma. Thus every penalized minimum lies in one fixed compact.
Letting delta decrease to zero shows that F attains its global minimum
there. A positive minimum contradicts the positive reaction cF; hence
the minimum is zero.

If F is positive elsewhere, continuity gives a closed positive-volume
level ball. The fixed comparison box can contain that ball and the
zero minimum. With a compact nonnegative cutoff equal to one on the
comparison box, G=chi F is globally nonnegative. At every comparison
base the receiving modification only decreases the function, so

    M^-G-BG<=M^-F-BF<=-cF<=0.

Its selected minimizing row and fixed-test small-mark approximation
are exactly the already audited literal construction. Dynkin from
the zero minimum, retaining the genuine post-exit value, gives
`0>=a P(hit A)-e_zeta T_0`. The fixed-set hit probability is strictly
positive independently of zeta. Removing the cutoff proves the
contradiction.

Applying this to F, or to -F using the paired extremal inequalities,
rules out a nonzero one-sign profile. Combining it with the audited
small-degree sign-changing exclusion proves the stronger result for
all nonzero ancient profiles in the SAME classical, continuously
homogeneous, one-active-position scope. No unrestricted failure-profile
extraction, viscosity extension, discrete ancient extension, or target
regularity theorem is inferred.
