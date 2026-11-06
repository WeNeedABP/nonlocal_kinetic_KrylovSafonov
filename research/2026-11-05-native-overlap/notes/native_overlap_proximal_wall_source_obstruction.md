# Full receiving fibers and Brownian proximal budgets do not exclude a wall

Date: 2026-11-05. Author: /root/native_overlap.
Abbreviation: PWS.
Status: proved auxiliary obstruction; independent audit requested.
This is not a native failure family or a counterexample to the target.

## 1. Exact question isolated

NSE's actual graph is a quadratic-envelope graph, not an arbitrary
velocity perturbation. BMS proves that Brownian time integration of
an autonomous strictly increasing scalar graph has a spatial law
equivalent to Lebesgue measure. PSM's singular frozen-center
population therefore does not by itself refute the autonomous
Brownian mechanism.

This note answers the next question explicitly. Can a rough
spatially dependent quadratic-prox graph have all of the following
and still keep two Brownian-center spatial populations apart?

* A positive coercive lower semicontinuous profile.
* A profile finite at every receiving velocity on every finite
  spatial fiber.
* A unique smooth strictly increasing center-to-winner graph in
  the interior of its finite spatial domain.
* Finite full stable curvature, and finite moments of the actual
  selected-path receiving and height budgets.
* The exponential opposite-color finite-level separation used in
  FLR.

The answer is yes. The missing premise is the bounded native source
inequality at off-contact receiving velocities. An explicit pair
below violates that inequality by a positive x^{-2} term near the
wall. Thus full fibers and pathwise curvature budgets cannot
replace the original source equation.

## 2. Profiles, stable order, and literal quadratic proximal graph

Fix one scalar stable order

    1<sigma<2,

