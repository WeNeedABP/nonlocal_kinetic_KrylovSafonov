# The scalar Pucci-power criterion has one threshold

Date: 2026-11-02. Author: `/root/lower_activity`.
Status: proved quantitative refinement of the GPC sufficient criterion;
independent audit requested. This is not an optimality statement for
all kinetic barriers, nor a solution of the source-domination gate.

## PPT1. Strict monotonicity of the normalized coefficient

Fix 0<sigma<2 and 0<lambda<=Lambda. For 0<q<sigma define

    d_q(w)=(1+w)^q+|1-w|^q-2,             w>0,
    Phi(z)=lambda z_+-Lambda z_-,
    A(q)=integral_0^infinity Phi(d_q(w)) w^(-1-sigma)dw.

The integral is finite and continuous on this open q interval.
Near w=0, the symmetric difference is O(w^2), uniformly on compact
q subintervals. Near w=1 it is bounded, and at infinity its growth
is O(w^q). These bounds also justify continuity.

Then A(q)/q is STRICTLY INCREASING. To prove it take
0<q_1<q_2<sigma and theta=q_2/q_1>1. Put
u=|1+w|^q_1 and v=|1-w|^q_1. Convexity gives

    d_(q_2)(w)=theta d_(q_1)(w)+R(w),
    R(w)=[u^theta-1-theta(u-1)]
          +[v^theta-1-theta(v-1)]>=0.

R is strictly positive on an interval of w of positive measure.
The piecewise linear function Phi has slope at least lambda, and is
positively homogeneous. Hence

    Phi(d_(q_2))>=theta Phi(d_(q_1))+lambda R.

The R integral is finite by the same local and tail bounds. Integrating
and dividing by q_2 proves the strict assertion.

Also A(q)->+infinity as q increases to sigma: the positive tail has
size at least c/(sigma-q), whereas the negative part is uniformly
bounded near this endpoint. For sigma>1, positivity already holds
at q=1, where d_1(w)=2(w-1)_+ and

    A(1)=2lambda/[sigma(sigma-1)].                  (PPT1)

Thus the sign condition A(q)>0 has a single threshold in q. This is
only the threshold for this SPECIFIED scalar power test; a different
angular kinetic barrier may work outside it.

## PPT2. The exact zero-power limit

Define positive finite constants

    P_sigma=integral_(sqrt(2))^infinity
                   log(w^2-1) w^(-1-sigma)dw,
    N_sigma=-integral_0^(sqrt(2))
                   log|1-w^2| w^(-1-sigma)dw.

Then

    lim_(q->0) A(q)/q=lambda P_sigma-Lambda N_sigma. (PPT2)

Indeed d_q(w)/q tends to log|1-w^2|. Near zero a uniform symmetric
Taylor estimate gives O(w^2). Near w=1 the difference quotients are
bounded by a constant plus |log|1-w||. At infinity choose any fixed
q_max<sigma and dominate by C(1+w^q_max)log(2+w).
The Lipschitz function Phi therefore passes through dominated
convergence. Its positive and negative regions at the limit are
exactly w>sqrt(2) and 0<w<sqrt(2).

For completeness the sign and value of P_sigma-N_sigma have the
following direct integral calculation. Symmetric exclusion around
w=1 justifies integration by parts; the two logarithmic boundary
terms cancel and both endpoint terms vanish. With u=w^2 this gives

    P_sigma-N_sigma
      =(1/sigma) PV integral_0^infinity
                       u^(-sigma/2)/(u-1)du
      =(1/sigma) integral_0^1
          [u^(sigma/2-1)-u^(-sigma/2)]/(1-u)du.    (PPT3)

The final integral is ordinary and convergent. It is positive for
sigma<1, zero for sigma=1, and negative for sigma>1, directly from
its numerator. Expanding 1/(1-u) and integrating gives the absolutely
convergent paired series

    (1/sigma) sum_(n>=0)
       [1/(n+sigma/2)-1/(n+1-sigma/2)].

Equivalently, the elementary partial-fraction expansion of cotangent
evaluates this as (pi/sigma)cot(pi sigma/2). The sign and all results
below already follow from the displayed self-contained integral.

## PPT3. A genuine arbitrary-row contrast window when sigma<1

For 0<sigma<1 put

    R_sigma=P_sigma/N_sigma>1.                    (PPT4)

If Lambda/lambda<=R_sigma, PPT2 is nonnegative. Strict monotonicity
then proves A(q)>0 for EVERY 0<q<sigma, including at equality in
the contrast condition. GPC5 therefore gives every such q conditional
crossing potential and, for EVERY p>1, its buffered BOUNDED-VELOCITY
time-tube estimate in the actual arbitrary-row class with this
contrast bound. For 1<p<1+sigma use q=p-1; all larger p follow on
the bounded velocity patch by comparison with one admissible smaller
exponent. The same extension of the visit potential restricts its
visits to that bounded patch; no high moment of unrestricted velocity
is inferred.

This includes rows with arbitrary measurable time, state and mark
dependence; it is stronger than the predictable scalar-multiple
specialization. Independent pair rows preserve the contrast ratio.
The local small-mark lower-floor version follows from GPC's already
proved constant tail-error argument.

The window is nontrivial at every sigma<1 and expands as sigma tends
to zero. In fact N_sigma tends to a positive finite limit by dominated
convergence, while P_sigma diverges like 2/sigma^2. More explicitly,

    N_0=(1/2) integral_0^1 [-log(1-u)]du/u
          +(1/2) integral_0^1 [-log u]du/(1+u)
        =pi^2/8,
    R_sigma is asymptotic to 16/(pi^2 sigma^2).      (PPT5)

The two N_0 integrals are evaluated by geometric-series integration:
they are respectively one half of the Basel series and one half of
its alternating version. The P_sigma asymptotic follows by replacing
log(w^2-1) with 2log w on w>=2; the difference has a uniformly bounded
integral, whereas integral_2^infinity 2log w w^(-1-sigma)dw is
asymptotic to 2/sigma^2.

Thus any FIXED finite contrast belongs to this all-p>1 trace window
when the stable order is sufficiently small. The constants can depend
on the chosen p, and no p=1 endpoint or target Holder theorem follows.

## PPT4. The other threshold cases

If sigma<1 but Lambda/lambda>R_sigma, the continuous strictly
increasing A(q)/q starts negative and ends positive. There is a unique
q_* in (0,sigma), with A(q)>0 exactly for q>q_*.

For sigma=1, P_sigma=N_sigma. Equal bounds give threshold zero; any
strict contrast gives a unique q_* in (0,1).

For sigma>1, the equal-row fractional-power computation in GPC gives
A(sigma-1)=0 when lambda=Lambda. Its positive and negative increment
integrals there are both nonzero. With strict contrast,

    A(sigma-1)=-(Lambda-lambda)
                  integral (d_(sigma-1))_- w^(-1-sigma)dw<0.

Together with PPT1 and strict monotonicity, this gives a unique
q_* in (sigma-1,1) for strict contrast, and q_*=sigma-1 for equal
bounds. GPC's unshifted translated-power construction uses q>q_*.
This conclusion is NOT an obstruction to the shifted angular
barriers currently under separate investigation.
