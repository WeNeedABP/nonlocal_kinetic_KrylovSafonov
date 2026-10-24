# Retaining velocity dissipation after fixed Bessel smoothing

Version FCE1, 2026-10-24. Written auxiliary candidate; self-checked,
separate review pending. This is a full-radial-class velocity estimate
in d=1 for every 0<sigma<2. It does not control the spatial mixed flux
and is not a regularity theorem for the target.

## FCE1 — Exact posterior collision operator

Let mu be a positive phase-space measure of mass M<=1, and let
lambda<=k(z,w)<=Lambda be measurable and even in w. Write
nu(dw)=|w|^(-1-sigma)dw. Let

    p=S_h J_4 mu,
    n_w=S_h J_4(k_w mu),
    a_w=n_w/p,

where S_h is either the original Gaussian or the adapted Gaussian AGF1.
For M>0 the Gaussian makes p strictly positive; M=0 is trivial. Then

    lambda<=a_w<=Lambda,
    a_w=a_-w,
    |partial_v a_w|<=2Lambda,
    |partial_vv a_w|<=6Lambda.                         (FCE1.1)

Indeed |j_4'|,|j_4''|<=j_4 give |p_v|,|p_vv|<=p and
|(n_w)_v|,|(n_w)_vv|<=n_w. Differentiating n_w/p proves the displayed
bounds. No derivative of the original k is taken, and all bounds are
uniform in w,h and the prior measure.

Translation convolution commutes with the fixed increment shift w.
Consequently the original smoothed collision is exactly

    S_h J_4 L_k^* mu=L_a^*p,

where L_a has coefficient a_w at its base point and the same stable
increment measure. In the adjoint pair symmetrization the two
coefficients are a_w(x,v) and a_w(x,v+w), with the SAME w index.
This is legitimate because a_-w=a_w. It is not an assumption that
a_w(x,v)=a_w(x,v+w).

## FCE2 — Modified entropy retains a full fractional velocity energy

For a nonnegative density p define

    E_sigma(sqrt(1+p))
      =integral dz integral nu(dw)
          [sqrt(1+p(z+(0,w)))-sqrt(1+p(z))]^2.

Let C_h be the modified-entropy collision pairing

    C_h=<log(1+p),L_a^*p>.

Then

    C_h+(lambda/2) E_sigma(sqrt(1+p))
      <=C_(sigma,lambda,Lambda) M
                       [1+log(1+||p||_infinity)].     (FCE2.1)

For the adapted Gaussian this is bounded by
C_(sigma,lambda,Lambda,theta) M(1+|log h|). Thus the original entropy
rectangle can retain the nonnegative fractional velocity dissipation,
rather than discarding every trace of the lower ellipticity bound in
the collision pairing.

Here is the algebra. Work first on a symmetric truncated increment
annulus. Put p'=p(x,v+w), a'=a_w(x,v+w), a=a_w(x,v),
delta p=p'-p, and ell=log(1+p). Pair reversal (v,w)->(v+w,-w) gives

    C_h=-(1/2) integral nu(dw)dz delta(ap) delta ell.    (FCE2.2)

Set a_bar=(a+a')/2, p_bar=(p+p')/2. The product difference is

    delta(ap)=a_bar delta p+p_bar delta a.

Let D_p=delta p delta ell>=0. Choose

    r_0=min(1,lambda/(12Lambda)).

Then |delta a|<=lambda/6 for |w|<=r_0. The cross term satisfies

    |p_bar delta a delta ell|
       <=(lambda/4)D_p
                      +C lambda^(-1)|delta a|^2(p+p'). (FCE2.3)

To check every ratio regime, if max(p,p')>=2min(p,p'), then
p_bar<=3|delta p|/2, so the first term alone suffices. Otherwise the
values are comparable and

    (delta ell)/(delta p)<=1/[1+min(p,p')].

Young's inequality with parameter lambda/4 gives FCE2.3, since
p_bar^2/[1+min(p,p')]<=C(p+p'). Equal values give zero cross term and
are included by continuity.

Since a_bar>=lambda, FCE2.2--FCE2.3 imply for small increments

    C_small<=-(lambda/4) integral_(|w|<=r_0) D_p nu(dw)dz
                     +C_(lambda,Lambda) M
                                integral_(|w|<=r_0)w^2 nu(dw).

The elementary inequality

    (u'-u)(log u'-log u)>=4(sqrt(u')-sqrt(u))^2,
    u,u'>0,

with u=1+p proves C_small<=-lambda E_small+C M.

For |w|>r_0, the original unsymmetrized pairing and
0<=log(1+p)<=log(1+||p||_infinity) give

    |C_large|<=C_(sigma,lambda,Lambda) M
                                      log(1+||p||_infinity).

Also (sqrt(1+p')-sqrt(1+p))^2<=|p'-p|, so E_large<=C M.
Combining these estimates proves FCE2.1 with room to spare in its
displayed coefficient lambda/2. The centered small-jump limit is
legitimate: p and a_w have the uniform derivative bounds in FCE1,
and the pair integrand is bounded after phase integration by Cw^2M.
The large-jump part is absolutely integrable. Thus no unproved
principal-value symmetrization is hidden in FCE2.2.

## FCE3 — The Bessel transport label is controlled by this energy

Put q=-4 partial_v(1-partial_vv)^(-1)p. Since the resolvent kernel is
(1/2)exp(-|w|),

    q(v)=2 integral sign(w)exp(-|w|)[p(v-w)-p(v)]dw.     (FCE3.1)

The omitted x coordinate is unchanged. Since |p_v|<=p,

    (1+p(v-w))/(1+p(v))<=exp(|w|).

Factor the density difference in FCE3.1 as a difference of square roots
times their sum, and use Cauchy--Schwarz against nu(dw). The remaining
weight is bounded by

    8 integral exp(-2|w|)|w|^(1+sigma)
                                      [exp(|w|)+1]dw<infinity.

This proves the pointwise bound

    q(z)^2/(1+p(z))
      <=C_sigma integral nu(dw)
          [sqrt(1+p(z-(0,w)))-sqrt(1+p(z))]^2.          (FCE3.2)

After phase integration,

    integral q^2/(1+p)<=C_sigma E_sigma(sqrt(1+p)).     (FCE3.3)

The same proof, using p(v-w)/p(v)<=exp(|w|), also gives
integral q^2/p<=C_sigma E_sigma(sqrt(p)). The sign in FCE3.1 follows
from the odd derivative of the resolvent kernel; the energy estimate
itself is insensitive to that sign.

## FCE4 — Exact limitation and use in the conditional rectangle

This dissipation is already bounded for arbitrary priors after fixed
J_4 smoothing. In fact integral |p_v|^2/p<=M and
integral |p_v|^2/(1+p)<=M. The translation estimate for square roots
pays small increments by Cw^2M, while large increments cost at most
CM. Hence both E_sigma(sqrt(p)) and E_sigma(sqrt(1+p)) are bounded by
C_sigma M, independently of spatial concentration.

Thus FCE2 provides a retained lower-elliptic term for a possible future
compensator; it does not itself generate spatial mixing. In the AGF2
rectangle it permits an extra nonnegative term proportional to
integral_t integral_h E_sigma(sqrt(1+p_h)) on the left. FCE3 bounds the
velocity factor of the mixed flux, but its other factor is a spatial
derivative. Direct Young's inequality against the available Gaussian
spatial diffusion loses a nonintegrable power at h=0 and is not claimed
to close the rectangle.

The actual full-class signed mixed-flux bound remains open. No Holder
estimate or projected occupation theorem is concluded from this note.
