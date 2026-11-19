# Uniform higher log derivatives and translation entropy for the hard-cap law

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **HLC32**, version 1.
Status: auxiliary kernel theorem. No native signed-current absorption
is inferred from the logarithmic derivative bounds.

Exact inputs are HLS32,
`alternative_hardcap_logarithmic_relative_derivatives.md`, blob
`45888cc3a772c172f21c440acb256128158c01d1`, and NQF32,
`alternative_nonstable_causal_exact_convolution_factor.md`, blob
`25eef00f7e38a093d58ed686a7d24bec6afdd986`. Both complete proofs were
read and constructed in this continuation. Receiving independently
suggested the fixed-saddlepoint cancellation below while estimating
the complete current. This note records its exact all-tail scope.

## 1. Fixed-saddlepoint logarithmic cumulants

Use the normalized n=2d dimensional density p_t of HLS32, for either
its positive hard-cap Levy measure or its signed coarse/fine quotient
measure. In the signed case t>=T_0, so positivity is the already proved
NQF theorem. Write C for the corresponding cumulant exponent and

    grad C(theta)=x/t,
    E_theta(k)=C(theta+i k)-C(theta)-i grad C(theta).k,
    I(theta)=int exp[t E_theta(k)]dk.

HLS4--5 give uniformly in theta and t>=T_0,

    I(theta)>=c t^(-n/2)det(D^2 C(theta))^(-1/2)>0,
    int |k|^j |exp[t E_theta(k)]|dk
       <=C_j t^(-(n+j)/2)det(D^2 C(theta))^(-1/2).    (HLC1)

At a specified spatial point x_0 choose its saddlepoint theta_0, then
HOLD theta_0 FIXED in the exact contour-shifted Fourier representation
as x varies in a neighborhood of x_0. Define the normalized complex
moments at x_0 by

    m_j=I(theta_0)^(-1)
          int (-i k)^(tensor j) exp[t E_(theta_0)(k)]dk.

Thus `|m_j|<=C_j t^(-j/2)` for every fixed j. Differentiating the same
fixed-theta formula gives

    grad log p_t(x_0)=-theta_0+m_1,
    D^2 log p_t(x_0)=m_2-m_1 tensor m_1.             (HLC2)

The theta terms cancel exactly in the second expression. More
generally, every derivative of order j>=2 is the order-j cumulant of
these complex Fourier moments:

    D^j log p_t(x_0)
      =sum_(partitions pi of {1,...,j})
         (-1)^(|pi|-1)(|pi|-1)! tensor_(B in pi) m_(|B|),       (HLC3)

with the usual symmetrization of tensor indices. Every product in this
finite sum has total order j. Consequently

    ||D^j log p_t(x)|| <=C_j t^(-j/2),
                     all x, t>=T_0, j>=2.            (HLC4)

The logarithm is real because p_t is strictly positive, although the
intermediate moments are complex. Differentiation under the integral
is justified by the full-frequency bounds in HLC1. One does NOT
differentiate the optimizing map theta(x,t): the fixed-theta contour
formula is an exact local identity before its derivatives are evaluated
at x_0. This avoids both an omitted saddlepoint derivative and any
assumption that an exponentially tilted signed candidate is a law.

In particular

             -C t^(-1) Id <=D^2 log p_t<=C t^(-1) Id.          (HLC5)

## 2. Full-tail paired logarithmic translations

Integrating HLC5 along the two segments from x to x+e and x-e gives

    |log p_t(x+e)+log p_t(x-e)-2log p_t(x)|
                                      <=C |e|^2/t,            (HLC6)

for EVERY x,e. Equivalently,

    exp(-C|e|^2/t)
       <=p_t(x+e)p_t(x-e)/p_t(x)^2
       <=exp(C|e|^2/t).                              (HLC7)

These are global paired LOGARITHMIC comparisons. Individual density
ratios `p_t(x+e)/p_t(x)` are still unbounded in x for fixed nonzero e.
Also `D^2p_t/p_t=D^2log p_t+(grad log p_t)^(tensor 2)` still contains
the unbounded logarithmic score square. HLC5 does not improve HLS32
to a globally bounded ordinary relative Hessian.

