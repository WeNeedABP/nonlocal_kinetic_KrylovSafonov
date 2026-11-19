# Independent audit of BRF31: a common completed-current floor

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: `notes/communication_bridge_fan_current_floor_and_native_comparison.md`,
BRF31 v1, blob **4fd0b42c08b10d3ecfb0f668307007a94e0646b6**.
Verdict: **NO_GAP_FOUND at the stated smooth actual-proximal scope**.
The native receiving-work comparison remains conditional.

## 1. Conditioning and its actual drift

I reconstructed the complete BRF source using its FRC31 v2 input,
already independently audited at blob
`0160af071617e7290ebbe6492c7bc359d8d25603`, and the original BSC/SOF
height and finite-entrance scopes. Conditioning on the independent
initial center and the terminal center gives the displayed Brownian
bridge exactly. Its extra drift is
`(c-z)/T-sqrt(2)a beta_t/(T-t)`; it is not the unconditioned law.
Minkowski applied to `E beta_t^2=t(T-t)/T` proves the finite square
moment of the time integral of its absolute value. No time L2 norm
of that singular drift is asserted.

At the actual smooth proximal winner, `p^2<=4bD`, `D_cc<=2b`, and
the full original source comparison gives the BSC upper bound on
H. Localization, BDG and Young then give BRF9: the signed ramp
has absolute-integral cost |z-c|, the remaining bridge drift has
cost O(a) in L2, and `D^(1-sigma/2)` is sublinear. The resulting
height bound also prevents phase explosion through the winner's
distance from its actual center. This calculation does not transfer
an unconditioned source expectation to a conditioned process.

## 2. The signed ramp and the common floor

For z>c, integrate the exact height equation and use
`integral p=2b[integral C-(X_T-x_i)]`. Solving for X_T yields BRF10
with the displayed signs; only after solving is the nonnegative
terminal height discarded. The bridge noise contributes O(a), the
initial height O(R^(sigma-1)), the sublinear source
O(R^(1-sigma)), and the quadratic center term O(a^2/R). The mixed
bridge drift and martingale terms have mean absolute size O(aR)
before division by z-c. These verify BRF11--12. After division by
R all errors vanish for every `0<sigma<2` and `a=o(R)`.

The common endpoint centers z_+,z_- follow by averaging the sum of
the two nonnegative entrance heights on each remote interval.
Markov's inequality on the two endpoint deficits yields the stated
positive bridge probability uniformly for bounded terminal centers
and a fixed warm interval. No joint successful event for both colors
is needed: each individual averaged current receives the same floor.

At fixed bridge and terminal c, varying z changes the entire center
by `(1-t/T) dz`. The actual endpoint derivative is exactly W=J-Q,
and scalar comparison gives monotonicity. The area formula for the
smooth monotone map therefore fills its endpoint interval with its
W-weighted current. On the relevant z interval the prior is at least
`1/(12R)` and the Gaussian terminal-center density is at least the
displayed factor. This proves j_* and BRF17, with the full
exponential Gaussian price retained. The common rectangle has mass
at least `2J C_0 j_*` as stated. The constants can be tiny but R is
fixed before the native limit.

## 3. Exact comparison gates and the derivative payment

At each smooth stage the response current is on the same actual
law, so its common part has the stated Radon--Nikodym derivatives.
The conditional receiving inequality BRF19 is explicitly an extra
native premise for the required compact; it is not inferred for
arbitrary two fields from the coarse current theorem. Applying it
inside the compact and bounding the error by one outside gives
BRF20. Splitting instead at `r_i<=L` gives BRF21 with exactly its
RN-tail and unweighted compact-complement terms. The statements
correctly retain physical-time integration of the native ledger.

The full-state FRC identity cancels the two center derivatives and
gives the signed spatial derivative of the joint response current.
Testing its total variation with the bounded decoder error and
using Cauchy proves BRF23. This pays error against spatial variation,
not against the value of the current; the source does not conflate
those measures. The smooth conditional area formula also directly
gives the claimed joint density in (x,c).

## 4. Weighted-height identities and the unresolved term

At time t, differentiate
`Q_t=t^(-1) integral_0^t r g_c(r)exp(integral_r^t g_x)dr`.
It gives `Q'=g_c+g_xQ-Q/t`; together with the exact equation for J
this proves all of BRF24. Prior integration by parts gives

    E[D partial_Z p]=E[zeta Dp-p(p+Jq)],

so BRF26 follows with the stated signs. The independent Gaussian
terminal-coordinate integration has state derivative (Q,1),
which gives the displayed identity for `E[xi Dp]`.
Equivalently, applying the exact Stein difference to Dp yields

    E[W(pq+D D_cx)]=E[(zeta-xi)Dp].

Since `g_x=-D_cx/(2b)`, substituting this in the direct equation for
DW proves BRF27. The term `E[W D_c D_x]/(2b)` survives. It cannot
be canceled by complementary field derivatives evaluated at
different actual winners or paths.

## 5. Scope retained

The result is a positive common response-current floor and two
precise native comparison gates in the globally smooth unique-
selector class. It does not prove response uniform integrability,
rough current domination, the receiving-work gate, or native
overlap. Original boxes remain an additional issue when the full
source is only available before exit. No CPB/PES law is substituted
for this Brownian proximal law, and the authoritative target stays
open.
