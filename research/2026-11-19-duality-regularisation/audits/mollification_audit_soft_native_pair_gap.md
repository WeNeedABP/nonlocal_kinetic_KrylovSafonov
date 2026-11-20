# Independent audit: logarithmic native pair gap at a fixed metric

Date: 19 November 2026 UTC. Reviewer: `/root/kinetic_mollification`.
Candidate read completely: `../notes/root_soft_native_envelope_pair_gap.md`,
Git blob `41136c02c99190b057d397bb0cfa26b599a7b54f`.
The complete native sum/difference argument C (`24a8a742...`) and static
metric v2 (`a580539...`) were already read/authored in this window and
their precise G1 premises were checked again against this candidate.
The complete current upper-reference source `f703ca48fd31206e10fc6d41f8283c43878b4954`
was read for the G7 interface.

## Verdict

**NO_GAP_FOUND in the stated fixed-Q native geometry and conditional
Laplace-gate scope.** No uniform-in-Q source or contact constant is
inferred, and the quantitative gate is not proved to be strict.

## Checks

1. With `H_Q=Q diag(I,(1+T^2)I)`, the sum of two penalties controls
   their original velocity difference and their original spatial
   difference after undoing Y=X+cV, uniformly for 0<=c<=T. For P/Q<=1,
   the kinetic distance is at most `C_T(P/Q)^(1/[2(1+sigma)])`.
   The exponent a in G2 is therefore correct; no actual/contact
   identification is made.

2. Under a putative sum below Hgap<M, both caps are inactive and
   nonnegativity gives P<Hgap. The guard then confines the ORIGINAL
   contacts, so the same compact version of G1 applies to them. It
   also confines the possible low output through its finite penalty;
   the claim over all outputs does not require a global unguarded
   barrier derivative bound.

3. Applying the same-point sum bound and the one-field difference
   bound gives G4, including its negative barrier/guard Lipschitz
   term. Replacing P by max(1,P) only in the distance estimate is
   safe and eliminates the singular logarithm at P=0. At fixed Q,
   that new quantity lies in a compact interval bounded away from
   zero. The alpha expansion is uniform on it. The term delta_j/alpha
   vanishes by taking j first at each fixed alpha.

4. The elementary inequality `P-a log(max(1,P))>=0` holds for all
   P>=0 because 0<a<1. The classical/alpha error of one and the
   geometric derivative error of one account for the two units in
   C0. Taking C0 strictly larger gives the advertised contradiction,
   including arbitrarily close contacts if exact attainment is not
   used. Compact-uniform original inputs give the stated time
   uniformity.

5. G5 is the same exact original cross estimate at two contacts.
   Exponentiation gives G6 after the prescribed limits for each
   fixed positive distance. The candidate expressly does not use
   a logarithmic expansion uniform as that distance tends to zero.
   This is a two-field cross-product relation, not individual
   regularity.

6. Given G3, the pointwise inequality
   `exp(-kappa W0)+exp(-kappa W1)<=1+exp(-kappa Hgap)` is correct.
   Splitting the two constant reference endpoint measures by their
   common submeasure gives G7 with exactly the factor b. No
   Doob-transformed laws are identified, and forward entropy is
   not used as an inverse-density comparison.

## Remaining boundary

The original source and stable curvature debit still enter A_i.
The fixed-metric gap grows logarithmically in Q, while the displayed
coarse source debit grows like `T(kappa Q)^(sigma/2)`. The candidate
records this issue rather than declaring an admissible parameter
choice. The exact target remains open.
