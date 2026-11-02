# Conditional velocity moments and exact regression for the additive kinetic copy

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary derivation; independent audit requested.
This concerns ONLY the independent reflected additive stable copy, not
the arbitrary original state-dependent kinetic row or its heat kernel.

## CVM1. Precise primary-source input

Let the reflected copy at unit time have density p(x,v), x,v in R^d,
with fixed positive isotropic stable amplitude and order 0<sigma<2.
Hou--Zhang, [arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2),
Theorem 1.1, equations (1.12)--(1.14), provides two-sided comparison with

 N_beta(-x,v)=(1+|(x,v)|)^(-1-beta)
                  (1+dist(-x,[0,v]))^(1-beta), beta=d+sigma>1.

The reflection only changes x to -x. I checked the primary theorem directly;
its additive assumptions are exactly those of SFC's independent copy.
All constants below may depend on the fixed amplitude, d and sigma.
The following conditional-moment and regression calculations are supplied
here, rather than inferred from an unconditional stable moment.

## CVM2. Conditional moments gain exactly one order

Let kappa(x)=integral p(x,v)dv be the positive spatial marginal. For every
0<=q<1+sigma,

 integral |v|^q p(x,v)dv<=C_q(1+|x|)^q kappa(x).       (CVM1)

For every q>=1+sigma and EVERY fixed x,

                   integral |v|^q p(x,v)dv=infinity. (CVM2)

Thus a conditional first velocity moment exists for every stable order,
including sigma<=1. The conditional second moment is finite only when
sigma>1. A quadratic conditional-variance estimate at sigma<=1 would be
invalid, even at one fixed spatial observation.

Here is the complete profile integration. Put R=1+|x|. On |v|<=2R, the
left integrand in CVM1 contributes at most (2R)^q kappa(x). For |v|>2R,
write v=r omega. Up to the harmless spatial reflection, the nearest point
of the segment [0,v] to x is the origin in the backward hemisphere, and
has perpendicular distance |x| sin(theta) in the forward hemisphere.
The latter projection lies inside the segment because r>2R.

For d>=2 and |x|>=1, the angular integral therefore satisfies

 integral_(S^(d-1)) (1+dist(x,[0,r omega]))^(1-d-sigma)domega
                  <=C R^(-(d-1)).                   (CVM3)

Indeed, near the forward axis it is bounded by

 C integral_0^(pi/2) theta^(d-2)(1+c R theta)^(1-d-sigma)dtheta
 <=C R^(-(d-1)) integral_0^infinity
                        u^(d-2)(1+u)^(1-d-sigma)du.

The last integral is finite: its tail has power -1-sigma. The backward
hemisphere contributes at most C R^(1-d-sigma), which is smaller. In d=1,
the two angular points give the same claim with R^0. If |x|<=1 all angular
integrals are uniformly bounded and the same R notation applies.

The radial q-moment tail is consequently bounded by

 C R^(-(d-1)) integral_(2R)^infinity r^(q-sigma-2)dr
                         <=C_q R^(q-d-sigma),         (CVM4)

precisely when q<1+sigma. To compare with kappa, its lower bound
kappa(x)>=c R^(-d-sigma) follows directly from the lower profile. For
|x| large, integrate p(x,v) over a tube of fixed transverse radius around
the segment of velocities v parallel to -x with length comparable to |x|
and |v| between 2|x| and 3|x|. The distance from -x to [0,v] is bounded
on this tube; its volume is comparable to R and its profile is at least
c R^(-1-d-sigma). On bounded x a fixed velocity ball gives a positive
lower bound instead. Combining this with CVM4 proves CVM1.

For CVM2, at each fixed x the distance factor is bounded BELOW by
(1+|x|)^(1-d-sigma)>0, because dist(-x,[0,v])<=|x| and the exponent is
negative. The lower profile is therefore at least c_x |v|^(-1-d-sigma)
for sufficiently large |v|. Its radial q-moment diverges exactly when
q>=1+sigma, including logarithmic divergence at the endpoint.

