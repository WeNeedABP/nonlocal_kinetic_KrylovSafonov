# Audit of the fixed-label Gaussian matrix obstruction

## CANDIDATE_VERSION

Complete `gaussian_matrix_no_go.md`, GMN1–GMN4,
Git blob `7d4f0886f55050690972ddd86fe6b80ca4a895ea`.
The source was verified before review and not edited.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written review by `/root/profile_reviewer`, 2026-10-24,
of a root-authored candidate. The reviewer read the complete frozen
source and reconstructed every matrix identity, limiting step, and
scope claim. Relevant ROG3 and GLP context was read to check the
stated specialization and interpretation. The parent supplied the
transported-covariance mechanism with the task. The reviewer has
extensive prior Gaussian entropy context. This is not a blinded
review, formal verification, or external expert certification.

A child reviewer read the complete frozen candidate and the complete
ROG/GLP contextual sources, reconstructed GMN1–GMN4, and reported
NO_GAP_FOUND. Its check covered signs and factors, singular Gaussian
factorization, the locally absolutely continuous matrix derivative,
the endpoint limit, and the ROG specialization. It inherited prior
task/repository context; no blinded review is claimed. Its complete
result was received before this audit was frozen.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked: symmetric positive semidefinite two-by-two covariance
matrices C(h), locally absolutely continuous on `(0,h0]`, satisfying
`C(h)>=m e_v e_v^T` for fixed m>0; nonnegative measurable d(h),
locally integrable away from zero with finite weighted integral
`integral_0^h r^2 d(r)dr`; the stated transported-projection endpoint
condition; and the almost-everywhere Loewner domination

`-(BC+CB^T)/2+d e_v e_v^T-C'/2 >=0`.

The conclusion is the necessary inequality
`m h^2<=2 integral_0^h r^2 d(r)dr` at every positive h, and
the resulting impossibility for bounded d or an upper power
`d(h)<=D h^(-gamma)` with gamma<1 near zero.

No power-law form, bounded covariance, positive auxiliary derivative,
or convergence of the whole covariance is needed. Singular Gaussian
covariances are permitted with their usual probability-measure and
distributional interpretation.

Not established: sufficient conditions for matrix positivity, a
score-restricted entropy obstruction, a bound on the actual posterior
coefficient, failure of signed physical-time cancellation, or a
counterexample to the projected-occupation or Hölder target.

## VERDICT

**NO_GAP_FOUND** in the complete frozen GMN1–GMN4 scope.

## ISSUES

No material mathematical issue found. Both the fixed vertical
factorization and the transported-projection endpoint condition are
load-bearing assumptions. The threshold discussion at `d=D/h`
concerns only the necessary scalar inequality and does not assert
sufficiency for the full matrix condition; the source explicitly
retains this distinction.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. The exact commutator matrix and its factor of two

With `B=[[0,1],[0,0]]`, write
`C=[[C_xx,C_xv],[C_xv,C_vv]]`. Direct multiplication gives

`BC+CB^T=[[2C_xv,C_vv],[C_vv,0]]`.

For the convention that a symmetric matrix A denotes
`sum A_ij partial_ij`, its off-diagonal entry contributes twice
that entry to the mixed derivative. Hence

`M(C)=-(BC+CB^T)/2`

represents exactly `-C_xv partial_xx-C_vv partial_xv`.
This agrees with the Gaussian moment identity
`v K_C=-C_xv partial_x K_C-C_vv partial_v K_C`.
Indeed the transport/convolution commutator is the spatial
derivative of this kernel moment. Its sign is therefore the
negative sign in GMN, not its opposite.

Differentiation of the Fourier multiplier
`exp(-xi^T C(h) xi/2)` gives auxiliary diffusion matrix C'/2.
These identities hold for positive definite covariance densities
and extend to positive semidefinite Gaussian measures in
distributions. Thus allowing a singular covariance does not
change the algebra. Local absolute continuity suffices for the
auxiliary derivative almost everywhere; its sign need not be
positive. Adding local vertical diffusion d gives precisely the
matrix stated in GMN1.3.

The condition `C>=m e_v e_v^T` is exactly Gaussian
factorization into an independent vertical variance-m Gaussian
and a Gaussian with covariance `C-m e_v e_v^T`. The latter
may be degenerate but is a probability Gaussian. Conversely
independent Gaussian convolution adds these covariance matrices.

