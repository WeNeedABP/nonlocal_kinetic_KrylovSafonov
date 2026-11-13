# Proportional source and bounded killing do not give lower cone representation

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: SCK.
Status: explicit geometric countertest, not a native kinetic counterexample.
The unrestricted target in docs/research/TARGET.md remains unresolved.

## SCK1. The proposed implication

For the ordinary spacetime occupation m, one can integrate actual
reset-born curves until a cone exit or a finite lifetime. Their currents
have positive time component, directions in prescribed velocity cones,
and masses absolutely continuous with respect to m by count weighting.
Their divergence is birth minus endpoint measure.

A possible shortcut would assert that

    |J_C| <= C m,
    Div J_C = a_C m - k_C,
    0 <= k_C <= K (J_C)_time,                 (SCK1)

forces m << |J_C|, at least on the singular part of m. The next example
disproves this implication. It even supplies two independent forward
cones and an exactly constant killing hazard. This strengthens the
algebraic diagnostic beyond a generic endpoint-locality objection.

SCK1 is NOT the complete actual kinetic interface. In particular it
does not encode the simultaneous partition of one phase population
by velocity, nor that endpoints are genuine transitions of that same
population at the same spatial position. Section SCK5 keeps this
limitation explicit.

## SCK2. A common finite singular spacetime source

Work on O=(0,H) times R, with H>0. Set

    rho(x)=exp(-|x|),
    mu(dx)=delta_0(dx)+rho(x)dx,
    m(dt,dx)=dt mu(dx).                       (SCK2)

Thus m(O)=3H and its positive singular part is dt delta_0(dx).

For epsilon in {+1,-1}, define a positive measure n_epsilon(t,dx) by

    n_epsilon(t,dx)
      = integral_0^t exp(-2u) mu(d(x-epsilon u)) du.

For every t>0 this has an ordinary spatial density. Indeed,

    n_+(t,x)
      = exp(-2x) 1_(0<x<t)
        + integral_0^t exp(-2u)rho(x-u)du,     (SCK3)
    n_-(t,x)=n_+(t,-x).

Changing the values on x=0 or x=t has no effect. The atomic source
has become the absolutely continuous density on the first line of
SCK3 by the exact substitution x=u.

The stationary upper envelope is

    n_+^infinity(x)
      = rho(x)/3,                           x<0,
      = exp(-x)+exp(-2x)/3,                 x>0.

Consequently

    0 < n_epsilon(t,x) <= (4/3)rho(x)         (SCK4)

for almost every x and all t>0. Conversely,
rho(x-epsilon u)>=exp(-u)rho(x), so

    n_epsilon(t,x)
      >= [(1-exp(-3t))/3] rho(x).            (SCK5)

Thus on every positive time buffer t>=t0, each cone occupation is
uniformly equivalent to the absolutely continuous part of m. The
failure below is exactly on the singular component, not a shortage
of mass at a time endpoint.

## SCK3. Two independent normal currents with bounded killing

Define

    J_epsilon=(1,epsilon)n_epsilon(t,x)dt dx. (SCK6)

Its time component is nonnegative and its speed is exactly one. The
two directions (1,1) and (1,-1) are linearly independent. Both currents
have finite mass on O, and SCK4 gives

    |J_epsilon| <= (4 sqrt(2)/3)m.            (SCK7)

For phi in C_c^1(O), the ray formula and integration by parts in u give

    integral J_epsilon dot grad_(t,x) phi
      = - integral phi dm
        + 2 integral phi n_epsilon dt dx.

Equivalently,

    Div J_epsilon
      = m - 2n_epsilon dt dx.                (SCK8)

A direct derivation uses
(∂_t+epsilon ∂_x)n_epsilon=mu-2n_epsilon and n_epsilon(0)=0.
The right side of SCK8 is a finite measure; hence these are normal
currents. The killing measure is exactly twice the time component,
so it satisfies the strongest literal version of the bounded
hazard requirement in SCK1, with K=2 and source coefficient a_C=1.

