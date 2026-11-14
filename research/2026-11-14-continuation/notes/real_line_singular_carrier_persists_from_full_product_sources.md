# The existing real-line singular carrier persists from full product sources

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **RVP**, version 1.
Status: proved product-source extension and disintegration consequence of
the existing RLO law. This is not a new singular-law construction and
does not give a classical target counterexample or a native failure field.

RLO was stated with zero initial kinetic velocity. Its periodic real
path law also gives an exact kinetic embedding with ANY prescribed
initial velocity probability, independent of a compact uniform spatial
source. This includes the full Student receivers used by the native
product channels. The same pointwise row works simultaneously for a
continuum of birth times. Consequently the conditional velocity-density
premise in CVE cannot be inferred generically from product births and
positive physical evolution, even for a positive subpopulation.

## 1. The exact inherited input

Use RLO,
`research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
exact blob **26b7c0f7d7e7a2b22dad4939a4993b34905bcac7**, read in full.
It supplies a real cadlag martingale law Y with initial value
U=Y_0 uniform on [0,P), P=2pi, for one Borel periodic original-even
stable-comparable row khat(y,w). There is a periodic Lebesgue-null
Borel set B such that

    int_0^L 1_(B^c)(Y_r)dr=0 almost surely, every finite L.   (RVP1)

The law has the full stable jump characteristics, no continuous
martingale part, and zero symmetric-truncation drift. RLO constructs
it on the real line, with the marked reset retained through its limit;
it is not an unrecorded quotient path lifted afterward. Either of
RLO's two laws and its common glued row may be used below.

No uniqueness, strong Markov selection, or solution started from every
individual phase is needed in this note. We use this one joint path law
and an independent initial random variable only.

## 2. A full product initial source on the same real periodic row

Fix T>0 and 0<T_0<T. Let R be ANY probability on the real velocity
line, and choose V_* with law R independently of the ENTIRE path Y.
Write h(t)=T-t and set

    X_*=(U-T V_*) mod P in [0,P),
    K=-floor((U-T V_*)/P),
    Y_t^*=Y_t+P K.                                        (RVP2)

Then X_*+T V_*=U+P K=Y_0^*. For every fixed V_*=v, translation
modulo P preserves the uniform probability of U. Hence

    Law(X_*,V_*)=Uniform([0,P)) tensor R.                  (RVP3)

The integer K is measurable at the INITIAL time in the enlarged
filtration. It is allowed to depend on U and V_*; it does not depend
on the future of Y. Independence of V_* from the entire Y path first
preserves the martingale identities upon enlargement. On each event
{K=k}, periodicity then permits the deterministic translated test
phi_k(y)=phi(y+Pk). These events belong to the initial sigma field,
and all sup/C2 generator bounds are uniform in k. Summing their
identities proves that Y^* has precisely the same periodic row khat.
This argument retains the actual real jumps and their winding increments.

Put q(t)=int_0^t h(s)^sigma ds and define, on [0,T_0],

    V_t=V_*+int_0^t h(s)^(-1)dY^*_(q(s)),
    X_t=Y^*_(q(t))-h(t)V_t.                              (RVP4)

The deterministic stochastic integral is legitimate because h is
bounded away from zero. The product rule gives dX_t=V_t dt, and its
initial value is exactly X_*. A Y jump j corresponds to w=j/h(t).
The clock and mark Jacobian cancel exactly as in RLO11--12:

    q'(t)|h(t)w|^(-1-sigma)h(t)=|w|^(-1-sigma).

Thus the full kinetic row is

    q_kin(t,x,v,w)=khat(x+h(t)v,h(t)w).                    (RVP5)

It has the unchanged structural bounds and is even in the ORIGINAL
velocity increment w. Symmetric annular truncation does not add a drift.
There is no deletion of the initial velocity tail or of large physical
marks. In particular R may be the original Student receiver r_0(v)dv
or the natural product receiver eta(v)dv. No moment of R is required
for this pathwise construction; V_* is finite almost surely, and the
usual compact stopping justifies kinetic test identities if needed.

The outgoing coordinate satisfies

    X_t+h(t)V_t=Y^*_(q(t)).                               (RVP6)

Periodicity of B and the bounded positive clock derivative preserve
RVP1, giving zero ordinary-time occupation outside B on [0,T_0].
The genuine time-zero product source is unchanged. Its outgoing
coordinate is initially uniform modulo P, so it lies outside B almost
surely; this does not contradict the positive-time occupation assertion.

## 3. One common row for simultaneous birth-time cohorts

Let a<=S<=b<T_0<T be a random birth time with any prescribed finite
positive birth measure after normalization. Choose S independently
of Y and V_*. The following formulas are conditional on S=s:

    X_s=(U-h(s)V_*) mod P,
    K_s=-floor((U-h(s)V_*)/P),
    q_s(t)=int_s^t h(r)^sigma dr,
    V_t=V_*+int_s^t h(r)^(-1)d[Y_(q_s(r))+P K_s],
    X_t=Y_(q_s(t))+P K_s-h(t)V_t,              t>=s.       (RVP7)

The stochastic integral of the constant initial shift is zero; it is
displayed to preserve the exact outgoing coordinate. The integer K_s
and the clock are determined at birth by the available initial data.
Measurability follows from the displayed Borel formulas and the
deterministic time change of a cadlag path. Conditional on every s,
the source is exactly Uniform([0,P)) tensor R.

Crucially, all cohorts have the SAME physical row RVP5, because it
uses the global terminal h(t)=T-t. It does not use T-s or a row chosen
separately after the birth. Conditioning on S and using the same
initial-time martingale argument proves each cohort's actual kinetic
martingale identities with this common pointwise row.

Let M_t be the accumulated positive phase population of these born
cohorts. Dynkin from their actual birth times gives its ordinary source
equation, with literal source

    beta(ds) Uniform([0,P))(dx) R(dv).                     (RVP8)

It is not necessary to choose a new continuation at intermediate
times or to invoke uniqueness. By RVP1, the inverse clock bounds,
and nonnegative Fubini over s,

    int_a^T_0 M_t{(x,v):x+h(t)v notin B}dt=0.              (RVP9)

Thus temporal averaging of genuine product cohorts does not remove
this exact outgoing carrier. Multiplying cohorts by any finite
nonnegative path weights, or multiplying M_t by a positive finite
phase ground such as g(v), preserves the carrier assertion whenever
the resulting measure is defined. No new ground-transformed law is
required for that elementary support statement.

## 4. The precise conditional-velocity consequence

For a positive phase measure nu_t, suppose

    nu_t(dx,dv)=m_t(dx) r_t(x,v)dv,
    r_t>=0, with finite total mass.                       (RVP10)

The spatial marginal m_t may be singular. For h(t)!=0, the pushforward
under (x,v)->x+h(t)v is nevertheless absolutely continuous in the
output variable. Indeed for every Lebesgue-null E, each inverse set
{v:x+h(t)v in E} is null, so Tonelli gives zero nu_t mass there.
The same assertion holds after ordinary-time integration and for
subprobability populations. It needs no L2 norm or finite root energy.

If 0<=nu_t<=M_t and RVP10 holds at almost every ordinary t, RVP9
places its outgoing pushforward on the null set B. Absolute continuity
therefore forces

    int_a^T_0 nu_t(1)dt=0.                                (RVP11)

Equivalently, the time-phase population dt M_t has no nonzero positive
subpopulation with an absolutely continuous conditional velocity law
given (t,X). This excludes the entire CVE2 density premise here,
before its stronger averaged root-energy bound is considered.

This is a different Tonelli implication from MCE's factorization
u_t(x,v) dx r_t(dv): RVP10 allows an arbitrary spatial marginal but
requires velocity conditional absolute continuity. Both are obstructed
by the same inherited outgoing null carrier; neither is asserted to
be an obstruction to actual X-time occupation.

## 5. Scope for the native investigation

CVE remains a valid positive theorem and applies structurally to the
LITERAL product birth face. RVP shows that product input, full stable
tails, original increment evenness, and ordinary positive evolution
do not by themselves propagate its conditional-density premise for
all actual measurable-row laws. Even discarding part of this particular
population cannot leave a positive ordinary-time subpopulation with
that premise. Birth faces at exact age zero remain a distinct measure.

The RLO laws are not supplied with the synchronized classical Bellman
field and opposite-anchor failure package of the target. Their original
common initial source also prevents assigning opposite values of one
deterministic profile there. No statement here transfers this obstruction
to the actual native failure sequence or proves failure of the Hölder
estimate. A positive native use of CVE would need an additional SAME-field
or chronology-sensitive bound, not a generic source-density inference.

Exact dependencies: RLO 26b7c0f7d7e7a2b22dad4939a4993b34905bcac7;
MCE d918d1f1f79f49c8b7bef933e12d7f550aa25828;
CVE a4d18c94956a7f8d5facfcf7fd5c9e6c966b26a1.
The full-product and simultaneous-cohort extension was derived here
after /root requested a test of CVE's exact evolved-source premise.
