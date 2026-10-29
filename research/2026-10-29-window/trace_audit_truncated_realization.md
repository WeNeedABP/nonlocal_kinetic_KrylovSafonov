# Independent audit of the fixed-truncation realization bridge

Date: 2026-10-29. Auditor: `/root/receiver_trace`.

Audited source: `root_truncated_realization_and_bcv_audit.md`, frozen
Git blob `ce5448b519cc9b17cc6aa64e745ee5e0c72a84e7`.

Scope: NEW TNR1--3 and TNR6. The underlying NSR3--5 argument was read
in full, with its separately audited frozen source
`e0d60aaaa37b3b0b3fa403748f12b392847bdce1`. This audit excludes BCV
and FST algebra, which I authored; root's reconstruction of those
calculations is the independent review.

Verdict: **NO_GAP_FOUND in the fixed-truncation extension and its
stated dense bounded-jump law consequence**, conditional on the
explicit external RXZ superposition theorem as checked in NSR and
its independent audit. No new external theorem is silently added.

## 1. Operational time retains the exact jump cutoff

For a fixed cadlag Levy path W_u=v0+L_u^R, W is bounded on every
finite operational interval. The smooth bounded coefficient
a_epsilon has locally bounded derivatives in time and space.
Consequently the coupled equations

    T'=1/a_epsilon(T,Y,W),
    Y'=W/a_epsilon(T,Y,W)

have a unique adapted Caratheodory solution by local ODE arguments.
The derivative bounds are uniform on the compact range of W in
each such interval. The deterministic inequalities

    s+u/Lambda<=T_u<=s+u/lambda,
    |Y_u-x0|<=lambda^(-1) integral_0^u |W_r|dr

exclude finite operational-time explosion. The coefficient can be
defined past the desired finite physical horizon by the same
mollifier formula, or the ODE can be stopped when T reaches that
horizon; no endpoint extension issue affects the construction.

The inverse A_t is continuous, increasing and an operational
stopping time: {A_t<=u}={T_u>=t}. Moreover A_t<=Lambda(t-s).
Thus the ordinary time-change identities for compensated jump
martingales apply first under bounded stopping, with
dA_t=a_epsilon(t,X_t,V_t)dt almost everywhere. The jump compensator
becomes exactly a_epsilon nu_R dt. Physical marks are unchanged,
so no jump exceeds R. Chain rule gives X'=V. Since the original
Levy drift vanishes under symmetric truncation, the time change
does not create a velocity drift or continuous martingale part.

The ODE solution depends measurably on initial data and the Levy
path, by localization of its Picard construction. Uniqueness and
the independent increments of the driver give the Borel transition
family required to propagate the positive immigration measure.
This pays the smooth-dynamics step without amplitude scaling.

## 2. Forward equation and limiting characteristics

The fixed truncated operator commutes with phase convolution just
as the full stable operator does. In the sheared mollifier
g_t(x,v)=g_0(x-tv,v), the identity
(partial_t+v partial_x)g_t=0 cancels exactly the transport
convolution error. The positive immigration construction therefore
has the same conservative probability forward equation and lower
subsolution bound as NSR4.

The RXZ growth conditions are preserved by truncation: the
small-mark quadratic integral is finite, the remaining logarithmic
large-mark integral is bounded, and kinetic drift is linear.
The relaxed scalar-control compactness argument only uses those
bounds, continuity of compact-test generators and vanishing
small-mark quadratic mass. All remain true for nu_R. Tests
supported a positive distance beyond the closed jump ball identify
zero limiting intensity there. There is therefore no change of
cutoff, Brownian residue, or extra velocity drift in the limit.
The lower marginals pass at every deterministic physical time by
the same no-fixed-time-jump argument as NSR5.

For a moment order k>=2, the stopped martingale inequalities use
the uniformly bounded quadratic rate and
integral_{|w|<=R}|w|^k nu_R(dw)<infinity. Smaller positive orders
follow from the second moment of increments. Adding the initial
moments and integrating V gives the claimed phase moment bounds.
These estimates survive the weak limiting construction; the final
state-averaged realization preserves the one-time laws and has
the same characteristic estimates.

## 3. Dense spatial mixing

Let q_n and F_n=a_n q_n be the bounded spatial translates of the
BCV density and flux. Their source constants are identical. For
positive weights summing to one, put q=sum omega_n q_n and
F=sum omega_n F_n. Then lambda q<=F<=Lambda q, so F/q is an
admissible Borel scalar coefficient after assignment on a null set.
Linearity gives a positive finite source equal to the weighted sum
of the translated sources, with total mass C. Bounded shifts
preserve compact velocity support and every prescribed initial
moment. These are exactly TNR1's inputs.

Every open spatial interval in (-1,1) contains a translated
singularity. Since the actual occupation dominates a positive
multiple of that component on every nonempty time interval, its
spatial density cannot be L2 on any such rectangle. The argument
uses positivity and a true lower measure bound, not an inference
from a formal stationary distribution. Its initial spatial law is
still a density; no two-anchor or immutable-tag conclusion is
part of TNR6.
