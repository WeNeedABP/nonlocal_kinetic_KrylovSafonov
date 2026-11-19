# Logarithmic relative derivatives for the hard-cap observer and factor

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **HLS32**, version 1.
Status: auxiliary derivative theorem, relying on NQF32's frozen
saddlepoint argument; independent audit requested. No native-current
or infinite-mark closure is asserted.

## 1. Exact source and statement

Use NQF32, `alternative_nonstable_causal_exact_convolution_factor.md`,
blob `25eef00f7e38a093d58ed686a7d24bec6afdd986`. Its normalized hard-cap
Levy measures are denoted mu_h. Let eta be either

    eta=mu_1,    or    eta=mu_L-kappa mu_1,                       (HLS1)

with L chosen as in NQF32. Define

    C(z)=int[cosh(z dot e)-1]eta(de),
    p_t=Fourier_inverse exp[t C(i k)].

For the signed choice, NQF32 proves p_t is strictly positive for
t>=T_0. For the positive choice, all of the same estimates apply
directly, with G(theta,k) itself as the positive reference form; enlarge
T_0 once if necessary to cover both choices. Constants below depend
on d,sigma,L,kappa and derivative order, but not on t>=T_0 or x.

For every multi-index beta, with j=|beta|,

    |D^beta p_t(x)|/p_t(x)
       <=C_beta [t^(-1/2)+log(1+C|x|/t)]^j.                      (HLS2)

In particular, with theta(x,t) defined by grad C(theta)=x/t,

    |grad log p_t(x)+theta(x,t)|<=C t^(-1/2),
    |theta(x,t)|<=C log(1+C|x|/t).                               (HLS3)

The first estimate also identifies the logarithmic score growth; this
is not a claim of a globally bounded relative derivative.

## 2. Uniform normalized Fourier moments

Write n=2d, H(theta)=D^2 C(theta), and

    E_theta(k)=C(theta+i k)-C(theta)-i grad C(theta) dot k,
    I_t(theta)=int exp[t E_theta(k)]dk.

The proof in NQF32 supplies positive constants independent of theta,t,
for all sufficiently large t,

    I_t(theta)>=c t^(-n/2)det H(theta)^(-1/2),
    H(theta)>=m_0 Id,                                            (HLS4)

and, for every integer j>=0,

    int |k|^j |exp[t E_theta(k)]|dk
       <=C_j t^(-(n+j)/2)det H(theta)^(-1/2).                    (HLS5)

