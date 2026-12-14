# Independent audit of the selected logarithmic source calibration

Date: 23 November 2026 UTC. Auditor: /root.
Status: PASS in the declared instantaneous source-feasible scope.

## Exact reviewed source

SPO37, notes/repair_selected_power_logarithmic_source_calibration.md,
Git blob ac48b1a7ccd6d087e9a1f0bef8f8117b79a595ab.
The audit also uses the exact URC/PHR/SPS/RME dependencies listed there;
URC was independently audited before this continuation.

## Checks

The three-atom posterior and physical metric are unchanged from URC:
the sufficient observation has unit noise variance, physical shifts are
rho*w, and the full physical inverse metric is one. The sending active
feature u is fixed; the original unweighted Euler tests are used.

On each outer sheet the own-color posterior is bounded below. Therefore
the colored backprojection, multiplied by u^k, and its first two spatial
derivatives are O(p). The base has the paired small-mark bound Cp*w^2,
and its large-mark expansion gives the full integral
-(2*rho*u^c/pi)*p*log(1/p)+O(p). Its positive part is Cp. These facts
justify both the full-tail estimates and the uniform derivative bound
used in the implicit construction; that bound is not asserted for an
arbitrary source color.

The equation A(D,w)=Lambda*D with Lambda=p^-3 has a unique root between
zero and A(0,w)/Lambda, since A is decreasing in D. The true receiving
feature stays strictly inside (0,1), is smooth and even, and has the
correct sending value. The full stable error is bounded by
C*Lambda^-1*int min(p*w^2,1) dm=O(p^(7/2)), hence o(p).

For the finite annulus p<|w|<p^-2, the omitted raw mass is O(p^2).
The capacity nevertheless retains the entire curvature integral J.
The explicit binding row has values 2*kappa_h on positive curvature
and Q0-2*kappa_h on negative curvature, with the specified exterior
correction obtained by reducing the latter. Negativity of the capacity
ensures that correction remains admissible. Since the same Lambda
satisfies A=Lambda*D on every controlled mark, the exact raw value is
Lambda*c. No mark-dependent multiplier or alternative objective is used.

At the center, zero excess is feasible and the actual optimizing gain
lies between zero and Cp. The live receiving height cancels the growing
inverse-posterior tail. The exact sending identity gives
Pi_1=2*c*u^(c-1)+O(p), while the full curvature integral yields the
coefficient 4*rho*u^c/pi in Pi_1*J_1. Multiplying the source currents
by their actual masses gives the total leading coefficient

    -rho*u^c*(Q0-2*delta-6*kappa_h)/pi.

The signed material contribution Pi*c is present throughout. Direct
substitution of the prescribed material jet gives the original reference
source equality, with its full (delta+2*kappa_h)*J margin. Smooth disjoint
spatial neighborhoods realize the occupied-source profiles and jets;
they do not supply an unproved global native history.

The intrinsic-floor extension keeps its own Euler tests and optimizer.
For fixed L0>c*|log u|, the moderate-observation comparison is exponentially
accurate. The excluded Gaussian own-noise tail dominates the exponential
Euler bound; beyond physical marks of order 1/p, bounded base tests and
the live colored factors give an O(p) stable remainder. Constant base
subtractions cancel. Thus the logarithmic coefficient survives. The
stated limits of N_e and Z_e follow by dominated convergence.

Finally, the old posterior logarithmic derivatives are bounded. The
directional Fisher divided by p converges to a finite strictly positive
constant. The positive DGI reserve is consequently O(p^(3/2)) here,
and cannot offset the negative p*log(1/p) current with only a Cp defect.

## Consequence and boundary

SPO disproves a universal instantaneous selected Cp-current lower bound
under the precise static interfaces it constructs. It also excludes that
static route to a Fisher-reserve inequality with only a Cp defect.
It is not a counterexample to the original regularity target and does
not disprove a stronger estimate using additional native-history facts.
The larger logarithmic defect is still o(p^(1/2)); a conditional closing
criterion allowing that defect remains mathematically viable.
