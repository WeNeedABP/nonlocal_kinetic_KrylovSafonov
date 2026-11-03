# Audit of the viscosity OU hitting transfer

Date: 3 November 2026. Auditor: `/root/trace_geometry`.

Source: `copy_viscosity_ornstein_uhlenbeck_hitting_transfer.md`,
blob `e4c9dc400ff1cdd2345cc0a583c4d008dc44d89c`.

Verdict: **NO_GAP_FOUND** in VHO1--5, conditional on the already
independently audited AHO fixed-set hitting and Lyapunov arguments.
I reconstructed the envelope, patched receiving comparison, a.e.
passage, uniform Jensen error, actual Dynkin limit and homogeneous
viscosity test lift. I also read the full JSR source, TVA's precise
statement and approximation interface, and the exact GPO source.

## 1. Inf-convolution preserves the required one-sided inequality

Let eta minimize the Euclidean inf-convolution at xi and set d=xi-eta.
A lower contact phi for G_epsilon also lies below the touching
quadratic indexed by eta, so `grad phi=d/epsilon`. Translating phi
by d and subtracting the fixed quadratic cost gives a lower test for
G at eta. At every receiving velocity the envelope increment is at
most the corresponding G increment at eta; the small patched tests
are exact translates of each other. Monotonicity of M^- therefore
gives precisely

    M^-G_epsilon-B(xi) dot grad phi
        <=H-d^T Ld/epsilon.

The displayed OU matrix satisfies

    sigma d^T Ld
       =|d_z+(sigma/2)d_y e_1|^2
                +(1+sigma-sigma^2/4)d_y^2>=0.

Thus the drift error is favorable at every order 0<sigma<2. Nearby
minimizers remain in the original equation neighborhood when epsilon
is sufficiently small. This is the needed lower inequality only; no
second inequality or Euler derivative is claimed to survive the
envelope.

## 2. Semiconcavity and the uniform smoothing error

For fixed epsilon the envelope is bounded, globally Lipschitz and
globally semiconcave. At an Alexandrov point its quadratic expansion
minus a small positive quadratic supplies a local lower test. Shrinking
the patched velocity radius passes the operator to its actual value,
because the local second increment is O(|w|^2). This proves the
inequality almost everywhere.

The locally finite Hessian measure of a semiconcave function gives
the integrated estimate `integral_K |delta_w^2 W|<=C_K|w|^2` on
enlarged compact sets. Boundedness handles the distant marks. Thus
the full extremal is locally integrable and convolution/Fubini are
legitimate.

For the concave extremal integrand the positive Jensen defect is
exactly

    (Lambda-lambda)[E a^+-(E a)^+].

Upper semiconcavity bounds it by C_e|w|^2 even if the negative second
increments are large. Global Lipschitz continuity bounds it separately
by 8L_e delta. Splitting its stable radial integral at the point where
these two bounds coincide gives
`C C_e^(sigma/2)(L_e delta)^(1-sigma/2)`, tending to zero for fixed
epsilon. The linear drift commutator costs at most
`||L|| L_e delta`. These are the correct signs and orders in VHO5--7.

The sequential choice of the mollifier scale at each fixed envelope
scale avoids any need for uniform envelope derivative bounds. Positivity
is preserved exactly by both operations and uniform convergence holds
globally for the bounded uniformly continuous G used by AHO.

## 3. Literal-process comparison and genuine exits

Each resulting smooth lower test has a minimizing even row. Replacing
only its very small marks by the lower stable row gives the usual
fixed-test error tending to zero and the literal finite-remainder OU
process. AHO's hitting probability is uniform over all those rows.

On the closed target set the uniform approximation gives the correct
lower target value. At every other exit the smooth test is globally
nonnegative. Thus the actual post-exit receiver is retained in Dynkin.
First remove the mark cutoff for the fixed smooth test, then remove
the envelope/mollifier approximation. This yields VHO8 without a
limit process or a hidden density estimate.

## 4. Ancient viscosity consequence and remaining scope

AHO's global exterior comparison already uses smooth touching tests.
Its compact nonnegative cutoff of a continuous profile satisfies the
one-sided inequality with the same explicitly paid receiving tails.
VHO8 therefore replaces the only classical Dynkin step in the small-
degree contradiction. The one-sign argument transfers by the same
lower test and favorable cutoff comparison.

The homogeneous lift of a profile test has the correct tested time,
transport and velocity derivatives at tau=1. Exact homogeneity makes
it a genuine touching test of U near that slice, and its receiving
fiber agrees with the profile's patched receiving fiber. It never
tests the kinetic origin.

Hence the nonzero small-degree exclusion extends to continuous patched-
viscosity ancient homogeneous profiles in the same one-active-position,
arbitrary-velocity-dimensional geometry. JSR's one-sided approximation
is inherited and acknowledged. Neither TVA nor GPO supplies homogeneity
of a general small-power-growth ancient witness. The general GPO2
Liouville obligation and the unrestricted target remain open.