Here is the added moment verification. On the fixed small-frequency
ball, NQF20 bounds the modulus by exp[-t k^T H k/4]. The substitution
u=sqrt(t)H^(1/2)k and H>=m_0 Id prove the contribution in (HLS5).
Outside that ball NQF24 bounds the modulus by

    exp[-c t exp(beta_0|theta|)] exp[-c' t F_L(k)]

for the signed choice, with the analogous F_1 for the positive choice.
The elementary symbol bound NQF9 gives
`int |k|^j exp[-c't F_L(k)]dk<=C_j t^(-(n+j)/2)` for t>=1.
The determinant bound NQF25 then absorbs the exponential tilt exactly
as in NQF26. This proves (HLS5), including the full frequency tail.

At any fixed theta, differentiating the contour-shifted Fourier
formula at a specified spatial point multiplies its integrand by
`(-theta-i k)^beta`. One keeps theta FIXED in this differentiation;
there is no derivative of the optimizing theta map to estimate.
Evaluating afterward at grad C(theta)=x/t, (HLS4)--(HLS5) give

    |D^beta p_t(x)|/p_t(x)
       <=C_beta (|theta|+t^(-1/2))^j.                            (HLS6)

For the first derivative, separating the exact -theta term gives the
first assertion of (HLS3). Differentiation under the contour integral
is justified by (HLS5); the contour identity itself was established
in NQF32 without assuming positivity of a tilted candidate law.

## 3. Exposed packets bound the saddlepoint logarithmically

The finite packet cover from NQF32 Section 7 gives, for every unit q,
a fixed positive packet rho dominated by the relevant positive Levy
measure, and uniform beta_0,m_1>0, such that

    q dot e>=beta_0 on supp rho,    rho(R^n)>=m_1.

For the signed choice H>=H_+/2; for the positive choice the comparison
is equality. Consequently, along the ray theta=r q,

    q^T H(sq)q>=c exp(beta_0 s),    s>=0.

Since grad C(0)=0, integration gives

    q dot grad C(rq)>=c'[exp(beta_0 r)-1].                       (HLS7)

At the saddlepoint grad C(theta)=x/t, the left side is at most |x|/t.
This proves the second assertion of (HLS3), and (HLS2) follows from
(HLS6). Uniform exposed packets, rather than packets shrinking toward
an exposed support maximum, are sufficient.

## 4. Ordinary kinetic scale and half-amplitude observation

For the actual observer K_h^(a,c), write t=a c^(-sigma). Its exact
density is

    K_h^(a,c)(x,v)=c^(-2d) h^(-d-2d/sigma)
        p_t(x/[c h^(1+1/sigma)],v/[c h^(1/sigma)]),              (HLS8)

where p_t here uses eta=mu_1. Put

    y=(x/[c h^(1+1/sigma)],v/[c h^(1/sigma)]).

For spatial and velocity multi-indices alpha,beta, j=|alpha|+|beta|,

    |D_x^alpha D_v^beta K_h|/K_h
      <=C_(alpha,beta) c^(-j)
          h^[-(1+1/sigma)|alpha|-|beta|/sigma]
          [t^(-1/2)+log(1+C|y|/t)]^j.                          (HLS9)

Thus the deterministic age powers are the ORDINARY kinetic ones.
The remaining factor is a logarithm of the normalized output, with
no extra inverse power of h. Both the observer and its half-amplitude
kernel obey this formula when (a/2)c^(-sigma)>=T_0. Their exact
convolution identity is

    K_h^(a,c)=K_h^(a/2,c)*K_h^(a/2,c),                           (HLS10)

because they are members of the original positive infinitely divisible
observer family. No claim that the non-ID factor itself has every
fractional convolution power is needed.

## 5. The score has a double-exponential tail under its own noise

Fix t in a compact structural interval contained in [T_0,infinity),
and let Y have density p_t for the positive hard-cap choice. This law
has finite exponential moments in every real direction, directly from
its bounded-jump Levy representation. In particular E exp(b|Y|)<infinity
for every fixed b>0, by summing finitely many coordinate exponential
moments. From (HLS2)--(HLS3), the score S=|grad log p_t(Y)| satisfies

    E exp[exp(S/A)]<=B                                           (HLS11)

for finite structural A,B, uniformly over that fixed t interval.
Choose A large enough that exp(S/A)<=C(1+|Y|), and then use the
preceding exponential moment. Consequently, after adjusting constants,

    E[S^2 1{S>R}]<=B' exp[-c exp(R/A')],    R>=R_0.              (HLS12)

This follows by integrating the tail from Markov's inequality in
(HLS11), absorbing the polynomial R^2 factor into the exponential.
The normalized phase score of K_h in (HLS9) has exactly the same
age-independent bound under its own noise law. The same conclusion
holds for the half-amplitude noise in (HLS10).

For completeness the signed factor p_t also has all these exponential
moments once NQF32 proves its positivity: its convolution with the
positive kappa-times fine law is the bounded-jump coarse law. Tonelli
applied to an exponential of that independent sum proves finiteness
and the moment-generating quotient for the factor. This observation
is not needed for the actual observer score estimate.

The intended use of (HLS12) is a truncated reverse-score covariance:
a finite Jensen-variance loss can be multiplied by a squared
logarithm of a logarithm, instead of paying a global inverse-age
score supremum. The complete variance, density-power and age
integration ledger must still be written on the same actual native
history. That ledger is not asserted by this derivative theorem.
