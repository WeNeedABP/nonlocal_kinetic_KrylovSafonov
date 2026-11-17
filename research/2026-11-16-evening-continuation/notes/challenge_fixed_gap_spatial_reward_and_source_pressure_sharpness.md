# Fixed future spatial rewards: sharp weighted pressure at the literal product source

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: RFP26, version 2, with explicit stable measure and averaged-payoff corollary.
Scope: an actual same-row, fixed-future-gap, one-color calibration.
It does not disprove native two-color communication or the Holder target.

## 1. Exact setting and claim

Fix d>=1 and 0<sigma<2, put P_*=d+2sigma, and use the ONE original
even row q=1 for every member of the family. Its complete conservative
natural law has

    X'=V,
    Q(v,w)=g(v+w)/g(v),
    nu_d(dw)=|w|^(-d-sigma)dw,
    g(v)=c<v>^(-d-sigma),
    eta(v)=g(v)^2/int g^2.

The canonical natural drift and all receiving marks remain. Start at
time zero with a fixed compactly supported spatial probability and
independent velocity eta. Write mu_t for this actual ordinary law.
Its genuine marked reset channel has fixed rate a_*>0 and receiver
eta, so its literal product source at physical time t is exactly

    B_t(dx,dv)=mu_t^X(dx)eta(v)dv.

No recent law, accelerated rate or surrogate parent is used.

Take the fixed source strip J=[1/2,1] and fixed terminal time T=2.
Choose 0<=Phi<=1, smooth compactly supported in B_(1/2)(2e_1),
and equal to one on B_(1/4)(2e_1). For D>=D_0 define the spatial
terminal reward and its actual backward harmonic field by

    H_D=Phi(X_T/D),
    U_D(t,x,v)=E^g_(t,x,v) Phi(X_T/D),
    I=0.

Thus every future gap T-t on J lies in [1,3/2], independently of D.
The SAME full natural row generates U_D and the actual parent/source.
The field is bounded and smooth at the constructed q=1 stage.
Only the location/scale of the spatial terminal payoff varies.

Observe source position with ONE fixed-width positive Student kernel
K, independent of V. Let

    m_t(y)=int K(y-x)mu_t^X(dx),
    u_D(t,y)=E_(B_t)[U_D(t,X,V)|Y=y],
    delta_D(t)=E_(B_t) U_D,
    r_D(t)=E_(B_t)[(U_D-u_D(Y))^2],
    M_(D,k)(t)=E_(B_t)[<V>^k (U_D-u_D(Y))^2].

For every fixed 0<k<P_* there are positive constants independent
of t in J and D such that

    delta_D(t) asymp D^(-P_*),
    r_D(t) asymp D^(-P_*),
    M_(D,k)(t) asymp D^(k-P_*).                       (RFP1)

In particular, M_(D,k)/r_D grows like D^k. If P_*>2 and k=2,
the same conclusion holds with |V|^2 in place of <V>^2. The source
conditional velocity mean is exactly zero, because the source is
mu_t^X tensor eta and Y observes only X. Thus this k=2 statement is
the usual source pressure moment with V centered at its current
conditional mean.

The power M_(D,k) asymp delta_D^(1-k/P_*) demonstrates that fixed-gap
future spatial harmonicity alone does not improve the generic
velocity-moment interpolation to a uniform linear-risk estimate
at the LITERAL product source. It is not a statement about ordinary
positive-age pressure after conditioning on X_t, which is a different
prior and can reveal the velocity.

## 2. Exact inherited moment input

The full NML v2 theorem, blob
4e3c82f3e99140dcb5623cce6f500514d923e758, supplies the sharp product-born
natural path tail, uniformly on bounded horizons and starting x:

    P(sup_(0<=s<=2)<V_s> > R) <= C R^(-P_*).         (RFP2)

It follows by tail integration that, for 0<k<P_*,

    E[sup <V>^k 1_(sup <V> > R)] <= C_k R^(k-P_*).   (RFP3)

The original compact initial X and X'=V also give
P(|X_t|>R)<=C R^(-P_*) uniformly for t in J.
All these are inherited actual-law statements; no new moment theorem
is claimed here.

The q=1 ground transform also has bounded potential V_g=L_1 g/g.
For a fresh leg started at v, its path law relative to the original
additive symmetric stable velocity path has weight

    [g(V_Delta)/g(v)] exp(-int_0^Delta V_g(V_s)ds).   (RFP4)

