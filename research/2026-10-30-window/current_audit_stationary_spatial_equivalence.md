# Independent audit of stationary spatial equivalence and tag exclusion

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `scalar_stationary_spatial_equivalence_and_tags.md`, final frozen Git
blob 21b006a66e56446b271a1c868f7e213fa2f086e4. Its SAE1--5 are unchanged
from the initially audited f3f8362edee0942f5d03e5a1d2f3a3e156e23219.
Outcome: **NO_GAP_FOUND** in SAE1--6, with SOA's stated spatial absolute-
continuity theorem retained as an explicit dependency. I read SOA through
its stationary flux reduction, but this audit does not replace the separate
full SOA/PSH source audit. No stationarization of the ancient family follows.

## 1. Exact conditional OU noise calculation

For dX=(V-kappa X)dt and dV=-beta Vdt+dM, the deterministic velocity-to-
position kernel is

    A(u)=int_0^u exp[-kappa(u-r)]exp[-beta r]dr.

It satisfies c u<=A(u)<=u for 0<u<=1. Solving both linear equations
after a stopping time tau gives exactly the formula in SAE2.2. The
future noise is a predictable jump integral with transformed marks
A(h-s)w. Its conditional upper stable activity is

    Lambda int_tau^h A(h-s)^sigma ds<=C Lambda h^(1+sigma).

Splitting these transformed marks at r/2 pays the large count by
C h^(1+sigma)r^-sigma and the remaining quadratic variation by
C h^(1+sigma)r^(2-sigma). Symmetric truncation gives no residual odd
drift. Conditional Chebyshev gives SAE2.3 at every 0<sigma<2. This
does not invoke a nonexistent large-jump first moment or an independent
future noise. The same split for int exp(beta s)dM_s and its martingale
maximal inequality gives the C h velocity bound in SAE2.4.

The constants in these estimates are independent of the received phase
state. That uniformity is necessary after the large steering jump and
is correctly retained in SAE2.

## 2. Literal receiver construction and first-point probability

The steering center w_* solves the deterministic terminal position
equation exactly. Since h-t>=h/2 on the birth interval and the departure
state lies in K, w_* and its radius-d mark interval lie in a fixed
finite [-B,B]. The chosen constant density q/(2d) is no larger than
lambda B^(-1-sigma), hence no larger than the actual density everywhere
on that interval. A neighborhood of mark zero is harmless for this
finite receiving submeasure.

Independent uniform marking and thinning changes no physical law. Its
first selected count has intensity q 1_K before h/2. The conditional
bound P(previous selected point by t)<=q t follows directly from
compensation. Independently of that event, the probability of leaving
K by h/2 is at most 1/4 by the unconditional actual-law velocity maximal
bound. The union bound, with qh/2<=1/4, leaves at least one half of
each pre-birth time mass available. Integrating the FIRST-point
compensator gives qh/4, exactly SAE2.6.

The event of a selected large receiving overshoot is not suppressed:
only the DEPARTURE state appears in the first-point compensator. After
that receiver, its deterministic terminal position lies within r/8
of y. The uniform conditional residual estimate gives success at least
one half. Optional conditioning at this actual stopping time then gives
p=qh/8. There is no implicit Markov restart or averaging over a chosen
replacement future. The argument is conditional on the full retained
past, so its stopped version follows as stated.

## 3. Null-set primitive and exact chain rule

For a bounded pi_X-null set E, the primitive Phi(x)=int_(-infinity)^x
1_E is bounded and one-Lipschitz. One-time stationarity plus Fubini
gives int_0^T 1_E(X_t)dt=0 almost surely. The sample path X is Lipschitz
on every finite time interval because V is cadlag there and the linear
OU equation keeps X bounded there.

The primitive's exceptional differentiability set is Lebesgue-null.
The one-dimensional area formula implies X'=0 at almost every time
whose X value lies in that exceptional set. At those times the
Lipschitz composition also has derivative zero. Therefore the selected
representative 1_E may be used in the chain rule, and

    d Phi(X_t)/dt=1_E(X_t)(V_t-kappa X_t)=0

