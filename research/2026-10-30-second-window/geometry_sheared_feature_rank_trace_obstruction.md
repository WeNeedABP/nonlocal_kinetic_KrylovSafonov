# A sheared feature can hide a fully singular spatial base

Date: 2026-10-30. Author: `/root/matrix_pressure_trace`.
Status: exact observation/entropy counterdiagnostic, with an actual
free-flow realization. There is no stable lower jump noise in the
example. It refutes the final proposed trace implication, not the
authoritative regularity target or an estimate using additional actual
stable-source information.

The full-covariance Gaussian factorization suggests replacing V by
`W=V-kappa X`, where kappa=b/e. This makes the conditional Gaussian
velocity center constant and its variance R2=v-b^2/e explicit. The
following example shows why a uniform small rank entropy for W cannot
then be interpreted as exclusion of a singular X base.

## SFR1. Uniform logarithmic posterior covariance for Cantor measure

Let nu be the usual middle-third Cantor probability on [0,1], and let
`delta=log(2)/log(3)`. There are fixed constants c,C such that

    nu(B(y,r))<=C r^delta

for all real y and all r>0. For r>=1 this follows from total mass;
for r<1, count the basic Cantor intervals at the first scale shorter
than r. This also supplies the bound for centers outside the support.

Let X have law nu and observe `Z=X+tau G`, where G is an independent
standard Gaussian and 0<tau<=1/3. Define

    V_tau(Z)=Var(X | Z).

Then

    E[(-log(V_tau(Z)/tau^2))_+] <=C                     (SFR1)

with one constant independent of tau. In particular the posterior
variance is strictly positive almost surely.

Here is an elementary proof. Choose a basic parent Cantor interval
containing the realized X whose length ell lies in [tau,3tau]. Its
two child intervals each have mass at least c tau^delta; their
separation is at least tau/3 and all their points are within 3tau of X.
The Gaussian likelihood at either child is at least

    exp[-(|G|+3)^2/2]

up to the common normalization, since Z=X+tau G. The likelihood
normalizer is at most C tau^delta: split into annuli centered at Z,
use the displayed Frostman upper bound, and sum
`C tau^delta sum_(j>=0)(j+1)^delta exp(-j^2/2)`.
Thus each child has posterior probability at least
`c exp[-(|G|+3)^2/2]`.

For two independent posterior draws, the event that they lie in the
two different children gives

    V_tau(Z)>=c tau^2 exp[-(|G|+3)^2].                   (SFR2)

This is a bound evaluated under the joint original X,G law, which is
enough for expectation. Its logarithm and the Gaussian second moment
prove SFR1. Endpoint ambiguities in the Cantor interval representation
have zero Cantor measure and can also be resolved by either parent.

## SFR2. The unchanged base is singular and the original velocity is zero

Take the actual free flow

    X_t=X_0,       V_t=0,

with X_0 distributed according to nu. Its base occupation is
`dt nu(dx)` and is fully singular with respect to dt dx. The original
conditional velocity is a point mass at zero at every base point.
Consequently every raw affine-velocity moment matrix has rank one,
and its normalized rank entropy is the entire scalar mass.

This process has no nondegenerate jump generator. The point of the
example is to test an OBSERVATION TRACE implication after a shear,
not to satisfy the original kernel lower bound.

## SFR3. Independent Gaussian observations of X and the sheared feature

Let kappa!=0, e>0 and R>0, and put W=-kappa X. Observe

    Y=X+sqrt(e) G0,
    A=W+R G1,

with independent standard Gaussians G0,G1, independent of X. This is
exactly the product-coordinate representation of the general Gaussian
factorization after the shear `W=V-kappa X`.

The pair of observations is statistically equivalent, for inferring X,
to one Gaussian observation of variance

    tau^2=(e^(-1)+kappa^2/R^2)^(-1).

Indeed its precision-weighted mean is `X+tau G`; the complementary
Gaussian linear combination is independent of X and of that mean.
Therefore

    Var(W | Y,A)/R^2
       =c_* V_tau(Z)/tau^2,
    c_*=kappa^2 e/(R^2+kappa^2 e).                       (SFR3)

If `kappa^2 e>=R^2`, then c_*>=1/2. For tau<=1/3, SFR1 implies

    E[(-log(Var(W | Y,A)/R^2))_+] <=C.                  (SFR4)

On the other hand, using A itself as the estimator of W gives
`E Var(W | Y,A)<=R^2`. Thus for every 0<alpha<=1,

    0<=1-E[(Var(W | Y,A)/R^2)^alpha]<=C alpha.           (SFR5)

The left inequality is Jensen. For the right inequality use
`z^alpha>=1+alpha log z` and SFR4, or its bounded truncation followed
by monotone limits. The Gaussian MMSE bound controls the positive
logarithmic part if needed; the lower estimate only uses the negative
part already bounded in SFR4.

SFR5 is exactly the center-integrated normalized small-power rank
entropy of the one-dimensional sheared feature W. It is O(alpha)
uniformly through the indicated small observation scales, even though
the underlying spatial base remains fully singular.

## SFR4. Application to the ordered covariance geometry

For the ordered-face curve FCM13, kappa=b/e satisfies

    kappa^2 e=b^2/e -> v0>0,
    R2=v-b^2/e ->0,
    e->0.

Hence `kappa^2 e>=R2` for all sufficiently small h, and the effective
tau in SFR3 tends to zero. SFR5 applies directly with R^2=R2.
One can also see the mechanism in the simpler exact family

    kappa=-1/h,       e=h^2 R0^2,       R<=R0.

Then W=X/h, and the two observations of X have variances
`h^2 R0^2` and `h^2 R^2`; their combined variance is
`h^2 R^2 R0^2/(R0^2+R^2)`.

The sheared feature predominantly observes a fine spatial fluctuation
of X, rather than the original conditional velocity at exact X.
A Cantor measure has nondegenerate covariance relative to Gaussian
noise at every such scale while remaining Lebesgue singular. Thus the
new feature's uniformly small rank entropy does not retain the original
velocity-hyperplane rank test.

The conclusion is limited and concrete: a source estimate in the W
gauge may still be useful, but its final passage to the raw singular
base needs additional information. It cannot be justified solely by
SFR5, an affine change of feature at each positive parameter, or a
claim that the original hyperplane kernel is unchanged in the singular
parameter limit.
