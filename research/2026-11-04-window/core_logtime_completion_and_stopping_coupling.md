# Relative small-mark completion and long-horizon stopping coupling

Date: 2026-11-04. Author: /root/core_response.
Status: auxiliary proof candidate; needs independent audit.
Abbreviation: LSC.

This note checks the quantitative part of the long-horizon idea proposed
by /root. The actual small-only completion stays close to its original
path on logarithmically long selfsimilar horizons. Literal finite-core
laws with different hidden-history feedbacks can be coupled to meet at
one common deterministic skeleton time with probability bounded below
independently of the core radius. The coupling preserves each complete
old/completed block law and hence discrete optional sampling of the old
sharp martingales. A common smooth readout with an adequate optional
trace is still an additional, unproved premise. Repeated coupling
does not itself pay that premise.

## LSC1. Relative core completion on the actual old law

Write sigma=2s in (0,2), nu(dw)=|w|^(-d-sigma)dw. Let P carry an
actual conservative kinetic law on physical times t>=1, with immutable
bit I, X'=V, no continuous velocity martingale, zero symmetric drift,
and even predictable multiplier lambda<=k_t(omega,w)<=Lambda.

Keep the complete old path. On an independent Poisson driver add
the centered small-jump martingale

    M_t = int_1^t int_(|w|<=r u^(1/sigma)) w N_tilde(du,dw),

whose predictable intensity is
(Lambda-k_u(omega,w))nu(dw)du. The independent driver is read causally
and never enters the old row. Thus, conditional only for analysis on
the entire old path, its intensity is deterministic. Set

    V^r_t=V_t+M_t,
    X^r_t=X_t+int_1^t M_u du.

This is an actual law Q^r on the enlarged space. Its exact row is

    k^r_t = Lambda on |w|<=r t^(1/sigma),
            k_t     on |w|> r t^(1/sigma).                 (LSC1)

All old large marks are retained. There is no far-tail completion,
likelihood tilt, or Markov-mimic substitution.

For logarithmic time zeta=log t, put b=1/sigma and a=1+1/sigma.
Use the normalized phase coordinates

    v_bar_zeta=t^(-b)V_t,       x_bar_zeta=t^(-a)X_t,

and their completed versions. Their differences are

    R_zeta=t^(-b)M_t,
    Q_zeta=t^(-a)int_1^t M_u du.                          (LSC2)

They satisfy

    dR=-bR dzeta+dL_zeta,       dQ=(R-aQ)dzeta,            (LSC3)

where L is a centered jump martingale with marks |y|<=r and
predictable even row bounded by Lambda against nu(dy)dzeta.
This follows by w=t^b y and dt=t dzeta:
dt nu(dw)=dzeta nu(dy). In particular,

    d<trace L>_zeta/dzeta <= C r^(2-sigma).                (LSC4)

## LSC2. Uniform maximal error on a logarithmic horizon

For every S>=1 and p>=1,

    || sup_(0<=zeta<=S)(|R_zeta|+|Q_zeta|) ||_(L^p)
      <= C [ r^(1-sigma/2) sqrt(log(2+S)+p)
                    +r (log(2+S)+p) ].                  (LSC5)

Constants depend only on d,sigma,Lambda. The same estimate holds
conditionally on the whole old path, with the same constants. It
therefore survives any coupling of the two old/completed populations
that retains each population's full path law.

Here is a direct proof, including the infinite-activity point. For
a scalar projection e dot L, the compensated exponential formula
and |e dot y|<=r give, for 0<=theta<3/r,

    int [exp(theta e dot y)-1-theta e dot y] row nu(dy)
       <= theta^2 C r^(2-sigma)/(2(1-theta r/3)).          (LSC6)

The integrand is integrable at zero because it is O(|y|^2).
One obtains the formula first on truncated marks and then passes
using the square-integrable martingale convergence and the uniform
exponential compensator bound. The elementary series inequality
behind (LSC6) is
exp(x)-1-x <= x^2/[2(1-|x|/3)] for |x|<3.