Kinetic scaling now gives, at copied horizon h and fixed amplitude A,

 E[|G_h^v|^q | G_h^x=x]
       <=C_q(A^(1/sigma)h^(1/sigma)+|x|/h)^q,
                         0<=q<1+sigma.              (CVM5)

The conditional q-moment is infinite for q>=1+sigma. The density is
smooth and positive, so these conditional statements use its canonical
positive-density disintegration at every x.

## CVM3. The exact regression holds even without a global first moment

For the reflected copy write its characteristic function as

 Phi_h(xi,eta)
      =exp[-a integral_0^h |eta-r xi|^sigma dr],

where a>0 includes the fixed Levy normalization and amplitude. Then

    E[G_h^v | G_h^x=x]=-(sigma+1)x/(sigma h).         (CVM6)

This is NOT justified by differentiating an absolutely integrable global
velocity moment when sigma<=1. The required localized justification is
as follows.

First, the upper profile with its distance factor omitted gives

    integral |v| p(x,v)dv<=C(1+|x|)^(-sigma).

The same scaled bound holds at h>0. Thus the velocity first-moment density
is locally finite and tempered, and is absolutely integrable against
every Schwartz test in x. For such a test, differentiating the factor
exp(i eta.v) under the joint density is legitimate by domination with
|v| times that Schwartz test. Hence the Fourier transform of the vector
density integral v p_h(x,v)dv is (1/i)partial_eta Phi_h(xi,0), in the
distributional sense.

The characteristic exponent can also be differentiated at eta=0 for
xi!=0. The integral of r^(sigma-1) is finite. To justify passage under a
Schwartz xi test when 0<sigma<1, use

 integral_0^h |eta-r xi|^(sigma-1)dr
                   <=C_sigma h^sigma |xi|^(sigma-1), xi!=0.

This follows by projecting eta onto the xi direction and integrating the
one-dimensional negative power over an interval; a transverse component
only decreases that negative-power integrand. The bound is uniform in eta
and locally integrable in xi in every d>=1. For sigma>=1 the corresponding
bound for |eta|<=1 has only polynomial growth in xi. Dominated convergence
therefore identifies the analytic and distributional derivatives.

Direct calculation gives

 partial_eta Phi_h(xi,0)
        =a h^sigma xi |xi|^(sigma-2) Phi_h(xi,0),
 partial_xi Phi_h(xi,0)
        =-a sigma h^(sigma+1)/(sigma+1)
                                  xi |xi|^(sigma-2) Phi_h(xi,0).

Thus

 partial_eta Phi_h(xi,0)
             =-(sigma+1)/(sigma h) partial_xi Phi_h(xi,0).

Fourier inversion in tempered distributions proves

 integral v p_h(x,v)dv=-(sigma+1)x kappa_h(x)/(sigma h).

Both sides are continuous in x: for the left side use smoothness of p_h
and the uniform integrable |v|-tail bound on compact x sets. The identity
therefore holds at every x. Dividing by the positive kappa_h proves CVM6.

## CVM4. Consequence and limit for the observed-velocity route

The innovation G_h^v+(sigma+1)G_h^x/(sigma h) has conditional mean zero
given G_h^x. It need not have an integrable UNCONDITIONAL first moment.
All uses with a latent prior must retain a justified localization or a
weighted integrability calculation before disintegration and cancellation.

There is an available conditional moment strictly above one at every
stable order: choose 1<q<min(2,1+sigma). Thus a bounded binary posterior
difference can be paired with a conditionally unbounded observed velocity
using Holder, with exponent (q-1)/q on its conditional quadratic-information
budget. A square-root Cauchy--Schwarz pairing is available from this route
only for sigma>1. The remaining physical transport/current estimate must
still pay its spatial weights, actual tails, and all true time/copy faces.
No positive communication or original-row density theorem is proved here.
