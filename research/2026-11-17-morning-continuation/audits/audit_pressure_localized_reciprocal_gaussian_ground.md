# Independent audit of localized reciprocal change and Gaussian path tails

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.
Verdict: **NO_GAP_FOUND**, scoped to GLG27 version 1.

Reviewed source:
`notes/root_localized_reciprocal_ground_change_and_gaussian_path_tails.md`,
Git blob **6b1c9bd46e05b4bc651b473158e90b86c73b57b8**.

The conclusion is conditional on the existing conservative natural law
specified in GLG1--2. In particular this audit does not import NRS's
Student superposition growth check into the Gaussian setting. The
converse construction from an existing original even-row law is also
checked below.

## 1. Local reciprocal identity with full receiving tails

For h=1/g and Q=q g(v+w)/g(v), the untruncated algebra is

    L_Q h=-(L_q g)/g(v)^2.

On a compact sender set, the small paired integrals are controlled by
the local C2 bounds and positivity of g. On |w|>1, multiplication of
h(v+w) by Q cancels g(v+w); the resulting integrand is bounded by
q/g(v) plus a compact multiple of Q. Both large rates are integrable.
Thus Ito's formula is justified despite an unbounded exit overshoot.

Multiplying by exp(int H) cancels the exact finite-variation term.
The jump multiplier of the resulting positive local martingale is
phi=g(v)/g(v+w). Its initial value is one before any initial-law tilt.

## 2. Why the stopped density is a true martingale

On the predictable stochastic interval up to and INCLUDING tau_R,
the pre-jump sender satisfies |V_(t-)|<=R. The pre-jump density Z_(t-)
is bounded by the compact bounds on 1/g and H and by the global
upper bound on g(V_0). This statement concerns the pre-jump value;
it does not bound Z_(tau_R) after a large exit jump.

For small marks, g is bounded away from zero on B_(R+1), hence
|phi-1|<=C_R|w| and Q<=C_R nu. The stopped compensated small-jump
integral is therefore L2. On the entire large-mark tail,

    |phi-1|Q=|q-Q|<=q+Q.

This supplies a uniform L1 compensator bound on compact senders even
when phi itself is arbitrarily large. The stopped large compensated
integral is a true L1 martingale with integrable total variation.
Both stochastic integrals consequently have zero expectation, so
E[Z_(T wedge tau_R)|F_0]=1. The initial-information assertion is valid
and is needed later for the independent receiver tilt.

The choice tau_R=inf{|V|>R} is harmless for continuous boundary exit:
at the exit time the stopped position has norm at least R. The proof
only needs that lower bound, not a strict overshoot. When the initial
velocity already lies outside B_R, tau_R=0 and the stopped density is
one; there is no unbounded pre-exit segment to estimate.

## 3. Stopped original characteristics and uniform exit probability

Under density Z_(T wedge tau_R), the jump compensator on the stopped
active interval is phi Q=q nu. The canonical drift correction is

    int_(|w|<=1) w(q-Q)nu,

which cancels exactly the natural drift int w(Q-q)nu in GLG2. The
integral is absolutely convergent after this difference, so neither
a missing principal value nor an extra force is introduced.

The stopped law thus has the ORIGINAL even compensator up through
its true exit mark. For 0<p<min(1,sigma), its small compensated part
has an L2 maximal bound independent of R; the large-mark p-power
sum has expectation bounded by Lambda T int_(|w|>1)|w|^p nu.
Subadditivity for p<=1 then proves the displayed maximal increment
bound. No initial velocity moment is used.

The unchanged initial law, the event |V_0|<=R/2, and the stopped
displacement at exit give

    P_R^o(tau_R<=T)
       <=P(|V_0|>R/2)+C_T R^(-p) ->0.

This estimate is under the EXACT stopped changed law, rather than
under an unrelated reference process or a law with a deleted tail.

## 4. Removing the stop and changing the receiver

On {tau_R>T}, the stopped and unstopped densities agree. Therefore
E_P Z_T>=P_R^o(tau_R>T)->1. The opposite inequality follows from
the positive-local-martingale property. This proves E_P Z_T=1 on
every finite horizon and hence the full true-martingale change.