For fixed zeta, R_zeta is the stochastic convolution with kernel
exp(-b(zeta-u)). Its jump magnitudes are at most r and its predictable
quadratic variation is at most C r^(2-sigma)/(2b). Chernoff therefore
bounds each coordinate by

    P(|R_zeta|>q | old path)
       <= C exp[-c q^2/(r^(2-sigma)+r q)].                (LSC7)

On [j,j+1], write
R_(j+h)=exp(-bh)R_j+exp(-bh) int_j^(j+h) exp(b(u-j))dL_u.
The second term is controlled by the exponential martingale maximum
bound; its bracket and maximum jump are at most fixed multiples of
r^(2-sigma) and r. Combining this with (LSC7), taking finitely many
coordinates, and then taking a union over ceil(S) intervals gives

    P(sup_(zeta<=S)|R_zeta|>q | old path)
       <= C(1+S) exp[-c q^2/(r^(2-sigma)+r q)].           (LSC8)

The bound is understood as its minimum with one. Integration of this
tail gives its L^p bound in (LSC5). Finally
Q_zeta=int_0^zeta exp(-a(zeta-u))R_u du, so
sup|Q|<=a^(-1)sup|R|.

Thus for every fixed exponent m>0, S<=r^(-m) costs only

    O(r^(1-sigma/2) sqrt(log(1/r))+r log(1/r))=o(1).      (LSC9)

The physical horizon exp(S) can be enormous without creating an
exponential completion error. The estimate is Euclidean in the
normalized phase coordinates. In the kinetic distance, the position
term is raised to power 1/(1+sigma), and that weaker power must be
retained.

## LSC3. Literal finite-proposal form in normalized time

The normalized completed process has common deterministic linear
drift

    dx_bar/dzeta=v_bar-a x_bar,       dv_bar drift=-b v_bar.

Its jump row is Lambda for |y|<=r and between lambda and Lambda
outside. Split it into the deterministic additive mark channel

    a_0^r(y)=Lambda 1_(|y|<=r)+lambda 1_(|y|>r)

and a nonnegative finite remainder bounded by
(Lambda-lambda)1_(|y|>r). Its potential proposal rate is

    M_r=(Lambda-lambda)nu(|y|>r)<=C r^(-sigma).           (LSC10)

This representation can be made on an extension of the actual law
without replacing its marginal law. Randomly mark the large jumps
to split off intensity lambda, and add rejected remainder proposals
with the missing intensity. The aggregate small channel already has
deterministic multiplier Lambda. The joint baseline/proposal point
measure then has a deterministic compensator on the disjoint channel
space, so the point-process characterization gives independent
Poisson baseline and potential-proposal channels, independent of
the incoming past. This assertion concerns the causal operational
filtration, not conditioning that filtration on the whole old future.

Equivalently one can build the same construction from the original
marked Poisson realization, retaining all old drivers and completion
coins. Conditional on any incoming full history, on a future interval
with no potential proposals the normalized completed path is exactly
the deterministic linear-flow baseline from its incoming phase.
Hidden allocation of its core jumps between old and added marks does
not alter that baseline phase path.

## LSC4. Uniform small-time endpoint submeasure

Fix a compact ball K in normalized full phase. For all sufficiently
small h>0 there is a subprobability eta_h, common to every initial
z in K, such that the baseline normalized endpoint kernel satisfies

    P^0_h(z,.) >= eta_h,       |eta_h|>=c_K h^(2+2sigma). (LSC11)

The constants are uniform in r, since the baseline row remains
between lambda and Lambda. The two-selected-jump proof of SOC13
applies with its endpoint map replaced by the linear-flow map.
For completeness, if

    A=[[ -a Id, Id],[0,-b Id]],       B=[[0],[Id]],

