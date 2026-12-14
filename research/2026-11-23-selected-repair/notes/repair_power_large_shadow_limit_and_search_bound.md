# Large raw-shadow limit and a finite annular search bound

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **SLL37**.
Status: proved finite-annulus consequences of RME37. They are not
physical-tail estimates or native-history counterexamples.

## 1. Exact envelope and coefficient range

Read RME37 in full, exact
`0f10fc3869bead25adb3f1fdb021a61af8840da5`, including the declared
actual power objective, the original source allowance, and exterior J.
Use its notation A_min(w,m), d(m)=H(2u-m), pi, C, B, c_0, and

    gamma_+=2kappa_h,
    gamma_-=Q_0-2kappa_h.

Assume `0<gamma_+,gamma_-<Q`, as in the enlarged-box regime.
At one source the minimized annular envelope is

    G(lambda)=(pi+lambda)c_0+int_E F_lambda^min(w)dm,
    F_lambda^min(w)=min_(0<=m<=2) F_lambda(w,m).          (S1)

Any fixed exterior background can simply be added to G. The
annulus is bounded away from zero and infinity, and the old positive
Gaussian backprojections are finite and continuous there. Thus all
coefficient bounds used below are finite. No uniform bound in an
expanding annulus or in the posterior floor is inferred.

## 2. A lower bound independent of the shadow price

For d>=0 the lambda-dependent part of the integrand is

    gamma_+ lambda d+Q(A-lambda d)_+>=0.

For d<0 write t=lambda|d|>=0. Since `0<gamma_-<Q`,

    -gamma_- t+Q(A+t)_+>=-gamma_- A_-.                  (S2)

This follows directly by minimizing in t: the minimum is
gamma_- A when A<0 and Q A when A>=0. The remaining pi term
is nonnegative on d>=0 and bounded below on d<0 by

    -pi(a-delta+gamma_-)_+ |d|.

Since A_min>=B-2C and `|d|<=2H(1-u)` on the down side,

    F_lambda^min(w)>=-D(w),
    D(w)=(a+gamma_-)(2C-B(w))_+
           +2H pi(a-delta+gamma_-)_+(1-u).              (S3)

Consequently, with D_E=int_E D dm,

    G(lambda)>=pi c_0+lambda c_0-D_E.                  (S4)

This estimate keeps the actual material price and the true receiving
cap. It uses neither a false bound on the raw negative part nor an
observer-specific multiplier.

If c_0>0 and U is any finite tested value of G, every multiplier

    lambda > (U-pi c_0+D_E)/c_0                         (S5)

is unable to improve that tested value. The right side may be
replaced by its nonnegative part. With a separately retained
exterior background B_out and a tested full value U_full, replace
U in S5 by U_full-B_out. This gives a rigorous finite search interval
for the finite-annulus envelope. Sampling that interval still does
not certify its global minimum; S5 only excludes larger shadows.

## 3. The large-shadow limit when c_0 is zero

Assume now `0<u<1`, so the sending mean 2u is interior to the
true receiving-mean interval. Put

    A_0(w)=A_min(w,2u).

Then, pointwise in every finite mark,

    lim_(lambda->infinity) F_lambda^min(w)
       =(a+gamma_+)(A_0)_+-(a+gamma_-)(A_0)_-.           (S6)

This is generally NOT the value obtained by simply setting d=0
before taking the limit.

To prove S6, first note that any minimizing sequence must have
d->0. If |d| stays bounded below, the positive slopes gamma_+
on the up side and Q-gamma_- on the down side force the lambda
part to infinity, whereas the choice m=2u has finite value.
Hence A_min->A_0 and all pi*d and pi*|d| terms tend to zero.

If d>=0 along a subsequence, set t=lambda d>=0. The remaining
minimization is

    min_(t>=0) [gamma_+ t+Q(A_0-t)_+]
                       =gamma_+(A_0)_+.

If d<0, set t=lambda|d| and use S2. The corresponding minimum
is gamma_- A_0 for A_0<0 and Q A_0 for A_0>=0. Choosing the
better sign and adding a A_0 gives S6. Bounded t follows from the
same positive asymptotic slopes; otherwise the value diverges.

For the matching upper bound choose
`d=A_0/lambda`, or refine it to the nearby unique raw threshold
`A_min(m)=lambda d(m)`. These means lie in the true interval for
all sufficiently large lambda. The residual raw positive part tends
to zero, giving exactly S6. If A_0=0, the sending mean itself works.

On a fixed annulus, the lower bound S3 and the uniformly bounded
choice m=2u justify dominated convergence of the minimized values.
Thus, when c_0=0,

    lim G(lambda)=int_E[(a+2kappa_h)(A_0)_+
                       -(a+Q_0-2kappa_h)(A_0)_-]dm.    (S7)

At the endpoint u=1 the down side is unavailable; S6 must be
replaced by `(a+gamma_+)(A_0)_+-a(A_0)_-`. No endpoint down
perturbation is allowed by the cap.

## 4. Interpretation and scope

Near S6, the receiving curvature is of size 1/lambda, yet the
source capacity and the selected raw repair value remain coupled.
The relation `d=A_0/lambda+o(1/lambda)` can force a finite excess
rate on an adverse raw mark even though delta*pi*J tends to zero.
This is compatible with the exact SPS selected signs: the adverse
marks have tiny NEGATIVE curvature rather than exactly zero curvature.

The statement is a finite-annulus calibration. A true exterior J
contributes lambda*c_0, and S4 then makes the envelope coercive.
For example, zero receiving features in the physical tail have
positive height curvature and a positive c_0; deleting that term
would change both the source problem and the limit. Likewise a
mean-preserving unfloored receiver tail can leave nonintegrable
positive colored Euler values. Neither tail may be discarded to
turn S7 into a full-stable obstruction.

No signed raw level, actual control history, native barrier geometry,
or literal covariance copy has been replaced in deriving S3--S7.
The results supply an honest search bound and a diagnostic limiting
face for the exact RME relaxation, not a conclusion about the target.