This follows from the exact conservative natural ground transform
and retains the whole tail. It is used below only on a finite-horizon
event where both starting and ending velocities have comparable
large size, so the weight has a fixed positive lower bound.
It is not a uniform global path-likelihood comparison.

## 3. Uniform lower bound for a genuine remote reward

Choose a fixed R_0 so that mu_t^X(B_(R_0))>=3/4 for every t in J;
RFP2 gives such a choice. Put Delta=T-t in [1,3/2].
For each such t let

    A_(D,t)=B_(c_0 D)(2D e_1/Delta),

where c_0>0 is a sufficiently small fixed number.
For x in B_(R_0), v in A_(D,t), and D sufficiently large, the
unperturbed ballistic endpoint (x+Delta v)/D lies inside a smaller
fixed ball contained in the plateau of Phi.

Under the original additive stable law, the event

    sup_(s<=Delta)|V_s-v| <= c_1 D

has probability at least 1/2 for all large D, with fixed small c_1.
This follows from its stable maximal tail, or from the almost-sure
finiteness of its finite-horizon supremum and scaling. On this event,
the accumulated spatial error is at most Delta c_1 D, still inside
the plateau after fixing c_0,c_1 small. Both v and V_Delta have
size comparable to D, hence the ratio in RFP4 is bounded below.
The bounded potential gives a further fixed positive lower bound.

Consequently, uniformly in these x,v,t,

    U_D(t,x,v) >= c >0.                              (RFP5)

The eta mass of A_(D,t) is comparable to D^(-P_*): its volume is
comparable to D^d and eta there is comparable to D^(-2d-2sigma).
With an extra factor <V>^k, that mass is comparable to D^(k-P_*).

This lower bound is an actual fixed-time-gap future reward estimate.
It is not a terminal-velocity reward, a shrinking future gap, or a
row chosen after the observation output.

## 4. Upper fidelity and weighted future-reward estimates

The support of Phi is separated from the origin. Therefore the
terminal reward event implies either

    |X_t| >= cD

at the source parent, or

    sup_(t<=s<=T)|V_s| >= cD

on the fresh product continuation. The first event has probability
O(D^(-P_*)) under the ACTUAL parent mu_t^X. The second has that same
bound from the fresh eta start by RFP2. Thus

    delta_D(t) <= C D^(-P_*).                        (RFP6)

The lower bound follows from RFP5 and the compact parent mass.
For the weighted quantity, independence of the source eta receiver
and parent X pays the first event by a finite eta k-th moment.
For the second event, <V_t>^k is at most the path supremum weight,
and RFP3 gives

    E_(B_t)[<V>^k U_D]
                 <= C D^(k-P_*).                   (RFP7)

All source/parent integrations use the literal B_t. No tail receiver
has been deleted.

## 5. Raw-position observation and the exact pressure comparison

The density m_t(y) is bounded below by a fixed positive constant
for y in B_1, since the parent has mass at least 3/4 in B_(R_0)
and K is positive there. As K is bounded, RFP6 gives on this output ball

    0<=u_D(t,y)<=C D^(-P_*).                         (RFP8)

For x in B_(R_0), y in B_1 and v in A_(D,t), K(y-x) has a fixed
positive lower bound, while RFP5--8 give U_D-u_D>=c/2 for all
large D. Integrating over this product region proves

    r_D(t)>=c D^(-P_*),
    M_(D,k)(t)>=c D^(k-P_*).

The risk upper bound is
r_D<=E U_D^2<=E U_D=delta_D.
For the weighted upper bound use

    M_(D,k)<=2E[<V>^k U_D^2]
                    +2E[<V>^k u_D(Y)^2].

The first term is paid by RFP7 because U_D<=1. In the second term,
source V is independent of Y and has law eta, so it equals its finite
k-th moment times E u_D(Y)^2<=E U_D^2<=delta_D. This proves all
comparabilities in RFP1. The same lower proof uses |V|^2 on A_(D,t)
when k=2, and its upper proof is weaker than the <V>^2 estimate.

There is no hidden change to a posterior velocity law: independence
is used only at the genuine product receiving instant. This is why
the conclusion is carefully restricted to that source.

## 6. Actual martingale work, count weights and absent native premise

Along the original ordinary law U_D(t,X_t,V_t) is the actual bounded
martingale with terminal spatial reward H_D. Its terminal expectation
is O(D^(-P_*)) by the original compact product start and RFP2.
Therefore its ordinary quadratic work is at most O(D^(-P_*)).
The same assertion holds for the future work of each literal source
birth, uniformly over t in J after integrating its actual parent.

