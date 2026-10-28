# Independent audit of the sublinear-coercivity free-law obstruction

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Candidate: `sublinear_observed_coercivity_free_law_obstruction.md`, SOC1--7,
Git blob `765f0b13ebfb46cf04fefff97ab0bd4f795ab44b`.
Conclusion: **NO_GAP_FOUND** for the stated abstract-current obstruction.
The construction has K=0 and does not satisfy the stable lower bound.

I independently reached the same transport-ridge/biased-dyadic mechanism before
reading the author's file, then checked every displayed step of that file.

## 1. The spatial measures and their exact carriers

A Bernoulli(theta) binary cylinder of length 2^(-n) has mass between
2^(-n alpha_max) and 2^(-n alpha_min). An interval of radius r intersects only
a bounded number of dyadic cylinders at a comparable larger scale, and contains
one at a comparable smaller scale. This proves the required upper and lower
power bounds, including near unit-cell boundaries after extension to R.
The extension's positive Gaussian integer weights give full support, all
exponential moments, a uniform global upper ball bound, and a lower bound
uniform on each compact interval.

The binary frequency carriers are Borel, disjoint, and null for Lebesgue
measure; the two biased laws give their respective carriers full probability.
Dyadic expansion ambiguity is a countable null set for all measures involved.
There is no assertion that singularity is preserved by an arbitrary translation
of a carrier: the spacetime comparison instead uses Fubini in the time variable.

## 2. Actual free paths and spacetime segregation

The countable dense velocity law with weights proportional to
2^(-j)exp(-v_j^2) has every exponential moment. It produces the exact conservative
free kinetic paths X_t=X_0+tV, V_t=V and full fixed-time phase support for each
tag, because the initial spatial measures have full support.

For distinct velocities, a fixed initial spatial point sees a translated null
carrier at only a null set of physical times. Tonelli applies to each pair of
velocities, and their countable union preserves nullity. For equal velocities,
the two colors' initial carriers are already disjoint. This gives the actual
mutual singularity of the tagged spacetime occupations and the stated Borel
label. Applying the same comparison within one color shows that the conditional
velocity is one atom at almost every occupation point. The full projected
occupation is singular with respect to dt dx, since every fixed-time carrier
is a countable union of translated spatial null sets.

## 3. Currents, normalization, and source

For one constant velocity v, each row of
(1,v) tensor (1,v) dt nu(dx-tv) has zero divergence in the time interior.
Positive summation gives Div M_i=0. The chosen W makes W(v)(1+v^2) bounded,
so the common coefficient relative to the unweighted occupation is bounded.
On the almost-disjoint spacetime carriers its value is precisely
W(v_j)(1,v_j) tensor (1,v_j), and a Borel enumeration resolves irrelevant
overlap points. Thus both tags are restrictions of one coefficient with the
same source zero. Relative to weighted mass, the normalized (0,0) entry is
one and the relative source is again zero. These are valid normalizations;
no common uniformly elliptic unsmoothed coefficient is asserted.

## 4. The observed power bound

The global upper local-mass exponent alpha_min gives
rho_i^r<=C r^(alpha_min-1) by summing the polynomial-kernel annuli. The sum
converges because its tail exponent b is greater than one and hence greater
than alpha_min. This upper bound holds for either weighted or unweighted mass.

Two fixed distinct velocity atoms have positive probabilities and positive W.
On a compact spacetime observation region their shifted centers stay compact.
The lower ball exponent alpha_max and phi_r>=c/r on B_r give each anchor a
contribution at least c r^(alpha_max-1). The sum of the two fixed rank-one
matrices is positive definite, with determinant proportional to
(v_1-v_2)^2. Therefore

    M_i^r>=c r^(alpha_max-1) I
          >=c' r^(alpha_max-alpha_min) rho_i^r I.

Taking theta close to one half makes that last positive exponent arbitrarily
small. In particular it can be smaller than 2/(1+sigma), producing a lower
bound stronger than the NVC corollary on every fixed compact region. Exponential
velocity moments also provide the logarithmic posterior-second-moment upper
bound by the same tail/denominator argument as NVC5. No missing high-moment
hypothesis explains the failure of the abstract conclusion.

## 5. Scope and the information this example fails

Initial phase is not compactly supported, and the file says so explicitly.
The model nevertheless satisfies the current/support/observed-coercivity
properties whose abstract communication implication is being tested. It has
no stable velocity noise. In particular it fails the conditional parent-square
production NVC4.5: after the past is fixed the future velocity is exactly V_s,
so choosing b=V_s leaves no epsilon^2 quadratic production. If one formulates
NVC4.5 first only for deterministic b, continuity after taking a countable
rational intersection permits this F_s-measurable choice as well.

Consequently the sublinear-power covariance corollary and bounded current
sources alone do not prove communication. The original conditional production
estimate, or other information from the actual stable generator, must remain
in a successful closing argument. This audit does not weaken or refute that
actual-law NVC estimate or the repository's mathematical target.
