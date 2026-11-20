# Broad velocity smoothing: a small mass defect and a principal transport obstruction

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **BVG34**.
Status: exact auxiliary estimates and a fixed-shape coercivity
diagnostic. The observable mass estimate was independently derived by
`/root/native_challenge`; the determinant diagnostic was independently
noticed by both agents. No native no-go theorem is claimed.

## 1. Why the broad observation was considered

SFG34 supplies a finite probability velocity potential Psi_R with mean
zero and second moment at most C R^2, an exact positive matrix flux,
and a retained positive tail channel of rate at most C R^(-sigma).
PCA34 supplies a small affinity for the ORIGINAL spatial cohort
marginals. It is consequently natural to ask whether a fixed broad
velocity Gaussian, while only its spatial resolution tends to zero,
can avoid the original/potential mass mismatch.

For this question use in one space and one velocity dimension the
Gaussian of ACTUAL covariance

    Sigma_h=eta [[a h^2,b h],[b h,c]],
    a,c>0,       b<0,       D0=ac-b^2>0,           (BVG1)

with fixed shape a,b,c and eta>0. Tensoring with the identity gives
the same diagnostic in every dimension. Denote its convolution by
K_h. The following mass comparison is valid without any density of
the original nonnegative finite measure mu:

    ||K_h*(mu-Psi_R*_v mu)||_TV
                                <=C (R^2/eta)mass(mu). (BVG2)

Indeed a centred velocity shift has zero first Taylor term, while
the L1 norm of its second velocity derivative is bounded by
`C (Sigma_h^(-1))_vv=C/eta`. Integrate the Gaussian translation
formula against Psi_R and use its second moment. The constant
depends on the fixed positive shape, including its determinant gap.

Thus eta much larger than R^2 makes the OBSERVABLE mass defect small,
while a large R makes the physical tail rate small. This is a genuine
useful statement and not itself a kinetic closure.

## 2. The exact transport commutator retains a critical age factor

Let `T=partial_t+v partial_x`. Since Psi_R acts only in velocity,

    [T,Psi_R*_v]mu
         =partial_x int w Psi_R(w)mu(t,x,v-w)dw.   (BVG3)

After applying K_h, subtract the zero first moment of Psi_R in the
integrand. The mixed Gaussian derivative has L1 norm at most
`C/(eta h)`. Therefore

    ||K_h*[T,Psi_R*_v]mu||_TV
                              <=C R^2/(eta h)mass(mu). (BVG4)

This is a positive-lag estimate on the original carrier. The factor
1/h is real and does not follow from the smallness of BVG2 alone.
For a relative entropy use, an unweighted mass bound in BVG4 is not
automatically the matching overlap or native source carrier.

## 3. The standard local physical/age matrix cannot be coercive to h=0

Even before the fractional-mass issue, consider the favourable local
model

    T mu=partial_v^2(A mu),       lambda<=A<=Lambda.

Let `rho_h=K_h*mu` and let the flowed coefficient be
`A_h=K_h*(A mu)/rho_h`. It retains the same bounds. Direct Gaussian
integration by parts, with no derivative of the physical A, gives

    T rho_h=partial_v^2(A_h rho_h)
               -b eta h partial_x^2 rho_h
               -c eta partial_x partial_v rho_h,
    partial_h rho_h=a eta h partial_x^2 rho_h
                                      +b eta partial_x partial_v rho_h.

Consequently the matrix for `T-kappa partial_h`, even allowing an
arbitrary nonnegative multiplier kappa=kappa(h), is

    G_h=[[eta h(-b-kappa a), -eta(c+kappa b)/2],
         [-eta(c+kappa b)/2, A_h]].                (BVG5)

Put beta=-b>0. If G_h is nonnegative definite, its upper left entry
forces `kappa<=beta/a`. On that entire range,

    c-beta kappa >= c-beta^2/a=D0/a.

Its determinant is therefore bounded above by

    det G_h<=eta h beta Lambda-eta^2 D0^2/(4a^2).  (BVG6)

In particular no such coercivity is possible whenever

    0<h<eta D0^2/(4a^2 beta Lambda).               (BVG7)

The same failure is visible by trying to cancel the cross term:
`kappa=c/beta` then makes the upper left entry
`eta h(beta^2-ac)/beta<0`. This calculation uses the actual covariance
derivative, not an informal treatment of broad velocity smoothing as
an unchanged scalar floor. It already occurs for a fixed constant
physical coefficient A.

## 4. Scope of the obstruction and remaining possibilities

BVG7 excludes the standard uniformly positive local
physical-minus-age matrix for the fixed positive shape BVG1 as h
tends to zero. It does not exclude a source-specific signed
cancellation, an additional auxiliary variable, or a changing shape
that becomes nearly rank one. Such alternatives require their actual
shape derivatives and their loss of auxiliary coefficient control to
be retained; the fixed-shape calculation does not authorize dropping
them.

There is also a different fixed ENDPOINT-velocity Gaussian in forecast
coordinates. Along the physical-minus-lag characteristic it stays
fixed, so it is not covered by BVG5 as a fixed CURRENT-coordinate
shape. At lag zero it would leave only velocity smoothing and hence
connect naturally to the original spatial PCA bound. But its
inverse-forecast covariance is a sheared rank-one floor, so the old
current-coordinate age monotonicity and coarse time-bulk comparison
do not follow. Those faces and comparison costs have to be proved
for that different observation.

The valid conclusions here are BVG2 and BVG4 plus the explicit
fixed-shape obstruction BVG7. They preserve the complete physical
row and do not resolve the SFG fractional-mass kinetic transport
obligation or the authoritative Hölder target.