choose once \`1<beta<sigma\`, and fix b>0. Set

    Phi(u)=(1+u^2)^(beta/2).

Define the extended profiles

    h_+(x,v)=1+x^2+x^(-1) Phi(v-1),    x>0,
             +infinity,               x<=0,

    h_-(x,v)=h_+(-x,-v).                               (PWS1)

They are time independent. Each is lower semicontinuous on R^2,
including the wall: Phi>=1 forces h_+ to tend uniformly to infinity
as x decreases to zero. Each is positive and has compact sublevels.
Indeed a sublevel bounds x both away from zero and above, and then
bounds v by the Phi term. Every finite spatial fiber is finite at
every velocity and is smooth there.

For x>0 let

    g_+(x,c)=argmin_v [h_+(x,v)+b(v-c)^2].               (PWS2)

The second derivative

    Phi''(u)
      =beta (1+u^2)^(beta/2-2)
                         [1+(beta-1)u^2]>0

is strictly positive. Thus the objective in PWS2 is strictly convex
and coercive, its minimizer is unique, and the implicit equation is

    x^(-1) Phi'(g_+-1)+2b(g_+-c)=0.                    (PWS3)

The map g_+ is smooth on x>0 and c in R, strictly increasing in c,
and has limits plus/minus infinity with c. Its derivative is

    partial_c g_+
       =2b/[2b+x^(-1)Phi''(g_+-1)]>0.

Moreover g_+(x,c) lies between c and 1. This follows directly from
the signs of the two terms in PWS3 outside that interval. In
particular

    |g_+|<=max(1,|c|),  |g_+-c|<=1+|c|.                (PWS4)

For x<0 define \`g_-(x,c)=-g_+(-x,-c)\`; this is the unique proximal
winner for h_-. No convexification, Gibbs replacement, or arbitrary
path selection is used.

## 3. Full literal stable curvature is finite

Use the single constant even row k=1, with

    Lf(v)=PV integral [f(v+q)-f(v)] |q|^(-1-sigma) dq.

For 1<beta<2, Phi has bounded second derivative and globally
(beta-1)-Holder derivative. The latter follows, for example, by
splitting two arguments according to whether their difference is
at least half the larger absolute argument; on the complementary
region integrate
\`|Phi''(u)|<=C(1+|u|)^(beta-2)\`.
Consequently

    0<=delta_q^2 Phi(u)<=C min(q^2,|q|^beta)
                                              for all u,q. (PWS5)

Convexity gives the lower inequality. Integrating the two upper
bounds over |q|<=1 and |q|>1 shows

    sup_u integral |delta_q^2 Phi(u)| |q|^(-1-sigma)dq
       <=C_(sigma,beta)<infinity.                       (PWS6)

The small-mark integral converges because sigma<2, and the large-mark
integral converges because beta<sigma. Thus at every finite source,

    0<=Lh_+(x,v)<=C/x,
    integral |delta_q^2 h_+(x,v)| nu(dq)<=C/x.           (PWS7)

The mirror has the same bound with |x|. These are full receiving
integrals with the literal constant row. The tail has not been
deleted or fitted only along a selected path.

At a quadratic winner the corrected paired receiving gap is
\`delta_q^2 h+2b q^2>=0\`. On every fixed finite receiving radius r,

    integral_(|q|<=r) [delta_q^2 h+2b q^2] nu(dq)
       <=C/|x|+C b r^(2-sigma).                         (PWS8)

The quadratic correction is not claimed integrable over all marks.
Only the original h curvature in PWS7 has the full-radius bound.

## 4. Brownian-center actual proximal paths stay on their own sides

Let C_t be a scalar Brownian motion with any fixed positive variance
rate and deterministic initial center. For x_0>0 solve

    X_0=x_0,  X'_t=g_+(X_t,C_t).                         (PWS9)

For each continuous center path, let
\`M=sup_(0<=t<=T)|C_t|\`. This is finite on every finite horizon.
Put

    kappa=-Phi'(-1/2)>0,
    delta_M=min(1,kappa/[4b(M+1)]).

At v=1/2 the derivative of the proximal objective is

    -kappa/x+2b(1/2-c)<0

whenever 0<x<=delta_M and |c|<=M. Therefore its unique winner
satisfies g_+(x,c)>1/2 in that region. The scalar ODE cannot enter
the region below \`min(x_0,delta_M)\` from above. Local smoothness
in x, continuity in time, and PWS4 then give a unique global solution
on [0,T] and the explicit bounds

    min(x_0,delta_M)<=X_t
       <=x_0+T(1+M).                                   (PWS10)

In particular

    sup_(t<=T) X_t^(-1)<=C_(x_0,b,beta)(1+M).             (PWS11)

The mirror path started at -x_0 remains strictly negative and obeys
the same estimates. The two center processes may be independent or
identical; the spatial segregation is pathwise in either case.

Thus the time-position occupations of the two genuine proximal
path laws are mutually singular, supported respectively on x>0
and x<0 for every positive time. This remains so despite the
strictly increasing center graph at every interior point.

## 5. Height and receiving budgets have all finite moments

On a path satisfying PWS10--11, PWS4 gives

    sup_(t<=T) h_+(X_t,g_+(X_t,C_t))
       <=C_(T,x_0,b,beta)(1+M)^(beta+1).                 (PWS12)

The same is true for h_-. The original full curvature is bounded
by C(1+M), and each finite-radius corrected receiving budget is
bounded by that quantity plus the fixed term in PWS8. Also

    integral_0^T |g_+(X_t,C_t)-C_t|^2 dt
       <=T(1+M)^2.                                    (PWS13)

Brownian suprema on finite intervals have moments of every finite
order. Hence the height suprema, the full original curvature
integrals, all fixed-radius corrected curvature integrals, and the
quadratic center-displacement integrals have moments of every finite
order for both populations.

For any fixed center bound M_0, the event M<=M_0 gives deterministic
finite height and curvature bounds of the displayed form. The
claim is therefore stronger than a pointwise assertion of finite
values with no probabilistic control.

Every fixed bounded receiving-velocity ball likewise has finite
L1 height at each actual spatial fiber, with all finite moments
along the laws. This follows directly from PWS1 and PWS10--11.

These are moment budgets, not the original NET/NSE source-derived
ledger. No equality or source inequality from that ledger is
asserted.

## 6. The opposite finite levels even have FLR separation

Take finite points (x_+,v_+) and (x_-,v_-) of the two profiles, and
write \`H_+=h_+(x_+,v_+)\`, \`H_-=h_-(x_-,v_-)\`. Since Phi>=1,

    x_+>=1/(H_+-1),  -x_->=1/(H_--1).

With S=H_++H_->2,

    |x_+-x_-|
       >=1/(H_+-1)+1/(H_--1)>=4/(S-2).                (PWS14)

For the repository's exact gauge

    rho_0=((v_+-v_-)^8+|x_+-x_-|^(8/(1+sigma)))^(1/8),

we therefore have

    rho_0>= [4/(S-2)]^(1/(1+sigma)) >=exp(-S).           (PWS15)

The last inequality follows, for example, from S-2<=e^S and
1+sigma>1. Hence the elementary FLR exponential finite-level
separation alone does not exclude this wall. It is weaker than
the polynomial wall separation actually present here.

This does not construct the exact complementary classical native
failure sequence. It only verifies that the listed limit-level
geometric properties and pathwise budgets are compatible with
segregation.

## 7. Exact failure of the native source premise

At every interior source x>0,

    (T+L)h_+(x,v)
      =v[2x-x^(-2)Phi(v-1)]+x^(-1)L Phi(v-1).           (PWS16)

For the single fixed receiving velocity v=-1 this becomes

    (T+L)h_+(x,-1)
       =x^(-2)Phi(-2)-2x+x^(-1)L Phi(-2)
       >=x^(-2)Phi(-2)-2x ->+infinity                  (PWS17)

as x decreases to zero. The nonlocal term is nonnegative by
convexity; it cannot cancel the positive transport term.

This violation occurs on open sets of actual source phases near
each sufficiently small x. It is not a null-source representative
issue and cannot be repaired by choosing a favorable row, since
every admissible positive even row gives a nonnegative collision
term for the convex receiving profile.

There is no bounded additive source on the compact region touching
the wall. In particular there is no native inequality
\`T h+M^-h<=a(t)\` with the required finite source budget there.
The velocities moving into the wall are exactly the off-contact
receivers whose transport is left uncontrolled by the broad
path-only assumptions.

## 8. Consequence and next precise obligation

PWS supplies a literal instantaneous quadratic-prox realization
with finite receiving fibers and stable curvature, beyond HQC's
history-quantized slope. It shows that a general Brownian overlap
theorem cannot follow merely from those properties plus finite
selected-path moments and FLR separation.

BMS remains correct: PWS uses essential spatial feedback, absent
from its autonomous theorem. Any extension adequate for NSE must
use the native source inequality at off-contact receiving
velocities to prevent a wall of the form PWS17, or use the exact
complementary classical profile package in another way.

A concrete remaining obligation is a source-sensitive exclusion
of such separating spatial barriers for the selected native
graphs. The bounded source must enter this exclusion before
passing to a bare monotone graph and its moment budgets.

