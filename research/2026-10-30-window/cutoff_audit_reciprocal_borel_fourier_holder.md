# Independent original-classical and clock audit of the full reciprocal Fourier class

Date: 2026-10-30. Reviewer: `/root/fixed_cutoff`.
Candidate RBF: `root_reciprocal_borel_fourier_holder.md`, reviewed Git
blob `54ad394e5dbfd4546677819d713429c7a4749ebf`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: genuine separate worker, complete
reading and reconstruction of RBF plus complete RCG, BCR, PEA, BCS,
SCH and RSH source statements/proofs needed for this interface. The
inherited STF/STE/DSC/OCM/OLU/TFS machinery is retained at the already
audited scope listed in SCH/RSH, not re-proved in this review. LFC has
a separate analytic reviewer; its special sigma/2 calculation was
also reconstructed independently below.

VERDICT: NO_GAP_FOUND in the stated d=1 supplied-global-class theorem
and its added original-classical/clock/two-limit interface. This is
not a formal certificate and not an unrestricted-kernel result.

## 1. The scalar reference really supplies the required null-set payment

BCR's scalar reference is k_base(v,w)=a0 g(v). Since g is continuous,
bounded and uniformly positive, constant-small-mark finite-proposal
approximants have uniform stable bounds and converge through the usual
smooth-test martingale compactness to an actual reference law. The
prescribed test generator is phase-continuous, so no arbitrary-Borel
existence theorem is being assumed in that identification.

PEA applies with the real Hilbert space H=R, b(t,z)=a0 g(v), c(t,w)=1.
Both factors are bounded, the multiplier remains in the fixed stable
interval, and the reference law has zero symmetric drift and no
continuous velocity covariance. PEA's phase-occupation conclusion
requires neither an initial density nor an initial moment. In
particular it applies to either anchor/tag initial law. It is used
here only for absolute continuity of dt times phase occupation.

Exact source blobs checked: PEA
`6b070a27abe74cc07f319026ce1036ddfd7f0b54`; BCR
`410ff5f5412a4c820db4fed9a6b8d607264bded4`.

## 2. Principal-mark truncation works for the full Fourier measure class

The perturbation is switched off when |z|<delta in its PRINCIPAL mark
variable. On original velocities where chi is nonzero, |v|>=v_*>0.
Thus gamma_delta=k_ext^delta/(a0 g) differs from one only when
|w|>=delta v_*^2. Its ratios lie in a fixed positive interval, and
the reference intensity of the changed mark set is uniformly finite.
The finite-rate stochastic exponential is a true positive martingale
with finite second moment; its logarithm is a finite jump sum plus
a finite compensator. Its conditional mean given the initial sigma
field is one, so initial positions, velocities and label probabilities
are all preserved.

Every finite truncation is therefore an exact actual original state
law, strictly equivalent to the scalar reference. This transfers all
phase-time null-set statements needed for the a.e. original PDE and
the a.e. agreement with the supplied global extension. The quantitative
likelihood bound need not be uniform in delta: only equivalence is
used for this step.

Evenness of Gamma in the principal mark gives evenness in w at each
original base. Hence the finite truncation-drift correction is zero.
No Fourier-frequency truncation, clock approximation, or continuity
of the full measure kernel in its mark variable is needed.

On a stopped compact original velocity set, omitted marks satisfy
|w|<delta v^2<=C delta. The multiplier difference is bounded by the
fixed variation budget, and the centered test increment is bounded
by ||D_v^2 test||infinity |w|^2. Its integral is at most
C_j ||D_v^2 test||infinity delta^(2-sigma). The individual classical
Hessian and kinetic normalization may enter C_j. Choosing delta_j
after fixing that prelimit test pays a debit 1/j; no unjustified
uniformity in its derivatives is needed.

The corresponding reciprocal principal target is simply the same
BCS Fourier measure multiplied by 1_(|z|>=delta). It has identical
variation and digit bounds for every delta, including after the
kinetic/Galilean normalization. This closes the finite-original-law
to-uniform-target interface without constructing the full original
arbitrary-Borel martingale problem.

## 3. Reciprocal principal coefficient, drift and receiving pole

Write r=1/v and use the LINEAR original-mark coordinate z=-r^2 w.
The transformed clock density contributes r and this linear mark
substitution contributes r^(2sigma), so the principal multiplier is

    r^(1+2sigma) k_ext(y,s,1/r,-z/r^2).

On the live cone, g(1/r)=r^(-1-2sigma) and chi=1. The resulting
coefficient is exactly a0+integral exp(i[n y+m r]) Gamma_(s,z),
with no additional state multiplier or phase cutoff.

The actual nonlinear receiving increment is psi_r(z)=r z/(r-z).
It differs from z by O_K(z^2) near zero. Pairing in the ORIGINAL
even mark, the difference of bounded Lipschitz test values is at
most min(2A,C_K Lip(test)|z|^2). Integrating gives order sigma/2,
while the remaining finite-rate marks cost C_K A. This comparison
never estimates Gamma at two different marks, and thus remains valid
for arbitrary Borel mark dependence. RCG's exact PV cutoff calculation
retains the transformed non-even drift; setting it to zero would be
wrong, but RBF does not do so.

For a normalized reciprocal plane wave the physical Lipschitz norm
is |eta|/ell. Multiplying the physical generator by ell^sigma gives
precisely C[ell^sigma+ell^(sigma/2)|eta|^(sigma/2)]. This is uniform
over every finite principal-mark truncation.

