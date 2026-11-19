# Independent audit: subscale kinetic Cauchy single-density entropy payment

Date: 19 November 2026 UTC. Reviewer: `/root/kinetic_mollification`.

CANDIDATE_VERSION: `../notes/root_subscale_kinetic_cauchy_entropy_payment.md`,
Git blob `d0821129d649ddee93f9388dbfb7c63505110de8`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate, the complete
kinetic Cauchy input `duality_kinetic_cauchy_reverse_carrier_budget.md`,
blob `4a9168ad1eb25196cc028315b507eab448b079a3` (KC), and its independent
challenge audit. Reconstructed the two translation-entropy estimates,
the entropy-production symmetrization, the full radial integral, and the
physical/auxiliary generator coefficients. The arbitrary extra observer
is held fixed at each auxiliary age, exactly as declared.

SCOPE_CHECKED_AND_NOT_CHECKED: K1--K8 for every finite positive prior,
all `0<sigma<2`, `a>=1` with `a>1/sigma`, and every additional probability
convolution at fixed h. In particular the absolute single-density charge
is paid for either sign of the auxiliary direction. This audit does not
supply a common evolution for moving Bessel pair members, a source test,
a physical finite-matrix carrier identification, or a fine-face bound.

VERDICT: **NO_GAP_FOUND in this scope.** Mathematical review, not formal
verification.

## 1. Same-prior entropy comparisons

Both listed Gaussian covariance choices are comparable to
`diag(h^2 epsilon^2 I, epsilon^2 I)`, where `epsilon=h^(1/sigma)`.
Their full inverse quadratic form on `(s w,w)`, `|s|<=C_* h`, is therefore
at most `C|w|^2/epsilon^2`. Relative entropy between the shifted Gaussian
and itself is one half this form. Normalize the prior by its mass and
convolve both arguments with that same probability and the two remaining
observers. The integral log-sum inequality gives K3 with the factor M.
Translation reversal gives the other orientation without assuming that
an arbitrary prior or the final observed density is symmetric.

KC proves its polynomial density lower bound, bounded density, and
finite logarithmic moment by a direct two-compound-Poisson extraction.
Those statements imply its translation KL comparison for every phase
shift. Under the exact kinetic dilation, `(s w,w)` becomes
`(s w/h^(a+1),w/h^a)`, whose size is at most `C|w|/h^a` in the stated
slope range. The same-prior convolution contraction gives K4. Neither
argument assumes moments, a density, or finite ordinary entropy of the
original prior. Both bounds are on the same pair of observed measures,
so taking their minimum is legitimate.

## 2. Entropy production and the infinite background

For `eta(z)=(1+z)log(1+z)-z`, finite-annulus symmetry gives

    -int L_s z eta'(z)
      = (1/2) int nu_1(dw) int (z'-z)(log(1+z')-log(1+z)).

Let `D_gen(a||b)=int[a log(a/b)-a+b]`. At a fixed mark the sum of
`D_gen(1+z'||1+z)` and its reversal is the inner monotonicity pairing.
Integration over the even mark measure makes the two orientations equal.
Thus the displayed half-factor yields exactly the integral of one
orientation, as claimed in K5.

Pointwise log-sum, applied to the two-component vectors `(z',1)` and
`(z,1)`, gives

    D_gen(1+z'||1+z) <= D_gen(z'||z).

The subtraction terms are included, so no infinite mass is assigned to
the unit background. The right side is the ordinary equal-finite-mass
relative entropy. Hence K3 and K4 bound the K5 integrand with the same
M. The nonnegative monotonicity integrand also permits increasing mark
annuli directly.

At positive h, convolution with a positive Gaussian gives bounded smooth
z, integrable first and second derivatives, and finite mass. Its entropy
is finite since `eta(z)<=C_{||z||_infinity} z`. These facts justify the
finite-annulus pairing and passage of the generator against the bounded
`log(1+z)` test. The omitted small marks are controlled by the L1 second
derivative estimate; the outer marks have finite intensity. Alternatively
the nonnegative relative-entropy integrand and the explicit integrable
bound below give the same limit. Thus the assertion is valid for arbitrary
finite priors, not only compactly supported smooth approximations.

## 3. Full core and receiving tail

The order-one Levy radial measure is a constant times `r^(-2) dr`.
The Gaussian estimate on `0<r<epsilon` contributes at most
`C M epsilon^(-2) epsilon=C M/epsilon`. For the outer marks K4 gives
both the finite constant term `C M/epsilon` and the logarithmic integral.
Integration by parts gives exactly

    int_epsilon^infinity log(1+r/H) dr/r^2
      = epsilon^(-1)log(1+epsilon/H)
        +H^(-1)log(1+H/epsilon).

The last term is at most `1/epsilon`. With `H=h^a`, constants inside
the logarithm are harmless. Since `a>1/sigma` and `h<=1`,

    log(1+epsilon/h^a)
      <= log 2 +(a-1/sigma)|log h|.

This proves K6 with all marks and either slope sign. No relative-kernel
bound was substituted for the proved entropy comparison.

## 4. Signed generator weights and strict integrability

KC's Fourier convention makes the physical commutator symbol
`xi.grad_eta F_h`. Integration by parts in the slope gives
`-h^(a-1)L_h+(a-1)int_0^h s^(a-2)L_s ds` when `a>1`, and the lower
endpoint `-L_h+L_0` when `a=1`. Adding `q h^(a-1)L_h` therefore leaves
total variation of scalar weights at most
`(|q-1|+1)h^(a-1)`. Each generator's entropy test equals the negative
nonnegative production in K5. Taking its absolute value thus proves
K7, including negative q; no adverse generator is declared favorable.

Writing `delta=a-1/sigma>0`, the remaining integral is

    int_0^H h^(delta-1)(1+|log h|) dh
      = H^delta[(1+|log H|)/delta+1/delta^2], H<=1.

It is finite and tends to zero. The a=1 case is compatible with the
strict condition only when sigma>1, in which case delta is positive.
At the excluded critical equality the displayed certificate is not
summable, and the candidate correctly does not claim otherwise.

## 5. Scope retained

An arbitrary additional probability convolution can depend on h in the
statement of the pointwise bound: at each fixed h it is only a common
convolution in a KL comparison. Its h derivative is not included in K7
or K8. In particular the result cannot replace the exact moving-shear
terms in a pair entropy ledger. The proof pays the stated single-density
Cauchy sector and leaves those distinct currents visible.

ISSUES: no material issue found. The estimate is an all-prior, full-tail,
strictly subscale auxiliary error bound, not an unsmoothing theorem.
