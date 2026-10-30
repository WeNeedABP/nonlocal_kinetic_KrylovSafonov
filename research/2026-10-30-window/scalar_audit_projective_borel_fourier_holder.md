# Independent audit of the projective Fourier pullback interfaces

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.
Reviewed source: `cutoff_projective_borel_fourier_holder.md` (PGF),
final reviewed git-blob hash `b42cc7aa112bac53e4c4a220dc4c9ce545d8522e`.
Verdict: NO_GAP_FOUND in the reconstructed interfaces below, conditional
on the stated inherited PEA, SDH/FSD and original-classical realization
theorems at their recorded scopes. This is not formal verification of
their entire dependency tree and is not an unrestricted-target claim.

The initial source `4867e5a50d159335344b98b7ef2e01912980a9ae` omitted the
small-jump truncation in its drift-correction sentence. The author has
inserted the exact indicator `1_(|w|<=1)` in the reviewed version. This
matters when sigma<=1, because the full large-jump first moment need not
exist. No further correction was needed in the interfaces checked here.

## APG1. Inputs and scope reconstructed

Read PGF completely. Re-read PEA's complete statement and proof,
`../2026-10-29-window/root_factorized_power_occupation.md`, especially
PEA1 and PEA6; SDH's complete all-dimensional statement and interfaces,
`../2026-10-29-window/trace_sparse_fourier_holder_all_dimensions.md`;
FSD's complete statement and proof,
`../2026-10-29-window/trace_finite_spatial_generator_density.md`; and
BCR's original-law construction and null-set payment,
`../2026-10-29-window/coupling_borel_clock_reciprocal_holder_realization.md`.
The separate LFC and one-dimensional RBF generator audits by this reviewer
are in `scalar_audit_lower_order_fourier_comparison.md` and
`scalar_audit_reciprocal_borel_fourier_generator.md`.

PEA requires an EXISTING actual conservative law, fixed stable bounds,
zero symmetric-truncation drift and continuous velocity covariance, and
a bounded strongly measurable REAL Hilbert factorization of its actual
multiplier. It supplies phase occupation AC uniformly over all initial
probabilities, without an initial moment. PGF applies it only to its
separately constructed angular baseline. The finite-principal-mark
likelihood transfers AC, not a cutoff-uniform quantitative density bound.

SDH/FSD supply actual deterministic target laws and buffered spatial L2
occupation from every initial probability. PGF retains their spatial
complexity hypotheses and strict variation ratio epsilon/a0<1. It does
not infer those hypotheses from stable ellipticity. Its conclusion is
local in one fixed positive velocity cone.

## APG2. Angular factorization and baseline realization

On the compact support of chi0, the matrix J(v) is invertible and its
singular values have fixed positive lower and finite upper bounds.
Consequently B(v,theta)=v1^(-d)|J(v)theta|^(-d-sigma) is smooth and
strictly positive there. The convex patch
`b=1+chi0(B-1)` is globally positive and bounded, with uniform angular
derivatives of every fixed order. It equals B on the live cone and 1
outside a compact velocity set.

Extend `a0 rho(z)b(v,z/|z|)` on the period-four cube by zero near its
boundary and the origin, taking rho radial and equal to one on the
unit sphere. Its Fourier coefficients beta_n(v) are real and even in n.
For any integer p>d/2,

    sup_v sum_n (1+|n|)^(2p)|beta_n(v)|^2 < infinity,
    sum_n (1+|n|)^(-2p) < infinity.

Thus PGF's real ell2 factors are bounded and their scalar product is the
absolutely convergent cosine Fourier series evaluated at w/|w|. This is
exactly a0 b(v,w/|w|). The Fourier normalization pi/2 is correct for
period four, and no extra factor two is needed when summing over all
n in Z^d. Uniform derivative bounds of higher order also give strong
continuity of the first ell2 factor; dominated summation gives that of
the second. The latter is even in w. This works unchanged for d=1.

For the actual baseline, a scalar lambda0-stable reference plus finite
accepted proposals on |w|>delta is literal. Every approximant is even.
Its compact smooth-test error relative to a0 b is O(delta^(2-sigma)),
uniform in state. The prescribed limiting test generator is continuous
in velocity by dominated convergence. Stable compact containment and
localized martingale passage therefore identify the intended generator,
not an unspecified relaxed row. The limiting continuous velocity
covariance vanishes with the small-jump second-moment rate. Arbitrary
initial probabilities follow by initial tightness; no first moment of
large jumps has been inserted. These are exactly PEA's hypotheses.

The finite-principal-mark perturbation is supported in
|w|>=delta/M_J, with likelihood ratio between 1-epsilon/a0 and
1+epsilon/a0. The finite deterministic proposal-rate bound gives a true
strictly positive finite-horizon likelihood. The drift correction is

    int 1_(|w|<=1) w(k_ext^delta-k_base)nu(dw)=0,

an absolutely convergent odd integral. The principal truncation removes
only |w|<M_inv delta; paired C2 test differences pay its
O(delta^(2-sigma)) debit. Its dependence on the individual original test
and scale is allowed before choosing delta_j. Hence the unchanged BCR
AC/null-set interface applies to each such original law.

