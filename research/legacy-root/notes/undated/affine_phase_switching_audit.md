# Whole review of the finite affine-phase switching theorem

Reviewer: proof-route worker, 2026-10-24. **NO_GAP_FOUND** for the complete
APS1–APS5 candidate in `affine_phase_switching.md`, frozen source
`38136a5ac3bb3ad34afb05c053070400913ac7c0`.

This is a written independent-worker reconstruction, not formal
verification or an external expert certificate. The reviewer authored
the APO/APOD occupation dependencies and participated in their derivation;
this dependency provenance is disclosed. The reviewer did not author
APS, read its entire final source, and reconstructed its actual-process,
occupation and deterministic PDE interfaces. Root's AHP proof and the
complete relevant CB2–CB6/NB2 arguments were also read. The separate
APOD whole review is
`affine_phase_occupation_all_dimensions_audit.md`, frozen
`abfe405c531b11cc48cf560e50499221f6bd9f06`, at candidate
`e7a88741b6391056a79111948bcbe9cafe9cc1c4`.

## Frozen scope and precision repairs

The initial APS source read was
`a41020073bd9fb03ba8e7f57e659d95bc04031ec`. The reviewer requested two
precision repairs before the final verdict: replace a literal carriage
return in the displayed visited-piece label, and explicitly restrict
the literal N omega occupation bound to time windows within the original
partitioned strip [0,1]. The final source makes both repairs. For windows
that visit the constant extensions it uses N+2 instead. Neither repair
changes the theorem or its N-dependent constants.

The verdict covers all dimensions, all 0<sigma<2, arbitrary contrast,
arbitrary radial complexity, every deterministic partition with at most
N intervals, and no lower bound on interval lengths. It retains the
stated classical domain and the fixed finite N hypothesis. It does not
approve a uniform-in-N conclusion, a limiting arbitrary-switching law,
or the unrestricted target.

## Actual law and switching times

On each time piece the dyadic a0,j lies in the SAME fixed interval
[lambda/2,lambda]. APOD constructs its strong Markov physical law from
the operational stable process and finite positive residual proposals.
The next deterministic physical switch is a legitimate stopping time
for that law. Retaining its actual (X,V) and restarting with independent
future noises for the next prescribed kernel gives the correct finite
concatenation. There is no independent draw of an incoming state and no
discarding of the transported correlation.

The physical clocks on all pieces have fixed positive bounds. A finite
number of nonexplosive pieces remains nonexplosive. The index of the
current piece is a deterministic function of physical time, so the
concatenation is strong Markov on the extended state including time.
Compensators and the exact transport identity concatenate on the open
pieces; the finitely many partition times have zero dt measure and
introduce no new velocity increment. For a continuous classical test,
the stopped Dynkin identities telescope through the identical boundary
state. Thus no interface term is missing.

## Uniform projected occupation and qualitative null-set avoidance

Conditioning at a partition boundary is on survival and the actual
current state. APOD is uniform from EVERY deterministic initial state
in the comparison region and for every remaining duration at most one.
It therefore applies to this conditional starting distribution without
an independence assumption. The first, possibly partial, interval is
handled in exactly the same way from the given deterministic start.

The contribution of piece j is bounded by omega(|E_j|), or by that
quantity times the probability that the piece is reached. Dropping
the latter factor only enlarges the bound. Summing at most N terms and
using monotonicity of omega proves N omega(|E|). The total elapsed time
is at most one, yielding the displayed capped modulus. The corrected
N+2 convention covers the optional time extensions. The resulting
modulus tends to zero for each fixed N, uniformly in all partition
locations; no minimal interval length enters.

For a jointly Lebesgue-null exceptional set, APOD gives zero conditional
joint occupation on each piece from each possible incoming state.
Integrating over that state and summing proves zero total occupation.
The switching times themselves have zero occupation. This uses only
the qualitative, per-cutoff joint absolute continuity actually proved
in APOD; no uniform joint density or terminal density is silently
substituted.

## Scaling and the classical source interface

A kinetic affine change acts monotonically and affinely on physical
time, so the restricted transformed interval meets at most N pieces.
Time reversal changes their order, not their count. On every piece
the nonzero affine phase vector is renormalized exactly as in APOD4;
its positive multiplier is absorbed by the logarithmic offset modulo
one. The common physical increment cutoff becomes delta/r on every
piece. Thus the entire cutoff family, not only the formal coefficient
class, remains of the stated form. Offset choices are fixed in advance
and are already uniform in the occupation theorem.

The symmetric small-increment formula bounds the generator error at
each base by

    C(d,sigma) Lambda ||D_v^2 G|| delta^(2-sigma).

Only the currently active piece occurs in this pointwise estimate.
Integrating it over the total physical time produces no factor N.
Switching-time values are immaterial to the a.e. inequality, and the
joint occupation result justifies its use in Dynkin comparison.

The actual-kernel nonnegative velocity-cutoff argument from AHP3
remains valid in every dimension: at comparison velocities G=g,
while L_k G<=L_k g; the test-dependent small-jump error is corrected
by adding a nonnegative linear time term. Essential source and solution
bounds are treated by the same clipping/Fubini/null-set-avoidance
argument. An extremal kernel that might destroy the phase structure is
never selected.

## The complete Holder implication and its limit

CB2's support argument applies to any actual pure-jump law with these
fixed stable bounds. Its finite-large-jump likelihood proof does not
require an independent additive baseline in physical time, so it is
valid across the custom piecewise clocks. PH confinement and landing
intensity bounds likewise use only these actual characteristics.
CB3–CB5 then use the actual Markov restart, nonnegative stopped
comparison and omega_N. Their measure-to-point and one-scale constants
may depend on N, as claimed. They do not require the receiving cylinder
to avoid a partition time.

NB2's clipping changes the source, not the coefficient. Its rescaled
cylinders still meet at most N pieces by the verified closure. Hence
one-scale oscillation iterates across switching times and gives the
stated interior Euclidean Holder bound, in the stated classical domain,
with structural constants allowed to depend on N. The inference is
not just a patching of estimates on the open time pieces.

APS5 is correctly labeled as a limitation of the available estimate.
For a hypothetical local power modulus m^beta with beta<1, summing
equal pieces gives N^(1-beta)m^beta. Similarly the density-layer
accounting can sum to order one when total receiving volume tends to
zero with N. These are failures of a bound to remain informative, not
lower bounds on actual occupation. The source explicitly retains this
distinction and makes no admissible counterexample claim.

No material gap remains in APS1–APS5 after the two precision repairs.
The fixed-N, one-affine-phase-on-each-piece restriction remains essential
to the scope of this reviewed result.
