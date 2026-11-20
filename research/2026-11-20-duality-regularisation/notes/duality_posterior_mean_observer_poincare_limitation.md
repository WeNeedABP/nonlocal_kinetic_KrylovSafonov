# A precise limitation of the posterior-mean bridge: its raw observed posterior need not satisfy a uniform Poincare inequality

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **PML34**.
Status: proved auxiliary-channel counterexample. It does not concern a
native kinetic solution and does not contradict the target theorem.

PMG34, exact blob **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**, supplies a
valid same-endpoint martingale bridge with a global conditional receiving
Gaussian lower bound. PSR34's posterior Poincare and logarithmic Sobolev
estimates use the different stationary SDR bridge, whose current density
is a bounded tilt of ONE Gaussian. The following calculation shows that
the latter property cannot be transferred to PMG merely from the bounded
tilt at its endpoint and its uniformly bi-Lipschitz current map.

## 1. An exact allowed Gaussian tilt and bridge

Work in one dimension, with transported variance theta=1. Fix
`0<s<1`, put `q=1-s`, and choose a sufficiently small fixed
`0<epsilon<1/10`. The normalized even endpoint tilt is

    f(z)=(1+epsilon cos z)/(1+epsilon exp(-1/2)).

It is bounded above and below by fixed positive constants and has
integral one against the standard Gaussian. On the endpoint-tilted
Brownian law, at fraction s,

    h(x)=P_q f(x)=c_f(1+a cos x),
    a=epsilon exp(-q/2),
    p_B(x)=h(x) gamma_s(x).

The PMG current is W=F(B_s), with

    F(x)=x+b(x),
    b(x)=q h'(x)/h(x)=-q a sin x/(1+a cos x).          (PML1)

The small fixed epsilon makes `1/2<=F'(x)<=3/2` directly; the stronger
GTC covariance identity also supplies a structural bound. Thus F is a
smooth globally bi-Lipschitz increasing diffeomorphism and is exactly
an inherited PMG map, not an arbitrary nonlinear observation.

Observe `Y=W+N`, where N is an independent centered Gaussian of
variance `1/kappa`, with fixed kappa>0. The RAW conditional law of B_s
at a given output y has density proportional to

    h(x) exp[-x^2/(2s)-kappa(F(x)-y)^2/2].             (PML2)

There are no height or colour weights in this posterior.

## 2. A sequence of outputs with two separated wells

The periodic function b is nonconstant. Its positive maximum is

    B=q a/sqrt(1-a^2),

attained once in each period at `xi+2pi k`, where
`cos xi=-a` and `sin xi<0`. The maxima are nondegenerate, as follows
either by differentiation or from

    b'(x)=-q a(cos x+a)/(1+a cos x)^2.

Set

    A=s^(-1)+kappa,
    R_n=xi+pi+2pi n,
    y_n=(A/kappa)R_n+B,
    u=x-R_n,
    delta(u)=B-b(R_n+u).

The functions delta and `h(R_n+u)` are independent of n by periodicity.
We have delta>=0, with precisely the nondegenerate zeros
`u=(2k+1)pi`. After removing a positive constant independent of u,
the conditional density (PML2), expressed in u, is exactly

    w_n(u)=h(R_n+u) exp[-A u^2/2
                    -(R_n/s)delta(u)
                    +kappa u delta(u)-kappa delta(u)^2/2].     (PML3)

To verify PML3, write b=B-delta and first complete the square in the
terms containing B. The choice of y_n makes that square centered at
R_n, not at the midpoint of an approximate nonlinear image.

Let `Z_n=int w_n(u)du`. There are constants c,C>0 independent of n
such that, for all sufficiently large n,

    c R_n^(-1/2)<=Z_n<=C R_n^(-1/2).                 (PML4)

For the lower bound integrate over either interval of radius
`c_1 R_n^(-1/2)` around u=pi or u=-pi. On each such interval the
nondegenerate minimum gives `R_n delta(u)<=C`, while all remaining
terms in PML3 are uniformly bounded. Each interval therefore carries
at least `c R_n^(-1/2)` unnormalized mass.

For the upper bound, delta is bounded and Young's inequality gives

    w_n(u)<=C exp(-A u^2/4) exp[-(R_n/s)delta(u)].

On each period, delta is bounded below by a constant times squared
distance to its one zero. Its periodic integral against the second
factor is consequently at most `C R_n^(-1/2)`. The Gaussian factor
makes the sum over periods finite uniformly. This proves PML4.

In particular the normalized posterior gives each of the two
shrinking well intervals near -pi and pi mass at least a fixed c>0.
On the fixed interval `|u|<=pi/4`, however, delta has a strictly positive
minimum delta_*. PML3--4 imply

    int_(|u|<=pi/4) w_n(u)/Z_n du
        <=C sqrt(R_n) exp[-(delta_*/s)R_n].           (PML5)

## 3. Failure of a uniform Gaussian-scale Poincare or LSI constant

Choose a fixed smooth function phi with values in [0,1], equal to zero
on `u<=-pi/4`, equal to one on `u>=pi/4`, and with bounded derivative
supported in `|u|<pi/4`. Write rho_n for the normalized posterior in u.
The two well masses give

    Var_(rho_n)(phi)>=c>0.

The Dirichlet energy is, by PML5,

    int |phi'(u)|^2 d rho_n(u)
       <=C sqrt(R_n) exp[-(delta_*/s)R_n].            (PML6)

Consequently any Poincare constant for this posterior is at least

    c R_n^(-1/2) exp[(delta_*/s)R_n],                 (PML7)

and tends to infinity. The covariance scale `(s^(-1)+kappa)^(-1)` is
fixed throughout, as are the endpoint-tilt bounds, the ellipticity of
the PMG martingale covariance, and the Lipschitz constants of F.

The same conclusion holds for the actual W posterior. Transfer the
function by `psi_n(w)=phi(F^(-1)(w)-R_n)`; its variance is unchanged
and its w-Dirichlet energy is bounded by a fixed multiple of PML6.
A uniform logarithmic Sobolev inequality is also impossible, because
its expansion at the positive constant function implies a uniform
Poincare inequality.

## 4. Scope and surviving statements

This is a counterexample to an all-output, all-test raw-posterior
Gaussian Poincare/LSI estimate for PMG. It does not disprove a special
inequality for an actual arithmetic endpoint height, a source-paid
estimate with an additional output weight, or an estimate after
integrating a correlated native experiment. None of those more
restricted statements is asserted here.

PMG's global conditional endpoint Gaussian comparison, its marginal
Gaussian upper and lower bounds with different variances, its exact
original endpoints, and the GAP34 native pair-barrier transfer all
remain valid. Stationary SDR still has the exact bounded-single-
Gaussian-tilt posterior needed in PSR34. The useful tradeoff is now
precise: one may use PMG's global receiving kernel or SDR's proved
posterior entropy inequality, but an argument combining both must
supply a real bridge/observer comparison instead of citing only
uniform ellipticity and a bi-Lipschitz change of variables.
