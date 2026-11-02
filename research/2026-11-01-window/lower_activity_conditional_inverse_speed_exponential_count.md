# Conditional inverse-speed potential and exponential crossing counts

Date: 2026-11-02. Author: `/root/lower_activity`.
The all-speed combination of positive and negative powers was also
identified by `/root/carrier_packing`.
Status: complete candidate; independent audit requested. It strengthens
actual crossing integrability, not source-occupation domination.

## CIE1. Scope and source weights

Use either NPT's sufficiently small near-constant class, at any
0<sigma<2, or SCL8's full strict-contrast class at 0<sigma<1.
Their small-full-mark versions and fixed projections are allowed.
Choose a fixed negative exponent q=-a with

    0<a<sigma, a/(1+sigma)<beta,

and all additional profile restrictions in NPT or SCL8. Choose also
one fixed admissible positive crossing exponent
q_+ in (0,min(1,sigma)) within the actual small-power barrier range.
All constants below may depend on these fixed choices and a fixed
available horizon H. Put k=1+sigma and

    s(D,Y)=|Y|+(b|D|)^(1/k),
    W(D,Y)=1+s(D,Y)^(-a)+|Y|^q_++|D|^(q_+/k),
    g(y)=1+|y|^(-a)+|y|^q_+.                       (CIE1)

At a crossing, W(0,y)=g(y). We exclude the joint-origin source, where
W is infinite. Sources may be bounded stopping times and retain the
entire actual history; no Markov representation is required.

## CIE2. The negative barrier works conditionally without a time buffer

For the fixed negative q, the unit Gaussian or kappa-stable negative
power profile is comparable to (1+|u|)^q. This follows by the same
bounded-density/singular-neighborhood/tail split as the corresponding
negative-power convolution estimates. Consequently its kinetic lift
satisfies the sharper two-sided magnitude bounds

    -C s(D,Y)^(-a)<=U_q(D,Y)<=-c s(D,Y)^(-a)         (CIE2)

away from the joint origin, after making its even multiplier large
enough. At D=0,Y!=0 both one-sided traces have the same bounds.

After any stopping source S, conditional CPC gives for 0<u<=h_*

    E[|D_(S+u)-c|^(-a/k) | F_S]<=C u^(-a/sigma),   (CIE3)

uniformly over centers c. Indeed its spatial scale is u^(k/sigma),
and layer cake is finite since a/k<beta. For longer elapsed times,
condition at the beginning of the last h_* interval. Since a<sigma,
the singularity in CIE3 is time-integrable.

This pays NPT's finite-activity row error immediately after the source,
including all D-mollifier shifts. The sharp initial bound CIE2 pays
the negative endpoint by C s(D_S,Y_S)^(-a). For D_S!=0 take the D
width to zero below |D_S|/2; at D_S=0,Y_S!=0 the initial profile is
uniformly controlled by |Y_S|^(-a). As in CLP this can be implemented
along countable regularization sequences and source localizations.

Apply the smooth nonpositive test conditionally. Discard its terminal
value as an upper bound, pay the error by CIE3, and remove the
regularizations in the NPT order. The outgoing-visit argument gives

    E[sum_(S<tau<=S+H, transverse meetings) |Y_tau|^(-a)
                      | F_S]<=C_H[1+s(D_S,Y_S)^(-a)]. (CIE4)

The source time is excluded here for subsequent strict-future
iteration. Including its outgoing visit, when present, changes only
the constant because its weight is already on the right.

## CIE3. Power capacity excludes the remaining tangencies

The same optional stopping gives a power improvement of LPC/CLP.
At first entry into s(D,Y)<epsilon, choose the D and Y smoothing
widths small enough that all sampled states have s<=C epsilon.
Then CIE2 bounds the smoothed terminal test above by -c epsilon^(-a).
It is nonpositive on the complementary event. Initial and error
payments are those in CIE2--3. Hence

    P(inf_(S<=t<=S+H) s(D_t,Y_t)<=epsilon | F_S)
       <=C_H epsilon^a[1+s(D_S,Y_S)^(-a)]            (CIE5)

for sufficiently small epsilon relative to the nonzero source phase.
The open/closed entrance convention is handled by replacing epsilon
by 2epsilon. No endpoint value of the unsmoothed odd D interface is
used. As in LPC, ordinary annular compensation and conditional spatial
non-atomicity exclude velocity jumps at D=0 after S. Thus every meeting
is transverse, there are no zero accumulations on compact intervals,
and CIE4 counts all meetings.

## CIE4. Add the positive power to cover all meeting speeds

The fixed positive AAP or GPC conditional potential gives

    E[sum_(S<tau<=S+H) |Y_tau|^q_+ | F_S]
       <=C_H[1+|Y_S|^q_++|D_S|^(q_+/k)].           (CIE6)

Its original positive-moment endpoint proof applies after every actual
stopping source. The local-floor error is constant after the fixed
positive-power Holder estimate; finite projected errors are paid by
their q_+ moment. No small-q limiting argument is needed here.

For every y!=0, 1<=|y|^(-a)+|y|^q_+. Combining CIE4 and CIE6 gives
the self-consistent all-speed potential

    E[sum_(S<tau<=S+H) g(Y_tau) | F_S]
                                            <=C_H W(D_S,Y_S). (CIE7)

This is the point at which bounding only inverse speeds would have
been insufficient for arbitrarily large crossing velocities.

