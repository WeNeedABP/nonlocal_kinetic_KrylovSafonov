# Root audit: broad velocity observation and signed spatial current

Date: 2026-11-09 UTC. Reviewer: `/root`.
Candidate: `notes/broad_velocity_observation_signed_spatial_current.md`.
Frozen candidate blob: `c77a8da6001003fd21ad3bdf1e1a70b9a60273e4`.

**NO_GAP_FOUND in the stated auxiliary comparison.** The root requested
the broad-observation test; its BVS proof was supplied by
`/root/scalar_endpoint`. The subsequent QVE refinement is separate and
does not alter these frozen candidate bytes.

The full even-row upper bound with compact initial support supplies
every fixed sub-sigma velocity moment, uniformly on finite physical
and copy horizons. The colored translation estimate uses only that
moment and the W^{1,1} norm of p_1. The binary perspective has component
derivatives -b^2 and 2b-b^2, bounded in absolute value by one, so its
colored total-variation continuity gives BVS6. The same argument can
be disintegrated over a singular spatial marginal. No global first
velocity moment is claimed when sigma<=1.

For BVS7, differentiating the observation kernel gives the stated
relative velocity derivatives of both colored densities. Quotient
differentiation gives bounded first and second derivatives of the
posterior at scales H^{-1} and H^{-2}. The FULL binary test therefore
has second increment bounded by C min(1,|w|^2/H^2). Pairing against
the original history-attached row and the subtracted reference row
uses only their absolute stable bounds. The complete radial integral
is C H^{-sigma}; no source-to-receiver coefficient change or tail
discard occurs.

The centered added observation leaves the velocity-integrated spatial
flux unchanged. Thus D E(s)=W_X for the original copied flux, and
subtracting it from STP's identity gives BVS8. I checked the rectangle
orientation: the two physical faces have signs + at b and - at a;
the copy faces have signs + at tau_0 and - at H_c. BVS9 includes all
four. On a diagonal strip the genuine moving physical-time strips
are retained.

Since D r_X=-W_X and D r_H=-(T_q^H+W_H), direct differentiation of
log[(r_X+eta)/(r_H+eta)] gives exactly BVS11. Its face bound and the
absolute collision bound yield BVS12 uniformly in a positive fine
floor. These are absolute values of signed integrated comparisons;
they do not estimate an absolute current or a positive part.

The scale interval in BVS13 is nonempty precisely when
theta<beta/(beta+sigma). Both p beta>theta and p sigma<1-theta are
used. The fixed-horizon native direct curvature budget pays BVS14,
and the copy floor is taken separately for each fixed alpha and H.
This does not assume a uniform modulus of the raw field or transfer
an L1 estimate through an unbounded likelihood.

BVS correctly credits the inherited covariance and Student Stein
identities. Its actual contribution is a quantitative uniform signed
comparison. QVE subsequently improves the information exponent from
beta to sigma by a quadratic Hellinger argument; it does not improve
the colored total-variation claim BVS5. Neither argument supplies the
missing upper bound for W_X. The unrestricted target stays open.
