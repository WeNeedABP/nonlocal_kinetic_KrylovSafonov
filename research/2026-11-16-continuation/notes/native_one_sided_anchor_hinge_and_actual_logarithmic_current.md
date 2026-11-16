# A one-sided anchor hinge bounds the actual logarithmic current by the same entropy

Date: 2026-11-16 UTC. Author: `/root/native_current`.
Abbreviation: **OAH**, version 1.
Status: auxiliary written proof; independent audit requested.
Scope: d=1, FCL's finite-physical-rate native law and the same common
harmonic reference field. The REFERENCE-row current remains unbounded.
This is not a proof of the unrestricted target or of SLC11.

## 1. Why a fixed positive-offset rectangle is not a legal terminal repair

The exact shear has xi=(T-r)e. At the true terminal face r=T one has
xi=0. A rectangle with xi>=c>0 therefore stops a path at
r=T-c/e, where the reference field is U(r,X-c,V+e). Its spatial offset
c is nonzero, and GSL's terminal velocity-smoothing bound does not
apply. A vanishing cutoff at xi=c has an additional entropy loss or
transport boundary of this same type. This is a precise failure of
that rectangle repair; it is not an obstruction to every anchor weight.

The construction below keeps the true terminal face and instead removes
the artificial EARLY anchor edge. It leaves one half-line boundary in
the parameter variable, whose convex hinge has a useful sign.

## 2. Legal anchor and shear weights

Retain the source times s in the original I_src and choose B strictly
before the reward strip and strictly after the old late-anchor interval
J. For each source integrate all true anchors

    s<T<B,           anchor weight B-T.                 (OAH1)

All paths still run from their actual source s to their actual anchor
T. The terminal face is r=T. The old interval J is a subset of these
anchors, so its common source floor remains available.

Choose a fixed smooth positive function chi on R with

    |chi'|+|chi''|<=C chi,
    chi(e)<=C<e>^(-p),          p>3+sigma,
    pi(e)=e^2 chi(e) 1_(e>0).                         (OAH2)

For example take a sufficiently high power of (1+e^2)^(-1/2).
Then pi is an integrable finite density, positive on every compact
positive shear interval, and pi<=C p_age for one fixed positive stable
density p_age. It can be normalized without changing the argument.

The common coarse source lower bound is unchanged in kind: choose a
compact receiving spatial interval sufficiently far to the left, as in
IAA2/IAA4, so that all shears needed from the original compact sources
and ages T-s with T in J lie in a fixed positive compact interval.
The GSL22 source kernel is then bounded below for both colors at the
same source time. The factor B-T is bounded below on J.

The fine face is also legal. GSL19's nonnegative instantaneous bound,
integrated from s to B with bounded weight B-T, is paid by conditional
native work from that source. Its proof does not need a positive lower
bound for T-s. Since pi<=C p_age, the new nonnegative terminal
integrand is dominated by that stable average. No earlier anchor face
is deleted from an existing ledger: the new weighted ledger is derived
from the enlarged family of actual source-to-T intervals.

## 3. Unbounded shears do not require a new uniform likelihood premise

Work first at physical cutoff delta>0. The finite-rate e-ground law
exists for every e, with total rate bounded by C(1+delta^(-sigma))
uniformly in e. The exact ground source-prefix weight relative to the
same g-ground cutoff path is

    W_r^e=g(V_r+e)/g(V_r) C_r(e),
    C_r(e)=exp(-int_s^r[V_e-V_0](ell,Z_ell)dell).      (OAH3)

GPC2 yields |partial_e^k C_r|<=C C_r for k=0,1,2 and two-sided bounds
on C_r itself. They are uniform in all e, in delta and the native index.

The stable Student-convolution estimate gives

    sup_v int pi(e) g(v+e)/g(v) de <= C.              (OAH4)

Hence all source-prefix masses are finite. For the same nonnegative
future reward Y_I,

    int pi(e)rho_e(v_s) E^(g_e,delta)_(s,z_s)Y_I de
      =E^(g,delta)_(s,z_s)[Y_I int pi(e)W_reward^e de]
      <=C E^(g,delta)_(s,z_s)Y_I.                    (OAH5)

This pays the new own-bit source budget by the zero-ground one. It
does not use a global-in-e exponential comparison or an assumed
moment of the actual velocity.