## APG3. Exact projective jump and clock calculation

Write r=F(v), so v1=1/r1 and v_perp=r_perp/r1. Solving z=J(v)w gives

    w1=-z1/r1^2,
    w_perp=z_perp/r1-r_perp z1/r1^2.

Substitution gives, component by component,

    F(v+w)-F(v)=r1 z/(r1-z1).

This verifies the full vector formula, including its transverse
components. For |z| small relative to the live lower bound for r1,
the difference from z is `z z1/(r1-z1)`, bounded by C_K|z|^2.
The pole hyperplane is a null set for the actual jump compensator.

The clock s=X1 has dt/ds=1/v1; with Y=(t,X_perp), its exact transport
is dY/ds=(1/v1,v_perp/v1)=r. Further,

    (1/v1) B(v,w/|w|)|w|^(-d-sigma)dw
       =|det J(v)| |J(v)w|^(-d-sigma)dw
       =|z|^(-d-sigma)dz.

Thus the principal coefficient is exactly the displayed Fourier target
with Gamma_(s,z), also for Gamma^delta. There is no comparison of Gamma
at nearby marks and therefore no missing mark regularity premise.

Pairing the original even mark before substitution gives PGF4.5. This
retains the induced nonlinear drift. It does not replace an unpaired
receiving PV by a symmetric principal PV and silently discard a drift.
For a plane wave, each small-mark receiving error is bounded by
min(2,C_K|eta||z|^2). Radial integration against the d-dimensional stable
measure is O(|eta|^(sigma/2)); the complement has finite intensity and
costs O(1). At scale ell the error is therefore

    C_K[ell^sigma+ell^(sigma/2)|eta|^(sigma/2)].

The constants are independent of principal cutoffs, Fourier frequencies,
and all Borel clock/mark oscillations. LFC applies with lower order
tau=sigma/2, whereas the actual reference damping has order sigma.

## APG4. Receiving tests and normalized spacetime geometry

The exact composed exponential may oscillate without a limit near v1=0
and has unbounded derivatives at large transverse velocities. Cut it
smoothly only in |v1|<1/N and |v|>M while retaining its exact values near
every live departure. From that compact live cone,

    rate{|v1+w1|<1/N} <= C/N,
    rate{|v+w|>M} <= C M^(-sigma).

The first estimate follows by integrating the d-1 transverse variables,
leaving C|w1|^(-1-sigma), with |w1| bounded away from zero. Both bounds
pay the generator error and the actual exit receiving value. They use
bounded exponentials, not a moment of the projective overshoot. A
continuous cone exit stays away from the singular hyperplane. Thus the
stopped Dynkin identity with the exact exponent is justified.

The target law is appended from the retained exit phase. Existence of
this continuation comes from SDH/FSD and its measurable initial-state
kernels; it is not inferred from LFC. The discrepancy is zero after
exit and has the preceding uniform bound before exit. Hence LFC gives
only the stated fixed-test weak comparison, which is sufficient here.

Directly substituting the original kinetic coordinates yields

    u'=v01 u+ell y1,
    y1'=-y1/v01,
    y_perp'=y_perp-(v0_perp/v01)y1.

The absolute spacetime determinant is one. Its inverse is exactly
PGF6.2. For fixed smooth compact original tests, the resulting target
tests have uniformly compact supports and bounded spatial derivatives
of any fixed order. Their spatial Fourier L1 norms are therefore
uniform, and their spacetime L2 norms are unchanged. The shear is only
a test transformation: the target coefficient was already normalized
by a scalar kinetic dilation, which preserves the allowed lattice or
finite-generator support.

At a normalized original restart, the clock offset is ell y01. The
fixed buffered observation window is a positive distance after all
these offsets once ell is small. Conditional target occupation bounds
are uniform over every conditional initial probability; mixing them
retains L2 by convexity. On the live segment du=(1/V1)du' has bounded
factor, and the original probability of cone exit over the shrinking
physical horizon is O(ell^sigma). This proves the displayed smooth-test
occupation bound with a vanishing, test-dependent error.

## APG5. Limits and exact conclusion

At each fixed original alpha, ell_j tends to zero in the INNER
classical blowup. For every fixed test and bounded continuous past
weight the LFC and cone-exit errors vanish before any density assertion
is made. Smooth duality then gives the conditional L2 occupation bound.
The constants do not depend on the probability of the past event, so
the recorded SCH/SDH approximation of general past events is applicable.
The same uniform bound is weakly closed in the outer alpha limit.

The final-time reflection sends n to -n and leaves m unchanged, with
a harmless phase and reflected arbitrary clock dependence. Both allowed
spatial support conditions are preserved. The proof does not request a
new projective boundary trace at original t=1.

Subject to the explicitly inherited sharp-family and density-cylinder
communication theorems, PGF therefore extends the supplied projective
proper class to all d>=1 and all 0<sigma<2. The additional representation,
strict Fourier-variation ratio, spatial complexity condition and fixed
positive velocity cone are essential premises of this conclusion.
