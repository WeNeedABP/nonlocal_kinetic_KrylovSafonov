# Independent audit of the actual full-phase source-age entropy obstruction

Date: 2026-11-03. Auditor: `/root/intrinsic_pairing`.

Verdict: **NO_GAP_FOUND in the stated actual-law scope.** Candidate:
`root_actual_full_phase_age_entropy_obstruction.md`, frozen Git blob
`0c6d7de038886518ab9e996cc067f3a1bbba7e0f`.

This is an actual full-row countertest with a fixed smooth initial law
and a fixed finite broad source. It rules out an unrestricted structural
bound for fine PHASE age entropy. It does not rule out the whole-graph
RBE gate, prove unbounded spatial age entropy, or refute the backward
Holder target. Those distinctions are mathematically necessary.

## AEA1. Inherited invariant input and its finite-frequency quantifiers

I read CSI completely and inspected IM's interlacing/reset argument and
the exact IM2 construction of the sets. The selected shell coefficients
have disjoint increment supports, so every row lies between the same
lambda and Lambda. At each final N only finitely many frequencies are
chosen, possibly depending on N. No nested infinite-frequency process
or quantitative frequency-growth theorem is used.

IM's S_N is a nonconstant finite trigonometric polynomial: its distinct
nonzero cosine modes have nonzero coefficients. Therefore the boundary
of `{S_N>m_*/2}` is a finite set. Both Haar and the invariant law have
densities, so passing to its compact closure changes neither mass. Its
compact delta-neighborhoods decrease to that closure. This proves the
neighborhood choice AEO3 without a uniform lower bound on delta_N.

The uniform destination-reset rate is inherited exactly from the row
outside all selected shells. Coupling at the first reset, then using
the same future circle construction, gives the sup-event TV estimate
`exp(-gamma t)` from ANY initial circle law. The reset remainder need
not be even; the unchanged complete row is even. This is not a changed
physical process.

## AEA2. Compatible period and unchanged fixed source

Choose `ell_N=B/(pi M_N)` with integer M_N. Scaling both velocity state
and increment by ell_N preserves the full original stable constants;
the circle dynamics speed up by ell_N^(-sigma). M_N can be made large
enough for the desired mixing loss 1/N on the whole positive buffer.
This does not depend on the initial phase law.

The physical period is `2pi ell_N=2B/M_N`. Consequently a uniform mark
on [-B,B] covers exactly M_N full periods. Modulo that period its true
POSTvelocity is Haar for every incoming velocity. This is an exact
counting identity, not an approximation by a shrinking channel.

The same fixed source density j_B lies below K_N/4 for all N. Marking
it only splits existing events and keeps every original stable tail.
The reset representation used for mixing need not be marked disjointly
from this source: mixing is a property of the unchanged full process,
and the source analysis uses its separate genuine thinning.

## AEA3. Source chronology and the short-lag estimate

The source PREhistory and mark disintegration is the one audited in ACE:
constant rate times the original deterministic-time past law, followed
by the true source mark and its actual future. The post-circle state is
Haar after averaging that mark. It is not declared independent of its
future.

For each actual POSThistory, the pure-jump stable upper-row maximal
bound gives the probability of a real displacement greater than
ell_N delta_N during lag u by

    C u(ell_N delta_N)^(-sigma).

If this event fails and the terminal circle position is in F_N, the
source circle position lies in the delta_N-neighborhood of F_N. The
Haar postlaw and the uniform conditional maximal estimate thus give
AEO8. No terminal event is inserted into an old compensator.

The normalized exponential lag has density
`h^(-1)exp(-u/h)/m_(h,t)`. Its truncated first moment is at most h/m.
This proves AEO9. The selection order is lawful: first choose N, its
finite row, the compact neighborhood width and compatible period;
then choose h_N so small that both AEO10 inequalities hold. This can
also be done along a decreasing sequence. Neither the source nor the
original ellipticity constants change at this last step.

For all large N, the age mass factor m is at least 1-1/N. The recent
cohort probability of F_N is then at most (A+3)/N, whereas the ordinary
law assigns its complement mass at most (A'+1)/N. Both estimates are
uniform for t in the full retained positive-time strip.

## AEA4. Binary entropy and exact mass conversion

The age measure is absolutely continuous with respect to the original
phase law by its definition on the same paths. Normalizing its total
mass gives a genuine probability. For the same terminal velocity event
outside F_N, write its recent probability p and ordinary probability q.
Binary data processing yields

    KL(nu||mu)>=p log(1/q)-log 2.

Substituting the two probability estimates gives exactly AEO12. If q=0,
absolute continuity would force p=0, so this case cannot occur once the
lower bound for p is positive.

For `n=lambda_B m nu`, the centered entropy is exactly

    lambda_B m KL(nu||mu)
              +lambda_B[m log m-m+1].

Its final term is nonnegative. Multiplying the binary lower bound by
m>=1-1/N proves the asserted `lambda_B(1-o(1))log N-C lambda_B`
bound uniformly in time.

Every individual entropy is finite by the actual Poisson second moment
and conditional Jensen. The lower bound is a divergence along finite
admissible models and ages, not an infinite-minus-infinite expression.
The conversion to psi entropy costs only a fixed mass-dependent
constant. No relation between log N and log(1/h_N) has been shown or
claimed.

## AEA5. Smooth common start, literal phase law, and graph limitation

For each finite list, the small-jump evolution is an additive kinetic
translation and free transport. A fixed smooth initial phase density
therefore remains absolutely continuous. Each of the finitely many
larger proposals multiplies by a bounded acceptance/rejection function
and, on acceptance, translates velocity. Averaging the proposal
histories preserves phase absolute continuity. This is the actual real
kinetic law; the torus is used only to observe velocity modulo a period.

Since the row is position independent, its chosen interlacing future
depends on V0 and independent noises, not on X0 once V0 is fixed.
Conditional translation of X0 gives the stated uniform spatial-density
bound `integral sup_x f0(x,v)dv`. The concentrated event and entropy
separation are therefore vertical. The candidate correctly does not
deduce a spatial entropy lower bound from this density observation.

The ordinary phase density excludes support on a single velocity graph
over time-position. Thus the countertest does not meet the whole-graph
hypothesis which would identify the phase posterior age with the base
posterior age in RBE. It also carries no sharp-profile immutable-label
fidelity package and produces no classical backward counterexample.

## Audited sources

The new steps were reconstructed against IM
`invariant_measure_probe.md`, blob
`f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`, its exact Section 2 and IM2
statements; CSI
`alternative_common_start_phase_density_obstruction.md`, blob
`bea4f5ad4d49885a09fdae9fb51b3c94de65084d`; and corrected ACE
`root_physical_age_coarse_entropy_from_source_coupling.md`, blob
`09a30699710e351de160326ddc26c66e71ca1350`.

This receipt audits the compatible-period/source-age argument itself;
it does not relabel the older invariant-density audit as covering it.