### 2. Transported covariance and the endpoint limit

Set `S(h)=exp(hB)=[[1,h],[0,1]]`. Rearranging the asserted
matrix domination gives

`C'+BC+CB^T <= 2d e_v e_v^T` almost everywhere.

Because B commutes with its exponential, differentiation of
the locally absolutely continuous matrix `E=S C S^T` gives

`E'=S(C'+BC+CB^T)S^T`.

Congruence preserves Loewner order and `S e_v=(h,1)^T`,
so

`E'<=2d(h)(h,1)^T(h,1)`.

In particular `E_xx'<=2h^2 d(h)`. Integrating on every
compact interval `[epsilon,h]` is legitimate by local absolute
continuity. The endpoint assumption is exactly

`E_xx(epsilon)=(1,epsilon)C(epsilon)(1,epsilon)^T ->0`.

The weighted integral on the other side converges to its stated
finite value since d is nonnegative and weighted-integrable.
Therefore `E_xx(h)<=2 integral_0^h r^2d(r)dr` for every
positive h, not merely for almost every h.

Independently, congruence of the fixed-factor condition gives
`E>=m(h,1)^T(h,1)` and thus `E_xx(h)>=m h^2`.
Combining the two proves the claimed necessary inequality.
No control on the separate entries of C at zero was inserted,
and no exchange involving an indefinite derivative or an
unbounded velocity variance is required.

### 3. Consequences and threshold scope

If d<=D near zero, then for sufficiently small h the upper
bound is `2D h^3/3`, contradicting `m h^2` as h tends to
zero. If `d<=D h^(-gamma)` with gamma<1, then

`m <= [2D/(3-gamma)] h^(1-gamma)`,

which is again impossible. The power integral is finite in this
range, so it is consistent with the assumed weighted-integrability
condition. The case D=0 is immediate.

For `d(h)=D/h`, the necessary inequality reduces exactly to
`m<=D`. This is a threshold in the weighted-average necessary
condition only. It does not prove that any covariance satisfying
all other hypotheses can achieve full matrix domination at the
threshold. Nor does the necessary inequality impose a pointwise
lower bound `d(h)>=m/h` in the general class; it controls the
stated weighted cumulative average.

### 4. The sheared-family specialization and the remaining methods

For the displayed ROG family, let `z_h=(-h,1)^T`. Then
`S(h)z_h=e_v` and `S(h)e_v=(h,1)^T`. Consequently

`E=2A(h)e_v e_v^T+(m+2kappa h)(h,1)^T(h,1)`.

Thus `E_xx=(m+2kappa h)h^2` tends to zero independently
of the magnitude or derivative of A. The original covariance
is at least `m e_v e_v^T` for the stated positive A,kappa.
This verifies every assumption used for the specialization.
Moreover the derivative inequality for this exact E_xx reads

`2m h+6kappa h^2 <=2h^2 d(h)`,

recovering the stronger family-specific condition
`d(h)>=m/h+3kappa`. This matches the ROG null-vector
calculation, including all factors and signs.

Finally, an instantaneous Loewner inequality requires positivity
on every vector. An entropy inequality restricted to actual
score fields need not imply it. Likewise an actual posterior
coefficient with no proved deterministic upper bound cannot be
replaced by bounded d in order to apply this obstruction. The
source's stated exclusions and remaining possibilities are
therefore necessary and are correctly retained. The argument
is deterministic and does not use a stochastic representation
or imply any target counterexample.

## SOURCE_AND_HYPOTHESIS_CHECKS

The main theorem is self-contained. For contextual checks, the
reviewer read the relevant definitions and ROG3 in
`rank_one_gaussian_probe.md`, blob
`1046b88350e6985cbafa26bec47a02a24970c60e`, and GLP1/GLP4
context in `gaussian_label_potential.md`, blob
`f9c03c8dd16c92e0b824d567f5297c0e6100ab10`.
These hashes were verified. This audit does not extend to the
other coefficient, KL, or entropy results in those files.
No external theorem is needed for the checked matrix argument.
The exact projected-occupation and Hölder problems remain open.
