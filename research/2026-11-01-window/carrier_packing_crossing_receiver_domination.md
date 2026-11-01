# Actual crossing receivers are dominated after averaging a positive age

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete candidate based on CPT's conditional potential bound.
This is an endpoint-marginal estimate with an explicit age cost. It
does not prove domination of the crossing source itself.

## CRD1. Weighted crossing measure and its conditional potential

Fix the level z, bounded velocity patch B, and finite horizon from
`carrier_packing_pair_trace_critical_power.md`. Let A be the adapted
increasing process obtained by summing the speeds u=W_t of all
right-moving visits with D_t=z, u>0 and |V_t|,|V'_t|<=B. Each jump
of A is at most M=2B. CPT4, with a harmless endpoint enlargement of
its constant, gives

    E[A_T-A_S | F_S]<=C                             (CRD1)

for every bounded stopping time S. This is a conditional statement
under the original two-copy law, with its full source history.
No Markov property, future-conditioned jump compensator, or changed
coefficient is used.

For a deterministic interval I, write A(I) for its crossing weight.
For every integer q>=1,

    E[A(I)^q] <= C_q E[A(I)].                       (CRD2)

The constants depend only on q, C and M. To justify this carefully,
first retain only visits of speed at least epsilon; there are finitely
many, enumerated by stopping times, and CRD1 remains valid. Suppose
uniform conditional moments of future remaining weight have already
been proved through order q-1. The reverse telescoping identity and
the mean value inequality give

    A(I)^q <= q sum_(tau in I) Delta A_tau
                       (Delta A_tau+A(I after tau))^(q-1).

Condition at each tau. Its weight is F_tau-measurable and bounded
by M; the future polynomial has a bounded conditional expectation by
the induction hypothesis. Therefore the right side has expectation
at most C_q E A(I). The same argument conditional on a source stopping
time proves the moments needed for the induction, using CRD1 at the
last step. Constants are uniform in epsilon; monotone convergence
removes this finite truncation. This proves CRD2 without treating a
future count as a predictable jump weight.

## CRD2. The exact aged receiver identity

Let rho denote ordinary one-particle time-phase occupation,

    rho(F)=E integral_0^T 1_F(t,X_t,V_t)dt.

For h>0, restrict crossing sources to [0,T-h] and define the averaged
future receiver measure along the FIRST actual particle by

    nu_h(F)=h^(-1) E sum_(tau<=T-h) Delta A_tau
                      integral_0^h
                         1_F(tau+s,X_(tau+s),V_(tau+s)) ds.   (CRD3)

This uses the actual responding continuation after each crossing.
Put R_h(t)=A([max(0,t-h),min(t,T-h)]), with endpoints chosen
consistently; endpoint conventions do not affect the time integral.
Tonelli gives the pathwise receiver identity

    nu_h(F)=E integral_0^T
                1_F(t,X_t,V_t) R_h(t)/h dt.          (CRD4)

It immediately gives absolute continuity of this endpoint marginal
with respect to rho for each fixed positive h. Taking conditional
expectation of R_h(t)/h given the first particle's current time-phase
point supplies a Radon--Nikodym density. No joint domination involving
an additional retained crossing-source label is claimed.

## CRD3. Uniform integrability and the age factor

CRD2 applied to each deterministic recent-time interval, then Tonelli,
shows

    E integral_0^T R_h(t)^q dt
       <= C_q E integral_0^T R_h(t)dt
       = C_q h E A([0,T-h]).                         (CRD5)

Conditional Jensen therefore bounds the Lq norm of the receiver
density relative to rho by the same expression divided by h^q.
For every Borel time-phase set F and integer q>=2,

    nu_h(F)
       <= C_q [E A([0,T-h])]^(1/q)
                    [rho(F)/h]^(1-1/q).             (CRD6)

Here C_q may change by a q-th root. The estimate is meaningful for
arbitrary Borel F and requires no spatial density for rho. For fixed
h, it is exactly a uniform-integrability bound relative to ONE-particle
occupation. Its constant diverges as h decreases to zero.

## CRD4. Why the source limit remains unpaid

For bounded continuous tests, cadlag V and continuous X imply that
nu_h converges, as h decreases to zero, to the crossing source measure
restricted to visits tau<T, with the post-visit phase value. Dominated convergence is justified
by the integrable total crossing weight. CRD6 does not imply that
this limit is absolutely continuous with respect to rho, because of
the factor h^(-(1-1/q)). The actual free-kinetic construction FCS
shows that this failure can occur when the lower floor is absent.

For a Lusin compact set K on which a monokinetic b is continuous,
CRD6 bounds bad receiver mass by a power of rho(K^c)/h. Comparing
two crossing descendants also needs h small enough for the modulus
of b on K to resolve their distinct velocities. Mere Lusin continuity
does not provide a relation between those two requirements. Thus
one cannot choose K first, then silently choose h both arbitrarily
small and larger than its bad occupation mass.

Lower-floor conditional PTC controls future spatial concentration
after a retained crossing source. That is a forward spreading bound;
it does not reverse CRD6 into a source-occupation estimate or remove
its age factor. A further quantitative use of lower-active chronology
is still needed to obtain the desired C rho(F)^theta control at the
source. This note records the exact receiver statement and leaves
that additional implication open.

