# Independent audit of QHC31: cap slack versus the scalar clock

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: `notes/root_quantitative_high_power_cap_clock_obstruction.md`,
QHC31 v1, blob **d3821bd0023e7eee86e9fa52fa473fba46bd355a**.
Review extended below to v2, blob
**b6a6ddd034ecd21b11b9540b226dadae666b44a7**, and v3, blob
**74f6a9b538c5a9d186131d20dc2ddbe329e92b85**.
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

## Covariance-uniform and general radial extensions

I read the complete added Sections 4--5 and reconstructed the age
derivative directly. With
`U=Gamma^(-1/2) S_r^(-1)Y`, one has
`r partial_r U=-M U`, where
`M=Gamma^(-1/2)D Gamma^(1/2)`. The symmetric matrix in the radial
shape derivative is consequently

    M+M^T
       =Gamma^(-1/2)(D Gamma+Gamma D^T)Gamma^(-1/2).

Cyclicity gives its trace `2 trD=2Q` without any commutation
assumption. In dimension 2d, its top eigenvalue is therefore at
least Q/d. The standardized physical mark matrix is injective for
every positive definite Gamma, and the gain-set bound already proved
uses no norm or condition number of that matrix. The clock is
required at every output, so selecting a different top eigenray at
each stage is legitimate. These facts establish the exact uniform
constants in QHC12, even for arbitrarily ill-conditioned covariance
shapes changing between stages. Each shape must remain fixed during
its own age derivative, as the source explicitly requires.

The constants are also uniform over `2<p<=P<infinity`: use the
positive infimum of the coefficient p/C_p and the finite supremum
of the already valid additive constants. No assertion is made for
unboundedly changing powers.

For the general radial profile, gain-set geometry implies both
receiving radii are at most 3r even if the profile has an initial
flat interval. Their profile values are at least varphi(0), giving
QHC13. Direct radial differentiation gives the factor
`varphi'(r)/(2r)` in QHC14. An unbounded convex nondecreasing
varphi is eventually strictly increasing, so its inverse at the
stated sufficiently large level is well defined. Choosing r_N
therefore makes all zero-curvature receivers feasible. The top
eigenvalue bound yields QHC15 uniformly in the covariance. Finally,
convexity implies
`r varphi'(r)>=varphi(r)-varphi(0)`, which tends to infinity along
r_N. This proves the qualitative divergence for every fixed smooth
convex radial profile satisfying the stated scalar integrability
convention. The local C2 bound supplies the same quadratic negative
mark bound; ratios at fixed U stay bounded on large marks by the
radial minimum.

Verdict for v3: **NO_GAP_FOUND at the enlarged scalar-method scope**.
The original v1 audit, blob
`c8bdcaefec52fceb55061d2d3dfe6ddaab35a23b`, is preserved in
`../versions/alternative_audit_quantitative_cap_clock_obstruction_v1.md`.
No actual shared receiving field, source-weighted history conclusion,
or target counterexample follows from this separately minimized
scalar obstruction.