almost everywhere. Absolute continuity gives constancy for ALL times
on each path, after intersecting the full-probability events for
integer horizons. No regularity of E or of the coefficient has entered.

## 4. Reverse absolute continuity and the tagged consequence

If |E|>0, Phi is a continuous nonconstant function. There is a point
c0 in the essential range of Phi(X_0), a sufficiently small delta, and
a compact initial phase box such that the event B in SAE4 has positive
probability. Nonconstancy supplies an open target interval where Phi
differs from c0 by more than 2delta. This also works if Phi(X_0) has a
single essential value: choose a target where the globally nonconstant
primitive differs from that value.

The conditional open-reachability bound gives positive probability of
reaching that interval from B, contradicting pathwise constancy. Thus
pi_X(E)=0 implies |E|=0. Exhaustion handles unbounded E. Together
with the separately supplied SOA theorem, this proves equivalence.

Conditioning on an initially retained bit preserves the actual stable
bounds and symmetric truncation. Stationarity of the JOINT one-time
law (I,X,V), not just of (X,V), gives stationary conditional phase laws.
Each conditional spatial marginal is therefore equivalent to Lebesgue
measure. A decoder at almost every deterministic time cannot equal
both different bits on two such equivalent measures. The allowed
physical-time dependence of the decoder does not change this argument.

## 5. Scope retained

The stationary theorem is qualitative and one-dimensional. It supplies no
uniform density lower bound, no quantitative mixing rate, and no
stationary reduction preserving the ancient field's spatial decoder.
In particular retaining an auxiliary time/environment variable after
Lamperti averaging is not the stationarity assumption used in SAE1:
the conditional laws given that environment generally evolve. SAE5
correctly isolates this remaining interface.

## 6. Added nonstationary time-erased equivalence

I read the final SAE6 and checked its additional inputs in full: PTC
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, and the explicit OU impulse
response in QSP3 of `cutoff_stationary_ou_spatial_krylov.md`,
016d604d7cc1aef8288c425f35e3f171df9f37d9. PTC supplies nonatoms of a
terminal scalar projection, not a velocity density.

For nu_I(E)=0, the null-primitive argument above gives pathwise constancy
throughout I without stationarity. Choose an interior base time s and
a compact positive-probability phase event there. SAE2's construction
works at EVERY sufficiently small positive h; its positive probability
can shrink with h. Hence h can be chosen inside I, and the same
reachability contradiction proves dx<<nu_I. No fixed lower bound on
the length of I is needed.

For the other direction, at every deterministic positive age the
terminal Y=V-kappa X has representation

    Y_T=-kappa exp(-kappa delta)X_(T-delta)
           +g(delta)V_(T-delta)+int_(T-delta)^T g(T-s)dM_s,
    g(u)=exp(-beta u)-kappa A(u).

On a sufficiently short LAST window, 1/2<=g<=1. Its transformed jumps
are even with uniform scalar stable bounds, and the symmetric cutoff
change has zero odd drift. PTC therefore implies P(Y_T=0)=0, even
with an arbitrary random initial scalar value and past-dependent row.
This also covers beta=kappa=0 directly, when g is identically one;
if only one drift vanishes the same short-window bound applies.
Fubini gives zero time occupation of Y=0.

For any Lebesgue-null N the pathwise one-dimensional area formula gives
int_I 1_N(X_t)|Y_t|dt=0. On |Y|>1/n the unweighted occupation is at
most n times this zero integral; the remaining zero-velocity set has
zero expected occupation. Exhausting n proves nu_I(N)=0.

Thus SAE6's full time-ERASED equivalence is valid. Neither half controls
a time-dependent null set N_t, so there is no implication that the
time-retaining occupation has a dt dx density. In particular it does
not exclude the original time-dependent spatial decoder. This scope
distinction is explicit in the final source and is essential.
