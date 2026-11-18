# Root audit — HPC30 full native entropy estimate

Date: 2026-11-18. Source inspected in full:
`13fe94d49f16e503a0c12362478f74c3f65c6eea`.
Supporting QHC30 source inspected in full:
`891b775225ae9baefb3890fc871068566fa76a0b`.

Verdict: **NO_GAP_FOUND for the full native lower bound and the stated
fine-age consequences.** This is a written review, not formal
verification. The actual Gaussian copy is a separate unresolved term.

## Scalar support, including the lower receiving boundary

For `P(x)=x/c+(x/L)^m`, the explicit ratio formula allows the fixed
choice `P''/(P')^2 <= 1/2`. Also
`(1+P)P''/(P')^2 <= m` and `xP' <= mP`.
These inequalities are sufficient for the global true-tangent support

`f_x(A) >= A - C_m A^2/(1+P(x))`,
`f_x(A) >= -m(1+P(x))`.

In the interior, `J=P-log P'` is strictly increasing and its derivative
lies between `P'/2` and `P'`. For `|A| <= (1+P(x))/4`, the inverse point
has comparable `1+P`; integrating the logarithmic derivative of P'
therefore bounds the deviation of `f_x'(A)` from one by
`C_m |A|/(1+P(x))`.

On the negative-A boundary branch, its derivative decreases when A
decreases. Only an UPPER bound on this derivative's deviation from one
is needed when integrating from zero to negative A. Thus crossing the
true lower-height boundary does not reverse the desired lower bound.
For larger negative A the actual height cap suffices; for larger
positive A convexity gives `f_x(A)>=0`. The proof includes x equal to
zero and never admits a negative receiving height.

## Pairing and full stable marks

The same Gaussian/seed mixture gives
`A_+ >= d.w - beta_obs |w|^2/2` and
`A_- >= -d.w - beta_obs |w|^2/2`.
Monotonicity of the exact scalar infimum permits these substitutions.
On `beta_obs |w|^2 <= U`, the quartic term in the two quadratic
supports is bounded by `beta_obs |w|^2`. On the complementary region
the true cap applies. Using both bounds yields

`paired cost >= -C_m min((beta_obs+|d|^2/U)|w|^2, U)`.

Evenness permits multiplication by the one actual paired row value.
The complete radial integral is finite for every `0<sigma<2`, and
gives exactly

`C[ beta_obs^(sigma/2) U^(1-sigma/2)
    + |d|^sigma U^(1-sigma) ]`.

This second term is essential. QHC's zero-height-curvature negative
pair rules out simply importing the linear-exponential ledger.

## Actual reverse-output score and uniform entropy power

The endpoint height moment follows from Holder inside the actual
observation followed by Holder at the output. Its summed slot-weight
bound is `E[1+2log(1/E)]`.

For the Gaussian score, retaining the same seed as a latent variable
gives the stated exponential moment by comparing the original Gaussian
with the doubled-covariance Gaussian. The identity between the forward
posterior joint measure and `nu_i C_i` times the reverse-output
posterior was checked. Conditional Jensen then bounds the actual
`grad_v log C_i` by the forward Gaussian score. The slot weights cancel
the apparent inverse-p factors: the summed logarithmic coefficient is
eight, not eight divided by p.

After normalization by E, both U and `|d|^2/beta_obs` have mean bounded
by `C[1+log(1/E)]`. For sigma at most one, generalized Holder uses
exponents sigma/2 and 1-sigma, with the remaining constant factor.
For sigma greater than one, `U^(1-sigma)<=1`. These are precisely the
two branches giving

`rho_sigma=max(sigma/2,1-sigma/2)<1`.

The estimate is uniform in the actual seed and entropy power. Positive
regularization and the finite-classical global ratio construction
justify the derivatives before limits; no native receiving value is
replaced by an independently sampled height.

## Fine ages and the remaining copy cost

The nonnegative deterministic shift can be chosen above the TLB source
subtraction, so high raw height implies high shifted height. The noise
radius proportional to `(log(1/r))^(m/2)` has logarithm only of order
`log log(1/r)`; the sharp-modulus exclusion consequently remains valid
below a fixed age. The same positive-subchannel estimate gives the
stated faster-than-every-fixed-power risk and copy bounds. All seed
parameters must still be chosen after any fixed age exponent.

The initial weighted mass loses `exp[-C(1+log(2+T))^m]`; this dependence
must not be replaced by the polynomial dependence of the linear
exponential weight. The low-risk transition calculation is valid when
`gamma_X=O(X^rho_sigma)` and `rho_sigma+1/m<1`.

For clarity, changing only the compatible covariance growth cannot
remove the copy obstacle. In one dimension let

`Gamma_r = integral_0^r u^(a-1) (u,1)(u,1)^T du`, `a>1`,
`M_r = [[1,r],[0,1]]`, `Sigma_r=M_r^{-1} Gamma_r M_r^{-T}`.

Direct differentiation gives

`Sigma'_r=r^(a-1)[[2r^2/(a(a+1)), -r/a],[-r/a,1]]`.

The physical covariance-copy direction becomes `(0,1)` in these free
coordinates. The smallest constant C such that
`(0,1)(0,1)^T <= C Sigma'_r/r^(a-1)` is its inverse Schur complement,

`C=2a/(a-1)>2`.

Thus this covariance family never provides a comparison coefficient
below one, even as a increases. This elementary calibration is not a
claim about every possible observation or signed covariance argument.
It explains why an unweighted monotone-age payment cannot silently be
used after weighting: integration by parts creates a copy term with
its actual coefficient. HPC proves a useful native bound, not a bound
for native minus Gaussian copy and not the target theorem.

## Version 2 addendum review

The finite-slot addendum in HPC v2,
`d3e1281e8def0675a9b9af092ca315310d6608a9`, was also read and checked.
For N positive slots, summing the endpoint moment bounds counts each
other slot N-1 times and gives
`E[1+sum_j omega_j log M_j+(N-1)log V_geom-N log E]`.
The Gaussian score sum gives logarithmic coefficient `4N` with no
inverse slot exponent. The normalization has total first-variation
mass E, so the full-mark Holder argument is unchanged. Zero exponent
slots are omitted. A combined original-color slot retains its latent
height and row; it is not assigned a fictitious phase height. This
proves the displayed finite-slot extension only, with the same unpaid
Gaussian-copy obligation.
