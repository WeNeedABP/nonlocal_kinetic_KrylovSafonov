# Independent audit of the Gamma-Gaussian scale and Stein channel

Date: 2026-11-02. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_gamma_gaussian_stein_channel.md`, frozen blob
`e834783c30fd9a0698c6d3ee7f5ce42e92cc01a2`.
Verdict: PASS. The c=0 posterior identities have the precise integral
interpretation below. The Gaussian mixture in GGS10 is the stable
LEVY density, rather than a stable transition probability density.

## GGA1. Convolution and Stein constants

The Gamma Laplace transform gives
`phat_(k,R)=(1+R^2|eta|^2)^(-k)`, with covariance `2kR^2 I`.
Both the shape convolution and the logarithmic scale derivative follow
directly. The scale generator has jump measure `2k p_(1,R)(w)dw`
and symbol `-2k R^2|eta|^2/(1+R^2|eta|^2)`, so its sign and finite
rate are correct. Integrating over a finite log-scale interval gives
a compound-Poisson probability convolution. Homogeneity is in shape k,
not in the scale variable R.

For the Gaussian of covariance `2R^2 a I`, the exact Stein variance
is `2R^2 a`. Gamma size bias by a and a^2 therefore gives, respectively,

    q=2kR^2 p_(k+1,R)*mu,
    q^2/f<=4k(k+1)R^4 p_(k+2,R)*mu.

Since the second receiving density is `f*p_(2,R)`, Holder and
probability contraction prove the stated potential for every gamma>=1.
No prior moment is introduced. The finite-density/common-dominating-
measure scope in any extra variables remains necessary.

## GGA2. Posterior integration by parts including zero displacement

Put `alpha=k-d/2` and `c=|u|^2/(4R^2)`. For c>0 all positive and
negative posterior moments exist. Integrating derivatives of
`a^alpha exp(-a-c/a)` and `a^(alpha-1)exp(-a-c/a)` gives

    E[a]=alpha+E[c/a],
    E[c/a^2]=1-(alpha-1)E[1/a].

At c=0 the posterior is Gamma(alpha). The first identity is valid
for alpha>0, with `E[c/a]` defined as the integral of the identically
zero function. For alpha>1 the second identity has the same precise
interpretation: `E[c/a^2]=0` and `E[1/a]=1/(alpha-1)`. One must not
write the first term as an undefined product of zero and an infinite
negative moment when alpha<=2.

For c>0, `E[1/a]^2<=E[1/a^2]` and the second identity imply

    sqrt(c) E[1/a]<=1,
    E[1/a]<=1/(alpha-1),  E[c/a^2]<=1.

Thus the score bound is exactly `|grad p|/p<=1/R`. The Hessian formula
is

    D_ij p/p=-(delta_ij/(2R^2))E[1/a]
                      +(u_i u_j/(4R^4))E[1/a^2].

It is bounded by `C_alpha/R^2`. At zero, continuity follows either
from the identities above or by differentiating the Gaussian mixture
twice with a dominating small-a power `a^(alpha-2)`, integrable for
alpha>1. In particular the quadratic second term tends to zero there.
This verifies the stated score, Hessian and exponential moderation
without an illicit negative-moment evaluation at c=0.

The first identity also gives `q/f>=2R^2 alpha` for alpha>0, before
and after prior mixing. All lower-bound constants are correct.

## GGA3. Physical channel and reduction scope

For every sigma in (0,2),
`exp(-a)<=C_sigma a^(-1-sigma/2)`. Substitution in the Gaussian
mixture for p_(1,R) gives

    p_(1,R)(w)<=C_(d,sigma) R^sigma |w|^(-d-sigma).

The right side is a Levy density. Consequently the global stable
floor contains the claimed constant finite channel, with a strict
residual floor after reducing its rate. A bounded physical jump law
contains only the admitted restriction. A bounded Gaussian-variance
clock likewise need not contain the full exponentially tailed channel.
The source correctly separates this actual inclusion from the abstract
positive observation-scale identity.

Exponential moderation is paid under bounded physical increments, or
under the stated bounded Gaussian clock together with its leading
small-q second-moment factor. It is not paid by the original full
stable large-mark tail. The source keeps this limitation explicit.

## GGA4. Two exact consequences and the remaining sign

The scale generator also has the useful identity

    partial_(log R)f=Delta_v q=-div_v Z.

This follows directly from the displayed Fourier multipliers. Even
when a constant physical channel matches this identity, the current
equation has the mixed term `-sum_i partial_(x_i v_i)q`. The zero
x-x block and nonzero x-v block make its principal matrix indefinite.
No ellipticity or signed-current bound follows from the scale channel.

The full-tail obstruction in `direct_fixed_student_collision_numerator.md`
is stronger for this observation. If alpha>0, its mixture formula gives
`p_(k,R)(u)<=C exp(-|u|/(2R))`: split the exponent a+c/a into halves,
use `(a+c/a)/2>=sqrt(c)`, and integrate the remaining a power against
exp(-a/2). Hence `integral p_(k,R)^(2-gamma)<infinity` for every
`1<=gamma<2`. A finite quadratic-over-power potential for ANY exact
second-order numerator of the constant full stable collision would
then imply an L1 matrix. Its bounded Fourier transform cannot produce
the order `|eta|^sigma` symbol from two derivatives at eta=0. Thus the
full stable collision potential is impossible throughout this convex
range, despite the valid finite Stein potential in GGS5.

The fixed-observation calculus is therefore sound and useful under
the stated reductions. It does not remove the physical mixed block
or justify restoring the discarded stable tail.
