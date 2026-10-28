# Holder regularity with time-dependent sliding logarithmic envelopes

Date: 2026-10-28. Author: `/root/reset_trace`. Status: new proper-class
theorem candidate; fresh independent audit requested. The argument uses
the original classical sequence throughout its time-measurable closure.
It does not assert pointwise viscosity stability at arbitrary measurable
time sections, and does not resolve the unrestricted target.

## TSL1. Exact additional hypothesis and conclusion

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda and B>0. Set

    dmu_log(w)=|w|^(-d)dw,       w!=0.

There exist L_*>0, gamma_*>0 and C_*<infinity, depending only on
d,sigma,lambda,Lambda,B, with the following property. Keep every domain,
source, receiving-velocity and classical convention of the exact saved
target, with sigma=2s and multiplier
`K(t,x,v,v+w)=k(t,x,v,w)|w|^(-d-sigma)`.

Assume there are deterministic Borel even functions a(t,w),e(t,w),
independent of x and v, such that

    lambda<=a(t,w)<=Lambda,       0<=e(t,w)<=Lambda-lambda,
    |k(t,x,v,w)-a(t,w)|<=e(t,w),                         (TSL1.1)

for almost every increment at each admissible good base, and, for almost
every physical time t and EVERY r>0,

    int_(r<|w|<exp(L_*)r) e(t,w)^2 dmu_log(w)<=B.        (TSL1.2)

The source/equation exceptional sets are handled in the inherited
essential-bound classical convention. No time continuity or time
modulus of a,e is assumed; their dependence on increment direction is
also unrestricted. One common envelope is required across all x,v at
each time. Equivalently the displayed window condition may first be
imposed for rational positive r on one full-measure time set: continuity
of the finite-window integral in its log center then supplies all r.

Then the exact Euclidean interior estimate holds:

    ||f||_(C^(gamma_*)((1/2,1) times B_(1/2) times B_(1/2)))
       <= C_*[||f||_(L_infinity(D))+||h||_(L_infinity(Q))].
                                                               (TSL1.3)

The constants are uniform over all permitted time dependence and all
coefficient choices. The window length is qualitative, not numerically
specified. Longer-window bounds with the same B imply (TSL1.2).
The deterministic increment case B=0, and lambda=Lambda, are already
covered by the rank-one Hilbert theorem.

This extends SLW from fixed increment envelopes to arbitrary physical-
time-dependent envelopes. The total logarithmic square integral at a
time may be infinite.

## TSL2. Established reference estimate and closure inputs

The classical reference estimate is EDH in
`entropy_approximation_square_dini_holder.md`, with its separate audits.
If deterministic time-dependent even l,a,b obey

    lambda<=l(t,w)<=a(t,w)<=b(t,w)<=Lambda,
    esssup_t int [(a-l)^2+(b-a)^2]dmu_log<=D,            (TSL2.1)

then every classical coefficient between l and b has reference a(t,w)
as a rank-one Hilbert factor, with product norm at most Lambda, and
remainder square bounded by the integrand in (TSL2.1). EDH therefore
gives a single exponent gamma>0 and constant depending only on the
structural data and D. The GLOBAL time-section budget is invariant
under arbitrary increment dilations and is unchanged under affine
time reparametrizations, so these constants remain uniform at all scales.

The replacement for a pointwise time-measurable viscosity bridge is:

- TPC, `counterexample_probe_time_endpoint_phase_closure.md`, frozen
  `370cfc709fa12e2b428d088f91da293e5870ca27`, and independent audit
  `reset_trace_time_endpoint_phase_closure_audit.md`, frozen
  `40b007b508e3d97d98106d13478959309f9ebb9d`.
- TET, `reset_trace_time_endpoint_temporal_regularization.md`, frozen
  `0b71b3f2134add1cac7d8e35c89989ad786207f9`, and independent audit
  `counterexample_probe_time_regularization_audit.md`, frozen
  `666772d814ae96c7f07cbf17b435d0fe660ee095`.