The receiving-plane approximation near original v=0 is paid in RBF:
modify the composed bounded test only on |v|<1/N. From live departure
velocities, the landing region has O(1/N) jump rate because the
corresponding original marks stay a fixed distance from zero. A jump
lands exactly at zero with probability zero, and the live cone exits
before any possible continuous passage to zero. Bounded convergence
passes the stopped identity with the actual reciprocal exit value.
No global C2 property of exp(i eta/(ell v)) is being assumed.

## 4. The Fourier comparison is uniform at the scope actually needed

Pasting the exact BCS target after the cone exit keeps ONE deterministic
principal coefficient before and after the exit. Only its remainder
has a history flag. A measurable target continuation is available from
the BCS finite-proposal approximations and their unique pointwise weak
path-law limits; these kernels are Borel in the starting time and phase.
The actual exit jump is retained. Its reciprocal velocity may be large,
but BCS's estimates are uniform over all initial probabilities.

For eta_u=eta+(t-u)xi and the free damping P0(u,t), the lower-order
remainder integrates to at most

    C ell^sigma T
      +C ell^(sigma/2)
         [integral P0|eta_u|^sigma du]^(1/2)
         [integral P0 du]^(1/2)
    <= C_T ell^(sigma/2).

The principal Fourier operator has norm epsilon/a0<1 on all bounded
characteristics, with the pre-shift velocity symbol and the correct
positive frequency shift (xi,eta_u)->(xi+n,eta_u+m). Subtracting the
two actual identities and rearranging this contraction gives the
uniform characteristic difference. The calculation does not require
either law to have a phase density or a velocity first moment.

Only fixed smooth tests are recovered by Fourier inversion. A fixed
nonzero ell does not acquire an L2 occupation density merely from
this comparison. The error must vanish first, as RBF explicitly does.

## 5. Random clocks and the ell-dependent shear do not change the constants

The exact original-to-reciprocal normalized map is

    u'=v0 u+ell y,       y'=-y/v0,

with absolute Jacobian one, and du=R du' on the positive prefix.
Its random initial clock u'_0=ell y0 lies in an interval of length
O(ell). Disintegrating the initial clock and phase gives target laws
with one common positive elapsed-time buffer before the observation
strip. BCS is uniform over those starts; Jensen retains the L2 bound
after mixing them. No rare-event probability appears in the constant.

For a fixed smooth compact phi(u,y), its image is
phi'(u',y')=phi(u'/v0+ell y',-v0 y'). Its support stays in one compact
strip and its first two spatial derivatives are bounded uniformly
for small ell and the allowed compact set of v0. Splitting the spatial
Fourier integral at |xi|=1, and using the second derivative above
that frequency, proves the required uniform L1 Fourier bound.

For nonnegative phi the positive pre-exit weighted occupation is at
most (1/v_-) times the full pasted target comparison. The latter has
the BCS L2 bound; the Jacobian preserves the test L2 norm. Original
stable maximal estimates pay the cone-exit event by C ell^sigma.
This proves the fixed-smooth-test conditional estimate RBF5.3 with
constants independent of the past-event probability and truncation.

## 6. Both limits and the final-time geometry are legitimate

In each fixed-alpha INNER original sequence, ell_j=r_j r tends to
zero for each fixed normalized restart and scale r. The smooth test
is fixed before this limit, so its finite Fourier norm is harmless.
The resulting inequality against every nonnegative smooth compact
test identifies an L2 density: for a signed smooth test, approximate
its absolute value from above by nonnegative smooth compact tests
with converging L2 norms, then use Riesz duality. Uniform control of
C_phi by the test supremum is unnecessary.

Continuous past-cylinder weights pass through the tagged path/control
limit. Arbitrary positive past events follow by L1 approximation with
slightly enlarged entry support, then lower semicontinuity. The same
local entry-box L2 property survives the OUTER alpha limit. This is
exactly the property used in the saved density-cylinder communication
argument; no global limiting Fourier representation is needed.

For original final time, the classical martingale construction runs
BACKWARDS into the available PDE past. Reflecting original position
restores X'=V while leaving the positive velocity cone unchanged.
The original time reversal changes n to -n (with a unit phase), and
the position reflection composes the arbitrary Borel clock with an
affine reflection. Both remain within the supplied Fourier class.
Thus all required short actual-law horizons lie in the expanding
backward classical domain even when the observation time approaches
original t=1. The reciprocal spatial coordinate is not being supplied
with a new terminal boundary condition. This is the original RSH
sharp-law geometry, not an unproved direct boundary estimate.

## 7. Exact supported conclusion

The reviewed argument removes mark regularity and common-profile
requirements from the d=1 reciprocal pullback of the full BCS class.
Arbitrary Borel clock/mark measures, including unrelated raw annular
profiles at all 0<sigma<2, are covered under the stated fixed global
Fourier variation and digit-complexity bounds. Constants remain
independent of kappa, clocks, mark variation and frequency magnitudes.

The supplied representation, bounded variation epsilon<a0, bounded
spatial digit cost, global g/chi data and positive cone are still
essential hypotheses of this theorem. None is obtained for a generic
kernel in the authoritative target. The unrestricted problem remains
unresolved after this audited proper-class result.
