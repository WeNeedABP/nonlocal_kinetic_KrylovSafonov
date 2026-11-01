# Independent audit of the separate-factor whole-graph exclusion

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic`.
CANDIDATE_VERSION: `carrier_packing_separate_factor_graph_exclusion.md`,
Git blob `ed28231a25af5f824aa87954fc2a71ba8f3d6447`.
REVIEW_MODE: fresh reconstruction of every SFG1--7 interface, including
the deterministic exceptional sets, compensation, and representative issue.
VERDICT: NO_GAP_FOUND in the stated whole-graph class. No arbitrary
jointly Borel field or proper-carrier conclusion is inferred.

## Approximate continuity and fixed exceptional sets

Lusin's theorem applies to a Borel map from a bounded Euclidean interval
into a separable metric space. Completeness of the target is unnecessary:
the map already takes its values there, and the Lusin conclusion uses
only its metric topology. Taking compact continuity sets with complement
measure tending to zero gives a full-measure union. Almost every point
of each compact set is its density point, proving approximate continuity
of the original map there. Countable exhaustion gives fixed deterministic
Borel null supersets T0,N0. The one-sided bad fractions are at most
twice the corresponding symmetric fractions.

The velocity jump compensator, restricted to compact times and a fixed
finite annulus, has finite deterministic intensity. It gives zero count
at T0. The one-dimensional AC area formula gives
int 1_N0(X_t)|V_t|dt=0 pathwise. Replacing V by V_- costs only the
countable jump times. The integrand using X and V_- is predictable;
compensation therefore excludes annular jumps with X_tau in N0 and
|V_(tau-)|>c. Taking countably many rational c, annuli, and compact
intervals yields one probability-one set supporting all uses.

## The local path argument

At a jump with nonzero same-sign pre- and postvelocities, cadlag
regularity supplies two-sided velocity bounds with one common sign.
The absolutely continuous X is consequently strictly monotone and
bi-Lipschitz near the jump. Each image half interval has length
comparable to its time length; the inverse Lipschitz bound transfers
o(h) exceptional spatial length to o(h) exceptional time length.
Thus approximate continuity of B at X_tau passes to B(X_t) at tau.
Intersect its density-one neighborhoods with those for A, then use
continuity of Phi at the actual pair of factor values. The composed
field is approximately continuous at tau. Its a.e. equality to V on
the whole time neighborhood contradicts unequal cadlag one-sided
limits. The proof correctly uses the whole-graph hypothesis here.

Choosing a small finite annulus below min(c/2,R_*) forces every jump
from |V_-|>c to preserve sign. The preceding exclusion and lower
compensator bound imply zero occupation of |V|>c. Countable c and
cadlag right continuity then force V identically zero on interior
times, contradicted by the positive annular compensator. No evenness,
Markov property, or drift assumption entered this argument.

## Continuous temporal sections

Choose a Borel null set N1 containing all spatial points with a bad
temporal section on the compact time interval in question. Such a
null superset is licensed by the stated a.e. hypothesis. On its
complement the map x->b(.,x) takes values in the separable Banach space
C(I1). Its evaluations at dense countably many times are Borel, and
these generate the Borel sigma-field of C(I1); extension by zero on
N1 is therefore Borel. Joint evaluation (t,g)->g(t) is continuous.

The original representative need not equal this extension on N1.
The argument correctly avoids asserting global equality: at the
relevant nonzero-speed jump and surrounding nonzero-speed interval,
the AC area formula excludes N1 in the required occupation sense.
The same local whole-graph proof then applies. A statement merely
about a C_t L-infinity_x equivalence class would not suffice.

## The factorization boundary

For the diagonal indicator, continuity of Phi(A(t),.) gives a
neighborhood of B(t) containing no B(x) for x!=t. It also forces B
to be injective on the interval. Its image would be an uncountable
discrete subspace of a separable metric space, impossible because
that space is second countable: assign to each isolated image point
a distinct element of a countable topological base. This verifies
the claimed separation of function classes. Evaluation on L0 or L1
does not repair it, since point evaluation there is not continuous
and does not respect equivalence classes.

The final warning concerning a proper carrier is essential. Return
in probability under PCR/TGI does not supply the density-one
whole-neighborhood equality used at an individual jump, nor a rate
of factor variation small compared with its shrinking jump size.
