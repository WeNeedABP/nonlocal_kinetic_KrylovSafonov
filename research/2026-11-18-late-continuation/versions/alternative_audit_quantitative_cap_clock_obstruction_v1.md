# Independent audit of QHC31: cap slack versus the scalar clock

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: `notes/root_quantitative_high_power_cap_clock_obstruction.md`,
QHC31 v1, blob **d3821bd0023e7eee86e9fa52fa473fba46bd355a**.
Verdict: **NO_GAP_FOUND for the specified separately minimized,
fixed-profile, fixed-shape scalar method**.

I read the complete QHC source and its complete NHP31 antecedent,
blob `84d21297422aea14c95130d3bc3b3b9f8bd3bbb9`. The native premise
and the full-mark integrability interface are used at exactly their
stated scopes; simultaneous realization by a common field is not
asserted.

For a mark in the gain set, radial monotonicity implies
`|Bw|<2|U|`. Both receiving radii are therefore at most `3|U|`.
Since both profile values are positive, half their absolute difference
is at most `0.5(1+9|U|^2)^(p/2)`, which is at most
`(3^p/2)(1+|U|^2)^(p/2)`. This checks the exact constant C_p.

The feasibility threshold is exactly
`|xi|/(n-1)<=artanh(eta)`. The two stated receivers lie in
`[0,1+eta]`, have zero summed curvature D, and the exponential/cosh
identity in QHC6 follows directly from
`1+-tanh(t)=exp(+-t)/cosh(t)`. Convexity of the profile gives b>=0.
Off the gain set, the receivers x=y=1 produce a nonpositive current.
Thus the full stable scalar integral is nonpositive at every selected
output, with no truncated-mark step or independent amplitude cost.

On the positive eigenray, putting
`1+r^2=(N/C_p)^(2/p)` gives the shape term exactly as QHC7.
The clock inequality has the correct sign: it implies
`gamma>=S(U)-c I(U)>=S(U)` since c>=0 and I(U)<=0.
When `N>=C_p 2^(p/2)`, the bracket in QHC7 is at least
`N/(2C_p)`. For the remaining N, the output U=0 supplies
`gamma>=-Q`. The displayed c_* and C_* cover both ranges for the
positive physical determinant dilation Q. Hence QHC8 holds uniformly
over n and positive slack.

Replacing B by sB multiplies the stable mark integral by s^sigma and
leaves the gain-set supremum unchanged after substitution. It cannot
alter this sign-based lower bound. Finally,
`artanh(eta)-log(1+eta)=-0.5 log(1-eta^2)>=0` and `n-1>=n/2`.
These verify QHC9 and the divergence conclusion for every positive-
slack sequence whose literal powered cap receiver tends to zero,
including shrinking slack.

The note correctly excludes an exact eta=0 conclusion, shapes or
profiles changing with n, actual shared-output receiver constraints,
and the signed PES history current. The clock obstruction is not a
native-history counterexample or a resolution of the target.
