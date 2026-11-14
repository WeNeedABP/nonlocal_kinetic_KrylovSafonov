# The free-horizon tensor is exact, but its direct scale bound is weaker

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **FHT**, version 1.
Status: exact auxiliary tensor and scale audit; no new unblurred
integrability theorem. This parks the direct boundary-norm route unless
an additional endpoint cancellation is proved.

Fix one physical time t and its actual phase law mu_t. While an
auxiliary horizon h varies, freeze that law and use ONE fixed spatial
blur k_ell. Put a(v)=(1,v) and w(v)=(1+|v|^2)^(-1), and define

    A(h,y)=int k_ell(y-x-hv) w(v) a(v) tensor a(v) mu_t(dx,dv),
    p(h,y)=int k_ell(y-x-hv) mu_t(dx,dv).             (FHT1)

Then A is positive symmetric,

    Tr A=p,                 Div_(h,y) A=0           (FHT2)

in the open horizon slab. Indeed every integrand is transported by
the constant vector (1,v), and w is independent of h,y. The bounded
projective weight makes every matrix entry integrable without a
velocity moment. Extension by zero outside a finite horizon interval
I creates exactly its two endpoint normal traces. Each has total
variation at most the total mass, since

    |w(v)a(v)|=(1+|v|^2)^(-1/2)<=1.

The inherited compensated-integrability theorem PWI therefore gives

    int_(I times R^d) (det A)^(1/d)<=C_d M^((d+1)/d), (FHT3)

where M is the total phase mass. This uses the theorem and whole-space
cutoff reduction in PWI, blob
`1d762b3b0f152ea96e8d4ef8a0125599f144223c`; it is not a new proof of that
external theorem. The true two horizon endpoints have not disappeared.

## Posterior determinant and the velocity tail

Let pi_(h,y) be the UNWEIGHTED velocity posterior for p. If, on a region,
pi{|v|<=R}>=m>0 and SPV's slab bound holds at velocity scale rho with
exponent delta, then the posterior restricted to that ball has

    Cov(pi restricted and normalized)>=c rho^2 m^(2/delta) I.

Choose epsilon so C epsilon^delta<=m/2 and use the simultaneous slab
bound. Since w>=1/(1+R^2) on the ball, positive-matrix comparison gives

    det A>=c p^(d+1) rho^(2d)
                m^(d+1+2d/delta)/(1+R^2)^(d+1).    (FHT4)

The part where m is small is a posterior velocity-tail region; it is
not removed for free. For example, with a finite s-moment of V_t,
the region pi{|v|>R}>1/2 has p-mass at most
2|I| E|V_t|^s/R^s. This can be combined with FHT3--4, but does not
improve the scale comparison below. The moment-free tensor identity
FHT2 by itself supplies no uniform lower projective determinant.

## Matching-scale comparison

Take a horizon interval H<=h<=2H and a fixed blur
ell=c H^(1+1/sigma). SPV supplies ordinary posterior covariance at
scale rho=H^(1/sigma). Even granting, favorably, a uniform velocity
ground/mass comparison so that the denominator and m factors in FHT4
are structural, FHT3 gives only

    int_I int p^(1+1/d) <=C H^(-2/sigma).            (FHT5)

Interpolation with int_I int p=HM gives, for p_exponent=1+epsilon,

    int_I int p^(1+epsilon)
                  <=C H^[1-d(1+2/sigma)epsilon].    (FHT6)

In contrast stable convolution alone gives

    int_I int p^(1+epsilon)
                  <=C H ell^(-d epsilon)
                  =C H^[1-d(1+1/sigma)epsilon].     (FHT7)

Thus the direct free-horizon estimate is weaker at the matching scale.
Handling the projective-weight tail cannot reverse this already
unfavorable comparison. The same loss occurs with a slow ground whose
weighted posterior covariance is pointwise controlled: the two horizon
boundary masses remain of order one while the interval length is H.

NPI, blob `8f253e6845910542919432df4178cb391db77fa5`, instead uses a
FIXED-length physical-time strip and a fixed blur. Its displayed
rho^(-2d epsilon) loss improves trivial convolution when sigma>1.
That result is not interchangeable with the shrinking horizon strip
in FHT6. Both retain their nonuniform blur cost.

A potential improvement would have to exploit signed cancellation of
the two horizon endpoint fluxes, an additional source/future relation,
or a sharper pair-intersection estimate. Simply invoking posterior
spread and the total variation norm of the endpoint traces does not
provide it. No varying-blur divergence has been silently dropped.
