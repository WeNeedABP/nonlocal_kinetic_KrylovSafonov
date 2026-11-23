# Independent audit of SWB35

20 November 2026. Reviewer: `/root`.
Exact proof reviewed: `alternative_source_weighted_normal_bands_and_canonical_fidelity.md`,
blob `4f05d7bc2818091e9c0446ebdc1ee51c7161f8b4`.
**Verdict: NO_GAP_FOUND in the stated local, time-integrated scope.**
This is a mathematical reconstruction, not formal verification. The
original theorem remains open at the physical current/face obligation.

## 1. The positive cross estimate is valid

I reconstructed the commutator for
`D=partial_t−B^T p dot grad_p`, `Z=grad u`, and `R=C−Du`:
`D Z=BZ−grad R`. Testing its squared gradient against the actual
transported compact normal weight gives SW5 with exactly its three
terms: the time face, the kinetic linear drift term, and the normal
cutoff term weighted by R. The derivative signs and the zero-divergence
use of `tr B=0` are correct.

The local integral of R is controlled by bounded u and the one-sided
transport derivative after changing to transported normals. No uniform
two-sided time Lipschitz norm or pointwise source bound is needed.
For the sum u+h its reserve is the SUM of the two reserves, and its
positive Hessian is the SUM of the two positive Hessians. Positivity
therefore pays the cross product `R_u tr D^2h` from the same quadratic
normal-current test. This step does not rely on a false product limit.

## 2. The nonsmooth meaning is appropriately restricted

The proof claims only the product of the ordinary L1 source with the
absolutely continuous Hessian density. I checked the regularization in
transported coordinates: positive convolution preserves normal convexity
and the one-sided D bound, and its sources converge almost everywhere.
The locally finite normal Hessian measures have the stated density limit
at almost every space-time point. Transforming back conjugates by smooth
bounded matrices. Nonnegative Fatou therefore proves SW9. The proof does
not multiply an arbitrary L1 source by a singular Hessian measure.

## 3. The switching potential has its own legal source

The key legality point is that h_r is an eta average of the ACTUAL dual,
not an asserted PDE for either restricted losing branch. Its source bound
therefore follows before invoking the two-branch formula. The formula
`h_r=f_1−delta eta_0+F_r(f_0−f_1+delta eta_0)` has the correct signs,
and evenness of the averaging kernel gives
`F_r''(a)=kappa(a/r)/r`.

At Alexandrov differentiability points the Hessian chain rule leaves
the two positive branch Hessians and the positive rank-one term. Thus
the source-weighted band bound follows from the cross estimate and the
native separation of the actual branch gradient contacts. It is uniform
in the switching level on a smaller eta interval, but it is integrated
over physical time. The proof does not overstate it as a time-slice bound.

## 4. Fidelity and source-weighted gradient stability

The secant estimate uses only convexity in eta, the slope interval
`[-delta,0]`, and the uniform approximation error. Multiplication by the
ACTUAL approximate-dual reserve and the dyadic band decomposition give
exactly the epsilon times logarithm bound. The outer band uses the real
L1 reserve budget. The PMC change of variables uses its own canonical
density and actual reserve `C+YGamma_e`; there is no convolution/determinant
swap or change of source carrier.

For SW28, the soft maximum of two epsilon-close convex potentials has
both weights bounded away from zero. Its normal Hessian consequently
dominates `c/epsilon` times the square of their gradient difference.
Its transport derivative is the corresponding convex combination, so
the cross estimate applies separately to both original reserves. The
augmented-parameter version is valid with zero drift in those added
normal coordinates and bounded added slopes.

## 5. The unresolved rescaled face term remains real

The new estimate rules out arbitrary source mass on arbitrarily thin
switching bands under the stated convex/source hypotheses. It bounds
`r^(-1) integral_band R`; it does not make that quantity vanish.
A Hessian of size 1/r can retain an order-one current on the same band.
The note correctly retains PMC's parameter flux and CFE's off-contact
matrix contribution. Source-weighted binary fidelity is not yet an
estimate for their derivative or for their signed interface transfer.