TPC acts on the ORIGINAL classical sequence, using phase-only kinetic
envelopes and phase mollification. It gives phase-smooth distributional
one-sided barriers under joint weak-star convergence of the endpoints
in (t,w). TET then time-mollifies those barriers and the endpoint/reference
triple. A continuous commutator with vanishing L1 time norm is removed
by integrated smooth corrections; a separate temporal Jensen defect
tends uniformly to zero at each fixed phase smoothing. The classical
construction stays inside the time-averaged endpoint interval. Jensen
preserves (TSL2.1), so the uniform EDH estimate transfers to the limit.
No uniform time modulus is needed for these approximation parameters.

## TSL3. Joint weak-star limits have a uniform global budget almost everywhere

Let L_n tend to infinity and suppose (TSL1.1)--(TSL1.2) hold with L_n.
Allow arbitrary original blowup times t_n and velocity radii r_n. In
normalized variables set

    a_n'(t,w)=a_n(t_n+r_n^sigma t,r_n w),
    e_n'(t,w)=e_n(t_n+r_n^sigma t,r_n w),
    l_n=max(lambda,a_n'-e_n'),
    b_n=min(Lambda,a_n'+e_n').                          (TSL3.1)

Extend the triples by l_n=a_n'=b_n=lambda outside their expanding
normalized time intervals. Dilation invariance of mu_log and the
arbitrary-window premise preserve the same bound B at almost every
normalized time. Galilean translations in x,v change neither these
deterministic functions nor their envelope property.

Extract a common subsequence of a_n',l_n,b_n weak-star on compact
subsets of time times compact increment annuli. A diagonal extraction
is available because the bounded L-infinity balls have separable L1
preduals on this sigma-finite product space. Write the limits a,l,b.
Positivity tests preserve lambda<=l<=a<=b<=Lambda and evenness.

Fix a bounded compact time interval J and an annulus
A_R={R^-1<|w|<R}. Eventually L_n>2 log R, and A_R is contained in one
permitted window. For any nonnegative continuous time weight phi
supported in J,

    int phi(t) int_(A_R)
          [(a_n'-l_n)^2+(b_n-a_n')^2]dmu_log dt
       <=2B int phi(t)dt.                             (TSL3.2)

Weak-star convergence implies weak L2 convergence on J times A_R.
Multiplication by sqrt(phi) preserves that weak convergence. Lower
semicontinuity of the squared norm of the two-component vector gives
(TSL3.2) for the limit. Testing all nonnegative time weights implies

    int_(A_R)[(a-l)^2+(b-a)^2]dmu_log<=2B

for almost every t in J. Use a COUNTABLE exhaustion of time intervals
and radii, discard their combined null set, and then let R increase.
Monotone convergence yields

    esssup_(t<0) int [(a-l)^2+(b-a)^2]dmu_log<=2B.       (TSL3.3)

Thus the limit satisfies the uniform global reference budget, not merely
an integrated time bound. No weak limit is commuted with max/min or
squaring; the two endpoints and reference are extracted separately.

## TSL4. A fixed-exponent classical failure sequence

Take gamma from TSL2 with D=2B and fix once

    0<alpha<min(1,sigma,gamma).

If some finite window length has a uniform weighted same-time alpha
estimate for this time-dependent class, STF2 already yields (TSL1.3).
Otherwise, for any L_n tending to infinity choose normalized classical
inputs whose weighted same-time alpha seminorms tend to infinity.
Apply the original sharp weighted blowup STF3--STF5 in
`same_time_sharp_failure_profiles_20261027a.md`, keeping each original
kernel and the deterministic time endpoints (TSL3.1).

All temporal compactness estimates in STF use only the original stable
bounds, not coefficient continuity. At this fixed alpha they therefore
give an ancient continuous limit u with

    |u(t,x,v)|<=C[|t|^(alpha/sigma)+|v|^alpha
                                  +|x|^(alpha/(1+sigma))],
    u(0,0,0)=0,      u(0,x_*,v_*)=1,
    rho_0((x_*,v_*),(0,0))=1.                           (TSL4.1)

