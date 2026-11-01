# Quantitative recent coverage from the actual small-jump lower bound

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: written auxiliary proof; independent reconstruction requested.
This is a quantitative strengthening of RSC for an ALL-MARK retained source.
It does not establish the strict rational-current contraction or the target
Holder estimate. The transverse-acceptance limitation is stated explicitly.

## LRC1. Same actual law and source

Write sigma=2s in (0,2). On [0,T], use the actual bounded-jump GMS law,
with predictable jump multiplier lambda<=k_t(w)<=Lambda for 0<|w|<R.
The original position X is continuous and its velocity jump compensator is

    k_t(w)|w|^(-d-sigma) dw dt.

Fix the finite compact receiver q Gamma(w)dw, with Gamma positive in the
ball and Gamma>=g0>0 on |w|<=r0<R. Choose q as in GMS so that the fresh
marking probability

    p_t(w)=q Gamma(w)|w|^(d+sigma)/k_t(w)

lies in [0,1]. Independent marking seeds do not affect the original path
or control. Let N be the selected count, W=2^(-N), and let S be ANY fixed
Borel subset of physical spacetime. Put A_t=1_S(t,X_t). Since X is
continuous adapted, A is predictable. For t>=h define

    J_h(t)=sum_(t-h<u<=t) A_u p_u,
    C_h(t)=sum_(t-h<u<=t,selected) A_u W_(u-)/2,
    Q_T=sum_(u<=T) p_u.

Here p_u is evaluated at the actual original increment. The original
occupation is rho=dt Law(X_t,V_t); the actual retained recent population
is nu_h=dt E[(C_h(t)/h) delta_(X_t,V_t)]. Both continue under the ORIGINAL
law after every selected event. Set

    theta=sigma/(d+sigma).

All constants below may depend on the fixed receiver, T, d, sigma,
lambda and Lambda. They do not depend on the Borel set S or on the law's
measurable state/history dependence. For simplicity 0<h<=min(1,T/2).

## LRC2. The actual jump-killing estimate

For a Laplace parameter z>=z0, define the predictable killing symbol

    psi_t(z)=integral (1-exp(-z p_t(w)))
                           k_t(w)|w|^(-d-sigma) dw.

On the ball of radius r0,

    p_t(w)>=c0 |w|^(d+sigma),       c0=q g0/Lambda.

Integrating over the annulus with inner radius
`(1/(c0 z))^(1/(d+sigma))` and outer radius r0 gives, uniformly in the
actual incoming history,

    psi_t(z)>=c z^theta,              z>=z0.          (LRC1)

The bounded finite mass at the outer endpoint is absorbed by increasing
z0. No independence of the row and the past is used.

For one deterministic interval [a,b] of length at most h, put

    Y_t=exp[-z sum_(a<u<=t) A_u p_u].

This is bounded, decreasing and adapted. Its compensated jump formula is

    E Y_b-1=-E integral_a^b A_t Y_(t-) psi_t(z) dt.

For a rigorous derivation, first omit sufficiently small jumps and then
use monotone convergence. The sum of p_u is finite almost surely because
its predictable integral is qT. Since jump times have zero dt measure,
Y_(t-)=Y_t in the time integral. Therefore LRC1 gives

    E integral_a^b A_t Y_t dt <=1/(c z^theta).          (LRC2)

Partition [0,T] into intervals of length h, the last possibly shorter.
For t in one interval [a,b], the window (t-h,t] contains (a,t], so that
`exp(-z J_h(t))<=Y_t`. Summing LRC2 and also using A_t<=1 proves

    E integral_h^T A_t exp(-z J_h(t)) dt
       <= min(T,C(T/h+1)z^(-theta)),  z>=z0.           (LRC3)

This argument is stronger than combining a small-occupation estimate
with an annular no-jump bound: there is no additional logarithmic loss.
It is an actual predictable jump calculation, not a frozen-prior estimate.

## LRC3. Negative moments of recent marked mass

For 0<p<theta, use the nonnegative Mellin identity

    x^(-p)=Gamma(p)^(-1) integral_0^infinity z^(p-1)e^(-zx) dz.

