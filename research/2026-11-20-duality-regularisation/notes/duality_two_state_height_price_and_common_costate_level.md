# A sharp two-state height-price calibration for the common costate level

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **THP34**.
Status: exact finite-dimensional diagnostic. It is NOT an example
of the native kinetic equation: it omits the original nondegenerate
kinetic source law. Its purpose is to identify which dual algebra
cannot by itself close the remaining communication argument.

The same calculation was independently reconstructed by
`/root/kinetic_mollification` while deriving the strict multiplier
estimate. It concerns the quadratic overlap used in GOC/UCO and
the common time-dependent level left by CHR/UVC.

## 1. Complementary heights and the exact constrained optimum

Take two sites A,B and two cohorts of initial mass one half each.
The complementary height fields are

    F_0(A)=0, F_0(B)=L,
    F_1(A)=L, F_1(B)=0,            L>0.             (T1)

Over a resource horizon of length T, allow each cohort to choose
a fixed allocation between the sites. Let theta be its common
cross-contamination fraction in the symmetric allocation:

    at A:  a_0=(1-theta)/2, a_1=theta/2,
    at B:  a_0=theta/2,     a_1=(1-theta)/2.         (T2)

The total own-height occupation and quadratic overlap are

    d=L T theta,
    J=T sum_(A,B) a_0a_1/(a_0+a_1)
                               =T theta(1-theta). (T3)

For 0<=d<=LT/2 this is the actual constrained maximum among
all two-site allocations with that own-height budget. Indeed,
interchanging the two sites and the two cohort names preserves
the budget and the objective. Averaging an allocation with its
interchange makes the two cross fractions equal. Concavity of
the overlap cannot lower its value. Its symmetric value is
increasing for theta<=1/2, so the budget is saturated.

Thus the exact value function is

    V(d)=d/L-d^2/(L^2 T),
    tau=V'(d)=(1-2theta)/L.                       (T4)

In particular the normalized multiplier satisfies the STRICT
bound tau L<1 whenever d>0. There is no loss from a rough upper
estimate in this statement.

## 2. The actual first variations have a nonzero common level

At the symmetric optimum the posterior of cohort 1 is theta
at A and 1-theta at B. The exact quadratic first variations are

    f_0(A)=theta^2,       f_0(B)=(1-theta)^2,
    f_1(A)=(1-theta)^2,   f_1(B)=theta^2.           (T5)

Combining T1,T4,T5 gives, for BOTH colours and BOTH sites,

    f_i-tau F_i=theta^2.                          (T6)

Every state therefore has the same gauged running reward.
The corresponding backward gauged value is exactly

    psi_i(t,A)=psi_i(t,B)=(T-t)theta^2.             (T7)

It is perfectly flat in the state variable. The strict multiplier
gap 1-tau L=2theta has not made this value zero. Its remaining
common time level is positive and has a precise origin in the
curvature of the quadratic risk.

The primal/dual identity retains that level:

    J-tau d=T theta^2.                            (T8)

Thus replacing the flat costate by zero would lose the exact
dual gap, even in this elementary fully solved optimization.

## 3. The large-allowance native scaling does not erase the level

For comparison of orders only, put L=1/alpha and let
d=alpha^(-kappa), with fixed T and 1/2<kappa<1. Then

    theta=alpha d/T ->0,
    tau/alpha=1-2alpha d/T<1,
    J-tau d=alpha^2 d^2/T.                        (T9)

The last quantity is larger than an O(alpha) original-source
error, since alpha^2 d^2/alpha=alpha^(1-2kappa) tends to infinity.
Consequently a proof that makes the original bounded source term
small but merely proves phase-flatness of the gauge has not yet
disposed of this larger common time level. Normalizing by that
level does not remove it; T7 then becomes a nonzero affine
function of time.

## 4. Exact limitation and the missing kinetic input

This model simultaneously has the exact concave overlap optimum,
the actual first variations, a strictly subunit normalized
multiplier, a completely flat gauged value, and exact scalar
duality. Therefore those algebraic facts alone cannot imply that
the native two cohorts communicate at a negligible height price.

It is NOT a counterexample to the target, to GOC, or to a proposed
regularization theorem. There is no increment-even stable lower
row, kinetic transport, or uniformly bounded ORIGINAL source for
the complementary heights in this two-site allocation problem.
That missing physical input is precisely what a successful
continuation must use to exclude or pay the common level T7.

The useful diagnostic is exact: do not infer a zero dual value
from phase-flatness, and do not infer it from tau/alpha<1 either.
The actual time level and its source/communication interpretation
must remain in the final argument.
