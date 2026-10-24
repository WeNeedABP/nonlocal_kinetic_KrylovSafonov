# Audit of the radial microbit relay obstructions

## CANDIDATE_VERSION

Complete `radial_relay_probe.md`, RRP1–RRP4, final Git blob
`c6d2ee13d55044886d25bfdcab9746a19d971b17`.
The original whole-proof review used frozen blob
`8873771f738117337405addaf6b68553c6f6b0e0`. During review the
author replaced one conditional-product sentence by an explicit real
signed Fourier-bias hypothesis and its product calculation. The new
passage was read and reconstructed. Reversing only that passage
reproduced the original blob exactly, verifying no other source change.

Load-bearing frozen dependencies:

| Source | Git blob |
|---|---|
| `scalar_coupling_probe.md` | `45292c4a2feb92d0188446803beb88193493c48b` |
| `terminal_affine_barrier.md` | `6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9` |

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written review by `/root/profile_reviewer`, 2026-10-24.
The reviewer read all RRP1–RRP4 and reread complete SCP1–SCP6.
The reviewer previously reviewed SCP and the complete TAB theorem,
including a fresh reconstruction of its scalar barrier, and checked
the unchanged hashes here. Every RRP estimate and limitation was
reconstructed, not only the two selected mechanisms. The author is
`/root/counterexample_probe`; root requested a whole review and
supplied no new proof, while the author identified the proposed
mechanisms. The reviewer has extensive repository context. This
is not a blinded review, formal verification, or expert certification.

A child reviewer read complete RRP and SCP and separately checked
the TAB interfaces and all RRP calculations, reporting NO_GAP_FOUND
for the original frozen source with the same signed-bias scope
clarification. Its full reconstruction was received before the final
report. The main reviewer subsequently verified the author's sole
precision edit. The child inherited repository/task context and was
informed of the clarification; no blinded review is claimed.

## SCOPE_CHECKED_AND_NOT_CHECKED

RRP1 is a one-dimensional, common, position-independent velocity
read-stage result for the actual full stable baseline plus finite
residual construction. The write stage may have full position
dependence and may differ for the two labels. The read decoder
uses terminal velocity only. Equal-prior decoding errors and the
write/read clock comparison are checked in exactly this setting.

RRP2 is a one-dimensional stopped-occupation cancellation estimate
for the full actual kinetic coefficient class, on a fixed bounded
phase-space rectangle and a physical time window of length at most
one. Its chirp coefficients have the displayed C2 bounds and a
strict positive lower bound on |a|. Constants are uniform over
the microscopic actual-process cutoff, coefficient complexity,
frequency, and initial points in the comparison rectangle.

RRP3 concerns normalized stopped occupation with a positive lower
mass bound on the fixed middle subinterval. Its conclusion is a
Haar sum-angle marginal for every weak phase-law limit, and the
specific Fourier-bias incompatibilities stated there. The constants
may depend on the fixed T and theta through the chirp's C2 norm.
No uniform T-to-zero claim is made.

Not checked or claimed: position-dependent read-stage latch
contraction, history-dependent or spatial decoders, a bound on all
phase-array information, exclusion of arbitrary correlated relays,
construction of a rough limiting process, or resolution of the
full projected-occupation or Hölder target.

## VERDICT

**NO_GAP_FOUND** in complete RRP1–RRP4 with the stated scopes.

## ISSUES

No unresolved material gap found. Two scope details matter:

1. Moment orders in RRP1.4 are positive orders `0<gamma<sigma`.
   The application uses SCP's fixed `0<gamma<min(1,sigma)`.
2. The original common-bit wording “same magnitude and sign” was
   clarified during review. The final source explicitly assumes
   conditional independence given a balanced bit B and real
   conditional coefficients equal to `B r_n`, with `|r_n|>=r_*>0`.
   Their mixed coefficient is `r_n^2`. Equal complex magnitudes
   alone would not suffice and are explicitly excluded in the final
   source. No general conditional-product or decoder prohibition is
   inferred.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. Common velocity semigroup, arbitrary input laws, and decoding

