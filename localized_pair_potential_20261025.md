# Localized reciprocal pair potentials and their zero-degree obstruction

Date: 2026-10-25. Author: `/root/uniform_switching`; localized-primitive
question supplied by `/root`. Status: author-checked auxiliary calculation.
No projected uniform-integrability or target conclusion is claimed.

## LPP1. Exact telescoping transport and localized collision

Use d=1, 0<sigma<2, 0<beta<sigma, p=1+beta, and the pair variables
D=X-Y, A=V-W of MSE. Set b=1+sigma, r_j=4^(-j),
delta_j=L r_j^b, and q=4^b. Let

    phi_delta(D)=delta^(-1)(1+D^2/delta^2)^(-a),
    Theta_delta(D)=int_0^D phi_delta(y)dy,
    Xi_delta=Theta_delta-Theta_(q delta).

Choose a sufficiently large fixed exponent, specifically
beta+b(2a-1)>3. Let chi be a smooth even high-pass cutoff, zero near zero,
one outside a larger fixed neighborhood. For any finite index interval I,
define

    H_I(D,A)=sum_(j in I) r_j^p Xi_(delta_j)(D) chi(A/r_j)/A.  (LPP1.1)

The quotient is smoothly zero near A=0. For each finite I this is a bounded
smooth pair test. Its exact transport is

    A partial_D H_I
      =sum_(j in I) r_j^p [phi_(delta_j)-phi_(delta_(j-1))] chi(A/r_j).
                                                               (LPP1.2)

After shifting the second index, the coefficient of an interior
phi_(delta_j) is

    r_j^p chi(A/r_j)-r_(j+1)^p chi(A/r_(j+1)).          (LPP1.3)

Where both cutoffs equal one, this is (1-4^(-p))r_j^p>0. A negative
coefficient can occur only in the high-pass transition collar, where |A|
is comparable to r_j. Thus localization creates a signed collar, rather
than preserving the everywhere nonnegative transport of MSE2.

The improvement is in the collision term. Fix D!=0 and write

    R=(|D|/L)^(1/b),  z=|A|/R.

With constants independent of I and all actual increment-even pair kernels,

    |L_A H_I(D,A)| <= C R^(beta-sigma) times
        z,                          0<=z<=1;
        z^(-1-sigma)(1+log z),       z>=1.             (LPP1.4)

In particular the collision error vanishes linearly as
A tends to zero with D fixed, in contrast to MSE2's |A|^(beta-sigma) bound.
At D=0, H_I and its velocity collision term are identically zero.

Here is a proof with the dependence on the rough coefficients explicit.
Elementary primitive estimates give

    |Xi_(delta_j)(D)|
      <= C min((R/r_j)^b, (r_j/R)^(b(2a-1))).         (LPP1.5)

For r_j>>R this is the small-argument bound on the two primitives; for
r_j<<R it is their common-limit cancellation and polynomial tail bound.
Only r_j<=C|A| contribute to H_I. Geometric summation, including derivatives
of chi at the finitely many comparable scales, therefore gives, for k=0,1,2,3,

    |partial_A^k H_I(D,A)|
       <= C R^(beta-k) z^(beta+b(2a-1)-k),   z<=1;
       <= C R^(beta-k) z^(-1-k),            z>=1.     (LPP1.6)

At comparable scales constants absorb the fixed cutoff thresholds. On the
large-z side the sum over R<r_j<C|A| is dominated by its smallest scale
because p-b=beta-sigma<0. The same estimates imply a global third derivative
bound C R^(beta-3), a first derivative bound C R^(beta-1), and oddness in A.

For |A|<=R, hold the actual even kernel at this base point fixed. The
centered second difference of H_I is zero at A=0 by oddness. Its derivative
in A is bounded by C R^(beta-3)|w|^2 for |w|<=R, and by
C R^(beta-1) for |w|>R. Integrating against the upper stable bound and
then integrating in A from zero proves the first line of (LPP1.4).
No derivative of the kernel is taken.

For |A|>=R, split at |w|=|A|/2. The inner part is bounded by
C R^(beta+1)|A|^(-1-sigma) using the second derivative in (LPP1.6).
In the outer part, the region where a receiving velocity has magnitude at
most O(|A|) costs

    C |A|^(-1-sigma) int_(|u|<=C|A|)|H_I(D,u)|du
       <=C R^(beta+1)|A|^(-1-sigma)(1+log(|A|/R)).

The remaining receiving velocities and the base term have the same bound
without the logarithm. The logarithm is retained because a measurable even
base kernel does not permit cancellation between receiving velocities near
opposite sides of the origin. This proves the second line of (LPP1.4).

For finite I all derivatives and generators needed by stopped Dynkin are
bounded, with bounds allowed to depend on the end scales. Consequently the
displayed pointwise identities are genuine actual-pair identities. They do
not yet produce a favorable sign after the transition collar and collision
terms are combined.

## LPP2. A bounded degree-zero endpoint cannot pay the full kinetic diagonal

The obstruction here already holds for two independent constant stable
processes. Start their difference at (D_0,A_0)=(0,0), write A_t as a
nondegenerate symmetric sigma-stable Levy process, and set
D_t=int_0^t A_s ds. Define the homogeneous kinetic radius

    R_*(D,A)=(|A|^(1+sigma)+|D|)^(1/(1+sigma)).

Stable scaling gives

    R_*(D_t,A_t) law= t^(1/sigma) R_*(D_1,A_1).       (LPP2.1)

There is a finite M with P(R_*(D_1,A_1)<=M)>0, since the random variable
is finite almost surely. Therefore

    E R_*(D_t,A_t)^(-sigma) >= c/t,
    E int_0^T R_*(D_t,A_t)^(-sigma)dt=infinity.       (LPP2.2)

This needs neither a transition density formula nor a negative-moment
upper bound. Tonelli suffices.

In particular there cannot be a family of globally Dynkin-admissible bounded
tests B_epsilon with a uniform bound |B_epsilon|<=C_0 and

    (A partial_D+L_A) B_epsilon
       >=c(R_*+epsilon)^(-sigma)-C_1                (LPP2.3)

for constants c>0,C_0,C_1 independent of epsilon. Stopped or deterministic
Dynkin would bound the expected integral of the truncated cost by
(2C_0+C_1T)/c. Monotone convergence as epsilon decreases contradicts LPP2.2.
The same reasoning excludes the reversed inequality with a bounded
nonnegative supermartingale potential, after changing its sign.

Thus p=1, beta=0 is a genuine zero-time endpoint obstruction to a bounded
homogeneous angular-potential strategy. A construction at that degree must
retain an inner boundary defect, a nonuniform endpoint, or some negative
angular contribution. Eliminating the collision singularity along A=0 away
from D=0 does not eliminate the full kinetic-diagonal obstruction.

## Remaining positive possibility

LPP1 localizes the collision error to |A| comparable to |D|^(1/(1+sigma))
and may permit a better positive beta through an angular inequality. It
does not establish that inequality. Any entropy or arbitrary-receiving-set
argument would additionally need positive-time information about the actual
law, rather than a uniform bounded-potential estimate starting at every
phase point. MSE's already audited positive Riesz exponent remains the
proved conclusion; this note does not turn it into spatial absolute
continuity or uniform integrability.
