# Independent audit: the three-mark switching-time density component

Date: 2026-11-02. Auditor: /root/signed_current.
CANDIDATE_VERSION: direct_three_mark_switching_time_component.md,
Git blob c96c443467cc2d0a51d3c862a060a10328981630.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independently reconstructed from the
complete source in a separate active agent; ordinary written mathematical
audit, not formal verification.
VERDICT: NO_GAP_FOUND in STC1--6 with the explicitly stated proper-class scope.
SCOPE_CHECKED_AND_NOT_CHECKED: checked the scalar constant stable velocity
law, deterministic Borel velocity-only transport with |g(t,v)-v|<=r, the
whole-space density component and running-source consequence. No result for
state/history-dependent velocity rows, spatially dependent transport, stopped
local paths, full absolute continuity or target Holder regularity was checked
or inferred.

## 1. Full conditional channel law

The extracted density a_Q0 1_(|w|<=Q0), with
a_Q0=(c_sigma/2)Q0^(-1-sigma), is bounded by half of the stable density
throughout its support. Its mass is exactly c_sigma Q0^(-sigma).
The residual measure is a symmetric Levy measure bounded above by the
original one. Large-jump splitting and the compensated small-jump L2 maximal
bound give the displayed C T M^(-sigma) supremum tail, uniformly in Q0.
Thus M can legitimately be selected before Q0.

The Levy decomposition makes this residual path independent of the extracted
compound-Poisson channel. For exactly one channel jump in each of the three
disjoint ordered bands and none elsewhere, the unnormalized time/mark density
is exactly exp(-lambda_Q0 T)a_Q0^3. There is no missing 3! factor: the order is
already fixed by the separated bands. Conditioning on the entire residual
path or its good event does not alter that density.

The final-velocity substitution z_3=z-B_T-z_1-z_2 has absolute Jacobian one.
No independence of z from B is assumed; z is the integration variable after
this substitution. Choosing Q0>max(2R+1,W+R+2) places all three marks strictly
inside the actual extracted density for every retained parameter.

## 2. Merely Borel switching-time differentiation

For a fixed residual path and fixed t_1,t_3,z_1,z_2,z, the velocity-only
integrands g(s,B_s+c) are Borel and bounded on [0,T], since B is bounded on the
good event and all offsets are finite. Each indefinite integral is absolutely
continuous. The fundamental theorem for Lebesgue integrals gives, for almost
every t_2,

    H_z'(t_2)=g(t_2,B_(t_2)+z_1)
                  -g(t_2,B_(t_2)+z_1+z_2).

The derivative does not require g to be continuous or differentiable in either
variable. Crucially, varying t_2 changes only the switching interval and does
not change the later residual path or evaluate g at a different position.
This is exactly where the constant center and absence of x dependence enter.

The bound |g(t,v)-v|<=r gives
-z_2-2r<=H_z'<=-z_2+2r. Since z_2>=2R-1 and R>r+2, the upper derivative
bound is strictly negative, uniformly. Absolute continuity then implies
strict monotonicity and the Lipschitz constant L_R=2R+1+2r. Exceptional
Lebesgue differentiation times depending on the fixed parameters cause no
problem: the resulting absolutely continuous map and distortion inequality
hold for each fixed parameter tuple.

## 3. Coverage and the endpoint arithmetic

After writing g=v+b with |b|<=r, the velocity-linear part is

    C_z+z_1(t_3-t_1)+z_2(t_3-t_2).

Replacing z_1,z_2 by -R,2R changes it by at most 2T. The bounded b integral
costs at most rT. The leading term is R(t_1+t_3-2t_2).
The exact worst endpoints are

    min(t_1+t_3)-2T/3=7T/24,
    max(t_1+t_3)-4T/3=-7T/24.

C_z is bounded before R is chosen, uniformly over the good residual paths,
initial compact set and target velocity interval. Therefore STC4.3 makes
the two H_z endpoints strictly straddle the full target spatial interval.
This is not a local Jacobian assertion without range control: both are
proved.

## 4. Borel-set distortion and the minorization constant

A continuous strictly monotone L_R-Lipschitz map covering the target interval
satisfies |H_z^{-1}(A)|>=|A|/L_R for every Borel target set A. One may apply
the elementary Lipschitz measure-distortion inequality to the preimage; the
inverse is Borel because the map is a homeomorphism of its interval onto its
image. The uniform negative derivative also makes the inverse Lipschitz,
although that stronger fact is not needed for the lower bound.

For a Borel phase set E inside the rectangle, apply the inequality to its
spatial section E_z and use Tonelli in z and the remaining parameters.
Each mark interval has length two, and the good residual event has probability
at least 1/2. Thus the prefactor is 4 times 1/2=2, giving exactly

    c_Q=2 exp(-lambda_Q0 T)a_Q0^3 |I_1||I_3|/L_R.

No density for the remaining endpoint law was assumed. This constructs one
positive absolutely continuous component, which is compatible with other
singular components or atoms.

## 5. Uniform time interval and complementary sources

For T in [T_a,T_b] with T_a>0, choose the residual bound using T_b, coverage
using the lower separation 7T_a/24 and all size bounds using T_b.
The band lengths are at least T_a/24 and
exp(-lambda_Q0 T)>=exp(-lambda_Q0 T_b). The resulting minorization constant
is uniform. A deterministic time shift replaces g(s,v) by g(s+s_0,v) and
does not change the proof.

Integration of the pointwise-in-time minorization against a nonnegative Borel
source gives STC6.1 by Tonelli. Two transports in this same proper class have
the same positive lower reference measure after taking the common uniform
constant, so complementary nonnegative costs cannot both have arbitrarily
small expectations on a fixed positive-volume rectangle.

## Fragile step and source checks

MOST_FRAGILE_STEP_RECONSTRUCTED: the conditional endpoint formula and
switching-time derivative. The proof succeeds because the residual Levy
path is independent of all three selected channel times/marks, and g depends
only on deterministic time and current velocity. With a state-dependent row
or spatially dependent g, that reconstruction is unavailable; STC7 states
these restrictions correctly.

SOURCE_AND_HYPOTHESIS_CHECKS: all substantive steps were reconstructed
directly from the stable measure, the independent Levy decomposition,
Lebesgue differentiation of bounded integrals, and one-dimensional measure
distortion. No uninspected external theorem supplies a load-bearing kinetic
regularity result. The local-cylinder and unrestricted target limitations
are explicit and material.

ISSUES: none requiring repair in the reviewed statement and proof.
