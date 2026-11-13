# Independent audit: rotating thinnings and the critical short-age fine budget

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Candidate: ROT v1, exact blob 1df4bf61d566a1642e39b3f6d25026b573dea449.
Source: notes/rotating_thinnings_and_critical_short_age_fine_budget.md.
Verdict: **NO_GAP_FOUND for the new joint marking, Poisson tail,
correlated-threshold fine budget, and same-field endpoint scope.**
No signed moving-current closure has been proved.

## 1. Exact setting and fixed-scale physical laws

I read ROT fully and reconstructed the probabilistic estimates from
its actual common-core representation. Exact shared inputs are MCS
97c7fe17997ca77370752b28ca7d6184cc2b39a2, SAC
8cb7aba2f85ab5f2476d59afb802e22eeabde1df, LCT
78fe9efaf48416da618348d26535321e1beffd5a, and the original NLA/LFB
native decoder package.

The auxiliary uniform mark u does not drive the unchanged physical
process. At every fixed z, u->{z+u} preserves uniform measure.
Therefore the retained density remains exactly
kappa_z Gamma_(l_z)(w)dw, with its same receiver and deterministic
rate. Its joint marked law with the physical path and immutable
tag is the same individual-scale law as SAC. An original-even
completion is invoked only for that individual scale when a
native estimate needs it.

The continuum of markings overlaps. Its rates are not added to
the physical generator. The new construction changes only the
joint coupling between different scale labels.

## 2. Uniform retained scale length per actual mark

On every interval [k,k+1], the fractional part {z+u} traverses one
unit circle. If the retention inequality holds then
{z+u}<=sup_[k,k+1] p_z(w). Thus the retained length of that interval
is at most this supremum.

The exponential envelope p_z<=P exp(-a|z-b(w)|), with a>1, gives

    int_0^infinity m_z(w,u)dz
       <=P sum_(k>=0) exp[-a dist(b(w),[k,k+1])].

That geometric sum has a uniform bound even when b is an integer,
where two adjacent intervals may attain distance zero. The source's
B0=P[1+2/(1-exp(-a))] is a sufficient upper bound.
This is a deterministic bound for EVERY w,u, not an averaged claim.
The fractional-part discontinuities have no effect on the scale
integral and the marking is jointly Borel.

## 3. The short-age shot noise and full Poisson formula

With h_z=exp(-z)/(1+z), the seeded constant-rate shot noise gives

    E L_z=1,
    Var L_z=[1-exp(-2c/h_z)]/(2 kappa_z h_z)
                                  <=C(1+z).

The seed is essential to the exact mean-one identity at finite c.
All statements also hold conditionally on the genuine first-source
data, because the post-source core retains its deterministic
conditional Poisson law.

For A_Z=int_0^ZL_z, Tonelli gives the one-point influence W_Z in ROT8.
Its age factor is at most one and 1+z<=1+Z, so the scale-length
bound gives W_Z<=B(1+Z). The deterministic seed is at most Z and
the integrated random influence has mean at most Z.
These facts prove a.s. finiteness at every fixed Z,c without any
finite-activity deletion from the physical law.

Put x=W_Z/(1+Z). For every theta>=0, 0<=x<=B and convexity gives

    exp(theta x)-1<=x[exp(theta B)-1]/B.

The Poisson exponential formula therefore gives ROT10:

    log E exp(theta A_Z/(1+Z))
          <=theta+[exp(theta B)-1]/B.

The full-tail/full-core passage is legitimate by positive finite
truncations: the exponential integrand is bounded by a constant
times the integrable first influence. No independence of scale
counts is required.

## 4. Chernoff tail and expected excess

For large r choose theta=B^(-1)log(r/2). Substitution in ROT10 yields

    log P(A_Z/(1+Z)>r)
       <=-(r-1)B^(-1)log(r/2)+(r/2-1)/B.

This is bounded above by -c r log(e+r) after changing constants
on a bounded r interval. Thus ROT11 holds uniformly in c,Z and
first-source data.

For integer n>=1, A_n/n<=2 A_n/(1+n). Integrating the tail of
A_n/n above K gives

    E(A_n-Kn)_+<=C n exp[-c1 K log(e+K)]

