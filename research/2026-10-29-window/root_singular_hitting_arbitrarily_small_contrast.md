# The singular hitting trace occurs at arbitrarily small contrast

Date: 2026-10-29. Author: `/root`.
Status: elementary parameter refinement and scope reconciliation;
independent audit requested.

Exact input: SHT,
`root_stable_singular_hitting_time.md`,
`02030a9e2c5e1eeaa7c97be22e67663623513bd3`.
Its smooth-shell carrier, likelihood and global continuation
interfaces have separate independent audits.

The complete inherited `../../small_contrast_holder.md`,
`7aef75dccbcd68275be69ba320bcf6bf25f04c4b`, and
`../2026-10-28-continuation/coupling_small_contrast_exact_holder.md`,
`0f53e5ae1f3c7eb9cde60b778873d485fc5065d1`, were read.
They retain priority for the classical small-contrast result;
no new Holder theorem is claimed here.

## SCT1. Every strictly nontrivial prescribed Cauchy interval is possible

Fix ANY 0<lambda<Lambda. Put

    A=(lambda+Lambda)/2,
    e0=(Lambda-lambda)/(Lambda+lambda)>0.

Choose v0>0 and 0<eta<min(1/4,e0/3). Take the live positive
velocity cone sufficiently narrow around v0. Choose the larger
support cone and smooth extension g in SHT4 so that

    g(v)=v^3 on a neighborhood of the live cone,
    (1-eta)v0^3<=g(v)<=(1+eta)v0^3 everywhere.          (SCT1.1)

This is elementary: on a sufficiently narrow larger positive
interval, v^3/v0^3 stays in [1-eta,1+eta]; use a smooth cutoff
there to interpolate between v^3 and the constant v0^3.
Choose the perturbation cutoff chi with support in that interval
and value one on the smaller live neighborhood.

In SEC/HME take

    a0=A/v0^3,        epsilon=eta a0.

The microscopic contrast is positive and below one, so the
conditional digit bias is still strictly nonzero. Its possibly
small size only makes the fixed number of cycles and fixed odd
gap B larger; no upper bound on either is required. The reciprocal
cone still has positive width. Choose H sufficiently short for its
survival bound, then choose N0 sufficiently large for the likelihood.
All choices are fixed structural numbers for this construction.

SHT4's exact row satisfies

    A(1-eta)^2<=k<=A(1+eta)^2.

Because eta<=1 and 3eta<e0,

    A(1-eta)^2>=A(1-3eta)>lambda,
    A(1+eta)^2<=A(1+3eta)<Lambda.                      (SCT1.2)

Thus the SAME full SHT conclusion is available within EVERY
prescribed nontrivial interval [lambda,Lambda] at d=1,sigma=1,
including intervals arbitrarily close to a constant multiplier.
The smooth independent product start and transverse cone merely
become narrower; their positive sizes do not tend to zero within
the one fixed example. The exact zero-contrast case is not claimed.

## SCT2. Coexistence with the established classical Holder estimate

Choose e0 below the inherited small-contrast threshold
epsilon_*(d=1,sigma=1) of SH1. Then the SHT row also satisfies
all coefficient hypotheses of that already proved CLASSICAL
Holder regime, without a regularity or angular/radial restriction.

Consequently every bounded classical solution for this kernel
satisfies the inherited structural Euclidean interior estimate
(on the authoritative domains and exterior convention), while
an actual kinetic law for the same globally defined row has a
singular nonatomic transverse first-hitting-time component.

This coexistence is consistent. A first-hitting distribution at a
spatial boundary is not a bounded classical sharp-failure field.
An absolute-continuity assertion for that trace is therefore a
strictly stronger, and false, generic intermediate requirement;
it cannot be treated as necessary for the desired PDE estimate.

This does not disprove a criterion that additionally uses two
independent actual populations, their spatial segregation, the
full sharp martingale family, or the exact retained source history.
It specifically separates the single-curve trace shortcut from
the still unresolved arbitrary-contrast classical target.
