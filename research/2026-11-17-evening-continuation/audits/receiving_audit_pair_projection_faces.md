# Independent audit of pair projection and receiver covariance faces

Date: 2026-11-17 UTC. Reviewer: /root/receiving_exit.

CANDIDATE_VERSION:
research/2026-11-17-evening-continuation/notes/material_pair_projection_and_true_receiver_covariance_faces.md,
PPC28 version 2, blob 2ce04819c04e7dab2f83db2c6bf3e5ba58100f9c.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
A separate worker read the complete PPC candidate, the complete PTC
source and its matching audit, the complete PAV source and matching
audit, and the complete GLG source. It reconstructed the pair
characteristics, focal operational-clock application, receiver product
estimate and Gaussian covariance faces. During review it identified
the v1 ground-transfer scope error and proposed the all-age
concentration extension; the author supplied the corrected v2.
This collaboration is disclosed. This is written scrutiny, not formal
verification or an independent re-proof of all historical ancestors.

VERDICT: NO_GAP_FOUND in PPC28 v2 at its stated auxiliary scopes.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked: original independent pair law; conditional initial records;
all physical marks; initial-color versus survival normalization;
fixed-age and bounded ordinary-time-average projection bounds;
PAV's same-physical-time difference process; actual Gaussian natural
law domination; arbitrary true receiving measures with time atoms
and overshoots; deterministic rotating covariance eigendirections;
normalized Gaussian faces and their first/higher fixed normalized
derivatives; initial-color density and Brier refinement PPC20--21.
Not checked or claimed: a new PTC proof from its remote FCR ancestor,
natural-law existence, a phase density, a receiving posterior denominator,
a correlated receiver/ordinary replacement, a general random
phase-dependent covariance, covariance-current closure, or the target.

## 1. A material v1 transfer error was repaired

Version 1 said that GLG one-sided domination transfers PPC4--PPC8.
This included PPC7's total-variation translation/Besov modulus, which
does not follow. A uniformly bounded density multiplier of a smooth
measure may oscillate on arbitrarily small scales; uniform domination
alone supplies no uniform power translation rate. For example,
alternating interval indicators with cell width tending to zero are
all dominated by Lebesgue measure on one fixed compact interval,
while translations by one cell width have order-one L1 difference.

The earliest invalid implication was therefore in Section 4's
transfer sentence, not in the original-law PAV theorem or GLG's
likelihood bound. The valid survivors are the positive small-ball,
negative-moment and interval estimates, and the Lp density consequence:
m^g<=C rho^o dy implies rho^g<=C rho^o almost everywhere.
Version 2 says exactly this and explicitly excludes the unsupported
Besov/strong-L1 transfer. No affected conclusion is still used.

## 2. Pair characteristics and PTC scope

Independence of the full path laws, conditional on an admitted
INITIAL common record, ensures no simultaneous physical jumps.
Each deterministic time has zero jump probability because the
jump compensator is dt-absolutely continuous. Conditional on the
countable jump set of one path, independence proves that the other
has no jump at any of those times. This does not treat all small
marks as one finite-rate process.

The difference velocity consequently has jump multiplier
q^0(w)+q^1(-w). It is predictable in the product filtration, even,
and lies between 2lambda and 2Lambda. The drift remains zero under
the same symmetric truncation, and the difference position has
derivative equal to that difference velocity. Thus PTC genuinely
applies to this actual full-row difference process.

PTC5's focal observable has differential
d[a.X_s+(b+(t-s)a).V_s]=[b+(t-s)a].dV_s exactly.
Projection produces stable scalar bounds times |b+(t-s)a|^sigma,
and the deterministic clock has no mass at its possible single zero.
The lower clock bound for unit (a,b), t in [h_*,H], follows from
compactness and positivity. There is no density or moment premise.
PPC4 and its negative-moment consequence PPC5 therefore have the
stated uniform scope.

An arbitrary retained survival restriction is paid by domination
WITHOUT normalization. Conditioning it costs its mass. In contrast,
conditioning on a genuine initial immutable color preserves the
martingale/compensator identities: multiply them by that F_0 event
before taking expectations. Thus PTC may be applied directly to
the normalized initial-color law with unchanged structural bounds.
This is a separate valid argument, and does not justify future
selection. A conditional pair-color event can likewise be handled
in its initial fibers, or by positive mixing of them.

## 3. The added all-age consequence is valid and properly limited

PPC5a follows by positive homogeneous norm equivalence:

    int_0^1|B+u A|^sigma du >= c (|A|^2+|B|^2)^(sigma/2).

Its left side has no zero on the unit sphere. Taking A=ta, B=b,
then using t<=H and |a|^2+|b|^2=1, gives a structural multiple of
t^(1+sigma) for the focal clock.

Shrinking the PTC exponent to beta_bar with
beta_bar(1+sigma)/sigma<1 makes the deterministic-time bound
C r^beta_bar t^(-kappa) integrable against bounded dt weights.
This proves PPC5b without a time derivative or initial moment.
The uniformity in directions and centers is established BEFORE
integrating, so a deterministic time-varying direction or center
is allowed. Arbitrary receiving age measures still carry the
explicit age^(-kappa) cost; the note does not erase it.