SCP applies because the read coefficient is the same Borel function
of time, velocity, and increment for both inputs, with an even finite
residual above the physical cutoff. Its reset/doubling coupling has
exact marginal rates, is nonexplosive between the finite residual
proposal times, and remains coalesced after meeting. The stopped
small-power cost gives the uniform meeting tail in SCP1.2. Hence
the total variation convention `sup_A |mu(A)-nu(A)|` yields
RRP1.1 with no extra factor two: coupling disagreement probability
already bounds this version of total variation.

For any coupling pi of two initial velocity laws and any Borel A,

`|integral [P(v,A)-P(v',A)]d pi|
 <= integral min{1,C|v-v'|^gamma t^(-gamma/sigma)}d pi`.

Taking the supremum over A gives RRP1.2 and its truncation by one.
This argument only uses the Borel transition kernel and avoids any
additional measurable selection of pairwise optimal couplings.
Arbitrary spatial correlations in the written law do not affect
this step because the read velocity evolution is closed and
position-independent.

Equal cell masses permit coupling the two restrictions within each
cell; their distance is at most rho, so the total gamma-cost is at
most `rho^gamma`. This proves RRP1.3 independent of the number or
complexity of microbits. Taking `t=A rho^sigma` with a sufficiently
large structural A makes total variation at most one half. With
equal prior probabilities, the optimal binary terminal-velocity
error is `(1-TV)/2`, hence at least one quarter. Every such decoder,
including a randomized one, obeys this lower bound.

### 2. Arbitrary writing has a cutoff-uniform positive moment bound

For a fixed excursion level R, proposals larger than R occur with
probability at most `C tau_w R^(-sigma)`. On their absence, the
velocity increment is its compensated jump martingale with jumps
of size at most R. Its expected quadratic variation is at most
`C tau_w R^(2-sigma)`. The truncated compensation has no drift,
because the actual increment coefficient is even at every state.
Doob's inequality therefore gives

`P(sup |V_t-V_s|>R) <= min{1,C tau_w R^(-sigma)}`.

Integrating this tail against `gamma R^(gamma-1)dR`, split at
`R~tau_w^(1/sigma)`, proves the moment bound for every positive
gamma<sigma. The constant can depend on that gamma, and is uniform
in the actual microscopic cutoff and arbitrary position dependence.
The argument needs no first velocity moment.

For the chosen gamma<1, subadditivity gives
`|v-v'|^gamma<=|v-v_0|^gamma+|v'-v_0|^gamma`.
An independent coupling of the two written laws through their common
deterministic initial velocity therefore costs at most
`C tau_w^(gamma/sigma)`. Applying the common read semigroup yields
RRP1.5. A classification advantage bounded away from zero consequently
requires a write/read clock ratio bounded away from zero in this
architecture. No such statement is made for spatial or history-based
readouts or for different read kernels.

### 3. Resonance is an admissible affine velocity graph

For `psi=a(t)x+c(t)`, its transport derivative is
`D=a(t)v+a'(t)x+c'(t)`. Since |a|>=a_*, the event
`|D|<=2delta` is contained in an affine velocity-graph slab of
width `2delta/a_*`, with deterministic slope `-a'/a` and
intercept `-c'/a`. The closed boundary can be handled by a
slightly larger open slab or a decreasing-radius limit.

TAB5.3 is uniform in these slopes and centers. Apply its killed
version at each positive elapsed time, then integrate as in the
velocity-graph occupation estimate. With alpha<1 and T<=1 this
gives `C delta^(sigma alpha)`. The time-dependent coefficients
of the graph are not differentiated in this application. The
exponent is exactly `kappa=sigma alpha`.

### 4. Corrector, scaling, and stopped Dynkin including overshoots

The fixed smooth cutoff makes `b_1(y)=chi(y)/y`, extended by
zero near zero, smooth and bounded with bounded first and second
derivatives. Its rescaling satisfies
`b_delta=delta^(-1)b_1(./delta)` and the three derivative
bounds in the source.

For `F=e^(in psi)b_delta(D)/(in)`, transport differentiation
gives exactly

`T F=e^(in psi)chi(D/delta)
 +(e^(in psi)/(in)) b_delta'(D)
       [a''x+2a'v+c'']`.

The factor 2 in front of a'v comes from both the time derivative
of a(t)v and transport of a'(t)x. The bracket is bounded before
exit, so its integrated contribution is at most
`C n^(-1)delta^(-2)`.

