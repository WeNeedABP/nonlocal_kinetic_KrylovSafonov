# A killed-law Fisher balance after smoothing only position

Version GKFB1, 2026-10-24. Auxiliary candidate, self-checked; separate
review pending. The collision coercivity input is GDP1--GDP4 in
`gaussian_drift_probe.md`. This note makes the finite-activity killed-law
source accounting explicit. It does not assert a rough limiting chain rule
or control its remaining compression term.

## GKFB1 — Precise process and smoothing scope

Work in one spatial and one velocity dimension. Fix `R,m,T>0`,
`0<sigma<2`, and `0<lambda<=Lambda`. For a fixed `epsilon in (0,1)`,
let an actual finite-activity kinetic process satisfy

    dX_t=V_t dt,
    jump intensity K(t,X_(t-),V_(t-),w)dw dt,
    K(t,x,v,w)=K(t,x,v,-w),
    K=0 for |w|<=epsilon,
    lambda |w|^(-1-sigma)<=K<=Lambda |w|^(-1-sigma)
         for |w|>epsilon.

There is no compensated velocity drift, since this is the symmetric
finite-activity convention. Kill at the first jump taking `V` outside
`I=(-R,R)`. Start with a finite law of mass at most one, with velocity in
`I` and position in a fixed bounded interval. For `0<=t<=T`, let `mu_t`
be the surviving law; the terminal horizon is not an extra killing atom
in the formulas below. Before killing, `|V|<R`, and the position remains
in a fixed bounded interval depending on the initial interval and `RT`.

This is an auxiliary finite-activity class. In particular it is not the
CB7 convention that retains an infinite-activity stable part below its
main cutoff. No passage between the two classes is asserted here.

Let `eta_delta` be a strictly positive centered Gaussian in `x`, with any
fixed variance `delta^2>0`, and define

    mu_bar_t(x,dv)=integral eta_delta(x-y)mu_t(dy,dv),
    rho_t(x)=mu_bar_t(x,I),
    p_t(x,v)=G_m*_v mu_bar_t(x,dv).

Only position has been smoothed in `mu_bar`; its velocity support is still
contained in `[-R,R]`. At positive mass, `rho_t(x)>0` for all `x`.
Position smoothing commutes exactly with `partial_t+v partial_x`.

The smoothed outgoing jump measure disintegrates as

    integral eta_delta(x-y)K(t,y,v,w)mu_t(dy,dv)
        =K_bar(t,x,v,w)mu_bar_t(x,dv).

One can first view this as a Radon--Nikodym derivative on `(x,v,w)`;
the ellipticity bounds make its base marginal absolutely continuous with
respect to `mu_bar_t(x,dv)dw`. The resulting measurable `K_bar` remains
even and has exactly the same cutoff and ellipticity bounds, almost
everywhere for that measure. Extend it arbitrarily within those bounds
on the null set. Both gain and loss terms use this same derivative,
so the smoothed forward equation is exactly the killed kinetic equation
with kernel `K_bar`. No independent-coefficient or spatial continuity
assumption has been introduced.

## GKFB2 — Finite-cutoff physical-time identity

For each `x`, form the scale-invariant first-variation function `d_(t,x)`
from GDP1 for the prior `mu_bar_t(x,dv)`. Put

    F(t)=integral_x D_m(mu_bar_t(x,dv)),
    U=-m partial_v log p,
    V_post=m+m^2 partial_vv log p,
    W(t)=(2/m^2) integral p V_post partial_x U.

Define the full small-jump collision contribution, including the
hypothetical values after a jump outside `I`, by

    C_epsilon(t)=integral_x integral mu_bar_t(x,dv)
       integral_epsilon^1 [d_(t,x)(v+w)+d_(t,x)(v-w)
                                  -2d_(t,x)(v)]K_bar(t,x,v,w)dw.

Define its actual small-jump exit correction by

    E_epsilon(t)=integral_x integral mu_bar_t(x,dv)
       integral_(epsilon<|w|<1, v+w outside I)
                         d_(t,x)(v+w)K_bar(t,x,v,w)dw >=0.

Finally let `L_tail(t)` be the killed-generator contribution from
`|w|>=1`, namely the integral of

    [1_I(v+w)d_(t,x)(v+w)-d_(t,x)(v)]K_bar(t,x,v,w).