## 3. Translation relative entropy and Fisher information

HLS32 gives logarithmic score growth and exponential moments of the
positive density, including the positive quotient factor. Hence
`grad p_t` is integrable and

                    int p_t grad log p_t=0.          (HLC8)

The same conclusion follows by integrating a smooth spatial cutoff
against grad p_t and sending its radius to infinity. Taylor's formula
for log p_t along a segment, HLC5, and HLC8 give

    D_KL(p_t(x)dx || p_t(x+e)dx)
       =int p_t(x) log[p_t(x)/p_t(x+e)]dx
                                      <=C |e|^2/(2t).         (HLC9)

The entropy is finite: its integrand is bounded in absolute value by
`|e||grad log p_t(x)|+C|e|^2/(2t)`, which is p_t-integrable. The same
bound holds for the reversed translation. Thus no central-region
restriction or unverified tail truncation enters HLC9.

For completeness integration by parts in HLC2, justified by the same
tails and ordinary derivative bounds, yields the Fisher identity

    int p_t (grad log p_t)^(tensor 2)=-int p_t D^2 log p_t,

and therefore

                int p_t |grad log p_t|^2<=C n/t.     (HLC10)

This integrated bound does not contradict the unbounded score at
individual far-tail points. It is a property under the observer's
OWN noise measure, not a pointwise comparison under an arbitrary
translated physical prior.

## 4. Exact kinetic scaling

For the actual observer K_h^(a,c) of HLS32 let

    t=a c^(-sigma),
    S_h=diag(c h^(1+1/sigma) Id_x,
             c h^(1/sigma) Id_v).

Then `K_h(z)=|det S_h|^(-1)p_t(S_h^(-1)z)`. For spatial and velocity
multi-indices alpha,beta, with j=|alpha|+|beta|>=2, HLC4 becomes

    |D_x^alpha D_v^beta log K_h(z)|
       <=C_(alpha,beta) t^(-j/2)c^(-j)
            h^[-(1+1/sigma)|alpha|-|beta|/sigma].     (HLC11)

For a general phase displacement e, both HLC6 and HLC9 hold with
`|e|^2/t` replaced by

    |S_h^(-1)e|^2/t
        =a^(-1)c^(sigma-2)
          [h^(-2-2/sigma)|e_x|^2+h^(-2/sigma)|e_v|^2].         (HLC12)

The same statements apply to the exact half-amplitude kernel when
`(a/2)c^(-sigma)>=T_0`, and to the positive non-ID factor in NQF's
coarse/fine convolution identity with its corresponding normalization.
The weighted hard-cap family WNC32 has the same conclusion after using
its already verified normalized moment bounds; the constants then
retain the fixed weight exponent m.

## 5. A valid mixture consequence, and its limitation

Let P=p_t*mu for any finite positive nonzero measure mu. The convolution
is strictly positive. Its derivatives can be differentiated under the
integral, because the ordinary kernel derivatives are globally bounded
and have the HLS tail decay. With posterior expectation over the
convolution input,

    D^2 log P(y)
       =E[D^2 log p_t(y-Z)|y]
                    +Cov(grad log p_t(y-Z)|y).       (HLC13)

The conditional moments are finite: the kernel times its logarithmic
score powers is bounded, and the denominator P(y) is positive. The
covariance is positive semidefinite, so

                    D^2 log P(y)>=-C t^(-1) Id.      (HLC14)

This lower bound is uniform over the prior. An upper bound does NOT
follow: the conditional score covariance can be arbitrarily large for
a separated multimodal prior. Ratios of two convolved populations do
not inherit HLC5 merely by subtracting their logarithms.

The complete native current must retain precisely these conditional
covariances and its own dissipation/source terms. The paired estimate
HLC6 and the mixture lower bound HLC14 are legitimate additional tools;
they do not by themselves absorb the signed coefficient current or
prove a risk-proportional bound.
