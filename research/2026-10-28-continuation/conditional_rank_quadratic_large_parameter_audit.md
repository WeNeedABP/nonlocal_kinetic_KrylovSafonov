# Independent reconstruction of the normalized quadratic clock

Date: 2026-10-28. Auditor: /root/conditional_rank.
Candidate: general_closure_quadratic_large_parameter.md (QLP),
Git blob 070947f2f05ae0ad31bc03352fecae659b41448b.
Auxiliary all-order extension: coupling_smooth_velocity_coordinate_maximal.md (DMT).
Status: NO_GAP_FOUND in the argument reconstructed below, conditional on
the saved QPH/ASC original-classical realization and the audited
NDF/VCF finite-receiver construction. The unrestricted target remains open.

## 1. Normalization and both orientations

Put L=|a|+|q|, c=a/L, d=q/L and b(t)=c+dt. Along a subsequence with
L tending to infinity, |c|+|d|=1 prevents b from vanishing identically.
An interior buffered interval with one sign epsilon and |b| bounded
away from zero always exists. This includes d=0 and either sign of q.
There is no need to divide by q.

The global h must be decreasing when epsilon=-1. A decreasing global
diffeomorphism agreeing with s^2/2 on a negative compact interval
exists with |h'| uniformly bounded above and below. The absolute
Jacobian in the jump change of variables handles its orientation.
Thus the signed case does not require a new symmetry assumption.

## 2. Exact energy coordinate and receiver closure

With theta=Y/L, y=epsilon theta and s=V1/L+b(t), direct expansion gives

    E1=L h(s)-Lc^2/2-dY=b(t)V1+V1^2/(2L)-dX1

on the retained quadratic branch. Hence

    s=epsilon sqrt(c^2+2d epsilon y+2E1/L).

The exact mark map is

    z1=L[h(s+w1/L)-h(s)],    zperp=wperp.

It is globally biLipschitz with uniform Jacobian bounds. Because h is
globally one-to-one, a jump to the opposite quadratic branch cannot
land back in the retained E ball. This is a real payment, not a
decision to ignore an extra root of a quadratic.

The original accelerated coefficient at a departure is
kappa(L epsilon y,Ls-a,Eperp,w), where Ls-a is the accelerated
longitudinal velocity. Together with the displayed s(y,E), this
determines its entire transformed receiver density and killing rate
from (y,E), even with arbitrary rough dependence on that accelerated
velocity. No hidden physical arrival time remains.

For the Markov assertion, closed generator coefficients alone would
not suffice. The correct stronger argument is available from QPH3:
the literal raw accelerated pair (Y,U), U=V+qt e1, is autonomous
strong Markov, with Y'=a+U1 and drift q e1 in U. Its finite-interlacing
acceptance rule depends only on (Y,U). The monotone y-clock gives
a time-inhomogeneous Markov U family, and the displayed E map is an
invertible deterministic change of (y,U). Thus the common receiver
continuation is supplied by an actual family before any weak limit.

## 3. Arrival renormalization and all derivative factors

Let T invert phi(t)=ct+dt^2/2 on the chosen branch and set
Uarrival1=L[t-T(theta)]. Since T'(theta)=epsilon/sqrt(A), with
A=c^2+2dtheta, while dt/dy=1/sqrt(B), B=A+2E1/L, differentiation gives

    Garrival1=L(B^(-1/2)-A^(-1/2)),
    Garrivalperp=Eperp B^(-1/2).

The two epsilon factors cancel exactly. The leading E1 derivative
is -B^(-3/2); the transverse diagonal block is B^(-1/2)Id and its
first column is -Eperp B^(-3/2)/L. Therefore

    det D_E Garrival=-B^(-(d+2)/2).

All first, second and clock-time derivative bounds needed by the
time-dependent VCF extension are uniform on a fixed E ball. In
particular the factor L in the first component is removed by the
difference before estimating derivatives. The arrival map is fully
d-dimensional; it does not merely smooth one projection.

## 4. The all-order transformed drift is retained

