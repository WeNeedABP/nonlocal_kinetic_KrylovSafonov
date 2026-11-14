# Independent audit of the recent transport trace and capacity interface

Date: 2026-11-14 UTC. Reviewer: /root.
This is written reconstruction, not formal verification.

Frozen candidates:

- RTC v2, `notes/recent_kinetic_test_trace_and_parent_receiver_commutator.md`,
  blob `ec6712b02bd0f94f0a9b5f770a103e21e443eff4`.
- NPR v1, `notes/nonlinear_control_radius_renewal_and_spatial_capacity.md`,
  blob `84b245884b664fa526b8b8aeb2058770025486d3`.

## RTC: the actual recent population and all source faces

The two Student convolutions are bounded by one Student kernel at
the sum of their lengths. Splitting the full convolution at half the
receiving distance proves the stated tail bound; ground ratios are
uniform on the fixed bounded scale range. Binary affinity then proves
RTC4 for each permitted fixed or premark-selected scale. This argument
does not move a postreceiver supremum through the integral.

The exponential recent population has the exact forward source
(B-C)/h and retains its initial face. At fixed positive u, the
velocity-smoothed field has the pointwise action and full mixed-bracket
bounds needed to pass time-space mollification. The product identity
therefore defines the stated canonical weak kinetic trace. Its terms
have the signs in RTC9, and the scale factors in RTC11 follow from
the actual recent fidelity and literal source fidelity. No derivative
of the rough transition in its starting velocity is used.

The identity for E=G-H has extended action K-T H-L_Q H. Expanding
D_Q(phi E) gives exactly RTC12, including the mixed jump bracket,
the source term h^(-1)(B-C)(phi E), and the negative endpoint when
the test does not vanish there. The conditional future-potential
estimates pay the actual descendant integrals in RTC13. They do not
give an extra delta on the instantaneous B(phi E) face.

The root review of v1 identified a missing scope distinction: a parent
population with ongoing first births has its own source. RTC v2 now
retains S^par in RTC14--19. The parent Dynkin identity has the negative
face -int S^par Psi, and the source-family commutator includes
Pi^* S^par. For a time-dependent kernel its time derivative is also
present. The parent generator remains frozen at V and is distinct
from the actual receiver generator at W. The source-free estimate
RTC16 is expressly restricted to a source-free strip unless the
additional parent-birth loss is separately paid.

Differentiating B_s P_(s,t) gives (partial_s B_s-A_s^*B_s)P_(s,t).
The exponential integration by parts yields RTC19 with this complete
commutator. It does not separate its parent-velocity transport term.
No gap found in the corrected frozen RTC v2 at its weak-test scope.

## NPR: exact equivalence and scoped local obstruction

For each reward level lambda, lambda times its occupation is at most
the occupation of the reward. Taking the smaller control supremum
therefore bounds Cap_r{e>lambda} by min(1,V_r(e)/lambda). Layer cake,
the larger capacity comparison, and integration in lambda give
NPR5. Indicator rewards give the converse. The finite-source mass
factor m^(1-theta) is the correct result of scalar normalization;
no small individual birth mass is divided out. The equivalence is
for ALL bounded spatial rewards, while only the native reward's
level sets would be needed for that particular application.

At v=0 the smooth cosine profile has nonnegative receiving increments.
Using NPR's explicitly declared half-integral convention, its full
centered work equals the unit-row action and is comparable to
epsilon k^sigma. Taylor's concavity remainder has two increments
and is O(epsilon^2 k^sigma), with the complete tail retained.
The prescribed time jet is realizable on a short positive classical
time neighborhood. Thus B>r leaves an uncanceled first-order
curvature term for any fixed increasing C2 concave transform near c.
This disproves the proposed pointwise algebraic radius renewal.
It does not construct a same-future native Bellman pair.

NPR accurately distinguishes the genuine killed height-power law from
a wider original-even coefficient ball. A fixed-floor power-loss
comparison would still need its use in the native fine budget checked:
the original constant fine budget uses linear near-bit error, and a
generic d_j^theta error is not interchangeable with d_j there.

No gap found in NPR's conditional equivalence or local obstruction.
Neither RTC nor NPR supplies the missing time-retaining spatial
capacity comparison, instantaneous source transport, or target result.