Then the finite-cutoff identity is

    F(T)-F(0)=integral_0^T
                  [W(t)+C_epsilon(t)-E_epsilon(t)+L_tail(t)]dt.
                                                        (GKFB2.1)

Here is the chain-rule scope and justification. At fixed `epsilon,delta`,
the jump rate is bounded. Position smoothing makes the transport derivative
a finite signed measure with total variation bounded by
`R ||eta_delta'||_1`, times the mass. Collision and killing have finite
integrated variation, so `mu_bar_t`, as a measure on `(x,v)`, is locally
absolutely continuous in time in total variation. Its velocity support
stays in the compact interval. Gaussian velocity convolution then permits
GDP1's variation calculation under the `x` integral. The posterior mean
is bounded by `R`; the Gaussian log-velocity derivatives have uniform
polynomial growth in `v`. All inputs and time derivatives have uniform
Gaussian tails after the two convolutions, with constants allowed to
depend on the fixed cutoffs. One may first integrate on a compact `(x,v)`
box, differentiate there, and remove the box using these bounds.

The transport term is exactly GDP5.1. For the collision term, pair the
killed generator with `d_(t,x)` on `I`, extended by zero outside. Adding
and subtracting the small-jump outside values gives the displayed
`C_epsilon-E_epsilon`, while the remaining large jumps give `L_tail`.
This proves GKFB2.1 for the stated finite-activity laws. Its justification
does not differentiate a rough spatial conditional law before smoothing.

## GKFB3 — Uniform accounting of exits and large increments

The posterior estimator lies in `[-R,R]`. Thus GDP1.2 implies

    0<=d_(t,x)(u)<=(2R+1)^2/m^2   for |u|<=R+1.

A small jump exiting `I` lands in this enlarged interval. The compensation
identity, followed by integration of `eta_delta`, therefore gives

    integral_0^T E_epsilon(t)dt
       <=(2R+1)^2/m^2 * P(exit by a jump of size below one before T)
       <=(2R+1)^2/m^2.                              (GKFB3.1)

This is independent of both cutoffs. The hypothetical endpoint values
appearing in `C_epsilon` have been paid only when an actual exit occurs;
no stable overshoot second moment is used.

For the tail, incoming values are nonnegative. The upper rate bound and
GDP1.3 give

    L_tail(t)>=-(2Lambda/sigma) F(t),
    0<=F(t)<=mu_t(total)/m<=1/m.                    (GKFB3.2)

Consequently GKFB2.1 implies the physical-time inequality

    integral_0^T C_epsilon(t)dt
       <=F(T)-F(0)-integral_0^T W(t)dt
          +(2Lambda/sigma)integral_0^T F(t)dt
          +(2R+1)^2/m^2.                            (GKFB3.3)

Thus the stable tail and killed-jump correction have finite budgets for
this intrinsic killed-generator calculation. The unbounded full-tail
pairing warned about in GDP5 is not being used.

## GKFB4 — The low-variance forcing and the still-uncontrolled term

At each position where

    D_m(mu_bar_t(x,dv))<=delta_*(R,m)rho_t(x),

GDP4 gives the pointwise contribution lower bound

    lambda rho_t(x)(1-epsilon^(2-sigma))/[(2-sigma)m^2].
                                                        (GKFB4.1)

For all compact priors, Gaussian derivative bounds in GDP3.2 also give
a uniform bound `|d_mu''|<=C_(R,m)` on `[-R-1,R+1]`. Hence the same
contribution is globally bounded below by
`-C_(R,m)Lambda rho_t(x)/(2-sigma)`. These bounds may be combined with
GKFB3.3, but its compression integral remains

    integral_0^T W(t)dt
      =(2/m^2) integral_0^T integral
                    p V_post partial_x U.

Neither the identity nor the small value of the posterior variance controls
this signed integral: `partial_x U` may grow as the position smoothing
scale vanishes. The moment interaction estimate controls high conditional
variance against high projected density, but it does not bound this
derivative-weighted compression or justify localization to an arbitrary
small projected set. In particular, this note gives no uniform low-variance
occupation estimate, no limiting rough Fisher chain rule, and no projected
occupation or Holder theorem.
