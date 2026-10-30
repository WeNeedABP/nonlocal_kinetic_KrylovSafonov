# Independent audit of the homogeneous nonlocal Bellman barrier

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Verdict: **NO_GAP_FOUND** at the frozen source below.

Source: `cutoff_nonlocal_bellman_barrier_box_occupation.md`, Git blob
`ed9e174080de74c620edcde6bfefc5d36f348b72` (NBB).
I read the whole source and independently reconstructed the argument,
including the endpoint refinement credited to `/root`.
The input NAE is separately audited in
`current_audit_nonlocal_angular_adjoint_exclusion.md`, blob
`147443c166a884d6e429410c26e027d021f6215c`.

## ANB1. Exact scope and conclusion

For d=1 and 1<sigma<2, NBB proves a structural strict gap below
degree three for jointly homogeneous positive stationary controlled
adjoint measures. It then constructs one C2, alpha-homogeneous
barrier, with 0<alpha<1, satisfying the strict inequality for EVERY
even stable-comparable mark row. The actual-law occupation estimate
admits predictable history-dependent rows and is uniform in the
initial position and target position.

The box-occupation exponent is not credited as a new improvement over
the inherited SVB theorem. The new structural statements are the
degree gap and the smooth joint homogeneous barrier. No phase density,
arbitrary-set occupation bound, unrestricted communication theorem,
or full Holder resolution follows in this file.

## ANB2. Degree-two example and normalized compactness

The time-integrated scalar stable kinetic law has homogeneity r^sigma,
hence density degree Q_hom-sigma=2. The large-time density bound
t^(-Q_hom/sigma) is integrable, because Q_hom=sigma+2. Its Fourier
bound follows from positivity and homogeneity of
integral_0^1|eta+u xi|^sigma du, whose minimum on the Euclidean unit
sphere is positive. Near time zero the occupation of a compact set
is bounded by its total time interval. Dynkin's formula therefore
gives an actual admissible degree-two Green measure on the punctured
plane; the source at the origin is outside the test class.

For beta_j tending to three, normalization on a fixed compact kinetic
annulus gives uniform mass on every compact annulus. Since
Q_hom-beta_j>=sigma-1>0, summing the inner shells gives exactly

    mu_j{rho<=r} <= C r^(sigma-1).

The outer-shell estimate C R^sigma suffices for the collision tail.
The state and controlled collision measures have a common vague
subsequence. The compact normalization passes, preserving nonzero
mass; positivity, comparison, mark evenness and joint homogeneity
pass on compact continuous tests.

The following three distinct truncations are all necessary and all
are paid in the source:

1. Near the departure origin, a jump reaching the compact test support
   has mark size bounded below. The full collision integral is bounded,
   and the omitted mass costs C r^(sigma-1).
2. At a large departure velocity, with position still in the fixed
   position projection of the test support, the arrival marks have
   size comparable with that velocity. Their integral is O(R^(-1-sigma)).
   After multiplying by annular state mass the cost is
   O(R^(1-beta_j))<=O(R^-1), summable over dyadic shells.
3. On a fixed departure annulus, small marks cost C delta^(2-sigma)
   and large marks cost C M^(-sigma), by the uniform comparison.

After these removals the paired integrand is continuous with compact
support in phase and mark, so vague convergence applies. The same
bounds hold for the limiting measures. The limiting degree-three
pair is admissible, contrary to NAE. Thus the strict gap is proved,
not merely inferred from the endpoint exclusion.

## ANB3. Weak-star row profiles and the separation step

The even interval of rows lambda<=a<=Lambda is weak-star compact and
metrizable in L-infinity(nu), since L1(nu) is separable. On the compact
kinetic sphere, D_w Phi(z) varies continuously in L1(nu): sufficiently
small marks stay away from the puncture and have a uniform O(w^2)
bound; large marks have an integrable O(1+|w|^alpha) bound; intermediate
marks that cross the origin use the continuous extension Phi(0)=0.

This L1 continuity, together with the uniform L-infinity bound, proves
JOINT continuity in state and weak-star row. It is enough for ordinary
Hahn--Banach separation of the linear image from the open positive
cone. Closure of the image is not required. A nonzero positive
functional annihilating the image is represented by a probability Pi
on the compact product of sphere and row profiles.

## ANB4. Radial controlled measure and Mellin identity

The radial state weight is r^(sigma-alpha-1); the controlled mark
weight before changing mark variables is r^(-alpha-1). Substituting
w_physical=r w supplies the factor r^sigma and yields exactly

    lambda mu tensor nu <= N <= Lambda mu tensor nu.

