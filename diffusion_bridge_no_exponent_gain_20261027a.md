# Why generic Holder smoothing plus the diffusion bridge loses exponent

Date: 2026-10-27. Author: `/root/near_local_audit`.
Status: elementary method diagnostic, with separate audit requested.
This is not an obstruction to a PDE-specific approximation theorem.

The positive-diffusion estimate in
`all_order_positive_diffusion_crossover_20261027a.md` (ADC) gives, for
its classical mixed equations and bounded data, the velocity-slice bound

    [w_epsilon]_(C^beta_v) <= C epsilon^(-q),
    q=beta/(2-sigma),                                  (DBG1)

where beta>0 is a fixed local-Pucci exponent. A natural proposed
continuation mechanism is to approximate a C^alpha viscosity solution
by such equations and use (DBG1) to improve alpha. The elementary
calculation below rules out one generic implementation: absorbing the
added epsilon Laplacian solely by an unsigned C^2 bound of smooth
barriers approximating an arbitrary C^alpha function.

The restriction to that implementation is essential. The original PDE
could supply cancellations, better structure, or a different approximation
rate that this diagnostic does not address. The cusp used below is a
test of a generic approximation lemma, not an asserted solution at one
fixed target ellipticity tuple.

## DBG2. A necessary Hessian cost of uniform smoothing

Fix 0<alpha<1 and let

    f_alpha(v)=min(|v|^alpha,1),  v in R.

It is bounded and has Holder seminorm at most one. Suppose g is C^2
on [-1,1] and ||g-f_alpha||_infinity<=tau, with 0<tau<1/4. Put
h=(4tau)^(1/alpha), so 0<h<1. The uniform approximation implies

    g(h)+g(-h)-2g(0)
       >= 2h^alpha-4tau = 4tau.

Taylor's integral remainder bounds the absolute centered difference
by h^2 ||g''||_infinity. Consequently

    ||g''||_infinity
       >= 4^(1-2/alpha) tau^(1-2/alpha).              (DBG2.1)

The same example in one velocity coordinate gives the same obstruction
in every dimension. It also applies to ordered smooth lower/upper
barriers whose gap and uniform approximation error are O(tau): each
such barrier remains a uniform approximation with a changed constant.

## DBG3. Rates available to an unsigned diffusion-error bound

Suppose an approximation method keeps the source uniformly bounded by
imposing

    epsilon ||D_v^2 g_epsilon||_infinity <= A,         (DBG3.1)

with A independent of epsilon. This is the specific jet-based sufficient
criterion being examined; it is not claimed necessary for the actual
mixed PDE residual, which may have cancellations.

Combining (DBG2.1) with (DBG3.1) forces, for the generic cusp family,

    tau_epsilon >= c_(alpha,A)
                    epsilon^[alpha/(2-alpha)].       (DBG3.2)

Thus a generic uniform error guarantee tau_epsilon<=C epsilon^kappa
based on this criterion cannot have kappa>alpha/(2-alpha). If the
method instead needs the additional diffusion residual to be at most
A tau_epsilon, then the stronger necessary condition is

    tau_epsilon >= c_(alpha,A) epsilon^(alpha/2),
    kappa <= alpha/2.                                (DBG3.3)

The alpha-dependent constants do not alter these fixed-alpha rate
ceilings as epsilon tends to zero. They are not uniform lower bounds
as alpha itself tends to zero.

## DBG4. Interpolation with ADC cannot improve alpha at alpha<sigma

If one has a uniform approximation rate
||w_epsilon-u||_infinity<=A epsilon^kappa, then (DBG1) yields

    |u(v)-u(v')|
      <= 2A epsilon^kappa+C epsilon^(-q)|v-v'|^beta.

Balancing the two terms supplies the exponent

    gamma = beta kappa/(kappa+beta/(2-sigma)).         (DBG4.1)

Using even the more optimistic bounded-source ceiling (DBG3.2), the
exponent furnished by this interpolation bound satisfies

    gamma <= alpha beta(2-sigma)
               / [alpha(2-sigma)+beta(2-alpha)].      (DBG4.2)

For 0<alpha<min(1,sigma), the right side is strictly less than alpha.
Indeed, the denominator minus beta(2-sigma) equals

    alpha(2-sigma)+beta(sigma-alpha)>0.

Under the vanishing-residual criterion (DBG3.3), the stronger ceiling is

    gamma <= alpha beta(2-sigma)
               / [alpha(2-sigma)+2beta] < alpha.      (DBG4.3)

This failure occurs already on velocity slices, where the kinetic and
local distances both reduce to Euclidean velocity distance. Converting
ADC to a full kinetic or Euclidean modulus cannot improve this slice
calculation.

## DBG5. Exact remaining alternative

Generic Holder smoothing, an unsigned Hessian payment for artificial
diffusion, and the present ADC interpolation do not form an exponent-
improving bootstrap. Iterating that calculation only decreases the
available exponent. A successful diffusion homotopy must use genuinely
PDE-specific information, such as a stronger error rate not controlled
by the cusp jet bound, a cancellation in the mixed residual, or an
estimate whose epsilon loss improves on (DBG1). No such improvement is
proved here, and no counterexample to the original Holder target follows.