for all sufficiently large structural K. The integration is valid
because r log(e+r) is increasing and has increasing derivative;
its tail integral is bounded by a fixed multiple of its value at K.

## 5. The finite-range envelope is valid at a correlated threshold

Take dyadic n_j=2^j through the first one above M. Their sum is
at most 4M. Every 1<=Z<=M has a next dyadic n_j<=2Z, so

    A_Z<=2K Z+max_j(A_(n_j)-K n_j)_+.

The expectation of that maximum is at most the sum of the expected
excesses. This proves ROT13 without any independence assertion.

For

    K_M=K0+C0 log(e+M)/log(e+log(e+M)),

one has K_M log(e+K_M)>=c C0 log(e+M) on the large-M range.
Choose C0 large enough and K0 to cover the bounded range. The
right side of ROT13 is then uniformly bounded (in fact the displayed
choice gives a bound decreasing for large M). This proves ROT15.

The finite dyadic maximum is jointly measurable in c. The envelope
holds pathwise simultaneously on 1<=Z<=M, so substitution of the
correlated random threshold min(Z_*,D/(b0 alpha)) is legitimate.
The source correctly includes its indicator of being at least
z0>=1, where the envelope is available. If the threshold is smaller,
the classifier integral is zero. No optional-stopping or conditional
independence claim is being used.

## 6. Native fine-face estimate

The original sharp spatial decoder is kept on the ONE ordinary
population. After changing L to c, the nonnegative horizon integrals
fit in one common physical strip. The pathwise envelope then gives

    int_(z0)^(Z_*) L_z(c)1_(D(c)>b0 alpha z)dz
       <=2K_M D(c)/(b0 alpha)+R_(c,M).

Ordinary native fidelity and the uniform expected remainder prove
ROT19, including the e_j/alpha residual before the fixed-alpha
classical passage.

For displacement, E L_z^2<=C(1+z) and the actual ordinary
2beta velocity moment give the physical contribution
C sqrt(1+z) tau_z^beta. The independent copy uses its beta moment
and E L_z=1; a 2beta copy moment is not needed. Markov's inequality
at the same level-set separation exp(-z/4) gives the stated
summable sqrt(1+z)exp(-3beta z/4) error.

This proves ROT20 on the genuinely moving prior. It is not LFB
applied separately to different latent priors, and its numerical
loss is retained as O(log Z_*/loglog Z_*).

All source marks retain their actual full future, including every
companion and tail event. No later source time is revealed.

## 7. Same-field error, endpoint rate, and limitations

At each fixed scale the marking law is unchanged. LCT gives

    E L_z(|F-I|+|U-I|)
       <=C d_j[1+(kappa_z h_z)^(-1)]
       <=C d_j(1+z)

before reward. Bounded squared-loss comparison pays the difference
between true conditional variance of F/U and immutable Brier risk.
Integrating in the logarithmic scale gives C d_j(1+Z_*)^2.

After fixing alpha, all positive floors and source parameters and
then removing the classical/exit/smoothing residuals, this error
vanishes for Z_*=alpha^(-r1), r1<1/2. No uniform derivative norm
of the classical field is used.

The initial seed is one at c=0 for every choice of source parameters.
Thus the genuine coarse product-born population is unchanged.

For Z_-=alpha^(-r0), Z_+=alpha^(-r1), 0<r0<r1<1/2,

    K_(Z_+)/log(Z_+/Z_-)->0

at the stated inverse-loglog rate. This establishes the fine-face
part of the coefficient-one conditional comparison. It does NOT
show that r1<1/2 suffices for every as-yet-unproved moving-current
error: the source correctly requires their full location-weighted
payment separately.

Finally, W_Z<=B(1+Z) and E int W_Z<=Z only give a second cumulant
of order Z(1+Z). Thus bounded moments of A_Z/(1+Z) do not imply
QSM's vanishing C/Z prior comparison. The source retains this
distinction explicitly.

All moving age/scale derivatives and the complete signed source
and physical square remain in the next current calculation.
The original target is unresolved.