Fixed polynomial weights in the genuine reset count still give
vanishing work by the bounded-martingale bracket moment estimate and
the existing count moments, as in PWW26. Any use of a polynomial
velocity weight keeps the strict allowed NML/PWW range. Nothing here
asserts an instantaneous source Gamma_U bound.

The immutable color is I=0, so the reward and source fidelity vanish.
There is no nondegenerate two-color coarse face. In particular the
construction does NOT rule out a stronger pressure statement that
uses that missing native premise, nor does it refute the target.
It only shows that actual future spatial harmonicity, fixed positive
gap, literal source chronology and vanishing ordinary/future work
do not by themselves force a source bound M_k<=C r.

## 7. Provenance and continuation

NLA supplies the actual q=1 natural process, the exact ground
identity, the true constant eta channel and literal product source.
NML supplies the complete sharp path tail and count moments.
PWW26 v3, 2ca2b6c925f7baeb37aeaacde17a15f2b3dc5ba7, is the separately
audited path-weighted work theorem; the present calculation concerns
a pressure norm at the fresh receiver, not a new version of that work
estimate. HPG26 v2, 3fb9425f337c5384ea615b9d7ca9849f0522181e, separately
records the exact Gaussian affine pressure geometry and a wrapped
fixed-gap fifth-flux calibration. This note uses ordinary raw-X noise
at a literal product birth, without wrapped observation or a laminate.

The next target-facing obligation remains to control the exact
ordinary old-parent signed transport or to exploit the nondegenerate
two-color chronology. The present example says precisely which
one-color assumptions do not supply a linear fresh-source pressure
bound. It makes no conclusion about that stronger obligation.

Storage: unattached GitHub blob during local runtime failure.
Parent owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.


## 8. Fixed short time-averaged future spatial reward

The same conclusions hold for the native-shaped bounded reward

    H_D^av=10 int_2^(2.1) Phi(X_s/D)ds,

with the SAME fixed source strip J=[1/2,1], the SAME original q=1
natural law and genuine product source, and the SAME Phi as above.
For t<2 define

    U_D^av(t,x,v)=E^g_(t,x,v) H_D^av.

It is harmonic on the whole pre-reward interval. Every source time
is separated from the reward interval by at least one unit; no gap,
time interval or physical row depends on D.

For the lower bound replace A_(D,t)'s center by

    2D e_1/(2.05-t).

For t in J, the ratio between any elapsed reward time s-t,
2<=s<=2.1, and the central elapsed time 2.05-t differs from one
by at most 0.05/1.05. Thus the normalized ballistic endpoint differs
from 2e_1 by less than 0.096. Choose the fixed velocity-ball radius
and stable-tube radius sufficiently small. Their accumulated error,
plus the compact initial x divided by D, then fits within the
remaining radius of the SAME B_(1/4)(2e_1) plateau, simultaneously
for every s in [2,2.1]. On that tube H_D^av=1.
Apply the exact ground likelihood RFP4 up to time 2.1. The starting
and ending velocities remain comparable to D, so the probability
lower bound is unchanged.

For the upper bound, a positive averaged reward implies that at some
s in [2,2.1] the position enters the remote support. The same actual
supremum-tail split, now on the fixed horizon up to 2.1, proves RFP6
and RFP7. All raw-X posterior and weighted-pressure estimates then
repeat verbatim. Consequently RFP1 holds for U_D^av as well, uniformly
over the fixed source strip.

Before time 2, U_D^av along the actual path is the bounded future-reward
martingale. If a work identity is continued into the reward interval,
the correct martingale is

    10 int_2^(t wedge 2.1) Phi(X_s/D)ds
       + E[10 int_(t vee 2)^(2.1) Phi(X_s/D)ds | F_t],

with the second integral interpreted as zero after 2.1. Its jumps
come from the remaining conditional reward; the accumulated part is
continuous finite variation. This is the same standard accumulated-
reward convention used in the native averaged-payoff construction.
The vanishing work/count conclusions therefore remain valid without
asserting that the remaining-reward field alone is harmonic after
the reward interval has begun.

The payoff still moves to remote position scale D, and the immutable
color is still the degenerate I=0. This corollary does not supply a
nondegenerate two-color coarse face or a bound on the ordinary
positive-age conditional pressure.

## Version history

Version 1 is preserved as blob 5624e72c0f8a2696339923381add1ea96ef8536c.
Version 2 explicitly declares the original stable measure
nu_d(dw)=|w|^(-d-sigma)dw and adds the fixed time-averaged spatial
reward corollary. The original terminal-payoff proof and its
one-color/source-only scope are unchanged.
