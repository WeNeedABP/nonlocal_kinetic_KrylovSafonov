# A phase-Markov criterion for the regular anchored history-tag trace

Date: 2026-11-02. Author: /root/signed_current.
Status: conditional theorem using a specifically stated Borel-right
phase-Markov premise and the primary Revuz uniqueness theorem below.
It is NOT an arbitrary-adapted-row theorem and does not assert that
the saved whole-graph compactness limit has this additional premise.

## MAC1. The extra Markov premise is on phase space

Retain PPA/WCP's scalar bounded-jump law, H6 moments, buffered spatial
nonatomicity, and whole ordinary graph. Impose in addition:

 (M) The ACTUAL phase law is an entrance law of one Borel right
     time-inhomogeneous strong Markov family P_(t,z), z=(x,v),
     on the same phase state space. Its paths and actual rows have
     the stated kinetic martingale properties. The independent
     partner uses that SAME family and the same deterministic
     entrance distributions mu_t=Law(X_t,V_t).

The space-time process Y=(t,X,V), killed at a fixed terminal time T,
is then a Borel right process on the corresponding Lusin state space.
No Markov assertion about X alone is made. In particular no transition
at an off-graph receiving state is identified with an old base-space
transition.

The saved Markov-realization audits distinguish canonical finite-
interlacing prelimits from the merely adapted sharp whole-graph limit.
They have NOT supplied (M) for that limit. Even a deterministic original
state kernel does not by itself fill this realization/selection step.

## MAC2. The averaged partner clock is an intrinsic additive clock

For an actual first path and times a<b define

 A((a,b])=E'[sum_(a<r<=b, X_r=X'_r, V_r!=V'_r)
                                      |V_r-V'_r|].  (MAC1)

The prime averages one independent actual partner, not a newly chosen
path at each meeting. AES/WCP give a continuous increasing cumulative
version with finite moments on each buffered compact strip, and
identify it simultaneously on all intervals.