The state degree is 2+alpha and the collision scaling degree is
-alpha. This agrees with Q_hom-beta and 2-beta, respectively.
The construction uses L-infinity--L1 pairing on row equivalence
classes, avoiding an unjustified jointly measurable pointwise row
representative. On compact phase/mark sets the resulting positive
functionals are finite and define Radon measures.

For a punctured compact smooth test psi,

    Phi_psi(z)=integral_0^infinity r^(-alpha-1)
                                  psi(delta_r z)dr

is smooth off the origin, alpha-homogeneous, and continuous at zero.
Its radial support on any compact annulus is uniformly compact.
Transport scaling gives the factor r^(sigma-alpha-1)(rv), and the
mark substitution gives the same radial factor for the collision
operator with row a(w/r). Thus NBB5.4 has the correct weights.

The full-mark interchange is absolute, uniformly on the sphere.
At r near zero, the test vanishes at the departure and only marks
bounded away from zero can reach it; the remaining radial power is
r^(sigma-alpha-1), integrable because alpha<sigma. At large r, a
nonzero collision requires r^p x to remain in the fixed test-position
projection. On the sphere this forces |v| bounded below, so departure
velocity is comparable with r. The physical collision integral is
O(r^(-1-sigma)); the remaining radial power is r^(-alpha-2), integrable.
The middle annulus is controlled by ordinary paired differences.

The annihilating functional therefore produces an admissible pair of
degree 2+alpha>beta_*, a contradiction. Positivity on the compact
sphere/profile space gives a strictly positive minimum. Rescaling the
row within the same admissible class proves the claimed pointwise
universal barrier inequality on the entire punctured plane.

## ANB5. Mollification, no point defect, and actual predictable laws

The derivative bounds used for position mollification are locally
integrable uniformly in velocity:

    |Phi_x| <= C |x|^(alpha/p-1),
    |Phi_vv| <= C |x|^((alpha-2)/p).

The first exponent is greater than -1 because alpha>0; the second
is greater than -1 because alpha>1-sigma. Fubini on x-slices with
x!=0 identifies the v derivatives distributionally, and on v-slices
with v!=0 identifies the x derivative. The exceptional coordinate
slice has zero Lebesgue measure. Hence no extra point distribution
is hidden at the origin. Dominated convergence with these bounds
makes the position-mollified function C1 in x and C2 in v everywhere.

At each actual departure one fixes its entire predictable row profile
while convolving the universal inequality in position. Since the
inequality already holds for every profile at every shifted point,
no derivative or shift of the actual coefficient is introduced.
Small-mark integration is paid by the derivative bounds, and the
full tail by alpha<sigma.

For the global increment estimate, write
a=|h_x|^(1/p)+|h_v|. Near the origin the growth bound pays both endpoint
values by C a^alpha. Far from it, dilation to the unit sphere gives
increments of size at most (a/rho)^p in x and a/rho in v. The segment
stays in a compact annulus; the derivative bound gives
C a rho^(alpha-1)<=C a^alpha. This proves the global anisotropic
Holder increment bound, preserved under positive position convolution.

The actual stable maximal tail bound is conditional on retained
initial history and uses only the upper jump bound and even annular
drift cancellation. Its b-moments are finite for b<sigma. Applying
the increment bound to X_T-X_0 and V_T-V_0 gives precisely

    C[T^(alpha/p)|V_0|^(alpha/p)+T^(alpha/sigma)].

The integrated-noise position exponent is
(alpha/p)(1+1/sigma)=alpha/sigma. No initial-position term remains.
For compact stopping times the same estimate follows from the maximum
on [0,T]. Choosing a moment exponent strictly between alpha and one
pays uniform integrability of stopped endpoint increments, including
velocity overshoots. The jump Ito formula is legal for the smoothed
function because small marks are locally quadratic and the global
tail grows with power alpha<sigma.

Fatou first removes compact stops and then removes position smoothing.
The positive convolved potential tends to infinity at the origin and
to the desired power elsewhere. The box consequence follows from
rho<=C r there; under T<=R^sigma and |V_0|<=MR both endpoint terms
are at most C_M R^alpha. Galilean translation preserves the jump
assumptions and gives the stated relative-velocity form.

## ANB6. Remaining boundary

All nonlocal compactness, full-mark Fubini and actual-law steps needed
for the stated theorem are supplied. The proof uses sigma>1 at the
positive-flux input and at the uniformly integrable punctured-origin
mass bound. It does not produce a new arbitrary-set spatial estimate,
strip Green density, Harnack comparison, or a resolution of the
general time-dependent, position-dependent kernel problem.

Independence disclosure: I independently audited NAE and had discussed
the generic normalized-compactness route with its author. I did not
write the NBB separation, Mellin construction, or position-uniform
endpoint refinement; all are reconstructed above from the frozen source.