For sigma<1 the finite-variation calculation directly gives zero
continuous E drift, and SDF applies. For sigma>=1 that assertion must
NOT be repeated: the nonlinear jump change creates an Ito drift.
DMT gives the correct replacement at every sigma in (0,2).

Indeed work first with W=a+U1 in the y-clock. Its continuous drift is
L d epsilon/s. The transformation

    Phi_y(W)=Lh(W/L)-Lc^2/2-dL epsilon y

has derivative h'(W/L)=s on the retained region and time derivative
-dL epsilon. These ordinary drift terms cancel exactly. Its second
velocity derivative is bounded by C/L. The original clock kernel is
still increment-even, multiplied by the bounded positive rate 1/|s|.

DMT's transformed drift at a small jump cutoff r is therefore bounded
by C r^(2-sigma)/L. I independently recovered that estimate by comparing
the nonlinear retained set with the symmetric ellipsoid |Aw|<=r:
the nonlinear remainder is O(|w|^2/L), and their boundary shell has
thickness O(r^2/L). Both contributions integrate to O(r^(2-sigma)/L).
Over a block of duration O(r^sigma) this is O(r^2/L), so the usual
small compensated-jump maximal bound and large-jump count retain the
uniform NDF contraction. This also covers the critical sigma=1 case;
no logarithmically divergent annular drift was discarded.

## 5. Fixed E-confinement really controls the original path

At a bounded initial phase box the initial renormalized arrival
coordinate is uniformly bounded. Its derivative Garrival1 is bounded
on the fixed E ball, so it stays bounded. At a fixed clock plane,
write U=Uarrival1 and s0=b(T(theta)). Exact identities give

    t=T(theta)+U/L,
    X1=-s0 U-dU^2/(2L),
    V1=2E1/(s+s0)-dU.

The denominator has absolute value bounded away from zero for either
orientation. Thus confined X and V are uniformly bounded, and arrival
times are O(1/L) from the deterministic inverse clock. This rules out
false remote survival without assuming that E-confinement already
bounded V.

On the actual path limit, E=(b(t)V1-dX1,Vperp), and the arrival spatial
coordinate is (-X1/b(t),Xperp). As a further check,

    d(X1/b(t))/dt=E1/b(t)^2

on confined limiting paths, which gives the same boundedness directly.

## 6. Killing, label passage and common support

J1 convergence of V and uniform convergence of X give J1 convergence
of the physical E paths on the buffered interval. Choose a generic
ball radius excluding atoms of their running maxima for almost every
terminal time, simultaneously for both tags. The limiting velocity
has no jump at a deterministic terminal time. Strict surviving
prefixes therefore pass, and prelimit surviving arrivals converge to
the same deterministic plane by the confinement identities above.
Only the excluded equality of the running maximum with the radius
could obstruct indicator convergence.

The uniform Fourier estimate consequently passes to the specific
confined marginal of the already designated LSP law, not to an
unidentified new martingale selection. The limiting spatial change
is invertible, so each tag has a smooth density in all spatial
coordinates. Known-time restriction to a common tiny phase box and
the original actual tube lemma give both confined tags full support
on the same small open endpoint ball: near-zero velocity controls
retain a strict E margin and vary their integrated endpoint openly.

For almost every physical time the exact LSP tag still separates
these submeasures. Two continuous nonnegative densities with full
support on one open ball have open dense positivity sets there, and
these intersect. Hence they cannot be mutually singular. This closes
the large-(a,q) alternative in the stated proper coefficient class.

## 7. Scope of the resulting compactness theorem

Bounded parameter sequences are handled by the same global signed
velocity-coordinate argument in the positive clock, using DMT for
all sigma. Unbounded sequences are handled above. Thus the argument
is uniform in both a and q, provided the complete QPH/ASC realization
is retained and the coefficient has exactly the displayed phase and
accelerated-velocity arguments. A separate physical-time or independent
ORIGINAL V1 argument destroys the closed receiver family when q is nonzero.

The historical velocity-independent d=1 subcase already lies in the
known source-receiver symmetric setting. The accelerated-velocity
extension permits arbitrary nonsymmetric base-velocity dependence
also in d=1. No assertion about the unrestricted saved all-kernel
target follows.