Tonelli and LRC3, with the split at z comparable to h^(-1/theta), give

    E integral_h^T A_t J_h(t)^(-p)dt
                                      <=C_p T h^(-p/theta). (LRC4)

At x=0 the identity has value infinity; thus LRC4 also proves J_h>0 at
dt times law-almost every current S-point. The restriction p<theta is
the integrability condition at the upper limit in this proof.

For every a>0, the same jump formula or its exponential supermartingale
version, using p_u<=1 and integral p_t(w) k_t(w)nu(dw)=q, gives

    E exp(a Q_T)<=exp[qT(exp(a)-1)].                    (LRC5)

Indeed `exp(a p)-1<=(exp(a)-1)p` for p in [0,1]. Localization and
monotone convergence justify the exponential moment even though there
are infinitely many original jumps.

Conditioning on the COMPLETE original unmarked path/control, independent
fresh seeds give the exact RSC product formula

    c_h(t):=E[C_h(t)|original path/control]
      =(1/2)sum_(t-h<u<=t) A_u p_u product_(r<u)(1-p_r/2).

Since `log(1-p/2)>=-p` for 0<=p<=1,

    c_h(t)>=(1/2)exp(-Q_T) J_h(t).                    (LRC6)

Fix 0<p<theta and choose a Holder exponent a>1 such that pa<theta.
Apply Holder on dt times the original probability space, using LRC4
at exponent pa and LRC5 at exponent pa/(a-1). Equations LRC4--6 yield

    E integral_h^T A_t [c_h(t)/h]^(-p)dt
                         <=C_p T h^(p-p/theta)
                         = C_p T h^(-pd/sigma).        (LRC7)

No lower pointwise bound has been asserted. The exponent d/sigma comes
from the actual finite receiver's probability of marking a small stable
increment; its origin is explicit rather than hidden in a generic constant.

## LRC4. Posterior density on the retained carrier

Let b_h=dnu_h/drho for the actual full phase/time observation. Because
the original path/control is unaffected by fresh seeds,

    b_h(t,X_t,V_t)=E[c_h(t)/h | t,X_t,V_t].

The observation determines A_t. Conditional Jensen for x^(-p), then LRC7,
gives

    integral_(pi^(-1)(S) intersect {h<t<T}) b_h^(-p) drho
                                     <= C_p T h^(-pd/sigma). (LRC8)

The same statement holds for every common observation that RETAINS S
membership: physical time and position, or physical time/position plus
an arbitrary common velocity observation, are examples. It does not
require a density of rho with respect to Lebesgue measure.

Let mu=E[(2-W_t)delta_(X_t,V_t)]dt be the USP whole population. Since
rho<=mu<=2rho, the analogous density r_h=dnu_h/dmu satisfies LRC8 with
an additional fixed factor 2^(p+1). This remains true after a common
velocity observation, including the fixed rational p_R used in RDG.

In particular, writing m_S for the observed whole population restricted
to S and n_S for its recent counterpart restricted to S, Jensen for the
logarithm and LRC8 imply

    integral m_S log_-(n_S/m_S)
                              <= C_S[1+log(1/h)].      (LRC9)

If mass(m_S)=M_S>0, one explicit bound is

    (M_S/p) log[1+C_p T h^(-pd/sigma)/M_S].

The statement is zero if M_S=0. This is a negative logarithm bound, not
uniform positive entropy or uniform integrability of the recent family.

## LRC5. Receiving-source logarithm and spatial smoothing

All source integrals in this section are on h<t<T, or on a fixed interior
source time band with h below its left endpoint.

Suppose the retained receiving source after the fixed rational velocity
observation satisfies the existing compact-mark domination

    S_R <= C_R m_S.                                   (LRC10)

This is the all-mark compact receiver on S; a further nonnegative
subsource is also allowed when the recent numerator REMAINS all-mark.
By LRC9 its exact-base negative logarithm is finite with O(log(1/h)) cost.