then a mark y at time u contributes exp((h-u)A)B y to the endpoint.
The velocity coefficient is exp(-b(h-u)); the position coefficient
is exp(-b(h-u))-exp(-a(h-u)), since a-b=1. For two times
u_1 in [h/8,h/4], u_2 in [3h/4,7h/8], the determinant of their
2d-by-2d mark-to-phase map is comparable to h^d, uniformly for
small h. Its leading map is exactly the kinetic map
((h-u_1)y_1+(h-u_2)y_2,y_1+y_2).

Peel a fixed lower-stable selected channel on an annulus with
|y| comparable to 1/h. Require one selected jump in each time
interval and no others. Its rate is O(h^sigma), hence its two-event
probability is O(h^(2+2sigma)). The remaining baseline noise is
independent. By its stable maximal estimate, with probability at
least one half it has velocity displacement at most epsilon/h and
position displacement at most epsilon. The linear flow changes
these comparisons only by fixed factors.

Choose a fixed large A_*, a target position ball around
A_*e_1/2 of fixed small radius, and a target velocity ball around
A_*e_1/h of radius epsilon/h. For sufficiently large A_* relative
to K and sufficiently small margins, both inverse selected marks
remain in the chosen annulus for every target and every good
remainder. Their density product is at least c h^(2d+2sigma).
Integrating the two time intervals, dividing by the determinant
h^d, and then integrating the target volume comparable to h^(-d)
gives (LSC11). The resulting eta_h is the same for all incoming
histories with phase in K.

Take h=c_* r^sigma, with c_*>0 sufficiently small and fixed.
No potential proposals over that whole interval has probability
exp(-M_r h)>=c>0 and is independent of the baseline. Thus each
completed full-history conditional endpoint law has

    Law(Z_bar_(zeta+h)^r | entire incoming history)
       >= eta_r,      |eta_r|>=p_r=c_K r^(2sigma(1+sigma))
                                                          (LSC12)

whenever its incoming phase lies in K. The same eta_r works for
both immutable tags and different predictable hidden-history rows.
If Lambda=lambda, M_r=0 and the same (possibly unnecessarily weak)
bound remains valid.

## LSC5. Iteration preserves actual marginals and discrete optional laws

Consider two completed populations, with tags 0 and 1, and their
retained original paths. Write H_j^i for the complete old/completed
history through deterministic normalized time jh. Standard Borel
regular conditional distributions provide each complete next-block
kernel from H_j^i. Couple the endpoint laws by their common eta_r
component when both completed incoming phases lie in K. Conditional
on the coupled endpoints, sample the two entire block histories
from the corresponding conditional bridge laws. Off that component
couple arbitrarily. Each full next-block marginal is exactly its
own prescribed kernel.

Consequently, if F_j is the joint history through jh, then for every
bounded next-block functional g,

    E[g(H_(j+1)^i) | F_j]
       = K_i(H_j^i,g).                                  (LSC13)

In particular, every original old-law martingale sampled at these
deterministic physical times is a martingale in the JOINT DISCRETE
filtration. This is enough for optional sampling at a skeleton
index. It makes no assertion about the joint continuous-time
filtration inside a block: the endpoint/bridge coupling can reveal
the other segment's future there. All stopping below is discrete.

Let J be the first skeleton index whose completed endpoints agree.
The success coin in a compact incoming pair can be chosen with
probability exactly p_r, by shrinking eta_r if necessary. The coin
is independent of the preceding history, conditional on the compact
indicator. Once a meeting occurs, stop; there is no claim that the
two tag-dependent laws can remain coupled afterwards.

Uniform normalized moment bounds hold for every old and completed
marginal. For 0<beta<min(1,sigma),

    sup_(zeta>=0) E(|v_bar_zeta|^beta+|x_bar_zeta|^beta)
          <= C(1+initial beta moment).                  (LSC14)

For velocity, apply the physical stable maximum bound up to t
and divide by t^(beta/sigma); for position, use
|X_t|<=|X_1|+(t-1)|V_1|+t sup_(1<=u<=t)|V_u-V_1|
and divide by t^((1+1/sigma)beta). This proof does not require
Markov feedback or moments of the entire stable tail. The completion
also has the same upper stable bound, so the same argument applies.

