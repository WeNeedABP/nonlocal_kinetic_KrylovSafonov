# Opposite actual Palm marks give expansive secants and labeled separation

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete auxiliary candidate; independent reconstruction requested.
This tests a proposed same-source sign-coupling closure of CPK/PCR.
Both marginal continuations below are exact original Palm continuations.
The result supplies a necessary expansive-secant geometry, and proves
that the proposed very-short-time SAME-SOURCE overlap has the opposite
behavior: its total variation tends to one.

## OPS1. Exact original sign pairing

Use CPK/PCR's one fixed actual law and fixed carrier E, bounded incoming
velocity B, and transverse annular trigger scales r_j. Let P_j denote
the normalized j-trigger Palm probability. Under it retain the incoming
source tuple

    A=(tau,x,v,w),
    x=X_tau, v=V_(tau-), w=Delta V_tau.

It satisfies |v|<=B, r_j<|w|<=2r_j and |n(tau,x).w|>=r_j/2.
Compensation expresses the incoming tuple law through the original
predictable intensity k_tau(w)|w|^(-d-sigma). Increment evenness and
the sign-even trigger acceptance therefore imply the EXACT symmetry

    Law_(P_j)(tau,x,v,w) = Law_(P_j)(tau,x,v,-w).       (OPS1)

This remains true if the tuple also records the original pre-jump
canonical path/history. Recording that extra standard-Borel information
is optional for the statements below; no Markov property is used.

Disintegrate the original Palm continuation law given A. Sample A from
its actual marginal; draw one future from its original conditional law
given (tau,x,v,w), and another from the original conditional law given
(tau,x,v,-w). The two draws can be conditionally independent. Denote
their paths by (X^+,V^+) and (X^-,V^-), with their postjump values

    X^+_tau=X^-_tau=x,
    V^+_tau=v+w, V^-_tau=v-w.                         (OPS2)

Each branch has EXACTLY the original normalized j-trigger Palm law as
its marginal, by (OPS1). In particular neither future kernel is replaced
by an additive, frozen, Markovized, or newly controlled law. Standard
disintegration on the actual Euclidean tuple and cadlag path space is
sufficient. No conditional independence already present in the original
law is asserted; independence here is only a choice of coupling of its
two existing conditional continuations.

## OPS2. A common age and the PCR diagonal

For each fixed a>0, PCR applies to every fixed bounded Borel observable.
Choose its diagonal sequence a_j down to zero so that it simultaneously
retains the carrier-return conclusion and the finitely many bounded
components of n, extended arbitrarily off E. The block construction in
PCR6 can still ensure sum_j a_j=infinity. Put

    h_j=a_j r_j^sigma.

Independently of the paired continuations, choose one COMMON age U_j
uniformly on [h_j/2,h_j]. Restriction to this upper half increases any
nonnegative full-window mean deficit by at most two. Thus both branches
return to the same fixed carrier S with probability tending to one, and

    n(tau+U_j,X^+_(tau+U_j))-n(tau,x) ->0,
    n(tau+U_j,X^-_(tau+U_j))-n(tau,x) ->0               (OPS3)

in probability. Only this unnormalized normal convergence is needed.

The actual conditional maximal bound, summed over the original Palm
events, also gives for each fixed epsilon>0

    P_pair( sup_(0<=u<=h_j)
       |V^+_(tau+u)-(v+w)| > epsilon r_j )
                   <= C a_j epsilon^(-sigma),

and the identical estimate for the minus branch. Hence the two suprema,
divided by r_j, converge to zero in probability. This statement does not
claim any uniform Lp constant for PCR as a_j tends to zero. The PCR
diagonal is used only for the fixed Borel tests; the maximal estimate
is an independent explicit bound at each j.

## OPS3. The exact expansive-secant consequence

Write t_j=tau+U_j, x_j^+=X^+_(t_j), x_j^-=X^-_(t_j), and
n_0=n(tau,x). On the event that both endpoints are in S put

    Q_j^+ = c(t_j,x_j^+) - n(t_j,x_j^+).v,
    Q_j^- = c(t_j,x_j^-) - n(t_j,x_j^-).v.

Carrier membership identifies c(t_j,x_j^pm) with the corresponding
normal applied to the ACTUAL current velocity. From (OPS2)--(OPS3)
and the o(r_j) future velocity errors,

    Q_j^+ = n_0.w + o_P(r_j),
    Q_j^- = -n_0.w + o_P(r_j).                         (OPS4)

The normal error is multiplied by w, whose size is at most 2r_j;
therefore PCR's unnormalized o_P(1) control is sufficient here. No
o(r_j) regularity of n or c was assumed.

Integration of the two actual velocity paths gives

    x_j^+ = x+U_j(v+w)+o_P(U_j r_j),
    x_j^- = x+U_j(v-w)+o_P(U_j r_j).                   (OPS5)

In particular their physical times are IDENTICAL, their common midpoint
is x+U_j v+o_P(U_j r_j), and

    n_0.(x_j^+-x_j^-) = 2U_j n_0.w+o_P(U_j r_j).

Since |n_0.w|>=r_j/2, the denominator below stays away from zero at its
natural scale with probability tending to one. Equations (OPS4)--(OPS5)
therefore prove

    U_j [c(t_j,x_j^+)-c(t_j,x_j^-)
                   -v.(n(t_j,x_j^+)-n(t_j,x_j^-))]
                 / [n_0.(x_j^+-x_j^-)] -> 1           (OPS6)