For a first path started at phase (a,z), the same definition uses the
partner entrance law mu_a followed by its family P_(a,z'). The Markov
entrance identity mu_a P_(a,b)=mu_b makes interval restriction and
time shift consistent. Consequently MAC1 depends only on the first
path segment on that interval and the fixed physical time coordinate.
It is additive under shifts. This is the intrinsic functional property
needed below; a collection of unrelated future conditional laws would
not suffice.

At the measure level the clock is adapted to the first path. Its tail
on a fixed future physical strip depends only on the first future
segment, because the partner segment law is the same prescribed
entrance law. Continuity makes the clock both forward optional and
backward predictable when placed on the stationary path construction
in MAC3. This is the continuous-additive-functional case of the
optional/co-predictable random measures in the cited theorem.

Multiplication by a nonnegative Borel function of (t,X_t,V_t)
preserves these properties whenever the weighted clock is locally
finite. In particular its indefinite integral remains continuous:
a finite continuous Stieltjes measure has no atoms even after such
weighting. The application in MAC5 uses only an indicator.

These statements only require versions on the entrance-law path
support and its time shifts, where AES/WCP's finite clock is defined.
No finiteness assertion at every arbitrary off-support starting state
is used in the characteristic-measure argument.

## MAC3. Occupation is excessive, and the characteristic measure is explicit

Define the finite space-time occupation measure

                 m(dt,dz)=dt mu_t(dz), 0<t<T.       (MAC2)

For the killed space-time semigroup P_s and f>=0,

 m P_s f=integral_s^T mu_t(f(t,.))dt<=m f.          (MAC3)

Thus m is excessive. Its associated stationary path measure can be
described explicitly here: choose a copy of the original entrance
path, place its birth at a global time b, and integrate its law over
Lebesgue db. At global time s its state is (s-b,X_(s-b),V_(s-b)) for
0<s-b<T and the cemetery state otherwise. The entrance identity gives
the defining finite-dimensional distributions of the Kuznetsov measure
Q_m. The physical time remains a STATE coordinate in this construction.

An intrinsic continuous clock A on the entrance path defines a
homogeneous random measure kappa on these translated paths. Its
characteristic measure is

 nu_A(f)=Q_m integral_(0,1] f(Y_s) kappa(ds)
        =E integral_0^T f(t,X_t,V_t)dA_t.           (MAC4)

The second equality is Tonelli: for each physical t, the set of birth
times b satisfying 0<b+t<=1 has Lebesgue length one. A clock supported
on a buffered physical strip avoids initial and terminal atoms.

For comparison, B_t=integral_0^t a(s,X_s,V_s)ds has

                         nu_B=a m.                (MAC5)

The equivalent small-time defining formula can also be checked without
stationary notation. Additivity and deterministic-time Markovity give

 h^(-1) E_m integral_0^h f(Y_s)dA_s
   =E integral_0^T f(t,X_t,V_t) min(h,t)/h dA_t
   ->nu_A(f).                                     (MAC6)

All these equalities are positive-measure identities. MAC6 by itself
is not a uniqueness proof; that is the next, explicit theorem input.

## MAC4. The exact Revuz uniqueness theorem used

Fitzsimmons--Getoor's primary author manuscript, *Homogeneous Random
Measures and Strongly Supermedian Kernels of a Markov Process*
(dated July 1, 2003), Proposition 3.8(ii), states uniqueness of optional
co-predictable homogeneous random measures carried by the process
lifetime when their common characteristic measure is sigma-finite.
The equality is indistinguishability under Q_m. Section 2 assumes a
Borel right semigroup on a Lusin state space with an excessive measure;
equation 3.7 defines the characteristic measure used here. This version
does not impose symmetry or a separately given strong dual process.

Primary source: https://mathweb.ucsd.edu/~pfitz/downloads/hrmlaf.pdf

Complete journal mirror, independently opened and checked by
/root/rank_source in this run:
https://emis.muni.cz/journals/EJP-ECP/article/download/142/142-298-1-PB.pdf
Proposition 3.8 is on PDF page 10. Its continuous-clock setting is also
consistent with Proposition 3.11 and Definition 3.14: intrinsic segment
locality gives the required compatibility with birth and killing, and
the present diffuse clock has no atomic term.

The setting, definition, and full uniqueness clause of Proposition
3.8(ii) were inspected from the primary PDF/search retrieval in this
run. The companion 1996 chapter's publisher summary confirms the
Borel-right/excessive-measure scope, but is not used as a substitute
for the precise uniqueness clause:
https://doi.org/10.1007/978-4-431-68532-6_3

Apply that theorem to MAC4 and MAC5. If

                         nu_A=a m,                (MAC7)

with finite local characteristic measure, then

                 dA_t=a(t,X_t,V_t)dt              (MAC8)

on the original entrance paths, on the buffered strip. To see why no
unpaid initial-exceptional-state inference is needed, first obtain
equality of the translated random measures Q_m-almost everywhere.
The event of unequal clock measures on the fixed PHYSICAL strip is
unchanged by translating the global birth time. Integrating over any
unit interval of births therefore transfers its zero Q_m measure
directly to zero probability under the original entrance law.

Finite nonnegative a is not assumed bounded. The clock in MAC5 has
finite expected mass on the strip by MAC7 and is finite almost surely
there. Its time integral defines the requisite continuous random
measure. This is a local use of uniqueness for sigma-finite measures.

## MAC5. Apply the criterion to the anchored-first regular pressure

Let Pi=p(t,r)dt dr+Pi_s be PPA's time--rank pressure. Choose its Borel
null carrier N for Pi_s together with the ordinary exceptional sets
in PPA. Let r=F_t(x), and fix a Borel whole-graph representative
v=u(t,r). Restrict MAC1 by the STATE function

 g(t,x,v)=1_((t,F_t(x)) notin N)
                              1_(v=u(t,F_t(x))).   (MAC9)

Call the resulting continuous additive clock A_*. At a regular
transverse meeting, PPA says exactly one of the two velocities equals
the ordinary graph value; WCP excludes the zero-gap diagonal. The
pair law is symmetric. Consequently the expected first-anchored
clock measure is exactly

 nu_(A_*)(dt,dx,dv)
       =p(t,F_t(x)) dt mu_t(dx,dv).                (MAC10)

There is no missing factor two. Pi is one half of the ordered-pair
weighted meeting measure; restricting the first endpoint to be the
unique anchored one also takes exactly one half by symmetry.

MAC8 therefore proves, under (M),

             dA_*(t)=p(t,R_t)dt                   (MAC11)

on the original entrance paths. For any bounded actual history tag T,
or any tag integrable for both sides, ordinary conditioning now gives

 E integral T_t dA_*(t)
   =integral p(t,r) E[T_t|R_t=r]dt dr.             (MAC12)

Equivalently, in PPA's regular pressure pair law, if T_* denotes the
tag of the unique velocity endpoint on the ordinary graph,

       integral T_* dLambda_(regular)
           =integral E[T|t,r] dPi_ac.             (MAC13)

The identity holds with arbitrary bounded Borel base tests, hence
locally as a measure identity. It identifies the entire conditional
history-tag distribution at that endpoint. No inverse-speed moment,
CIE contrast condition, or BV rank path is used in this conditional
phase-Markov argument.

## MAC6. Precise remaining limits

MAC13 is a REGULAR anchored-endpoint trace under the additional
realization premise (M). It does not identify the other endpoint.
It does not imply the false averaged-tag equality sigma_T=a sigma
in TTC. It gives no ordinary tag representative on Pi_s and no
absolute continuity for the unrestricted clock on that singular part.

Most importantly, the saved whole-graph limit is presently an adapted
law. Its phase-Markov realization with the SAME occupation/source
history and the intrinsic common partner clock has not been supplied.
Finite-interlacing prelimits being strong Markov does not prove that
this property survives the sharp limit. Nor does ordinary phase
Markovization justify a strong-Markov base transition at a source
birth that lies off the ordinary phase graph.

The theorem is therefore a concrete conditional improvement of the
regular tagged trace. The next executable obligations are to audit
the intrinsic clock under (M), and separately establish (M) for an
actual law adequate for the exact problem or avoid it by another
source-sensitive argument. Even if that bridge is established, the
singular-pressure and nonlinear signed-current obligations remain.

## Repository support

- AES/HLS/WCP: all-time continuous actual weighted partner clocks.
- PPA: regular velocity endpoint anchor and its null-set qualification.
- TSL: the previous tagged endpoint result under proper CIE classes;
  MAC uses a different additional premise.
- The saved PMS/ROR/MRP and root Markov-mimicking audit: the sharp
  limit's adapted-law scope, which is retained rather than overwritten.
- CTI/SCP/TTC: independent centered-current payments and the remaining
  signed and averaged-tag defects.