## 4. Same-time PAV and the true Gaussian change of law

PPC6 applies PAV to the actual difference process and the single
common physical time. Its initial moment follows from the
stated initial moments of the two velocities, and it stops at
the minimum of their actual stops. The endpoint is the true
difference endpoint, including every relevant overshoot. The
PAV assumptions require the complete row, which PPC3 retains.

The interval estimate PPC8 follows from the off-resonant BV
density: a finite L1 BV function on the line has essential
supremum at most its total variation, since its limits at both
ends are zero. The omitted nonnegative slab has the stated
small mass. Optimizing gives the displayed power without an
endpoint embedding claim.

GLG12 with the actual product receiver g^2/Z2 gives the literal
same-path density g(V_t)/A exp(-int H). The Gaussian ground has
H>=-C_g, so this density is bounded above on a fixed horizon.
The product-start change preserves the incoming initial record
because its fresh receiving velocity is kept mixed. Applying
the two independent density bounds gives the square constant.
Only positive tests and Lp domination transfer, as corrected.
The original law here exists by GLG's actual-law change; no
separate Markov selection or natural-law existence is inferred.

## 5. Arbitrary true receivers and normalization

For each literal receiver (t,z), PPC11 may be used with center
ell.z against the separate ordinary measure mu_t. The constants
are uniform at EVERY deterministic admitted time. Integrating
the positive inequality against R(dt,dz) therefore allows atoms
in t and any true receiving overshoot. This proves PPC13.
Layer cake then proves PPC14, with R(total) retained.

The displayed product R(dt,dz) mu_t(dz') is essential.
A correlated same-path ordinary state is not silently turned
into an independent copy. Nor is an ordinary posterior denominator,
a receiving refit square, or the mass of a conditioned rare
surviving component paid by this argument.

## 6. Rotating covariance faces and the exact determinant factor

At any deterministic positive definite C, choose a unit eigenvector
for lambda_min(C)=epsilon^2. Then

    d^T C^(-1)d/8 >= |e.d|^2/(8epsilon^2).

The small-ball estimate is uniform over ALL unit directions, so
choosing this direction after the law and covariance have been
specified is valid. Dyadic annuli give PPC16; polynomial Gaussian
weights are absorbed by a constant times exp(-Q/2), yielding PPC17.

This permits deterministic covariance families with rotating
eigendirections and any rank of collapse. It does not by itself
permit selecting C as a function of the same sampled phase
difference or the same observation without a conditional
small-ball estimate. Independent revealed parameters may be
integrated only with the appropriate unchanged conditional
law and constants.

Differentiating exp(-d^T C^(-1)d/8) gives the positive expression
in PPC18. If ||C^(-1/2) H C^(-1/2)||<=1, its absolute derivative
is bounded by Q exp(-Q). The preceding polynomial bound pays it.
On a compact covariance neighborhood, bounded polynomial-Gaussian
majorants justify differentiation against any finite difference
measure. Repeated fixed normalized derivatives have the same form.

The Gaussian convolution constant in PPC19 is exact for covariance
2C. Hence the result concerns the determinant-normalized pair
overlap U, not the raw collision density. The determinant
derivative contributes its stated dimensional clock, and is
correctly retained as an unresolved current term.

Finally, initial-color conditioning supplies normalized one-color
slab estimates with constants independent of pi_i. Dropping all
but the minimum-eigenvalue direction in the Gaussian exponent
therefore gives PPC20 with the literal factor pi_i. The pointwise
bound for P=P_0+P_1 yields

    int P_0P_1 <= ||P||_infinity B,

which combined with the exact determinant prefactor proves PPC21.
This is an upper boundary comparison; it gives no lower comparison
of U with the color ambiguity and no contradiction by itself.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The independent receiving product is bounded by applying a
fixed-time, center-uniform scalar slab estimate BEFORE integrating
against the arbitrary true receiver measure. This order is what
permits time atoms and overshoots without asserting a theorem
at the receiver's random exit time. The natural-law domination
is separately restricted to positive tests and Lp bounds.

SOURCE_AND_HYPOTHESIS_CHECKS:
- PTC source b2e48bd3e2adf15c23fc469d1f9b6860b004ccca;
  matching audit e186a2682c2534d91c2c9efce5d7206a1a6d5408.
- PAV source 8d61813e51b9604f6cf0a98c1229359ad5436f00;
  matching audit 5b54b1aaa30dd2ab148c5cb643dfee8bf50b6595.
- GLG source 6b1c9bd46e05b4bc651b473158e90b86c73b57b8.
All were read at these actual local blob hashes. PTC and PAV's
inherited theorem assumptions were checked at the present use
points; their full older ancestry is not certified by this audit.

ISSUES:
The v1 ground-transfer error is repaired in the frozen v2.
No further material gap was found at the stated auxiliary scope.
The exact unrestricted target remains unresolved.
