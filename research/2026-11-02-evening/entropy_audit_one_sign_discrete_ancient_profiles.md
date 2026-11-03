# Independent audit of the one-sign discrete ancient profile theorem

Date: 2026-11-03. Auditor: `/root/entropy_gate`.

Source: `copy_one_sign_discrete_ancient_profiles.md`, frozen blob
`e09bde34f700815abd79f0e6bffd77ae61924140` (SDP1--6).
Result: **NO_GAP_FOUND** in its stated classical one-sign scope.

I read the complete proof and independently reconstructed the following
interfaces.

The anisotropic implicit Lyapunov function has the displayed drift
identity in all active dimensions. Its directional velocity derivative
changes both q and z, as required. Implicit rescaling pays its first
and second directional derivatives, and the small/large mark split
pays the full stable extremal. Choosing a fixed beta below sigma gives
strictly negative OU drift outside one compact set.

At a global minimum of F plus delta times that Lyapunov function,
the time derivative vanishes because time is a compact circle. The
receiving minimum and the ordinary gradient identity give precisely
minus delta times the UPPER Lyapunov extremal as a lower bound for
the original LOWER extremal minus drift. Outside the chosen compact
this is strictly positive. Thus all penalized minima stay in one
compact set, their limit attains the global minimum of F, and the
positive zeroth-order term forces that minimum to be zero. No growth
comparison with the Lyapunov power is needed here because F is
nonnegative.

The two OU impulse coefficient vectors have distinct ratios at
distinct times. Their block map is therefore invertible for the
entire 2d-dimensional terminal phase. Requiring the two large
DRIVING proposals, their universal lower-floor acceptance marks,
and no other proposals above a fixed small scale has positive
probability. Conditional on this driving configuration, the small
driving measures retain their compensators. Predictable acceptance
may still depend on the state, but the small-noise bracket stays
bounded by the stated stable upper estimate. This proves the fixed
open-ball support statement uniformly in the literal cutoff; it
does not prove a moving measurable-set hitting estimate.

At bases where the nonnegative phase cutoff is one, every changed
receiving value decreases. The extremal correction therefore has
the favorable sign asserted in SDP6. Replacing the minimizing row
by the lower row only below zeta makes an error of order
zeta^(2-sigma) for this fixed compact classical test. The correct
integrating factor is exp(ct). Its Dynkin inequality retains the
nonnegative TRUE post-exit value, so the fixed terminal open-ball
event contradicts the vanishing cutoff error.

Finally, direct differentiation of the ancient similarity variables
gives BF minus partial_r F minus gamma/sigma times F. Discrete scale
a has period sigma log a. The lower extremal inequality gives the
displayed periodic nonnegative supersolution inequality, and changing
sign uses the other extremal. Compact parabolic-annulus continuity
and discrete scaling pay the receiving growth gamma<sigma.

This receipt verifies the stated theorem, not the extraction of a
homogeneous tangent, a sign-changing discrete degree floor, a
viscosity extension, or the unrestricted ancient Liouville premise.
The source's exact provenance distinctions from AHO, FVO/GPO and
the positive adjoint homogeneous theory are retained.
