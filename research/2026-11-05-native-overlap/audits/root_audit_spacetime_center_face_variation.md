# Independent audit of the absolute center-face calibration

Date: 2026-11-06. Auditor: `/root`.
Candidate: `../notes/receiving_geometry_spacetime_center_face_variation.md`.
Frozen Git blob: `ec964eaddd1b9f31482ee2831e8e99b9fe61468d`.
Verdict: **NO_GAP_FOUND in the stated absolute-variation obstruction.**

The complete candidate was read and its packet, full stable source,
linearized face and nonlinear error were reconstructed. The exact
GCF face used has source blob `0d16a2ed6474a7bb97a476bedd7ea19bf88a5cf1`.
This is a method obstruction at fixed `0<sigma<1/2`, not a native
complementary failure family or a counterexample to the target.

The two-polynomial recursion preserves coefficients in {+1,-1}
and gives the squared-norm sum 2N by direct cancellation. The prefix
bound follows by recursively decomposing into signed shifted dyadic
blocks; their square-root sizes form a geometric series. Summation
by parts against `|k-Nt|^sigma`, whose maximum and variation are
O(N^sigma), proves the uniform full-row source estimate. Each mode
is transported exactly, and the field's amplitude tends uniformly
to zero at rate N^(-sigma).

For the two fixed center laws, the variance densities differ:
at the nonzero tilted mean, the tilted variance density vanishes
while the untilted one is positive. Their difference has a nonzero
Schwartz Fourier transform K. Choosing one of the polynomial pair
by the exact squared-norm identity supplies L2 mass at least cN
for the translated K packet. Its L-infinity norm is bounded by
the absolutely summable integer translates of K. The two exterior
tails beyond [0,N] have uniformly bounded L2 mass, so its L1 norm
on [0,N] is at least cN. Spatial sine integration on the fixed
interval and the change p=Nt give the claimed linear face norm.

The rational moment formula for J A is exact: differentiating
`rho Sigma=M2-M1^2/M0` yields the three displayed moment derivatives.
Its linearization has weight `(v-beta)^2 pi`, hence exactly the
Fourier packet above. For the nonlinear error, expand each power
of the free-transport packet into spatial frequencies ell N.
The zero frequency has zero spatial derivative. For ell nonzero,
time Plancherel contributes `1/(|ell|N)` while the squared spatial
derivative contributes `(ell N)^2`. The bound on the polynomial
pair then gives GAV15, with at most exponential constants in the
power. The factorial exponential series is summable. The resulting
nonlinear derivative norm is smaller than the linear norm by
N^(-sigma), and the undifferentiated rational coefficients have
the same relative error. This verifies GAV9 and the divergent
absolute variation `N^(1/2-sigma)`.

The Gibbs density is uniformly comparable with its constant-field
law on the fixed center interval, so its covariance stays positive.
The source, actual receiver heights and Legendre seed bounds are
uniform throughout. Finally, integration of the exact signed GCF
continuity equation retains the two time faces and two spatial
faces, all bounded. Absolute variation diverges while the signed
total stays bounded. Any future propagation estimate must keep
that distinction; this audit supplies no obstruction to a suitably
signed GSE argument.