in probability on events whose probability tends to one. Off the two
carrier-return events the quotient can be assigned any value; these
events have vanishing probability.

For d=1 choose the canonical orientation n=1 and c=b. Then

    U_j [b(t_j,x_j^+)-b(t_j,x_j^-)]
                          / (x_j^+-x_j^-) ->1.        (OPS7)

Thus a hypothetical carrier requires actual, same-time, EXPANSIVE
secants with slope asymptotic to 1/U_j, seen under the paired source
sampling. This is stronger than an unsigned modulus statement. It is
not a monotonicity theorem for b over all spatial pairs, nor does it
identify either endpoint with the incoming source point at time t_j.

## OPS4. The labeled overlap sought by this coupling actually vanishes

The short-time sign experiment has an exact obstruction independent of
the hyperplane assumption. Let L_j^+ and L_j^- be the two laws of

    (A,U_j,t_j,x_j^pm),

where the SAME source label A=(tau,x,v,w) is retained in both laws. In
L_j^- the actual physical mark is -w, although the retained comparison
label is w. Define the Borel test

    T_j(A,U,t,y) = 1_{ (y-x-U v).w >0 }.              (OPS8)

On the event sup|V^+-(v+w)|<=r_j/4, (OPS5) without its error notation
gives T_j=1: indeed

    (x_j^+-x-U_jv).w
          >= U_j |w|^2 - U_j(r_j/4)|w| >0.

On the corresponding minus good event the same expression is negative,
so T_j=0. Each bad-event probability is at most C a_j by the original
upper stable bound. With TV normalized as sup_A |P(A)-Q(A)|, this proves

    TV(L_j^+,L_j^-) >= 1-C a_j ->1.                  (OPS9)

This is an ACTUAL-LAW statement, not a frozen-prior diagnostic. It
holds for any coupling of the two conditional futures, because it only
uses their marginal maximal estimates. At a fixed small a it gives
the quantitative bound 1-Ca instead.

Therefore opposite marks at the same labeled source, followed for
o(r_j^sigma) time, do not provide same-source spatial overlap. They
preserve an almost perfectly readable sign in the spatial displacement.
The lower jump activity does not contradict this: over that shortened
window its typical remaining velocity noise is smaller than the
selected mark. PCR returns each branch to the carrier; it does not
merge their distinct endpoints.

Forgetting A can create extensive overlap, but then a matched pair can
have different incoming x or v. The source-relative residual in (OPS6)
depends on that incoming v. Identifying it after forgetting the label
would be an additional nonlinear/source-coupling assertion.

## OPS5. A fixed-field diagnostic for forgetting the source label

The following STATIC construction illustrates the latter distinction.
It is not an actual kinetic process and is not a target counterexample.

For j>=4 let M_j=j, delta_j=2^(-2^j), and r_j=4^(-j). On the product
of digit sets {-M_j,...,M_j}, take independent uniform digits d_j.
The continuous map

    x(d)=sum_j delta_j d_j

is injective: each delta_j exceeds twice the maximal following digit
tail, so the first differing digit dominates. Its image C is compact.
The fixed function

    b(x(d))=sum_j r_j d_j

is bounded and continuous on C, by uniform convergence and the compact
embedding of the digit space. Let mu be the pushed product probability.

Define T_j^+ and T_j^- by increasing or decreasing the jth digit modulo
2M_j+1. They are inverse Borel bijections and preserve mu EXACTLY.
Conditional on the source x, their two endpoints are distinct, but both
unconditional endpoint laws are the same mu. Outside the two wrap
digits, an event of probability 1-2/(2M_j+1) tending to one,

    T_j^pm(x)=x +/- delta_j,
    b(T_j^pm(x))=b(x) +/- r_j.                        (OPS10)

The maps converge uniformly to the identity, since their maximal
displacement is 2M_j delta_j. Setting u_j=delta_j/r_j gives
u_j/r_j^sigma->0 for every fixed sigma, and the opposite endpoint
secant equals 1/u_j on the nonwrap event.

Thus fixed-field measurability, even continuity, diagonal couplings,
common-source opposite responses, and the STRONGEST possible marginal
domination (both endpoint measures equal the source measure) do not
identify incoming sources at matched endpoints. In this example the
inverse maps have different incoming b values at a common endpoint,
exactly compensating the opposite digit change.

The construction deliberately supplies neither X'=V with the common
drift term x+u v in (OPS5), nor a dt-diffuse stable compensator, nor
positive actual entropy production. It only tests the proposed passage
from global endpoint domination to source-preserving overlap. Those
missing dynamical properties remain possible sources of a new theorem.

## OPS6. Outcome and next exact obligation

The sign-symmetrization probe produces the checked candidate identities
(OPS6)--(OPS7) and the exact anti-overlap estimate (OPS9). It does not
close the target. Any contradiction through overlap must either retain
noise time comparable to r^sigma and pay the changed return estimate,
or couple different incoming sources while quantitatively controlling
their incoming velocity/plane mismatch. Alternatively, one may seek a
time-integrated obstruction to the repeated expansive secants in OPS7
using the actual common drift, full entropy sources, and both anchors.

Simply retaining the source label and asserting overlap is ruled out
by (OPS9); simply forgetting it loses the exact residual being compared.
These are concrete limitations of this attempted closure, not a global
claim that all coupling arguments fail.

Inputs read: carrier_packing_dynamic_roughness.md; direct_palm_carrier_return.md
and its independent audit. No external theorem beyond ordinary
disintegration of finite Borel laws and the already proved conditional
maximal bound is invoked. No whole-target resolution is claimed.
