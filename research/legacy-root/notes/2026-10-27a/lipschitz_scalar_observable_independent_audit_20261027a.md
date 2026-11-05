# Independent audit of scalar-observable partition exclusion

Date: 2026-10-27. Auditor: `/root/physical_winners`.
Candidate: `lipschitz_scalar_observable_partition_exclusion_20261027a.md`.
Frozen candidate Git blob: `38a6535ba63cce642582360fe48ff00d06b61eed`.
Verdict: NO_GAP_FOUND in the stated proper-class scope.

Provenance: the auditor authored the earlier scalar-primitive TPE mechanism
and FGR, and discussed the scalar-observable extension with the candidate
author. This is a complete mathematical reconstruction with shared-context
provenance, not a claim of blind independence. The new conditional waypoint
argument and its chronological rare-event accounting were checked in full.

## A1. Exact statement and finite change of law

The candidate excludes an immutable nontrivial binary label of the form
b(Phi(t,X_t)), with b arbitrary Borel and Phi deterministic locally Lipschitz
on interior spacetime. It does not assume that a general Borel chi admits
this factorization. FGR supplies an equivalent law with fixed finite-rate
Gaussian resets, and equivalence preserves the exact dt-almost-everywhere
identity and both initial label masses. No alpha-small expectation is
transferred through an unbounded likelihood.

## A2. Reconstructed one-waypoint probability

Given a compact phase starting set at time s, the bounded conditional
no-reset density exp(qr)1_{no reset} removes the finite reset component and
leaves precisely the predictable original even K-component. Its uniform
stable maximal estimate supplies a compact pre-reset state with conditional
probability at least 3/4 through a sufficiently short initial interval.
First-reset compensation gives the factor (3/4)(1-exp(-qepsilon)); it is not
obtained by subtracting an unconditioned bad-event probability from a rare
reset event.

The targeted receiving velocity center (x_*-X_tau)/(s+h-tau) lies in a fixed
compact set, since tau-s<epsilon<h/2 and the pre-reset position is compact.
A fixed nondegenerate Gaussian assigns a uniformly positive probability to
the prescribed ball of radius eta/(4h) around every such center. This
probability may be tiny but is never discarded.

Only after this mark is chosen does the proof use the conditional future
maximal estimate. Its error is C Lambda h(eta/(4h))^(-sigma), independent of
the initial velocity and the entire allowed past. Adding the further-reset
probability qh gives an error below 1/2 for small h. Both bounds remain valid
when K depends on past resets; the proof uses a union bound and makes no
future-independence assumption. Conditional success therefore retains half
of the rare Gaussian mark probability. The two spatial errors are each at
most eta/4, and the final velocity stays in a finite deterministic box.
This verifies LSO2.1 with a strictly positive history-uniform constant.

## A3. Two-step steering and scalar chain rule

The final velocity bound is necessary for the second waypoint application;
it is present. Both label populations possess positive mass in one compact
phase box at any selected interior starting time by conservativity and
positive label masses. The first and second target visits are then obtained
chronologically, at the same two deterministic times for both populations.
Their paths need not coincide. All time intervals can be chosen inside the
open region where the scalar endpoint inequalities hold.

On any compact interior time interval the actual position path is Lipschitz
because its cadlag velocity is bounded. Local Lipschitz regularity of Phi
therefore makes y(t)=Phi(t,X_t) absolutely continuous. The primitive
H_i'=1_{b!=i} is Lipschitz. The AC chain rule is valid with this derivative
representative: the scalar path derivative is zero almost everywhere on
the inverse image of the null set of nondifferentiability of H_i. Since the
label identity holds for almost every time, H_i(y(t)) is constant along an
entire interior path interval. Endpoints need not belong to the original
full-measure set of good times; continuity of this composition supplies
those endpoint values automatically.

## A4. The contradiction and its limits

If Phi has a nonconstant spatial slice at one interior time, continuity
supplies two fixed balls and one common time window where its values lie
strictly below l and above u. Both labels can visit these balls in order.
The two pathwise primitive statements imply respectively that {b=1} and
{b=0} have zero Lebesgue measure in [l,u], contradicting u>l. If every slice
is spatially constant, the supposed random label is deterministic at almost
every time, which contradicts its two positive masses by Fubini.

No density of the actual phase or spatial law enters. No weak convergence,
scheduled crossing jump, continuous spatial winner selector, or bounded
variation of the general LSP partition is introduced. The result is a
proper-class exclusion, complementary to the BV affine-frame theorem; it
does not settle the unrestricted Borel partition or the original target.
