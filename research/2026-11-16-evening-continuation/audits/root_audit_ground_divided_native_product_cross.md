# Audit: ground division of the native product cross source

Date: 16 November 2026 UTC. Reviewer: `/root`.

Frozen target: `../notes/native_ground_divided_product_cross_and_retained_actual_leg.md`,
GDC26 v1, Git blob **573484c923a8ad8edb56c3dbaafb04e0ee76ca0b**.

Verdict: **NO_GAP_FOUND in GDC1--10 and the explicitly retained actual
equation GDC11--12**, in d=1 and 0<sigma<1. I read the complete note and
checked its source algebra, full-tail estimates, frequency summation,
and exact natural conjugation. Its reference estimate does not bound
the actual nonproduct remainder. This is written review, not formal
verification.

Substitution of eta_g Q=r q g'/a_* into Delta(psi/g) gives exactly
r q Delta U[Delta psi-(g'/g-1)psi]/a_*. Thus GDC1 has the correct
sign and normalization. The extra term is a zeroth-order product source;
it is not part of the bilinear cross form. Since g is a constant multiple
of r, its absolute weight is |r(v+w)-r(v)|. Bounded logarithmic Student
derivatives give the first-difference bound at small marks precisely for
sigma<1, and the complete-tail convolution pays the rest.

The label of the extra product source is uniformly bounded. For its
total variation, discard q only using its upper bound. The absolute
Student difference is invariant under swapping sender and receiver, so
both binary error terms are paid by the SAME r-receiving fidelity. This
proves GDC5 without imposing sender-receiver symmetry on the original
q. The exact eta_g-to-r comparison has core cost R_v^(1+sigma)delta_g
and tail cost M_source R_v^(-sigma), hence exponent
kappa=sigma/(1+2sigma). No original velocity moment is presumed.

PCF's proof applies to the original q/r cross form with the same actual
natural parent. Its coarse energy uses the Student convolution; its
fine first-difference map uses the parent's actual upper activity.
Terminal weighting is exactly the already reviewed PCF16. For the new
zeroth-order term, WAC gives the uniform high-frequency block bound
N^(-1/2)log(eN)^(3/2). Its small spacetime total variation independently
gives Fourier amplitude C delta_r, since the reference evolution of
g(v)exp(ikx) is bounded by ||g||_infinity. On a block this costs
C sqrt(N)delta_r in L2. Splitting at N=delta_r^(-1) and summing squared
blocks yields GDC9. The factor delta_r^(sigma/2)log(e/delta_r) is
bounded for fixed sigma>0, so GDC9 is absorbed by GDC7. The resulting
native exponent in GDC10 is correct.

For the actual leg, A_g=g^(-1)A_q g-V_g implies
A_g^*H=g A_q^*(H/g)-V_g H. Dividing the forward equation by the same
time-independent ground therefore gives GDC11, and splitting
A_q=A_0+L_(q-a0) gives GDC12 with the displayed signs. These are
fixed-classical-stage identities. Here C^g/g is a finite signed source
at each individual stage: the first small-mark difference of the
classical U is integrable when sigma<1, and the ground remainder has
the finite envelope just proved. The bounded potential V_g and the
ground transition identity justify the corresponding finite-variation
conjugated evolution. Alternatively the mild equation is read through
bounded smooth reference dual tests and localization. No derivative
bound is claimed uniform in the native index.

The actual signed evolved Z is not a product source. Neither positivity
of the original transition family nor bounded prefix densities changes
that fact. The note also retains the separate transport commutator and
the velocity-dependent HVR loss test, so it does not promote the proved
reference projection to an actual source-minus-square theorem.