The same-time seminorm is sharp, the rescaled source tends to zero,
and STF's original exterior velocity tail tends to zero. Extract the
joint endpoint/reference subsequence in TSL3 along these SAME original
blowup radii and times.

We do not assert that u satisfies a pointwise viscosity sandwich at
every time for these merely measurable endpoint functions. The next
step uses the retained original classical sequence, which is the
essential premise of TPC.

## TSL5. Fixed-radius clipping and the reference estimate

Fix a large R and a backward time/spatial box of kinetic radius
comparable to R, with top time strictly below zero. Clip the normalized
classical inputs in remote velocity, equal to the originals on |v|<=2R
and supported in a fixed larger velocity ball. Their values on this
fixed receiving region are bounded by C R^alpha for all sufficiently
large n, by local uniform convergence and the STF intermediate growth.
Thus the clipped inputs are uniformly bounded on the whole velocity
strip. They are classical on every needed receiving compact for large n.

On |v|<=R, transport is unchanged and the original stable upper bound
pays the altered receiving tail by

    H_R+o_n(1),        H_R=C R^(alpha-sigma).            (TSL5.1)

The intermediate tail uses alpha growth; the original far tail is the
separately vanishing STF term. The constants are structural and independent
of R. The clipped inputs still satisfy restricted inequalities with
the SAME l_n(t,w),b_n(t,w), and converge locally to the corresponding
bounded clip u_R of u. No realizing coefficient is selected here.

Apply TPC to this fixed-radius original sequence. Its good-time/all-phase
extension of the essential inequalities is performed before any active
phase shift; when only finite receiving classical regions are available,
the available large-radius debit is retained and then sent to zero.
It yields the distributional phase-smooth barriers for u_R with source
H_R. Apply TET to them using the limiting triple a,l,b and (TSL3.3).
The resulting classical approximants use time-averaged endpoints and
reference with the SAME global budget 2B, have norm C R^alpha+o(1),
and have source bounded by H_R exactly on the needed inner region.

Dilate by R and apply EDH. The source norm becomes R^sigma H_R=O(R^alpha)
and the endpoint/reference budget stays at most 2B at almost every
normalized time. Send the classical approximation error to zero at
each fixed R. The transferred estimate therefore holds for u_R with
constants independent of R, despite arbitrary original time dependence.

## TSL6. Equal-time contradiction and scope

For any two fixed phase points at a fixed negative time, take the
preceding boxes large enough to place them in the inner cylinder.
The clip is the identity there. Their scaled velocity separation is
O(R^-1), their scaled spatial separation is O(R^-(1+sigma)), and their
scaled time separation is zero. Hence

    |u(t,z)-u(t,z')|<=C_(z,z') R^(alpha-gamma)->0.        (TSL6.1)

Thus u is constant in phase at each negative time. Continuity at time
zero contradicts the two distinct values in (TSL4.1). This proves that
some finite L_* has a uniform fixed-alpha same-time estimate, and STF2
gives the positive Euclidean estimate (TSL1.3), for example with exponent
alpha/(1+sigma) after the usual interior localization.

The theorem permits the rough increment bands or angular regions to
change measurably and arbitrarily quickly with physical time, provided
their common phase envelope obeys the sliding square budget. It includes
SLW and its strict separation examples from finite bounded-Hilbert-plus-
square-Dini representations. It requires neither a global square budget
for the original envelope nor a common time-independent radial pattern.

It still requires one envelope shared across all position and velocity
base points at each time. Arbitrary state-dependent roughness at full
amplitude on every logarithmic scale is not covered. Neither an actual
martingale problem for a weak coefficient limit nor a pointwise viscosity
interpretation of that limit was used. The exact unrestricted research
problem remains unresolved.
