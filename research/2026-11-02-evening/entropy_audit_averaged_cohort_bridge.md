# Independent audit of the sliding-slab cohort identities

Date: 2026-11-03. Auditor: `/root/entropy_gate`.

Source: `copy_averaged_cohort_bridge_and_true_faces.md`, frozen blob
`10a9c5a237c4c635cfd3d107ad4f0dfa8e8b2c04` (ACB1--4).
Result: **NO_GAP_FOUND** in the stated scope.

I read the complete note and reconstructed both the probability and
phase-equation calculations. PCT's exact density and true faces were
independently audited in `entropy_audit_terminal_pure_source_cohort.md`,
blob `cc5781562df848da8e017289e790999532b3bf17`.

## Fidelity calculation

At each start s the PCT terminal likelihood is the nonnegative,
terminal-measurable source sum. Multiplying the optional inequality
for the ORIGINAL nonnegative submartingale by this likelihood is
legal. Tonelli then gives the displayed deterministic edge weight.
Its complete-start value is exactly exp(ell)-1, and truncating either
outer time edge only decreases it. Thus the inverse-h factor is
indeed absent from the averaged estimate, while the actual terminal
error remains multiplied by the ORIGINAL Poisson source count.

The count/error product estimate uses no false independence:
on N<=k it is bounded by k E R, and on N>k by the Poisson count tail.
The identity E[N 1_(N>k)]=m P(Poisson(m)>=k) and a Chernoff choice
k of order log(1/epsilon)/loglog(1/epsilon) yield the stated bound.
The cautions about clipped errors and capped source restrictions are
necessary and correctly retained.

## Population and true terminal-face calculation

Integrating the distinguished-source kernel over starts gives
exp(ell-age/h)-1, which vanishes at age ell h. Its birth value is
exp(ell)-1 and its interior derivative is
-c exp(ell-age/h). Consequently the pathwise weighted population
has exactly the phase source in ACB5; there is no extra delayed atom
from the cutoff because that kernel is zero at its cutoff age.

The alternative moving-boundary calculation gives the same signs:
the incoming initial slab contributes M mu, the exiting slab
contributes -exp(ell) N_cut, and the integrated interior negative
old-law term is -lambda_A(exp(ell)-1)mu. The first and third cancel.
The pure-recent terminal face remains, as asserted.

The background coefficient d_h is nonnegative. Direct expectation of
the displayed source sum gives total mass M ell h, which agrees with
averaging the individual conservative populations. Equality of the
GLOBAL source and terminal masses does not imply equality of their
local base or momentum projections. Hence no local conservative
moment equation or convex raw hinge follows for the averaged
population. Normalizing by ell h restores the explicit source scale
of order 1/h rather than eliminating it.

The note therefore gives a valid integrated fidelity improvement and
an exact remaining face. It does not provide a current-sign theorem,
an averaged chart theorem, or a source-history subcurrent lift.
