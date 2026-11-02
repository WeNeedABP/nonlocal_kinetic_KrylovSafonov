# Gamma-Gaussian observation: positive scale channel and Stein potential

Date: 2026-11-02. Author: `/root/direct_route`.
Status: exact all-prior kernel calculus; independent audit requested.
This provides a convenient alternative fixed observation, not a solution
of the signed physical-current gate.

## GGS1. Definition and exact convolution algebra

Let g_Q denote the centered Gaussian of covariance Q I. For k>0 and
R>0 set

    p_(k,R)(u)=integral_0^infinity g_(2R^2 a)(u)
                            a^(k-1)exp(-a)/Gamma(k) da.

Thus p_(k,R) is a probability, has covariance 2kR^2 I, and has all
polynomial moments. Its transform and convolution algebra are

    phat_(k,R)(eta)=(1+R^2|eta|^2)^(-k),
    p_(k+l,R)=p_(k,R)*p_(l,R).                      (GGS1)

Write J_R=p_(1,R). Differentiating GGS1 gives the exact scale evolution

    partial_(log R) p_(k,R)
                        =2k(J_R-I)*p_(k,R).         (GGS2)

The right side is a genuine finite-rate symmetric Markov generator,
with jump measure 2k J_R(w)dw. Integrating that generator in log R
therefore shows that p_(k,R2) is p_(k,R1) followed by a probability
convolution whenever R2>R1. The generator depends on the current scale;
there is no assertion that the R variable itself is a homogeneous
convolution semigroup. Shape k, by contrast, is such a semigroup in GGS1.

## GGS2. Exact positive scalar Stein numerator

For a finite positive prior mu, carrying any other observed variables
unchanged, define

    f=p_(k,R)*_v mu,
    q=2kR^2 p_(k+1,R)*_v mu,
    Z=(u p_(k,R)(u))*_v mu.

Differentiating under the positive Gaussian mixture gives

    grad_v q=-Z.                                   (GGS3)

Indeed the unaveraged Stein variance is 2R^2 a, and multiplying its
Gamma(k) density by a gives k times the Gamma(k+1) density. Conditional
Jensen for this variance, with the actual noise posterior, gives

    q^2/f <=4k(k+1)R^4 p_(k+2,R)*mu.                (GGS4)

Since p_(k+2,R)*mu=f*p_(2,R), Holder and probability-convolution
contraction imply, for EVERY gamma>=1 with finite H_gamma,

    integral q^2 f^(gamma-2)
                   <=4k(k+1)R^4 integral f^gamma.  (GGS5)

At gamma=1 the last step is equality of masses. This is uniform as
gamma decreases to one and requires no moment of the prior.

There is also a pointwise lower coefficient bound when k>d/2. At a
fixed noise displacement u, put alpha=k-d/2 and c=|u|^2/(4R^2).
The posterior mixing density is proportional to

    a^(alpha-1)exp(-a-c/a).

Integration of the derivative of a^alpha exp(-a-c/a) shows
E[a|u]=alpha+c E[1/a|u]>=alpha. It follows before and after any positive
prior mixing that

    q/f>=2R^2(k-d/2)>0.                             (GGS6)

For the matrix q I, multiply the squared Frobenius bound in GGS5 by d.
Its quadratic-over-power common-heat dissipation in 1<gamma<2 is the
same convex calculation used in NSP and SFP.

## GGS3. Smooth moderation and the stated physical reductions

Take k>d/2+1, so alpha>1. Integration of the derivative of
a^(alpha-1)exp(-a-c/a) gives

    c E[1/a^2|u]=1-(alpha-1)E[1/a|u],
    E[1/a|u]<=1/(alpha-1),
    c E[1/a^2|u]<=1.                               (GGS7)

At c=0 the expression c E[1/a^2] means the integral of c/a^2,
which is zero; it is not a product of zero with a possibly infinite
unweighted inverse second moment. The remaining formulas follow there
by direct Gamma integration. The Gaussian
score and Hessian formulas consequently yield

    |grad p_(k,R)|<=R^(-1) p_(k,R),
    |D^2 p_(k,R)|<=C_(d,k)R^(-2) p_(k,R).          (GGS8)

For the score use (E[1/a])^2<=E[1/a^2]. Thus the fixed observation has
the exact exponential moderation

    p_(k,R)(u+w)<=exp(|w|/R)p_(k,R)(u).             (GGS9)

Actual bounded physical increments, as in GMS, pay the relative
Hessian and moderation collision estimates directly. The other admitted
reduction with a bounded Gaussian variance clock also pays them, since
its exponential Gaussian endpoint moments are finite uniformly after
extracting the leading small-q second moment. Compact original receiving
increments pay fixed source domination. Finite covariance pays the
observed flux square. Accordingly the fixed-scale RDG bookkeeping can
use this observation, preserving its ordered base limit and source/death
cancellation.

These statements do NOT claim bounded collision ratios for a full
untruncated stable row: its polynomial large-mark tails are not paid by
the exponential moderation in GGS9.

## GGS4. Actual finite channel under a GLOBAL lower floor

For every 0<sigma<2,

    J_R(w)<=C_(d,sigma) R^sigma |w|^(-d-sigma).     (GGS10)

One proof compares the mixture weights: exp(-a)<=C_sigma a^(-1-sigma/2).
The resulting Gaussian mixture is the exact stable Levy density up to its
constant and the scaling R^sigma. Thus a GLOBAL stable lower row
contains a fixed positive multiple of the constant jump law
2k J_R(w)dw, at rate of order lambda R^(-sigma). This channel can be
selected from the original jumps by independent thinning, leaving a
fixed fraction of the lower floor untouched.

The bounded-increment GMS law contains only the restriction to its
admitted mark ball. A bounded-Gaussian-q law likewise does not in general
contain the full exponential-tail J_R. The positive observation-scale
identity GGS2 still holds mathematically, but its omitted tails must not
be called an original physical channel. This separates the observation
calculus from the actual-law inclusion needed in an entropy balance.

## GGS5. The remaining cross term is explicit

For CURRENT vertical observation of the actual equation, GGS3 gives

    (partial_t+v.grad_x)f=C_f+S_f
                                    -sum_i partial_(x_i v_i)q. (GGS11)

As in SFP, the x-v principal block is -q I/2 and the x-x block is zero.
It is indefinite. GGS5--6 therefore supply a controlled positive
coefficient numerator, but do not by themselves yield spatial Lgamma,
a favorable signed current, or a strict version of the critical TSO
identity. Any use of GGS in a matrix or scale rectangle must still
account for this exact mixed block and for the actual channel scope in
GGS4.