For the terminal cutoff-to-full passage one may truncate to e<=R,
apply FCL at that fixed R and native stage, and then let R increase.
Because p>3+sigma, for some epsilon>0,

    pi(e)1_(e>R)<=C R^(-epsilon)p_age(e),             (OAH6)

for R>=1. OAH3--4 therefore bound the discarded terminal mass by
C R^(-epsilon), uniformly in the physical cutoff, current velocity
and native stage. Since the entropy is clipped, this also bounds its
discarded entropy by C(1+L_eta)R^(-epsilon). Thus

    limsup_(delta->0) [new weighted terminal entropy]
                 <= C(1+L_eta)d                    (OAH7)

at each fixed native stage, using FCL's bounded-shear passage first
and then R->infinity. Source mass factors are understood. The actual
sender-current estimate below is uniform in delta before this passage.

## 4. A uniform lower bound for a weighted convex half-line hinge

The following elementary lemma is the main new estimate.

Let a(w)=a(-w) satisfy 0<lambda_0<=a<=Lambda_0. Let A be smooth,
positive and satisfy |A'|+|A''|<=M A. Assume the positive receiving
tail below is finite. For every l in R put

    F_l(e)=A(e)(e-l)_+,
    L_(a,delta)F=(1/2)int_(|w|>delta)a(w)delta_w^2F nu(dw).

Then there is C depending only on sigma,lambda_0,Lambda_0 and M such
that, for every delta>0 and every e,

    L_(a,delta)F_l(e)>=-C F_l(e).                  (OAH8)

The constant is independent of l, A's size and delta. At F_l(e)=0
the claim follows from positivity of every receiving contribution.

Here are details for t=e-l>0. On a fixed small interval |w|<=r0,
relative derivative bounds and Taylor's formula give

    delta_w^2 F_l(e)
       >= A(e)(|w|-t)_+ -C_M A(e)(1+t)|w|^2,       (OAH9)

after decreasing r0 if necessary and changing the positive coefficient
to a fixed constant if needed. For noncrossing marks |w|<=t, this
follows from
t delta_w^2 A+w[A(e+w)-A(e-w)]. For crossing marks |w|>t, use
A(e+|w|)>=A(e)(1-C_M|w|) in the single positive receiver.

If t is sufficiently small compared with r0, the marks
r0/2<=|w|<=r0 give a positive contribution at least
c lambda_0 A(e) r0^(1-sigma). The total negative part of the Taylor
error for |w|<=r0 is at most
C Lambda_0 A(e) r0^(2-sigma). Choose r0 so that the latter is less
than one quarter of the former. The remaining marks |w|>r0 have
negative part at most C Lambda_0 A(e)t r0^(-sigma), because the
receivers are nonnegative. Then choose t0>0 sufficiently smaller than
r0. For 0<t<=t0 the full generator is nonnegative whenever
delta<r0/2. If delta>=r0/2, the elementary outgoing bound already
gives OAH8 with C proportional to r0^(-sigma).

For t>=t0, use the noncrossing Taylor estimate on
|w|<=min(t0/2,r0). Its negative part is bounded by C A(e)t|w|^2,
and the remainder is bounded below by minus its finite outgoing rate
times F_l(e). This proves OAH8 for the remaining t and all delta.
All estimates pair the original even marks before integration.

Now let G(e)=g(v+e), and let A(e)=chi(e)C_r(e)/g(v). Its relative
first and second derivatives are uniformly bounded by OAH2--3.
The required tail is finite by the decay of chi and boundedness of
C_r. Ground conjugation and |L_aG/G|<=C give

    L_(a,delta)^G [ A(e)(e-l)_+/G(e) ]
         >=-C A(e)(e-l)_+/G(e),                   (OAH10)

uniformly also in the actual physical velocity v.

## 5. Exact anchor transform and the same-weight adjoint bound

Fix an actual physical path at time r<B. Put G(e)=g(v+e) and
xi=(T-r)e. The new anchor/shear product satisfies

    pi(e)(B-T) de dT
      =chi(e)[(B-r)e-xi] de dxi,
    e>0,   0<xi<(B-r)e.                            (OAH11)

The lower anchor s is automatic when r>=s and T>r. At fixed xi>0
set l=xi/(B-r). The exact pulled-back density is

    m_(r,xi)(e)
       =(B-r)chi(e)(e-l)_+ W_r^e,
    m/G^2=(B-r) A(e)(e-l)_+/G(e).                 (OAH12)