The oscillatory factor is independent of velocity. In the collision
term, D changes by a(t)w. Centered differences therefore reduce
the absolute collision integral to that of b_1 after the change
of variable `z=a(t)w/delta`. Its factor is
`|a(t)|^sigma delta^(-1-sigma)/n`. The fixed b_1 integral
is uniformly finite using its bounded Hessian at small increments
and boundedness at large increments. This proves RRP2.4 without
any derivative of the coefficient or any Markov closure for psi.

The endpoint values of F, including a velocity exit overshoot,
are bounded globally by `C/(n delta)`. Apply the real and
imaginary stopped Dynkin formulas. The transport remainder is
integrated only before exit, where its bracket is bounded; local
stopping can be removed for the actual finite-remainder process.
No overshoot value is replaced by a pre-exit bound. The resulting
estimate is

`C n^(-1)[delta^(-1)+delta^(-2)+delta^(-1-sigma)]`.

For delta<=1 it is at most `C n^(-1)delta^(-m)`, with
`m=max{2,1+sigma}` exactly as stated. The missing part of the
cutoff lies in `|D|<=2delta` and is paid by the resonance
estimate. Choosing `delta=n^(-1/(kappa+m))` balances both
errors and proves the claimed exponent `eta=kappa/(kappa+m)`.
This delta is a corrector/resonance parameter; it is distinct
from the actual kernel's microscopic cutoff, over which the
bound is uniform.

### 5. Focus algebra, normalization, and exact weak-limit consequence

The two proposed phases have velocity coefficients -nt and +nt.
Adding them cancels velocity and gives exactly
`n T X/(T-t)`. On the fixed middle interval, the coefficient
`a(t)=T/(T-t)` is bounded away from zero and has finite C2
norm; its derivative bounds depend on the fixed T and theta.

At the left endpoint, condition on the past and survival. On
survival the state is in the comparison rectangle. The actual
future construction and the uniform bounds allow RRP2 from that
state with a deterministic time translation. Paths already killed
contribute zero. Thus the unnormalized Fourier occupation is at
most `C (|k|n)^(-eta)` for each fixed nonzero integer k, using
complex conjugation for negative k. Division by occupation mass
at least m_0 gives RRP3.2. No positive lower bound on each
path's individual occupation time is needed.

The phase-angle laws live on the compact two-torus. Along any
weakly convergent subsequence, all continuous characters
`exp(ik(theta_1+theta_2))` have limit zero for k nonzero.
The sum-angle pushforward therefore has exactly the Fourier
coefficients of normalized Haar measure, which characterizes it.

For a product law, the first sum coefficient is the product of
the two first marginal coefficients. A product bounded away from
zero is incompatible with the estimate. Non-Haar marginals whose
nonzero Fourier modes do not overlap are not excluded merely
by this first-coefficient example.

For a conditional product given a balanced bit b, the coefficient
is `1/2 (a_+ b_+ + a_- b_-)`, where a and b here denote the
two conditional first Fourier coefficients. Aligned real signed
biases with nonzero magnitude make the products positive; for
example `a_l=b_l=l r` for labels l=+1,-1 gives r squared.
The final source states this signed-bias case explicitly, allowing
real r_n with magnitude bounded below. Equal magnitudes of
arbitrary complex coefficients alone could permit cancellation
between the two bit values and would not justify the conclusion.

### 6. No all-relay or all-decoder inference

Haar sum-angle does not imply independence or loss of all information
in the pair, much less in larger correlated phase arrays. Weak
convergence against continuous torus characters does not control
arbitrary varying measurable decoders. RRP4 explicitly preserves
both limitations. RRP1 gives an all-terminal-velocity-decoder
statement only in its common position-independent read architecture.
VRS's different-kernel comparison does not violate that assumption,
and no common full-kinetic-state kernel is substituted into SCP.

## SOURCE_AND_HYPOTHESIS_CHECKS

The complete scalar source was reread, including exact marginal
rates, finite-cutoff nonexplosion, stopped cost estimates, and the
semigroup implication. The complete TAB source and its scalar
barrier were reviewed immediately beforehand; its current audit is
`terminal_affine_barrier_audit.md`, blob
`529d2f51b0a15b689ec3491a262a765b19c80666`.
No external result or unproved receiving-density theorem is used.
The original unrestricted target remains open.
