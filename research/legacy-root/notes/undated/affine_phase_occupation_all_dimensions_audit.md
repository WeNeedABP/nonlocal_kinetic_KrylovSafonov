# Whole review of the all-dimensional affine-phase occupation extension

Review date: 2026-10-24. Complete frozen candidate reviewed:
`affine_phase_occupation_all_dimensions.md`, Git blob
`e7a88741b6391056a79111948bcbe9cafe9cc1c4`.
The source was not edited during this review.

**Verdict: NO_GAP_FOUND for APOD1--APOD4 in every d>=1, in the stated
one-affine-spacetime-phase and custom-cutoff scope.** This is a complete
occupation/null-set-avoidance interface for that proper subclass. It
does not represent a general coefficient depending independently on all
time and position variables, and its PDE consequence is a separate step.

## APOD1--APOD2: actual laws and the vector Fourier lemma

The reviewer reread the complete frozen APO1--APO6 dependency
`71593f11664fcca8abe8ee32dc977b33d26ca108`, whose whole construction
was separately reconstructed in
`affine_phase_occupation_interface_audit.md`. The reviewer also read
the entire FC5 all-dimensional coupling argument at
`d23a8fa861a6001693c303b3f300c2a46d23c454`.

The operational construction of APO2 is unchanged in R^d: use a full
stable vector driver, finite nonnegative residual proposals, and the
bounded positive clock. The coefficient a0 depends on a+b dot v only
and remains between lambda/2 and lambda. The jump compensator,
strong Markov restart and bounded-test Dynkin formula follow from the
same explicit recursion and clock, without a rough-process limit.

FC5 gives the measurable velocity coupling with Euclidean meeting and
maximum bounds, including a deterministic common additive excess.
A global bi-Lipschitz homeomorphism F has unique inverse steering
points F^(-1)(F(v0)+/-pi e). Their increments have the stated uniform
annular bounds. The two-jump skeleton returns to v0 and produces the
exact vector phase +/-pi e/2. Time/mark perturbations and the remaining
small-jump vector martingale are controlled by the global Lipschitz
constant. The conditional large-proposal argument from APO1 therefore
retains a uniform positive mass for each branch.

FC5 then coalesces the two future velocity paths; their phase error is
at most M times the integral of their Euclidean difference. The equal-
mass cancellation works for every bounded complex terminal function.
F_r remains a global bi-Lipschitz homeomorphism with the same constants,
so scaling and the additive-functional semigroup identity give APOD2.1.
No ordering or differentiability of a vector F has been assumed.

Integration of exp[-c(t-s)|xi|^(sigma/(1+sigma))] over R^d gives the
exact exponent Q_d=d(1+sigma)/sigma. Joint (Z,V) absolute continuity
follows by the same disintegration/Fourier inversion argument as APO1:
the last proposed residual time leaves an independent stable-containing
velocity increment, and the integrable Fourier total-variation estimate
is an integrable L1(v) bound. This requires no velocity first moment and
does not supply a uniform joint-density bound.

## APOD3: triangular extension and exact matching before both exits

Rotating b to B e1 preserves the isotropic stable reference and
increment evenness. The time-x1 rotation has determinant one, and the
other position coordinates are unchanged. Dividing the transport by
|a+Bv1| gives precisely the displayed drift; its first component has
derivative epsilon/(a+Bv1)^2.

Affine tangent continuation of this first component remains globally
strictly monotone and onto, with lower absolute slope D_J^(-2).
Constant continuation of q0=1/|a+Bv1| is globally Lipschitz with the
stated bounds. For each fixed v1, the perpendicular scalar component
z+(q0(v1)-1)chi(z) has derivative between min(1,D_J^(-1)) and
max(1,d_J^(-1)), and is onto because its difference from z is bounded.
The cross dependence is bounded by Lip(q0)||chi||infinity.

Solving the first component gives |Delta v1|<=D_J^2|Delta z1|.
Solving each other component then gives APOD3.4. This proves a global
inverse Lipschitz bound, not only a nonvanishing local Jacobian.
The direct component estimates prove global Lipschitz continuity;
triangular surjectivity completes the homeomorphism assertion. All
constants are independent of band length and additive drift offsets.

The extension agrees with the original drift only on
J times [-R,R]^(d-1). The candidate explicitly stops at BOTH the v1-band
exit and the original comparison exit, where the other velocities
remain in that cube. This qualification is essential and sufficient:
before those exits the drift and jump rates agree, including the jump
that triggers a velocity overshoot. The band clock is exactly the
linear rescaling dq_band/dq_oper=1/c_J of the existing operational
noise until exit, so the concrete killed laws agree. The full extended
endpoint law dominates this killed law for the density argument.

## APOD4: uniform projected modulus and source interface

On a completed trimmed-band excursion, a displacement of V1 by eta
without a jump of full magnitude greater than eta/4 is supplied by
the first component of the square-integrable small-jump martingale.
The projected bracket is bounded by the full vector bracket. Disjoint-
interval isometry and the large-jump count therefore prove exactly the
same excursion bound, with a dimensional constant. Perpendicular
velocity motion is neither removed nor conditioned away.

Projection of the full even kernel gives the required scalar stable
bounds for V1. The resonance-width estimate, number/width of geometric
bands, and removed endpoint-layer occupation consequently remain
uniform in every normalized (a,b). On each excursion the entire d-
dimensional transverse position has the APOD2 density. Integration
over the rotated receiving set uses its full (d+1)-dimensional volume,
preserved by the coordinate change. The physical-clock weight and the
entrance count give APOD4.1 with Q_d. Sequential choices of r, eta, h
and |E| yield a genuine modulus for the SAME cutoff family; no process
is changed with the receiving set or error tolerance.

For qualitative joint occupation, countable band interiors and inner
excursions omit only countably many velocity hyperplanes, whose time
occupation is zero by the scalar slab barrier. The velocity path's
countable discontinuities do not affect the time integral. Conditional
joint (Z,V) density, Tonelli and the bounded band-clock weight prove
zero occupation of every dt dx dv null set. Thus essential source
inequalities can be integrated from every initial state. The B=0 case
is the already checked position-independent class.

The local Hessian bound and evenness give the stated
O(delta^(2-sigma)) operator error in any dimension. It is a fixed-test
error sent to zero after comparison, not a uniform coefficient
approximation. All-offset closure under intrinsic kinetic changes is
also correct: if the normalized transformed covector has raw norm N,
then ell_old=(N/r^sigma)ell_new; this positive factor shifts the
logarithmic offset modulo one. Rotations and backward reflection
preserve the absolute value used in a0. No additional covariance or
velocity drift is introduced by these affine kinetic transformations.

## Provenance and remaining scope

The reviewer proposed the explicit triangular extension and supplied
its inverse-Lipschitz inequalities before the author wrote this file.
The author independently incorporated them into the complete process,
Fourier, occupation and source proof. The present review reconstructs
that whole frozen proof and its dependencies with this shared context;
it is not a blind audit or a formal proof certificate.

There is no unrestricted target verdict, no claim for an unconstructed
rough limiting process, and no uniform joint-density estimate. The
one-phase hypothesis is retained in every conclusion.
