# Root audit of the fixed-label comb and conditional-energy estimate

Date: 2026-11-14 UTC. Reviewer: /root.

Exact sources read in full:

- FCA v1, `../notes/fixed_label_projected_amplitude_gap_has_a_multilevel_comb_obstruction.md`, blob `7e13fa1d31aaa77772e11cfa9cc40552f9935a54`.
- CVE v1, `../notes/conditional_velocity_ground_energy_pays_projected_amplitude_loss.md`, blob `a4d18c94956a7f8d5facfcf7fd5c9e6c966b26a1`.

Result: **PASS for both stated frozen-prior theorems.** FCA refutes a
uniform age-averaged amplitude estimate for unrestricted phase priors
with one fixed coefficient. CVE proves such an estimate with an explicit
conditional velocity root-energy cost. Neither is a theorem about all
actual positive-age native populations. This is a written mathematical
audit, not formal verification or a resolution of the target.

## FCA: the coefficient is genuinely fixed and every tail is paid

The circle argument has a quantitative strict gap. The extra stable
convolution has a positive uniform component on the compact amplitude
range. Revealing that component only increases posterior information;
its uniform part has the uninformative binary potential 1/4. The first
two nonzero Fourier modes give the displayed lower variance. The
normalization between the centered bit and the binary bit contributes
the factor four in FCA8 correctly.

The nested spatial construction is finite for each N. Choosing each
subdivision number after its parent length is fixed permits all three
required separations: the reference smoothing scale is comparable to
the grid spacing, the age is much larger than that spacing, and the age
is much smaller than the parent interval. Later descendants move each
level-j grid point by at most half its child width. Stable L1 translation
therefore controls this collapse uniformly over every band and parent.

Wrapping into the generating parent is explicitly a comparison law,
not an asserted transformation of an observed output. The coupling
fails only when the actual output exits its parent. The boundary-grid
count pays bounded displacements, and the full stable tail estimate
pays every larger displacement, including jumps over other parents.
Thus inter-parent ambiguity is covered. The wrapped output identifies
its parent, so the perspective integral is exactly the mass-weighted
circle potential; no mixture denominator was replaced.

Both partial derivatives of p1^2/(p0+p1) have absolute value at most
one. The colored-L1 comparison is consequently valid with the stated
coupling factor. The good phase set occupies a fixed proportion of
each age band once delta_j/h_j is small. Nonnegativity on its complement
follows from stable data processing at that fixed age. The sum of the
disjoint band contributions is at least a fixed constant times N.
Velocity smoothing can be chosen sufficiently narrow for the finite
set of bands. One smooth coefficient with fixed zero and one plateaus
then labels every constructed prior, independently of N and age.

The affine special case also checks. Its stable age is
h^(sigma+1)/|h-t0|^sigma. Away from a fixed finite logarithmic interval
around positive t0, its logarithmic derivative is bounded away from
zero. The one-parameter Stieltjes telescope therefore applies. This
does not extend through arbitrary hidden mixtures, as FCA demonstrates.

As a diagnostic independent of the comb proof, root integrated the
two-atom Cauchy formula for (X,V)=(0,0),(-1,1), kappa=1,2 over
log h in [-11,3]. Adaptive scalar quadrature gave
0.06805026125478339, with reported error 1.18e-14. The saved discrete
probe's matrix entry for c=(0,1) was 0.06805023 at (80,240) quadrature
orders and 0.06805026 at (160,480). This checks one implementation
calibration only; it is not a numerical proof of FCA or a certified
optimization over priors.

## CVE: the missing hidden-mixture term has its exact cost

Scaling the observed output by h changes the stable age to kappa h,
while retaining every hidden spatial shift x/h. For fixed h all
components evolve under the same symmetric stable semigroup. The
quadratic perspective derivative is exactly minus int p Gamma(u):
self-adjointness gives int p[2u L u-L(u^2)]. There is no extra factor
two and no discarded large-jump term.

The posterior increment splits into the within-component increment
and the change of the hidden-x posterior. Weighting the first part by
p(y+w) gives its conditional Jensen bound. For the second part,
Hellinger distance bounds bounded-test variation. The normalization
of the two posterior measures is paid by
||a-(||a||/||b||)b|| <= 2||a-b|| in L2(m). This yields precisely the
factor 16 times the root-density translation energy in CVE9. Symmetry
of the stable jump measure permits the p(y+w) weighting in the total
Dirichlet integral. After integration, the shifts x/h disappear by
translation; they were not frozen across ages.

Stable convolution contracts each Hellinger translation distance by
the positive-kernel Cauchy--Schwarz inequality. It therefore contracts
the full root energy. The amplitude rectangle has logarithmic overlap
length at most log(kappa1/kappa0), so nonnegative Fubini bounds its
within-component contribution by the total initial c-squared mass.
The mixture cost has amplitude length (kappa1-kappa0)h, giving exactly
H after dh/h integration. This proves the displayed CVE3 constants.

The Student product source has finite root energy: small translations
are bounded by |w|^2 times the L2 gradient energy of its square root,
and large translations by four times its mass. Both stable integrals
converge for 0<sigma<2. Spatial singularity does not affect this proof.

## Native scope remains a concrete obligation

FCA's increasingly narrow velocity bumps do not satisfy a uniform
old-source posterior velocity anti-concentration estimate at its comb
bands. CVE's finite conditional root energy likewise does not follow
from such anti-concentration. The exact positive native use established
here is a literal product birth face. To use CVE on a later actual law,
one must prove its conditional velocity density and quantitative root
energy, or pay a physical-current substitute in the original chronology.
No marginal covariance, source smoothness at one time, or generic
bounded-mass argument supplies that missing premise.