Nevertheless, for E=(0,H) times {0},

    m(E)=H,
    |J_+|(E)=|J_-|(E)=0.                     (SCK9)

In particular no positive lower density of either current, or of
their sum, with respect to m can follow from SCK1. Neither can
qualitative converse absolute continuity.

## SCK4. The curves and the exact endpoint measures

The example has a literal positive curve representation. At every
source point (s,y), sampled with intensity ds mu(dy), emit the ray

    u -> (s+u,y+epsilon u),    u>=0,

and give it an independent exponential lifetime of rate 2. Restrict
its occupation to 0<s+u<H. Integrating over sources s>=0 gives
exactly SCK3. The surviving time occupation is n_epsilon dt dx;
the exponential deaths have intensity 2n_epsilon dt dx. Initial
occupation is zero; tests compactly supported in O see no external
time boundary. The finite-horizon endpoint at H can instead be
retained when testing up to H.

Thus this is not merely a formal divergence equation. It is a
birth-to-curve-to-endpoint construction with a constant stopping
hazard, the same source m for both independent directions, and
uniform upper domination of all current masses by m.

The currents cannot be promoted to Alberti representations of all
of m: their mass misses the entire singular line. The source base
being equivalent to m is a boundary assertion and does not repair
the missing lower mass representation.

## SCK5. Missing same-population compatibility

The construction deliberately does not impose a single kinetic
phase population M whose velocity partition equals the sum of these
cone occupations. In fact SCK9 shows explicitly that these two ray
populations leave the positive singular line uncovered.

Adding an independent zero-velocity component dt delta_(x=0,v=0)
does not fix this issue. In an actual reset law that component loses
mass at resets. Its replenishment must be supplied by actual
same-position arrivals or other genuine velocity transitions.
SCK2 simply prescribes the source base; it does not prove that
balance. An independent external birth source would be an additional
operation, absent from the target law.

Likewise SCK8 is not a claim that a stable velocity process with
increment-even kernel generates these rays. The rays have fixed
velocity before death. No full nonlocal residual, native fold
profile, or native common near-bit field has been constructed.

For the actual law one must retain at least:

1. A single nonnegative phase occupation M with X'=V and all its
   velocity-weighted transport currents.
2. Source and receiver measures obtained from the SAME jump kernel
   and M, with full tails and actual spatial location.
3. Compensation of outgoing cone mass by genuine incoming
   transitions, with no extra spatial reinjection.
4. The original stable lower bound and zero symmetric-truncation
   velocity drift, or the precisely inherited natural drift.

A proof exploiting these conditions would be new progress. SCK
only parks the attempted implication from proportional birth,
bounded killing, and current upper domination by themselves.

## SCK6. Relation to existing exact countertests

The preceding construction was derived here. It complements:

- research/2026-11-02-window/rank_cone_current_vacuum_countertest.md,
  blob 36e9a1ed9c97136db50e5da0280e55f05ecf5bb7. That example has a
  bounded fixed-cone current whose positive divergence lives on its
  vacuum. SCK instead makes the source proportional to one common
  singular spacetime measure, supplies two independent cones, and
  gives literal bounded killing.

- research/2026-11-10-transport/notes/source_birth_singular_bundle_trace_gate.md,
  blob a14dde8be25243e21720d33031bb01bb6acaf925. BTT identifies the
  exact Borel source-normal trace missing from the native rank
  argument. SCK does not resolve that trace.

- research/2026-10-30-window/cutoff_source_equivalence_normal_current_countermodel.md,
  blob 863d8fbc9ef67d17ea20fec401d84488979db066. The actual bounded-
  acceleration reset process there supplies more same-population
  compatibility, but is outside the full-stable zero-drift class.

No conclusion about the exact target is drawn from these
out-of-class countermodels.
