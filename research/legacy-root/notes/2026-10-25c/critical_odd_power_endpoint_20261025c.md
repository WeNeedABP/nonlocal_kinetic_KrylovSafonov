# The critical odd-power endpoint for bounded-jump reference laws

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: complete auxiliary candidate, author checked; separate review requested.
Scope: d=1, 0<sigma<1. This simplifies one endpoint of OPI for actual
bounded-jump laws. Existing FDC/SVB already give a stronger small-separation
power below 1+sigma under the full lower ellipticity hypothesis; that result
is not being rediscovered or superseded.

## COE1. A uniform critical generator bound using odd tail cancellation

Put h_e(a)=a(e^2+a^2)^((sigma-1)/2), e>0. For every even kernel
0<=K(w)<=Lambda |w|^(-1-sigma), and for any symmetric retained set of
increments (in particular |w|<=1),

    (1/2)integral |h_e(a+w)+h_e(a-w)-2h_e(a)|K(w)dw
       <=C_sigma Lambda,                         (COE1.1)

uniformly in a and e. No lower ellipticity is needed.

Let R=(e^2+a^2)^(1/2). For |w|<=R/4 the local second-derivative bound is
|h_e''|<=C R^(sigma-2), so its stable integral is bounded. On
R/4<=|w|<=4R use |h_e(y)|<=|y|^sigma and |a|<=R; this contribution is
also bounded. On |w|>=4R, oddness gives

    h_e(a+w)+h_e(a-w)=h_e(w+a)-h_e(w-a).

The interval between w-a and w+a stays at distance comparable to |w|
from zero. Since |h_e'(z)|<=C |w|^(sigma-1) there,

    |delta_w^2 h_e(a)|<=C[|a||w|^(sigma-1)+R^sigma].

Its stable integral over |w|>=4R is bounded by C(|a|/R+1)<=C.
This proves COE1.1. The apparent divergent critical tail obtained from
|h_e(a+w)|+|h_e(a-w)| alone is removed by the exact odd cancellation.

OPI1's pointwise concavity argument still applies at beta=sigma<1, so
L h_e(a) has sign opposite a. The proof above, however, needs only its
absolute bound; it does not discard a separating-pair charge.

## COE2. Actual killed-law dispersion at exponent 1+sigma

Use APC1's existing actual law, killed at its first jump larger than one,
from bounded initial velocity. Before killing it retains all increments
|w|<=1, with an even upper stable bound and bounded killing rate Q_*. Its
surviving second moment is uniformly bounded, hence so is its sigma moment.
Take two independent copies. For any smooth even spatial probability
kernel phi_delta, let Theta_delta be its odd primitive, |Theta_delta|<=1/2.

The exact pair test Theta_delta(X-Y)h_e(V-W) gives the nonnegative
transport source

    phi_delta(X-Y)(V-W)^2[e^2+(V-W)^2]^((sigma-1)/2).

COE1 pays its entire retained collision charge by C T. Endpoints and the
bounded pair killing term are paid by the surviving sigma moments. Thus,
uniformly in e,delta,

    E integral_0^T 1_(both alive) phi_delta(X-Y)
       (V-W)^2[e^2+(V-W)^2]^((sigma-1)/2)dt<=C.     (COE2.1)

The test can be justified first by velocity localization. Bounded-jump
second moments give the required uniform integrability, since sigma<1<2.
Let e decrease to zero and use monotone convergence to conclude

    E integral_0^T 1_(both alive) phi_delta(X-Y)
                                      |V-W|^(1+sigma)dt<=C.    (COE2.2)

Equivalently, for a positive spatial convolution f_delta with mass m and
posterior pi, choose phi_delta=rho_delta*rho_delta to get

    integral_0^T integral m^2 E_(pi tensor pi)|V-W|^(1+sigma)
                                                    dxdt<=C. (COE2.3)

This is an unconditional actual-law estimate with an upper-bound-only
collision proof. It is not asserted for full stable-law critical endpoint
moments: the large-jump killing is essential to the moment argument used.
Existing FDC/SVB already give the smaller power 1+beta<1+sigma under their
stronger full-class hypotheses, and therefore stronger control when the
velocity spread is small.

## COE3. A useful conditional APC bookkeeping improvement from existing FDC

Suppose an actual reference law has a proved fractional pressure budget

    integral_0^T integral (m+m^2) D_p dxdt<=C,
    D_p=E_(pi tensor pi)|V-W|^p,   1<p<=2.         (COE3.1)

APC1 moments pay the m part. FDC/SVB pay the m^2 part for their admissible
p=1+beta<min(2,1+sigma); COE2 pays p=1+sigma when sigma<1.

In APC2's broad-posterior estimate one may replace
E chi((V-W)/r)<=C r^(-2)S by the sharper applicable inequality

    E chi((V-W)/r)<=C r^(-p)D_p.

Therefore the complete collision-side proof remains valid for

    0<theta<=1/(sigma+p),
    r(m)=r_*(1+m)^(-theta),

and its density source is still m(1+m)^(theta sigma). The exact signed
transport premise AT_theta is unchanged and remains unproved. Conditional
on that premise, the maximal resulting density exponent is

    q=1+sigma/(sigma+p),                          (COE3.2)

with projected occupation exponent sigma/(p+2sigma). This improves only
the conditional exponent/range relative to APC's p=2 bookkeeping; it does
not turn the collision certificate into an unconditional occupation theorem.

The same substitution in AEC permits theta_0<1/p in its time-integrated
continuity-of-entropy estimate. It still gives no bound for the separate
signed physical transport. No new source regularity or pair symmetry has
been inserted.
