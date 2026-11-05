# A sublinear velocity barrier above order one

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **complete auxiliary proof, author checked; separate review pending.**
This supplies the exponent inequality left conditional in FDC above sigma1.
It does not prove projected occupation or the target Holder estimate.

## SVB1 — A positive full-class power with exponent below one

Fix 1<sigma<2 and 0<lambda_1<=Lambda_1. There exist

    max(1/2,sigma-1)<p_0<1,
    kappa_0=sigma-p_0>sigma-1,
    c,C>0,

depending only on sigma,lambda_1,Lambda_1, such that for every r>0,
y in R, and every even kernel with

    lambda_1 |w|^(-1-sigma)<=k(w)<=Lambda_1 |w|^(-1-sigma),

one has, for phi_r(y)=(r^2+y^2)^(p_0/2),

    L_k phi_r(y)>=c(r+|y|)^(-kappa_0),
    |L_k phi_r(y)|<=C(r+|y|)^(-kappa_0).          (SVB1.1)

No regularity in the base or increment dependence is used. The principal
value is evaluated through the absolutely convergent symmetric second
increment, and p_0<sigma controls the far tail.

### Uniform smallness of the negative part as p approaches one

Put q=r+|y|, a=r/q, b=y/q, so a+|b|=1. For 1/2<=p<=1 define

    f_(a,p)(z)=(a^2+z^2)^(p/2).

After scaling w=qz, it is enough to prove the following uniform bounds at
base b. The limiting a=0 cases used in compactness are interpreted
continuously; the actual test always has a>0.

For |z|<=1/2, every point u between b-z and b+z satisfies

    a+|u|>=1/2.

The second derivative is

    f''_(a,p)(u)=p(a^2+u^2)^(p/2-2)[a^2+(p-1)u^2].

Its negative part is at most C(1-p), uniformly in a,b,u and p in [1/2,1].
Taylor's integral formula therefore gives

    (delta_z^2 f_(a,p)(b))_-<=C(1-p)|z|^2.       (SVB1.2)

On 1/2<|z|<16, the exponent-one function f_(a,1) is convex. Moreover

    partial_p f_(a,p)(u)
        =(a^2+u^2)^(p/2) log(sqrt(a^2+u^2))

is uniformly bounded for all relevant |u|<=17, a<=1 and p>=1/2, including
its continuous zero limit when a=u=0. Comparing to p=1 yields

    (delta_z^2 f_(a,p)(b))_-<=C(1-p).             (SVB1.3)

For |z|>=16, since a^2+b^2<=1 and |b|<=1,

    delta_z^2 f_(a,p)(b)
      >=2(|z|-1)^p-2>=|z|^p.                    (SVB1.4)

For example, (1-1/|z|)^p>=15/16 and |z|^p>=4 in this range, which verifies
the last inequality with room to spare. In particular this entire tail
has no negative contribution.

Integrating SVB1.2–3 against the upper kernel gives

    (1/2)integral (delta_w^2 phi_(r,p)(y))_- k(w)dw
        <=C_sigma Lambda_1(1-p)q^(p-sigma),     (SVB1.5)

where C_sigma includes 1/(2-sigma). Integrating only over the fixed scaled
annulus 16<=|z|<=32 in SVB1.4 gives a positive contribution at least

    c_sigma lambda_1 q^(p-sigma),               (SVB1.6)

uniformly for p in [1/2,1]. One may take
c_sigma=integral_16^32 z^(-sigma-1/2)dz, or decrease it once.

Choose

    0<epsilon<min(1/4,(2-sigma)/2,
                         c_sigma lambda_1/(2 C_sigma Lambda_1)),
    p_0=1-epsilon.

Then p_0>sigma-1, p_0>=3/4, and SVB1.5 is smaller than half of SVB1.6.
This proves the positive lower bound in SVB1.1. The absolute upper bound
follows from the usual small/large jump split: on |w|<=q/2 use the absolute
Hessian bound C q^(p_0-2), and on its complement use
C(|w|^(p_0)+q^(p_0)). The latter is integrable since p_0<sigma.

The additional choice p_0>sigma-1 makes kappa_0<1, consistent with ordinary
one-dimensional occupation scaling; it is not needed for the perturbation
argument itself. The strict inequality kappa_0>sigma-1 is the new point.

## SVB2 — Actual stopped inverse moments

Let A be an existing nonexplosive pure-jump semimartingale, with zero
continuous martingale covariance and zero drift under symmetric truncation.
Before tau<=T assume its predictable even jump compensator satisfies the
bounds above. Let |A_0|<=R_0. The usual stable Lyapunov functions
(1+A^2)^(q/2), p_0<q<sigma, have uniformly bounded generators.
Applying stopped Dynkin to phi_r, retaining every exit overshoot and using
the q moment for endpoint uniform integrability, gives

    E integral_0^tau (r+|A_t|)^(-kappa_0)dt<=C(1+T).
                                                        (SVB2.1)

This is precisely the VS3 localization argument with the new exponent;
its hypotheses are unchanged. In particular, for 0<rho<=1,

    E integral_0^tau 1_(|A_t|<rho)dt
                         <=C(1+T)rho^(kappa_0).          (SVB2.2)

One can either use layer cake as in FDC1 or directly monotone convergence
in SVB2.1. The direct consequence is

    E integral_0^tau |A_t|^(-kappa_0)dt<=C(1+T),          (SVB2.3)

with the extended value infinity at zero; thus zero velocity has zero time
occupation. Every smaller nonnegative inverse exponent is also bounded.
The argument uses only the actual compensator before the stop, not a
full lower bound for a generator from which killing jumps were deleted.

## SVB3 — Consequence for the fractional pair interaction at every order

For 0<sigma<=1, VS1 already supplies a barrier power p_0<sigma<=1.
For 1<sigma<2, SVB1 supplies p_0<1<sigma. Thus in every case one has

    p_0<min(1,sigma),    kappa_0=sigma-p_0>0.

Choose any

    p_0<beta<min(1,sigma),    p=1+beta.

Then sigma-beta<kappa_0, which is exactly the inverse-moment requirement
in FDC2.1. For independent actual kinetic paths in one spatial and velocity
dimension, the difference velocity has predictable even coefficient between
2lambda and 2Lambda, so apply this barrier with those constants.
The endpoint beta moments are controlled because beta<sigma. The signed
odd-power collision charge from OPI is bounded by
C(|A|+epsilon)^(-(sigma-beta)); SVB2 uniformly bounds its time integral.
The stopped OPI identity and monotone epsilon limit therefore yield

    E integral_0^tau phi_delta(X_t-Y_t)|V_t-W_t|^p dt
                             <=C(1+T),                  (SVB3.1)

uniformly over every smooth even nonnegative spatial probability kernel
phi_delta, every additional common stop tau<=T, and the full measurable
kernel class. No p-th endpoint moment is claimed or needed.

Consequently FDC3 and FDC4 apply unconditionally, in their stated actual-law
scope, for every 0<sigma<2 in d=1. They give high-density weighted-core
transfer with 1<p<min(2,1+sigma), including a positive margin
1+sigma-p=sigma-beta. The density threshold still diverges with the scale.
No fixed-threshold uniform integrability or full-target conclusion is added.

## Provenance and audit scope

The observation arose while separately reconstructing OPI and FDC. Root
had already closed the odd-power signed charge through the velocity-slab
inverse moment when its exponent exceeded sigma-beta. This note improves
the available barrier exponent above sigma1 by perturbing the convex
exponent-one profile from below. All coefficients, stopping interfaces,
and endpoint moment requirements remain those of VS/OPI/FDC.
