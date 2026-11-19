# Independent audit of perturbation-size normalization

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.

CANDIDATE: FPN32,
`../notes/root_forecast_perturbation_scale_normalization.md`,
frozen Git blob `4ec35b79ab8766a8c044bd39eb6d1f3d80bf6a8e`.

ACTUAL REVIEW: read and reconstructed the full candidate. The reviewer
is the author of the complete supporting FHP32 source at
`46fd1b7e58b7241903ba4a6913965de91fb85826` and has received and read
the independent source/likelihood review of that exact theorem. This
audit independently checks FPN's new scaling, whole-velocity domain,
final-time edge, norm conversion and parameter dependence.

VERDICT: **NO_GAP_FOUND**. The exponent can be chosen independently
of finite M in the stated proper class; the constant grows at most
as the explicit polynomial in FPN1. No unrestricted-class estimate
is inferred.

## 1. Fixed normalized theorem, exact rescaling

Applying FHP only to the class with relative-square bound at most one
gives a single beta and C0 depending on d,s,lambda,Lambda,N. With
r=r_*(1+M)^(-1/sigma), the FULL stable substitution u=r w gives
relative-square cost r^sigma M<=1. This includes every physical mark,
preserves evenness and ellipticity, and exactly preserves the finite
temporal forecast class. The transformed equation source is r^sigma h.
No approximation of a merely measurable forecast row is invoked.

## 2. All source and receiving points stay in the authorized domains

For t_end=min(1,t0+r^sigma/4), t_start=t_end-r^sigma, the center's
normalized time is in [3/4,1), since the original target excludes t0=1.
The original initial time is positive. For every point in the entire
rescaled strip [0,1]xB1xR^d, the original position differs from x0 by
at most |v0|r^sigma+r^(1+sigma), which is strictly below the available
distance to the spatial boundary for the displayed structural r_*.
The rescaled equation velocity ball lies in original B1 as well.

The position map is independent of v'. Thus each complete receiving
v' fiber maps to the full original velocity fiber at that same
original time and position. This is the full exterior-value convention,
not a bounded-velocity local chart with missing tails.

## 3. Nearby pairs, including the final-time edge

For Euclidean pair distance <=c r^(1+sigma), the displayed inverse-map
bounds give normalized coordinate differences bounded by a structural
multiple of c. Choose c sufficiently small to keep spatial and velocity
coordinates in the half balls and the earlier normalized time above
1/2. If t_end<1, the center has the uniform upper time margin 1/4.
If t_end=1, the second point's original t<1 itself gives its normalized
time <1, regardless of how small the center's distance to the final
edge is. No uniform nonexistent future margin is used.

The largest inverse-map factor is r^(-1-sigma), because 0<r<1.
The M<=1 estimate therefore gives FPN2, with norm factor
r^(-(1+sigma)beta). For all farther pairs the elementary supremum
bound gives the same seminorm estimate. This direct close/far split
requires no covering count or multiplicity factor.

Finally substituting r yields exactly
(1+M)^((1+sigma)beta/sigma), while the fixed r_* is absorbed into a
structural constant. The C^beta supremum term is already bounded.

## 4. The scope limitation is substantive

The conclusion fixes beta independently of M but still requires
M<infinity and permits the displayed constant to diverge with M.
Core replacement of a generic arbitrary row can make M diverge, so
this normalization does not provide a uniform passage to the full
unrestricted target or an estimate of FCF18's own-history defect.