Choose K so the probability that either incoming completed phase
lies outside K is at most epsilon at every skeleton index, uniformly
in r and the coupled construction. Let G_n be the number of compact
incoming pairs in the first n trials. Then

    P(G_n<n/2)<=2epsilon.

The predictable Bernoulli success construction also gives

    P(J>n, G_n>=n/2)<=(1-p_r)^(n/2).

One way to justify the latter is to list the predictable successive
compact trials and use the conditional failure probability
1-p_r at each; truncation gives the same inequality when fewer
than n/2 compact trials occur. Therefore

    P(J<=n)>=1-2epsilon-exp(-p_r n/2).                   (LSC15)

Take epsilon=1/8 and n>=2 log(4)/p_r. The meeting probability is
at least one half. Its total normalized horizon is

    S=nh=O(r^(-sigma(1+2sigma))).                       (LSC16)

The physical deadline is T=exp(S). AHB permits old sharp-field
fidelity/curvature errors tending to zero if alpha S->0.
The completion error through this horizon tends to zero by LSC9.

## LSC6. What this does and does not close

Suppose, in addition, there exists a family of common deterministic
tests F_j on normalized phase, 0<=F_j<=1, with a uniform Lipschitz
constant L, and the old paths satisfy the OPTIONAL trace bound

    E |F_(J wedge n)(Z_bar^i_(J wedge n))-i| <= e
                                                          (LSC17)

for the joint discrete stopping index just constructed. An old
maximal trace E sup_(j<=n)|F_j(Z_bar_j^i)-i|<=e is sufficient.
Then LSC5 and the pathwise Lipschitz comparison give

    E |F_(J wedge n)(Z_bar^(r,i)_(J wedge n))-i|
        <= e+C L[ r^(1-sigma/2)sqrt(log(2+S))
                              +r log(2+S) ].             (LSC18)

On {J<=n} the two completed endpoints and their skeleton index
coincide, so their two wrong-label losses add exactly to one.
By LSC15,

    1/2 <= 2e+C L[ r^(1-sigma/2)sqrt(log(1/r))
                              +r log(1/r) ].             (LSC19)

Hence an optional smoothed trace with e->0 and a Lipschitz
constant growing slowly enough as r->0 would close this route.

Neither same-time fidelity nor a uniform deterministic-time trace
implies (LSC17). Summing deterministic trace errors over n costs
n, which is polynomial in 1/r and defeats the present logarithmic
trace modulus. Conditional centering of the completion gives
quadratic weak errors only at fixed times; a stopping index selected
from the completed paths can destroy that centering, so LSC18 uses
the honest first-order maximal error.

The sharp field itself has optional fidelity by AHB, but its
alpha-Holder modulus changes a completion error delta into
delta^alpha. Making delta polynomially small in r does not make
that error vanish as alpha->0 at fixed r, and an exponentially tiny
r would make S too large for alpha S->0. Thus substituting the
sharp field into LSC18 is not a proof.

Likewise, HOC/SCT/WPT give strong optional control for ONE smooth
terminal posterior on its short physical strip. The very long
multiplicative interval in LSC16 is not such a strip relative to
a terminal observation at a much smaller spatial scale. A new
optional trace or another source-aware argument is still needed.

## Provenance

SOC: research/2026-11-03-evening/defect_small_only_common_feedback_criterion.md,
the actual completion and the two-jump baseline endpoint argument.
SCT: research/2026-11-03-evening/comm_stopping_birth_continuation_trace.md,
the existing distinction between deterministic and optional traces.
AHB: research/2026-10-30-window/current_ancient_horizon_curvature_budget.md,
long-horizon sharp-field budgets.

All assertions above are auxiliary to the unchanged full target.
No complete Krylov--Safonov or Holder theorem is claimed.
