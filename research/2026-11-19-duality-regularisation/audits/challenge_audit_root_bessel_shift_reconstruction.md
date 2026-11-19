# Independent audit of the Bessel shift-entropy reconstruction

Date: 19 November 2026 UTC. Reviewer: `/root/regularisation_challenge`.

CANDIDATE_VERSION: `../notes/root_bessel_shift_entropy_and_matrix_flux.md`,
Git blob `74dc324683e44ee46485688237fcb1f15681381e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete revised candidate and
reconstructed E1--E14, with particular attention to the elementary kernel
integrability proof, the infinite-background heat identity, and all Fisher
carriers. I also reread the earlier complete source
`challenge_bessel_shift_entropy_flux_coercivity.md`, blob
`17c91d6757853117d5e2172c1a5c98baca459756`, which I authored separately and
which was independently audited by the adjoint agent in
`../audits/duality_audit_bessel_shift_entropy_flux.md`, blob
`14a388026adaf092c727cce19af2234ab1682278`.

PROVENANCE RECONCILIATION: the candidate correctly identifies its shift
dissipation and matrix-flux conclusion as a reconstruction of that earlier
result. The earlier theorem allows arbitrary positive shift order; the
present reconstruction uses equal shift and observation orders. The
Gaussian lower bound plus Lp proof in E2 is a simpler distinct proof of
kernel-entropy finiteness. No additional flux closure is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: the fixed-m, finite-positive-prior auxiliary
shift-entropy budget and matrix-flux estimate E1--E14. Physical entropy
identities are first understood for the stated smooth approximants and
then with their displayed nonnegative bounds. The mixed Bessel transport
term, fine spatial closure, moving-m numerator, and unrestricted theorem
are not paid by this result.

VERDICT: **NO_GAP_FOUND in this scope.** This is mathematical review, not
formal verification.

## 1. The elementary finiteness proof works in every dimension

At m=1 the Gamma mixture restricted to q in [1,2] gives
`psi_1(v)>=c exp(-C|v|^2)`. Both psi_1 and its self-convolution have finite
second moments, so the negative logarithm is integrable against both.

For p>1 sufficiently close to one, Minkowski bounds the Lp norm of psi_1
by the Gamma average of `C_p q^(-d(1-1/p)/2)`. The negative moment is
finite precisely under the displayed strict inequality
`d(1-1/p)/2<b`. Young convolution gives the same Lp bound for psi_(2b,1).
The positive logarithm is also integrable: the first logarithmic integral
is bounded by a constant times `int psi_1^p`, while Holder gives

    int psi_(2b,1) log_+(psi_1)
       <=C_p ||psi_(2b,1)||_p
                   [int_(psi_1>=1) psi_1^p]^((p-1)/p).

These are finite. Thus the signed expansion in E2 is absolutely
integrable and Fubini is justified. Averaging the translated denominator
against psi_1 produces exactly psi_(2b,1). Scaling by sqrt(m) cancels the
common additive logarithmic constant because the two kernels have equal
mass. The constant is independent of m, as stated.

## 2. Data processing and the background do not change carriers

For each spatial fiber, compare the same mixture of translated psi_m at
numerator and denominator. The log-sum inequality bounds its relative
entropy by the mixing mass times the kernel relative entropy. Integrating
the fibers and the shift gives E4 for arbitrary finite priors. If the
spatial base is singular, this assertion is first a statement over that
base; after positive full-phase Gaussian smoothing it has the ordinary
Lebesgue-density form used below.

For each ordered pair u,v>=0, the logarithmic difference after adding one
is smaller in the same order. Hence the nonnegative symmetrized
expression E5 is bounded by its no-background counterpart. Equivalently,
the pointwise log-sum inequality for the common unit background bounds
the generalized relative-entropy density. Equal infinite background
masses are never subtracted as separate numbers.

## 3. Exact heat identity with infinite background

Let r=1+z and s=r translated by a fixed velocity mark. On a compact
positive Gaussian-age interval both are smooth, bounded above and below,
and solve the same heat equation with spatially constant matrix B_h.
The finite nonnegative relative-entropy density

    e(r,s)=r log(r/s)-r+s

satisfies the local identity

    partial_h e=div(B_h grad e)
                     -r |grad log r-grad log s|_(B_h)^2.

This identity follows by differentiating e and using the two common heat
equations; it introduces no ordinary entropy of the constant background.
Integrating against a cutoff chi_R moves the entire divergence onto
`div(B_h grad chi_R)`. Its error is bounded by
`C ||B_h|| R^(-2) int e`. Thus the cutoff estimate asserted in the
candidate is valid in this generalized-entropy formulation.

On positive age intervals, Gaussian score Jensen gives a finite Fisher
bound for z. Since `1<=r<=1+||z||_infinity`, the translated relative Fisher
terms are uniformly integrable in the shift, using that same Fisher
bound. Integration against the probability kernel and removal of the
cutoff therefore give E7. Pointwise Jensen gives E8 on the UNTRANSLATED
carrier r. Integrating positive ages and using E6 gives E9; the zero-age
limit is only an improper nonnegative integral and does not presume an
initial density or finite ordinary entropy.

## 4. Passive finite matrix and the three flux cross terms

At fixed m, the matrix numerator and Bessel-observed mass follow exactly
the same Gaussian heat evolution. The posterior matrix A_h is bounded
and elliptic, so its standard quadratic perspective identity gives E11.
Its total dissipation is bounded by the finite matrix-label variance
potential, at most a structural constant times M. No derivative of the
original coefficient is taken.

For E12, write `r=1+z`, `s_v=grad_v log r`, and
`D=J s_v-s_v`. Then `grad_v z=r s_v`. The matrix flux is

    -c_m int r s_v^T A_h(s_v+D)
        -c_m int z div_v A_h.(s_v+D).

Ellipticity gives `-c_m lambda0 I_v` from the first square. The
`s_v A_h D` term costs at most `c_m lambda0 I_v/4+C c_m Z_v`. The
`z div A_h.s_v` term costs at most `c_m lambda0 I_v/4+C c_m L_v`, since
`z^2/r<=z`. Finally `z div A_h.D` costs `C c_m(L_v+Z_v)`, using z<=r.
This leaves exactly the negative half-Fisher term in E12. Every cross
term has the carrier it actually requires: z for the coefficient label,
and 1+z for the convolved logarithmic-score mismatch.

The positivity comparison for the kinetic auxiliary matrix B_h pays the
velocity parts with weight `h^(p-1)`. Together with E9 and E11 this proves
E13. The weight is absent only when p=1. It cannot be discarded for the
natural stable choice p=2/sigma.

## 5. Remaining physical term and exact scope

The mass variational test is `S_h^*J log(1+z_h)`. It gives the matrix term
used in E12, the Gaussian commutator, and the positive-sign Bessel mixed
term in E14. The latter is still

    (b/m) int grad_v P_m z_h.grad_x log(1+z_h).

Its coefficient is fixed as the Gaussian auxiliary age tends to zero.
The shift budget does not make that spatial cross term uniformly small.
Nor is changing m free: it changes the positive matrix numerator and
invalidates the passive-label premise unless its variation is paid.
These limitations are correctly retained in the reconstruction.

ISSUES: no material mathematical issue found. The short earlier-audit
pointer in the candidate can be replaced by the full hash recorded at
the top of this report; that is a citation clarification, not a proof
change.
