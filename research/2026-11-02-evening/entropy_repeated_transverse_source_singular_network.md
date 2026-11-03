# Repeated transverse sources and normal currents can remain purely singular

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: complete auxiliary counterexample; independent audit requested.
This tests the proposed measure-level positive-exchange theorem. It does
NOT satisfy the original even stable velocity martingale assumptions and
does not refute the target. Its purpose is to decide whether repeated
positive sources, bounded losses, normal currents, and cone separation
alone force even a nonzero absolutely continuous base component.

## RSN1. The implication tested and the result

Fix q>0. There is an adapted process with continuous Lipschitz position
X and cadlag bounded velocity V on `[0,T]`, together with a cone state
`C in {0,1}`, for which the finite spacetime measures

    p_i(dt,dx)=P(C_t=i,X_t in dx)dt,
    j_i(dt,dx)=E[1_{C_t=i} V_t delta_(X_t)(dx)]dt,
    mu=p_0+p_1,
    T_i=(p_i,j_i)

satisfy all of the following:

1. `T_0,T_1` are normal currents locally on `(0,T) times R`.
2. Their directions lie in the disjoint cones with velocity intervals
   `J_0=[-9/4,-7/4]` and `J_1=[7/4,9/4]`.
3. The exact positive-source equations are

       Div T_0+2q p_0=q mu,
       Div T_1+2q p_1=q mu.                       (RSN1)

4. Each source is an ACTUAL rate-q birth clock acting on the entire
   same occupation mu, including the other cone and its own cone.
   The same chronological construction is repeated at every generation.
5. Both occupations are dominated by mu, but `p_0` and `p_1` are mutually
   singular, and mu is purely singular with respect to spacetime Lebesgue
   measure. In particular mu has no nonzero absolutely continuous component.

There is no source-current cancellation hidden in RSN1: each equation has
the positive source q mu and the bounded killing rate 2q. This rules out
the proposed abstract inference, even with repeated source emission.

## RSN2. A measurable cone path inside a countable network

Let `c_0=-2`, `c_1=2`, and let E_i be the union of all affine lines

    x=A t+B,     A,B rational,     |A-c_i|<1/4.

The set `E=E_0 union E_1` has planar Lebesgue measure zero. Lines from
the two families are never parallel, so `E_0 intersection E_1` is
countable. This is the straight-line version of CNO's curved-network
emission mechanism; the elementary construction is given here.

Fix a lifespan `ell>0`, a birth `(s,x)`, and a cone center c_i. Put
`d_n=ell 2^(-n)`. Choose rational times

    tau_n in (s+d_n, s+9d_n/8),             n>=1,

and rational positions xi_n satisfying

    |xi_n-[x+c_i(tau_n-s)]| < ell 4^(-n)/1000.

Use the first admissible rational in fixed countable enumerations.
The choices are Borel functions of `(s,x,i)`. The time intervals are
strictly ordered, and

    tau_n-tau_(n+1) > (7/16)d_n.

On `[tau_(n+1),tau_n]`, let the path be the affine interpolation of
these two vertices. Its slope A_n and intercept B_n are rational, and

    |A_n-c_i| <= C 2^(-n)/1000 < 1/4.             (RSN2)

Define the value at s to be x. Extend the first affine segment from
tau_1 to `s+ell`. The vertices converge to `(s,x)`, so this defines
a continuous Lipschitz path on `[s,s+ell]`, lying in E_i at every time
strictly after s. Its right derivative at s is c_i. Its right-continuous
velocity is A_n on the appropriate open segments, with the following
segment's value at each junction. It is cadlag and has finite variation:
`A_n->c_i` and

    sum_n |A_(n+1)-A_n| < infinity.

The only accumulation of these planned velocity jumps is at the birth
from the right, where their sizes tend to zero and the velocity has
the specified right limit c_i. Thus there is no hidden position jump
or unbounded speed. If a longer segment is needed, repeat this rule at
times `s+ell,s+2ell,...`, preserving the same cone. At each such renewal
the position remains continuous and the velocity is reset within J_i.

## RSN3. Genuine finite-rate sources on every part of the base

Let `N_0,N_1` be independent Poisson clocks, each of rate q. Start at
`X_0=0` with an independent fair state C_0. Between clock events follow
the RSN2 path in the current cone, with the just described internal
renewals when its lifespan expires. At a time of N_i, set C=i and
start a new RSN2 path from the actual current position, with initial
velocity c_i. This applies also when the previous state was already i.