The bound is uniform through common spatial convolution. Let subscript e
denote convolution by a spatial Gaussian, write a_e=(m_S)_e, and observe
that n_e>=(n_S)_e. Then

    log_-(n_e/m_e)
      <= log_-((n_S)_e/a_e)+log(m_e/a_e),

on a_e>0. The source satisfies S_R,e<=C_R a_e. Convexity of the perspective
`(a,b)->a log_-(b/a)` and common convolution show

    integral a_e log_-((n_S)_e/a_e)
                           <= integral m_S log_-(n_S/m_S).

For the other term, 0<=a_e<=m_e and `u log(1/u)<=1/euler` give

    integral a_e log(m_e/a_e)<=mass(m)/euler.

Thus, without differentiating any spatial density,

    sup_(e>=0) integral S_R,e log_-(n_e/m_e)
                                     <=C_S,R[1+log(1/h)]. (LRC11)

The uniform inverse-power estimate on the retained observation also
implies uniform integrability of these source negative logarithms at
EACH fixed h, by using a smaller positive exponent. This licenses the
fixed-age observation removal in this ALL-MARK version of the source term.
It does not license a bound uniform in h.

## LRC6. Why fixed transverse acceptance does not inherit this result

If the recent cohort itself retains a further actual endpoint acceptance
chi_t(w), its conditional mark probability is p_t(w)chi_t(w). The proof
would require the source-specific killing bound

    integral [1-exp(-z p_t(w)chi_t(w))]
                    k_t(w)|w|^(-d-sigma)dw >=c z^eta   (LRC12)

on the current carrier, with eta>0. This is a precise sufficient extra
condition and identifies the location of the small-jump gain.

For the RDG/DBP fixed transverse cutoff, the incoming velocity on the
hyperplane carrier satisfies n(t,x).v=b(t,x), with |n|=1, whereas retained
births have |n(t,x).(v+w)-b(t,x)|>=delta>0. Hence chi_t(w)=0 whenever
|w|<delta. Its killing symbol is bounded above by the FINITE accepted
annular rate, uniformly as z tends to infinity. LRC12 cannot hold.
The lower stable intensity of unaccepted marks does not change that fact.

With acceptance of all non-tangent increments and no fixed transverse
threshold, the excluded hyperplane has zero increment measure and the
all-mark proof survives. However a uniform geometric escape rate then
has to be reproved. This is a possible bridge, not a conclusion here.

## LRC7. Consequence for the current gate and exact remaining gap

The finite-activity FAD mechanism has an infinite source negative
logarithm already at fixed h. Equations LRC1 and LRC11 exclude that
particular mechanism for the actual all-mark stable recent cohort.
They use the small-jump LOWER bound in an essential and identifiable way.

They do not prove `P_ext(h,*)<=C/h` or a coefficient kappa<1 in ZTD11.
Even where all other terms in the physical entropy balance are bounded,
LRC11 only permits an additional O(log(1/h))/h contribution to the
current. This is compatible with RDG's forced divergence of h times
the current. In the clock-labeled formulation one must also check that
the additional full-clock observation preserves the fresh-seed posterior
argument; no such enlargement is silently made here.

The next precise question is whether the sharp common-field hyperplane
geometry yields either a stronger source-specific killing estimate for
the transverse numerator, or a packing/escape improvement for the
all-mark numerator that beats its h^(d/sigma) lower-density scale.

## Sources and verification scope

Source versions read: RSC `geometry_recent_coverage_on_retained_source_set.md`
(Git blob 13693866263f70adaa413cbc21f8f6d9e14ed5f1); QOC
`geometry_quantitative_old_birth_coverage.md`
(a23cec7076689b8e97e30870a7a6e25f7aac93d4); RDG
`clock_rational_discounted_log_gate.md`
(6fefb9c7a7ffa56877e9e6583cae62a15ab2f27f); ZTD
`clock_zero_temperature_diagonal_balance.md`
(394bc06400f4281238080fa26705c73e44069b5f).
These are inherited actual-law hypotheses. The new contribution is the
uniform predictable killing calculation, its posterior inverse moments,
and the source-log passage. No theorem about the exact target is claimed.
