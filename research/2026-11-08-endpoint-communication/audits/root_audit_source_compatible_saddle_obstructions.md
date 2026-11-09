# Independent audit: stationary and transport-aligned saddle obstructions

Date: 2026-11-09 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the fixed-tuple method obstructions SCC and TAS.**

Frozen sources:

- `notes/source_compatible_saddle_curvature_calibration.md` (SCC), Git blob `66e8758d03a4442b815fed069db318a53efeaa0f`.
- `notes/transport_aligned_saddle_fan_curvature_obstruction.md` (TAS), Git blob `48975e8b05bb4e0d80439146d27d3e27dba9b5bb`.
- TAS's prior label-only version is preserved at `notes/versions/transport_aligned_saddle_fan_curvature_obstruction.55099a5c4497.md`, blob `55099a5c449742f9193ede71bbe86b6947a2bdd7`. The old abbreviation collided with the inherited sign-controlled TSC law; no such identification is intended.

Both complete sources were read and their scalings, source equations and failure claims reconstructed.

## 1. One fixed saddle ellipticity tuple

Differentiating the radial amplitude r^2(r^2+e^2)^(-1/4) in the polar orthonormal frame gives exactly SCC4. The diagonal product and the square of the mixed entry give SCC5. On the normalized compact parameter set eta^2+|y|^2=1, the source remains uniformly away from the joint singularity. Local Taylor bounds, sub-sigma tail growth and the nondegenerate saddle yield continuous strictly positive upper and lower bounds for both uncut curvature integrals.

The cutoff error is uniformly bounded because its increments start a fixed distance from every source. The singular scaling ell^(beta-sigma)=ell^(-1/4) dominates that error near zero. The remaining parameter region is compact, with both signs still strictly positive. Consequently one finite Lambda_0 bounds both curvature ratios for the entire e-family. This is one fixed ellipticity tuple, rather than a contrast that diverges with e.

Choosing the two even increment multipliers from these ratios makes the two weighted full second-difference integrals equal. The original collision is zero at every required source. The complementary profile solves the SAME linear row. All full tails are included.

## 2. Pointwise obstruction and regularity

Coordinate interchange gives equality of positive and negative curvatures at zero. Angular integration supplies the factor four in SCC14; rescaling r=e z gives exactly e^(-1/4) and the finite positive limiting radial integral. Source height and centered receiving means remain fixed. Thus every uniform absorption with coefficient theta<1 fails.

The gradient bound near zero is C r^(1/2), uniformly in e; the fixed cutoff region has uniform derivatives. Hence the family is uniformly Lipschitz. Its fixed-fiber curvature estimate is integrable in dimension two. SCC alone is neither a target refutation nor a divergent fan example.

## 3. Transport alignment and divergent original fan cost

For TAS the variable z=(tv-x)/4 is annihilated by the original transport. The full receiving change y=(t/4)w scales the stable operator by (t/4)^sigma while retaining the same coefficient bounds. Every original source maps into the admitted SCC source ball. The t=0 convention is harmless, and at that face the profile is velocity constant directly.

On the actual fixed straight fan x=tv, the transformed source is identically zero for every incoming velocity and every time. The truncated receiving radius transforms to tR/4. Multiplying by e^(1/4) and using the explicit radial integral gives a bounded integrand converging at each positive time. Dominated convergence yields exactly TAS7. The initial receiving fiber has the constant value M, and the full original profile height is uniformly bounded.

Thus the unweighted absolute negative-curvature fan cost cannot be bounded from the general source, fixed seed and geometry, even with both source signs and a same-row complementary partner. The positive and negative weighted original collisions cancel; an argument charging all of one sign would lose that cancellation.

The target-coordinate derivatives remain uniformly bounded on the requested interior. TAS therefore invalidates a proposed method estimate, not the exact Holder target. Its complementary height is fixed, not the diverging native height with both seed bounds required for the unresolved contradiction.
