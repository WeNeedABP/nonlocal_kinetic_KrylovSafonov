# Independent audit of the positive Fourier velocity-measure test

Date: 2026-11-17 UTC. Auditor: `/root/alternative_route`.
Audit result: **NO_GAP_FOUND**, with the explicit scope below.

## Frozen candidate and sources actually inspected

The candidate is PFM27 v1,
`../notes/joint_current_positive_fourier_velocity_measure_kinetic_bound.md`,
Git blob **9fcdd85a97f805e670c945fbc02c61395c7ac308**.
I read its complete text and independently reconstructed all displayed
inequalities and the phase test. I also read the complete supporting SFM27
v1, `../notes/joint_current_stationary_natural_flux_and_paired_phase_obstruction.md`,
blob **a1c899ff447bc315c504a12085d91cd1f0544b0b**, including its full-row
bound, velocity cutoff passage, and exact paired-product Fourier expansion.
This audit does not rely on a projected natural process or an assumed
velocity-periodic model.

## 1. Full-row bounded test and uniform translated spread

For a bounded C2 velocity test F, the paired original-even representation
of the natural generator gives a uniform bound by its Cb2 norm. On small
marks the centered F difference is quadratic. Each ratio correction
`g(v+-w)/g(v)-1` is linear, and multiplies a linear F difference. Their
product is quadratic, so its integral is finite for every `0<sigma<2`.
On the complete large-mark region the uniformly bounded row integral of
`g(v+w)/g(v)` pays the bounded receiving difference. This retains the
canonical ground drift and the full receiving tail.

For `h_c(v)=(e.v-c)^2/[1+(e.v-c)^2]`, freeze the center at
`c0=e.v` only while evaluating the generator at that v. Then the
departure value is zero and every receiving difference is nonnegative.
The fixed mark region `1<=|e.w|<=2`, `|w|<=3` gives a strictly positive
structural lower bound, uniformly in v, because the ground has a bounded
logarithmic gradient. The fact that c0 was selected from the evaluation
point does not differentiate c0 or alter the test function in that
generator evaluation.

The Cb2 distance between h_c and h_c0 is bounded by `C|c-c0|`, using
the bounded first three derivatives of the one-variable rational profile.
Thus the generator stays positive near the center. Away from that fixed
neighborhood, h_c has a structural positive lower bound and the uniform
generator bound gives exactly `L h_c>=A-B h_c`. The bounded-test forward
identity and an integrating factor prove PFM6. A common full-measure set
for rational centers, followed by the uniform continuity in c, proves
PFM7 simultaneously for all real centers. Evaluating this lower bound at
a measurable center therefore does not differentiate that center.

## 2. The exact phase identity and absence of an acceleration term

From the complex-measure identity

    integral exp(-ikx) mu_t(dx,dv)=exp(-i phi(t)) alpha_t(dv),

with alpha_t positive, multiplication by `exp(-i phi(t))` after complex
conjugation gives the stated real identities for `sin(kx-phi)` and
`cos(kx-phi)`. They hold against every bounded real velocity test.
The signs in PFM9--11 are consistent with this convention.

Apply the actual weak equation to
`zeta(t) sin(kx-phi(t)) f_c0(v)` for one fixed center c0. The zeta'
term is zero by the sine identity. The transport and phase derivative
combine into

    k integral [r-phi'(t)/k] f_c0(v) alpha_t(dv).

There is no unweighted first-moment requirement: for fixed c0,
`r f_c0=h_c0+c0 f_c0` is bounded. Compact velocity cutoffs can be
removed with the uniform full-row bound and bounded transport factor.
The actual collision is the sine-weighted full `L_q^g f_c0`; no
receiving loss has replaced it.

Testing all rational centers on one common full-measure time set and
then using their Cb2 continuity permits the same-time substitution
`c0=phi'(t)/k`. This yields PFM11 and its nonnegative coercive left
side. It is a selection after the weak identity, so no derivative of
`phi'/k` is needed. The bound on the right remains the structural
Cb2 bound of f_c, uniform in c. Thus the claimed absence of a phase
acceleration cost is an exact consequence of the positive Fourier
measure, not a discarded moving-test term.

The extra comparison `alpha_t>=delta_t mu_t^V`, together with the
positive-age velocity spread, then gives PFM14. This comparison is
separate from the automatic upper bound `alpha_t<=mu_t^V`.

## 3. Exact finite paired products

The pair expansion has spatial frequencies `0,+-k_j,+-2k_j`, zero
coefficient `A_j=1+b_j cos(2 ell_j r)`, and positive `+2k_j`
coefficient `b_j exp(-2i phi_j)/2`. Under
`k_j>2 sum_(i<j) k_i`, the largest nonzero signed digit cannot cancel
all lower digits. This proves the exact zero coefficient and the exact
highest coefficient `2k_N`, without any averaging in the velocity
frequencies or asymptotic Fourier orthogonality.

Both the full velocity marginal and its highest positive Fourier
coefficient retain the identical product of every lower-index A_j.
Their ratio is `b_N/[2 A_N]`, so the lower comparison PFM17 follows
pointwise, including the endpoint amplitudes a_j=1. Applying the
previous result at k=2k_N gives

    k_N b_N/(1+b_N)<=Cf/kappa_a,
    a_N^2 k_N<=3 Cf/kappa_a.

The constant 3 uses exactly `b_N<=1/2`. The strong spatial
dissociation implies `k_N>=3^(N-1)`, hence uniform forward solvability
of every prefix forces a summable geometric majorant for a_N.
The upper product is uniformly bounded; its normalization has the
strictly positive lower bound `product (1-b_j)>0`. This gives a
common density domination by the base probability, even if a finite
number of early factors vanish somewhere. Weak limits cannot be
singular with respect to that base. Fixed phase data across prefixes
additionally give uniform product convergence.

## 4. Scope and remaining obligation

The audited theorem applies to one scalar transported position, full
real velocity, the complete natural generator, and the explicit
positive complex-measure phase structure. It permits arbitrary time
dependence of the common original-even row, C1 scalar phase motion,
and arbitrary measurable velocity frequencies in the finite product
test. It does not impose a stationarity or bounded-acceleration premise.

The positivity and lower velocity comparison are strong hypotheses.
They do not hold for general Fourier velocity coefficients, a freely
transported pair with a common velocity phase, or a generic native
two-color graph. The proof supplies no conditional velocity spread at
raw position, no common spatial occupation, and no Hölder resolution.
Those limitations are correctly stated by PFM27 and are retained by
this audit.