Every finite-horizon natural path is cadlag and bounded in velocity.
Local positivity of g and local boundedness of H make Z_T finite
and strictly positive. Mutual absolute continuity therefore follows,
and the stopped original characteristics exhaust to the full law.
The argument uses no uniqueness or common Markov selection.

For an independent eta=g^2/Z2 receiver, the initial density A/g(V_0)
has mean one and changes it to r=g/Z1. Since the stopped and full Z
martingales have conditional initial expectation one, multiplication
by this integrable F_0 density remains a true martingale. It yields
the exact endpoint formula A/g(V_t) exp(int H).

At a Palm birth, the incoming time/location/color/history may be
conditioned while retaining the fresh eta receiver. Conditioning on
its realized velocity and then treating it as eta would be invalid;
GLG does not do so. Reset count intensities are not claimed unchanged
under the reciprocal change. Only the actual path and zero events
are transferred by equivalence.

## 5. One-sided forward bound and Gaussian endpoint versus maximal moments

When H>=-C_g, the inverse likelihood at ANY bounded stopping time is
g(V_tau)/A times exp(-int H). Thus

    E_P F(V_tau)<=e^(C_g T) ||gF||_infinity/A

for nonnegative F. This is an exact same-law stopped change of measure,
not an assumed equivalence of one chosen Markov realization.

For Gaussian g=exp(-a|v|^2), the paired ratio is
exp(-a|w|^2)cosh(2a v.w). Dropping cosh to one and using q<=Lambda
on the resulting NONPOSITIVE integrand gives the stated global lower
bound on H. Both tails of int(1-exp(-a|w|^2))nu are finite.

Taking F=1/g proves the endpoint bound at the CRITICAL exponent a,
uniformly over bounded stopping times. Stopping at first exit gives
P(sup|V|>R)<=C exp(-aR^2). Integrating this maximal tail proves
E exp(b sup|V|^2)<infinity only for b<a. The source keeps these two
statements distinct; it does not claim the critical maximal exponential
moment merely from the tail bound. Large overshoots remain included.

Conversely, on any given original law with receiver r, the forward
ground density is a bounded positive local martingale when H>=-C_g.
Its initial mean is one. It directly constructs a conservative natural
law with receiver eta, with all the correct transformed characteristics.
For a fixed starting velocity the same boundedness holds with its
fixed g(V_0) normalization. Neither construction establishes uniqueness.

## 6. Full bounded-test expectation bounds and limitations

The exact product identity
g L_Q F=L_q(gF)-F L_q g has bounded right side for fixed F in Cb2:
the Gaussian ground and its first two derivatives are globally bounded,
small marks are paired, and the original large-mark rate is finite.
Similarly g Gamma_Q F is bounded by the full small quadratic and large
bounded-test integrals. The critical endpoint estimate E[1/g(V_tau)]
therefore gives uniform expectation bounds for |L_Q F| and Gamma_Q F.

These are expectation bounds, not pointwise bounded natural rates.
The same inference for arbitrary unbounded polynomial tests is invalid
without another estimate; the term F L_q g may grow at infinity. The
source explicitly retains this distinction and the possible failure
of a Gaussian replacement for the old pointwise affine sector bound.

No spatial moment is inferred from arbitrary initial position laws.
Gaussian displacement/position tails require the displayed compact
initial spatial restriction to have actually been made. The full-D
law is used throughout; no lower-dimensional projected natural law
or projection-dependent generator estimate appears.

## Scope of the verdict

The generic localized reciprocal theorem, exact product-start
likelihoods, Gaussian stopping/maximal tails, and bounded-test
expectation consequences are supported as written. A Gaussian native
source, its compactness/superposition interface, and any full physical
current theorem remain separate obligations, exactly as the source
states. The unrestricted target remains unresolved.

The audit independently reconstructs the new stopped argument. Its
comparison source RGL27 v2 is pinned at
b3b40494fff2b22ac458bd0d1bffb3608d5ab0ff; the earlier Student-specific
NRS27 version is 583ed9a90d7b500a2c45f8335e213ff59512fdad. No Gaussian
growth premise is imported from either by name alone.
