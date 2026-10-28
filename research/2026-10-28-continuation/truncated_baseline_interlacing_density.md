# Finite interlacing preserves phase densities for a truncated stable baseline

Date: 2026-10-28. Author: /root. Status: written auxiliary proof; independent audit pending.
This is a fixed-cutoff construction and supplies no cutoff-uniform density bound.

## TBI1. Exact setting

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and delta>0. Let a(w) be deterministic,
measurable and even with lambda<=a<=Lambda. Let k(t,x,v,w) be any Borel,
increment-even multiplier with the same bounds. Use the kinetic generator

    A_delta phi = v.grad_x phi + L_(k_delta) phi,
    k_delta(t,x,v,w)=a(w) for |w|<=delta, and k(t,x,v,w) otherwise.

For every initial probability on phase space there is a conservative actual
kinetic law with these characteristics. At every deterministic positive time
its phase marginal is absolutely continuous. Consequently its physical-time
phase occupation is absolutely continuous on every positive time interval.
Reflection of transport gives the identical result for X'=-V.

## TBI2. The truncated additive kinetic noise has a smooth density

Let L be the symmetric Levy process with measure
`a(w)1_(|w|<=delta)|w|^(-d-sigma)dw`. Its characteristic exponent psi satisfies

    psi(eta)>=c_(d,sigma) lambda |eta|^sigma-C_(d,sigma)lambda delta^(-sigma).

Indeed the full isotropic lambda-stable exponent is c lambda |eta|^sigma,
and the removed tail of 1-cos is at most 2lambda integral_(|w|>delta)nu.
The extra a-lambda part of the retained integral is nonnegative.

For h>0 the pair `(integral_0^h L_r dr,L_h)` has characteristic function

    exp[-integral_0^h psi(eta+r xi)dr].

There is c_(sigma)>0 such that

    integral_0^h |eta+r xi|^sigma dr
      >=c_(sigma) h (|eta|^sigma+h^sigma |xi|^sigma).

To justify it for every sigma>0, set r=hs and minimize
`integral_0^1 |u+s q|^sigma ds` over the compact set
`|u|^sigma+|q|^sigma=1`; the continuous integral can vanish only if
u+s q=0 for all s, which would give u=q=0. The same constant works in
every fixed dimension (or follows from equivalence of norms on this
finite-dimensional vector space).

The characteristic function is therefore bounded by

    exp(C lambda h delta^(-sigma))
      exp[-c lambda h (|eta|^sigma+h^sigma|xi|^sigma)].

It and every polynomial times it are integrable on R^(2d). Fourier inversion
gives a bounded C-infinity density for each h>0. No increment smoothness of a
was used. Translating by `(x+h v,v)` gives the transition from any phase point.
Convolving with an arbitrary initial probability preserves absolute continuity.
Constants may diverge as delta decreases to zero; no uniform estimate is asserted.

## TBI3. Explicit construction with measurable base coefficients

Independently of L and the initial phase, propose a Poisson random measure of
increments |w|>delta with density Lambda nu(dw)dt, and independent uniform marks.
Its rate q_delta=Lambda integral_(|w|>delta)nu is finite. Between proposals,
evolve by X'=V and the additive baseline L. At a proposal (t,w,u), accept the
velocity jump w exactly when

    u<=k(t,X_t,V_(t-),w)/Lambda.

The Borel evaluation is well defined; it uses only the preproposal state. This
recursive construction is conservative because only finitely many proposals
occur on bounded intervals, while L is conservative. The accepted compensator
is k 1_(|w|>delta)nu dt. The finite-annulus first moment vanishes by evenness,
so the symmetric-truncation drift is zero. No uniqueness theorem for a rough
infinite-activity state-dependent martingale problem is needed.

Fix a deterministic t>0. Condition on the finite proposal times and marks up
to t. They are independent of the baseline L. Almost surely the final proposal
time s is strictly smaller than t; set s=0 when there is none. The random state
after s depends only on baseline increments up to s and the initial data. The
baseline increment on (s,t] is independent of that state conditional on the
proposal data and has the TBI2 kinetic density for age t-s>0. Thus the conditional
law at t is absolutely continuous, hence so is its unconditional law. This
argument does not condition on accept/reject decisions separately: those are
functions of the past state and the already conditioned marks.

An alternative induction notes that each fixed proposed mark acts on phase
space by identity on one Borel set and by a fixed velocity translation on its
complement; both pieces preserve absolute continuity. The final positive-age
baseline segment already suffices, including for singular initial states.

Tonelli now shows absolute continuity of dt times the phase marginal. Therefore
an equation or source bound holding only Lebesgue-a.e. in (t,x,v) can be integrated
along this actual law. Endpoint values or stopped overshoots still require their
own bounds; this density statement does not remove those obligations.

## TBI4. Class-preserving small-jump replacement

If every row k obeys a quadratic increment budget relative to a, replacing it
by a on |w|<=delta decreases the integrand |k-a|^2 on every radial window.
For a bounded function u that is C2 in velocity on a neighborhood of the base
compact set, the operator error on that set is at most

    C_(d,sigma) Lambda ||D_v^2 u||_(nearby compact) delta^(2-sigma)

when delta is smaller than that neighborhood's velocity margin. This follows
from the centered second difference. The cutoff is chosen AFTER the fixed
function's jets. The resulting exact cutoff kernel remains in the original
row-budget class. This is a possible actual-law interface for classical
failure profiles; it is not, by itself, a classical-to-viscosity approximation.