The true final anchor B is retained in the hinge boundary. The true
physical terminal r=T corresponds to xi=0 and has not been discarded.

Freeze the ACTUAL original even multiplier a(w)=q(r,x,v,w). It is
independent of the auxiliary e and xi. OAH10 yields

    L_(a,delta)^G(m/G^2)>=-C m/G^2.                (OAH13)

For the immutable clipped bit vector b_I, define

    D_beta(e,xi)=sum_i d(b_(I,i)|h_i(r,x-xi,v+e))>=0.

Finite-rate reversibility against G^2de and
sum_i b_i L_a^G log h_i=-L_a^G D_beta give exactly

    int m sum_i b_i L_a^G log h_i de
       =-int G^2 D_beta L_a^G(m/G^2) de
       <=C int m D_beta de.                       (OAH14)

All integrals are legitimate at positive delta. The natural total
rate is bounded uniformly in e; the weighted mass is integrable by
OAH4; bounded clipped tests and finite-rate detailed balance justify
the change of variables. A large-e cutoff can also be inserted first
and removed by these absolute finite-rate bounds. The inequality is
uniform in delta, so no full-law signed trace limit is assumed.

After integrating xi, original paths, times and literal sources,
OAH14 states that the pure-bit ACTUAL-row logarithmic current is at
most C times its OWN raw entropy occupation with the SAME auxiliary
weight. This improves IAA18's two-profile bound at this new legal
one-sided anchor weight. It uses neither a posterior nor a changed
physical path law.

## 6. Pure-bit entropy ledger and what is still missing

The pure-bit test can be used from the outset. Unlike p in HPC,
the vector b_I is constant on each immutable-colored path. At positive
delta the reference harmonic equation gives the exact ledger

    D_beta(T)-D_beta(s)=J_beta-C_beta,
    J_beta=<int d_ref sum_i b_i Psi(h_(i,+)/h_i) nu dr>,
    C_beta=C_actual,beta-C_reference,beta,           (OAH15)

with all weights, sources and anchors as above and
Psi(R)=R-1-log R. There is no native martingale entropy, native loss
or mixed jump term in this direct pure-bit identity. The source floor
is exact from the two-color source kernel. The fine face is small by
the actual harmonic own-bit bound and OAH7.

OAH14 pays C_actual,beta by the same-weight entropy occupation.
The remaining term is literally

    C_reference,beta
      =<int q(r,x-xi,v+e,w) G(e+w)/G(e)
                    sum_i b_i log(h_(i,+)/h_i)nu dr>. (OAH16)

The e-dependence of q in OAH16 prevents using the reversible adjoint
in OAH14. Evenness in w does not make it independent of e or symmetric
between parameter senders and receivers. No derivative or adjoint
bound for this reference coefficient is supplied here.

A sufficient next estimate would control the combined reference
contribution J_beta+C_reference,beta from below by a negative
structural multiple of the same entropy occupation (or by a strict
fraction plus a vanishing native error), with the actual terminal
fine measure retained. Such an estimate is OPEN.

The new result removes the pinched two-boundary obstacle for the
ACTUAL pure-bit piece. It does not close the reference-row gate,
and no unrestricted or new proper-class Hölder theorem is asserted.

## Sources and provenance

Exact inherited sources are FCL v1 c660ddcf041cbbd39a7383a1761c5e98a535857f,
GSL v1 03a0b2b480ae49193e12665f8cb1baeb61fc7044, SLC v1
b7d11f600e71b2d5593631cb3abecae6321cd117, EGLP v2
77029d4a3a9b56b062ee4f79836d209a49244a86, GPC v1
cccfb9bf65ab8da2851fd49f3b1b103db8136fc8 and HPC v1
16d369795f25e4801143796f7ab6a6264463c4d3, all in the 15 November
continuation. IAA v1, native_integrated_anchor_adjoint_and_error_payment.md,
blob 89292d6d6b0f5f1f0395f7b14387a8382c09e852, is the preceding
integrated boundary-error result.

The parent proposed testing a rectangle in shear/offset variables.
The exact terminal-face check showed why its positive lower offset
was inadmissible without an extra spatial trace estimate. The enlarged
true-anchor interval, half-line hinge lemma, unbounded-shear domination
and same-weight actual-current bound were developed here. This note
awaits an independent version-specific mathematical audit.
