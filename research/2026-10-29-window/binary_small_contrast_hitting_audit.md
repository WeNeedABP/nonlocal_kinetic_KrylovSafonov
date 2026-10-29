# Audit of arbitrarily small contrast in the singular hitting construction

Date: 2026-10-29. Reviewer: /root/binary_current.
Verdict: **NO_GAP_FOUND in SCT1--2.**

Candidate read completely:
`root_singular_hitting_arbitrarily_small_contrast.md`,
`3741bf4042f605e74995e5ef2ea85bf9ac47bbff`.

The full SHT composition was independently reconstructed in
`binary_singular_hitting_composition_audit.md`,
`177faa1f35b1f370906d89cee536399eb4ecc651`, keyed to SHT
`02030a9e2c5e1eeaa7c97be22e67663623513bd3`.

For the coexistence statement, the complete inherited sources were read:

- `../../small_contrast_holder.md`,
  `7aef75dccbcd68275be69ba320bcf6bf25f04c4b`;
- `../2026-10-28-continuation/coupling_small_contrast_exact_holder.md`,
  `0f53e5ae1f3c7eb9cde60b778873d485fc5065d1`.

## The prescribed interval is respected globally

With A=(lambda+Lambda)/2 and e0=(Lambda-lambda)/(Lambda+lambda),
the prescribed bounds are exactly A(1-e0) and A(1+e0).
Choose 0<eta<min(1/4,e0/3). A sufficiently narrow positive velocity
interval about v0 has v^3/v0^3 in [1-eta,1+eta]. Smoothly interpolating
v^3 to the constant v0^3 inside that interval constructs the stated
global g, with equality to v^3 on a smaller neighborhood of the live
cone. The perturbation cutoff chi can be supported inside the same
positive interval. Thus there is no incompatibility between the smooth
global extension, the exact live inverse-clock row, and the global
small-contrast bounds.

Set a0=A/v0^3 and epsilon=eta a0. SHT's averaged two transformed shell
terms have total amplitude at most one, so the full physical row lies
between A(1-eta)^2 and A(1+eta)^2. Since eta<=1,

    (1-eta)^2>=1-3eta>1-e0,
    (1+eta)^2<=1+3eta<1+e0.

This is the asserted strict inclusion inside [lambda,Lambda], including
all base states and every receiving mark, not merely the live cone.

## Small positive contrast does not invalidate the carrier module

For every epsilon>0, SEC's one-band cosine bias remains strictly
positive: its defining integral has a positive smooth shell symbol on
all nonzero frequencies. Smaller epsilon may require more microscopic
cycles and a larger fixed odd scale gap to isolate that bias. Neither
construction imposes an upper bound on those choices.

The reciprocal cone can be arbitrarily narrow while retaining a fixed
positive width in the one chosen example. Choosing the clock horizon
shorter pays its survival estimate. The first shell can then be made
arbitrarily fine, independently of that horizon, to pay HME's quadratic
likelihood cost. The clock definition focuses at the chosen horizon for
every such first shell. These sequential parameter choices are compatible.
The smooth initial product densities retain positive support widths;
they need not have bounds uniform over a sequence of contrast intervals.

## Coexistence uses an inherited classical theorem, not a trace theorem

SH1--SH6 explicitly allow arbitrary measurable base, angular and radial
dependence once the multiplier interval has sufficiently small relative
contrast. They prove the complete target-shaped classical Euclidean
Holder estimate with its original essential norms and exterior convention.
The second inherited source independently reconciles that theorem with
the sharp-family reduction; it does not enlarge the regime.

Choose e0 below the SH threshold at d=1,sigma=1. The constructed SAME
global Borel row falls into that regime. Therefore its bounded classical
solutions enjoy the inherited estimate while an actual martingale law
for the row has the SHT singular nonatomic hitting component. No
classical solution is constructed from that hitting distribution, and
the regularity theorem does not assert absolute continuity of every
actual stopping-time trace.

The exact zero-contrast case is excluded, as required by the positive
digit bias. The result concerns one fixed spatial line, not another
independent actual stable population. It supplies no sharp nearbinary
field or segregated original two-tag family. SCT preserves all these
scope restrictions. It validly rules out a universal single-curve
trace-AC requirement even within a regime where the PDE target is
already known to hold.