There are finitely many Poisson events on each finite interval. Each
inter-event path has only finitely many lifespan blocks and a summable
velocity-jump variation within each block. Consequently X is Lipschitz,
V is cadlag and bounded, and the full construction is conservative and
adapted. The rational choices at a birth depend only on its current
data. Future Poisson events are not disclosed or conditioned on.

An actual N_i birth has compensator q dt against every past state.
Its projected birth characteristic is therefore exactly q mu. Every
N_0 or N_1 event kills the preceding cone-life and begins a new one;
the total life-killing rate is 2q. Self-resets are genuine births and
deaths even though they do not change the state indicator. Internal
lifespan renewals keep the state and cone unchanged and merely continue
the physical path. They are not counted as source-clock events.

At every source birth, the probability of no further source-clock
event for age u is `exp(-2q u)`. On that event the following path stays
in its prescribed cone for the full age u. Thus the construction has
uniform positive-length persistence and can be iterated through any
finite number of actual source generations. It does not rely on an
isolated endpoint emission or on a source selected only from one cone.

## RSN4. All current boundaries and singularity

For a compactly supported C1 test phi in the open time strip, the
ordinary product formula for `1_{C_t=i} phi(t,X_t)` gives

    0 = E integral 1_{C_t=i}(partial_t phi+V_t partial_x phi)dt
        +q E integral [1-2 1_{C_t=i}]phi(t,X_t)dt.

At an N_i event the indicator becomes one; at an N_(1-i) event it
becomes zero. This proves the displayed formula including self-resets.
All internal velocity jumps have continuous X and unchanged C, so they
contribute no further term. The formula proves RSN1 with the usual
distributional convention for Div. Bounded speed gives finite current
mass, and the right side is a finite signed measure. Hence the currents
are normal locally on the strip. Tests reaching 0 or T have exactly the
ordinary initial and terminal measures from the same product formula;
neither is being dropped from an asserted global identity.

Except at the finitely many source events and finitely many internal
block starts, a path with state i lies in E_i. Any discrepancy at these
times has zero time occupation. Thus p_i is supported on E_i, and mu
is carried by the Lebesgue-null set E. Every spacetime point has zero
occupation because the time marginal is dt. Since `E_0 intersection E_1`
is countable, both p_i give that intersection zero mass. They are
therefore mutually singular. Their masses are positive, since the
initial fair state and a no-clock-event interval already give positive
mass in each cone.

This also gives an explicit version of the proposed singular-base
exchange: `dp_i/dmu` are disjoint indicator functions, but each divergence
has a strictly positive source on the support of the other. Positive
exchange cycles between normal currents are therefore compatible with
pure singularity and chronological repeated emission.

## RSN5. Exact limitations and provenance

The velocity has planned finite-variation changes and predictable jumps
at its chosen junctions. It is not an even stable martingale and has no
stable lower floor. These are essential failures of the target assumptions.
The original terminal-velocity barrier already excludes the countable
deterministic network for genuine target laws. Thus the example cannot
decide whether that stronger original-row structure forces a common
component. It decides only the abstract current/source implication.

The construction combines two already saved mechanisms, with that exact
new interface made explicit: CNO's purely singular all-cone emission,
and CSC's two-state positive bounded-loss source equations. CSC alone
retained a singular component but also allowed an absolutely continuous
component; RSN rules out even the weaker conclusion that a nonzero
absolutely continuous component follows from the current equations.
RCO4 already identifies that a positive resolvent preserves only one-way
domination. RSN makes the repeated-resolvent obstruction chronological
and keeps the full positive source at every generation.

Sources read completely:

- `../../curved_network_cone_emission_obstruction_20261026b.md`, CNO1--4,
  blob `22b4ead5520eee7bd959dabd9544cbe93dfc92cb`.
- `../2026-10-29-window/coupling_positive_cone_source_compression_countertest.md`,
  CSC1--6, blob `0494d68b8942775f25a865f0f7dd280baa37cd55`.
- `../../original_renewal_cone_emission_20261026b.md`, RCO1--4,
  blob `b1e1c4cd5325ec86abbfb53a0bdc2786cd674757`.
- `../2026-10-29-window/coupling_positive_velocity_cone_source.md`, PCS1--5,
  blob `699bb4c800327d3802749ad75c76b93ff5de3e9c`.

The next valid mathematical action must therefore use an original-row
property absent from RSN, for example its genuine jump compensator or
the sharp physical profile. Repackaging these same two normal currents
as an iterated resolvent cannot alone establish the desired overlap.
