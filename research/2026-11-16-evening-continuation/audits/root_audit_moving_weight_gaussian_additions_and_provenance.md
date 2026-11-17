# Audit of the moving-weight Gaussian formulas and inherited telescope obstruction

Date: 2026-11-17 UTC. Reviewer: `/root`.
Status: CHECKED as a reconstruction plus the declared Gaussian/weight additions.

Frozen source: MPT26 v2,
`../notes/fourier_moving_mark_weight_blocks_positive_heat_potential_telescope.md`,
blob `f0ef3f32cfd9d6534d6c7a553c7871981e34f38e`.
The complete v2 and the complete inherited SMT source were read.
Root suggested testing the normalized moving weight and then recovered
SMT after v1 was frozen; that co-development/provenance correction is
explicit. The main countercalibration is NOT a new result of this window.

## Exact inherited scope

SMT, blob d89d9d3fd760f6ad426570d90a2baad3838e5df0, already supplies
the balanced annular row, actual stationary projected kinetic law,
normalized moving mark weight and linear-in-scales positive cost versus
a bounded fine face. Its stable kinetic copy is a genuine actual-copy
test. MPT v2 correctly credits this and preserves v1 separately. The
Gaussian specialization does not supersede the stronger inherited copy
interpretation and is not a subtractable reverse jump generator.

## Gaussian stationary specialization

The finite annular perturbation permits an explicit conservative
interlacing construction. Its Haar adjoint vanishes because each annular
cosine flux is exactly balanced; the finite perturbation justifies the
bounded-operator forward uniqueness used for stationarity. Smooth compact
initial densities with constant periodization exist by a smooth partition
of unity. Independent such X_0 makes X_t modulo the period uniform
conditional on the entire velocity path. No wrapped kinetic drift is
assumed for the underlying real process.

Writing r=2/sigma, the covariance derivative has determinant
tau^(2r)(r+3)(r-1)/12>0, so its asserted monotonicity is correct.
The only nonconstant coefficient Fourier mode is (0,n_j). Common
Gaussian convolution damps it by exp(-theta a_tau^2 n_j^2), and Haar
integration of its square yields MPT9 exactly. On each declared age
interval a_tau n_j lies in one fixed compact subset of (0,infinity),
so both the mark weight and the amplitude gap have a fixed positive
lower bound. The disjoint logarithmic intervals prove MPT12 while
bounded coefficients give the uniform potential face.

## Real Gaussian initial input

With prior covariance I and observation noise covariance 2theta Sigma,
the conditional mean of V is e_v^T C_theta^(-1)y and its conditional
variance is 1-e_v^T C_theta^(-1)e_v. Raising the observed Gaussian
density to gamma changes its normalized covariance to C_theta/gamma.
Consequently its cosine-square average is exactly
[1+exp(-2n_j^2 m_theta/gamma)]/2. This reconstructs MPT14, including
the determinant prefactor. On the jth scale, n_j^2 s_theta has the
uniform expansion 2theta(n_j a_tau)^2+O(n_j^(-2)). Thus the same
positive gap persists on all sufficiently high annuli. The linear
uncentered term is exponentially small in n_j^2; the constant term
has the favorable Gaussian contraction sign.

This is an actual INITIAL input snapshot only. The note correctly
does not claim that this real Gaussian law remains Gaussian at later
physical times. The separate periodic construction supplies its own
all-time stationary realization.

## Moving-weight derivative

Differentiating tau min(1,|w|^2 tau^(-2/sigma)) gives MPT15. The two
pieces agree at the moving boundary, so no delta boundary appears.
The positive outer mass derivative is 2c_sigma/(sigma tau); the
negative inner derivative has exactly the same absolute mass. This
proves both identities in MPT16 and total variation 4c_sigma/(sigma tau).
The full product-rule term in MPT17 therefore cannot be discarded
because its unweighted signed mass is zero. Its generic size is
nonintegrable in logarithmic age. A dilation likewise changes the
mark measure, so the unweighted Hao--Zhang telescope is not available.

No material algebraic gap was found. The actual signed density current
can vanish throughout this test while the positive markwise substitute
diverges. Neither spatial occupation nor target Holder regularity is
refuted. General PHASE occupation is separately excluded by the inherited
AVS construction; any positive occupation route here must be formulated
for actual time and position with its exact additional premises.