## CIE5. Factorial induction and the exponential moment

Let N count all meetings strictly after S up to the fixed horizon.
Enumerate the transverse meetings by stopping times. This may first
be done with finite count and speed cutoffs, then exhausted; all
quantities in the argument are nonnegative. At a meeting tau the
source weight for its strict future is exactly W(0,Y_tau)=g(Y_tau).

The subset-counting identity is

    binom(N,n)=sum_(tau) binom(N strictly after tau,n-1).

Conditional on each stopping time, induction and CIE7 prove

    E[binom(N,n) | F_S]<=C_H^n W(D_S,Y_S), n>=1.    (CIE8)

For n=1 use N<=sum g. For the inductive step apply the same estimate
to the remaining actual horizon, whose constants are bounded by C_H,
then sum g(Y_tau) and use CIE7. No future count is inserted into a
predictable jump compensator.

For 0<z<1/C_H, the nonnegative binomial expansion now yields

    E[(1+z)^N-1 | F_S]
          <=[C_H z/(1-C_H z)] W(D_S,Y_S).           (CIE9)

Thus there is theta>0 such that the ALL-SPEED meeting count has a
conditional exponential moment with the exact source weight W.

At an ordinary deterministic buffered source, spatial PTC pays
E s(D_S,Y_S)^(-a)<=C E|D_S|^(-a/k), and upper sub-stable moments
pay the positive powers. Therefore

    E exp(theta N_[s,T])<=C                         (CIE10)

uniformly for compact spatial level sets, under the original full-tail
law as well as the local-floor variants. Fixed deterministic endpoint
meetings have probability zero, so interval endpoint conventions do
not affect this buffered assertion.

## CIE6. Quantitative path-event integrability and its limit

For any event A in the ORIGINAL pair path space, conditional Jensen
on A gives from CIE10

    E[N 1_A]<=P(A)/theta *log(E exp(theta N)/P(A))
             <=C P(A)[1+log(1/P(A))].              (CIE11)

In particular crossing counts are uniformly integrable with an
explicit logarithmic modulus under small-probability path events.
If a bounded-velocity first-hit estimate gives
P(N_patch(I)>0)<=C_B |I|^beta, the same formula, using
N_patch(I)<=N_[s,T]1_(N_patch(I)>0), gives

    E N_patch(I)<=C_B |I|^beta[1+log(1/|I|)].        (CIE12)

This uses the established buffered CPT first-hit estimate and has
no hidden conditional moment evaluated at a future state.

These are path-event and crossing-count estimates. An ordinary
occupation-null Borel set can still be hit at a meeting with positive
probability; the free smooth/Cantor example illustrates exactly that
distinction. CIE11 does not replace P(A) by the ordinary occupation
of a current-source set. The graph-support/renormalization obligation
therefore remains open.

## CIE7. The actual rank variation has an exponential moment too

PRC8's conditional meeting representation gives, for almost every
first path,

    TV(R;[s,T])<=E'[N_[s,T] | first path].

Conditional Jensen and CIE10 therefore imply

    E exp(theta TV(R;[s,T]))
          <=E exp(theta N_[s,T])<=C.               (CIE13)

This requires no first velocity moment. For any event A in the FIRST
actual path space, the same entropy/Jensen calculation yields

    E[TV(R;[s,T])1_A]
                    <=C P(A)[1+log(1/P(A))].        (CIE14)

The fixed-direction rank conclusions in PLT hold with the same
argument. These estimates control variation under rare path events;
they still do not make rank variation absolutely continuous in
ordinary time or identify its velocity representative.

## CIE8. An improved all-speed time modulus

Fix any moment exponent 0<r<sigma. The actual upper-row maximal
estimate and bounded initial phase give a uniform buffered bound
E|Y_t|^r<=C_r. For I=[t_0,t_0+h], let A_I be the event of ANY
meeting with a fixed spatial level in I. For B>=1, if
|Y_(t_0)|<=B and the relative velocity increment stays at most B,
then all intervening speeds are at most 2B. A meeting requires
|D_(t_0)|<=2Bh. Therefore

    P(A_I)<=C[(Bh)^beta+B^(-r)+h B^(-sigma)].       (CIE15)

This union bound uses no independence of the incoming D and Y.
Its three terms are respectively spatial PTC, the ordinary initial
velocity moment, and the conditional stable maximal estimate.
Choose B=h^(-beta/(beta+r)) for 0<h<=1. Then

    P(A_I)<=C h^kappa, kappa=beta r/(beta+r)>0.      (CIE16)

The last term in CIE15 has exponent greater than one and is harmless.
Since N_I<=N_[s,T]1_(A_I), the already proved path-event estimate
CIE11 gives

    E N_I<=C h^kappa log(e/h).                     (CIE17)

Constants are uniform for levels in a fixed compact set. Coarea
therefore gives the SAME bound for

    sup_delta E integral_I eta_delta(D_t)|Y_t|dt,

with the usual compact enlargement for the mollifier's levels.
PRC8 gives it for E TV(R;I) as well. In the original full-tail law
r may be any fixed exponent below sigma; no endpoint sigma-moment
is assumed. The negative barrier exponent a affects constants and
the admissible row class, but no longer appears in kappa.

This sharpens the initial positive/negative-power interpolation
modulus while retaining every actual-law and source qualification.
It remains a positive time modulus, not absolute continuity of the
rank clock or domination by ordinary phase occupation.
