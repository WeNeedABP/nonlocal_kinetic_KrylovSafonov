# Independent audit of the weak-tail additive endpoint theorem

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND in the stated uniform-quadratic and linear-reference-Kato classes.**

The complete frozen target is
`communication_weak_tail_endpoint_holder.md`,
`4308912ef90a1fefba7e82ff06bc8e6c334bd52b` (EHT).
Its new analytic proof was rederived below. Its original-law PDE
inputs retain the exact scopes of QHT, KQH, VBA and KVB already
audited in this window, and of KIB independently audited in
`alternative_audit_kato_interpolation_and_budget_scaling.md`,
`919fc3e7f969b3b0561bad230da1a38f2dc3dc49`.

## 1. The derivative tail does not use a critical moment

The normalized kinetic increment is infinitely divisible with jump
map `(r,w) -> (rw,w)` and a measurable even coefficient between
the same two structural constants. Splitting the mark measure at
`|w|=1` gives a small-jump law and a compound Poisson law.

For the small-jump characteristic exponent, subtracting the finite
large-jump contribution from the full stable lower bound gives

    Re Psi_small(xi,eta) >= c (|xi|^sigma+|eta|^sigma)-C.

Every frequency derivative of order at least two is bounded by a
finite small-mark moment. The first derivative is also polynomially
bounded: its sine factor supplies the missing power of the small
mark. These bounds require no derivative of the measurable
coefficient. The characteristic function and all its derivatives
therefore decay faster than every inverse power. Fourier inversion
gives a uniformly Schwartz small-jump density `q`, including all
the derivative seminorms used in the argument.

The large-jump intensity is bounded. Conditional on count `n`,
the implication

    |J_1+...+J_n|>R => max_j |J_j|>R/n

and the one-jump stable tail give `C n^(1+sigma) R^(-sigma)`.
When `R/n<1` the same upper bound covers the trivial probability
bound. Uniform Poisson count moments yield the weak tail
`Pi{|Y|>R} <= C R^(-sigma)`.

For `p=q*Pi`, differentiate the Schwartz factor and split the
convolution at `|Y|=R/2`. On the complementary event, `|z|>R`
forces `|z-Y|>R/2`. Consequently, for every derivative order,

    int_(|z|>R) |D^m p(z)| dz <= C_m R^(-sigma).

This is EHT6 exactly. It does not state or require finiteness of
the critical weighted integral `int |z|^sigma |D^m p(z)| dz`.
The proof is uniform over all admissible time-dependent additive
coefficients.

## 2. The local dyadic endpoint and its integer velocity case

The identity for `F_u-F_(2u)` uses the exact evolution composition
and one fixed cutoff extension. Its bracket is `O(Au)` on an
enlarged interior region and `O(M)` globally. Starting on the
smaller buffer, an increment reaching the complement has normalized
size at least `c u^(-1/sigma)`. The initial ballistic shift stays
within a fixed buffer. Thus the derivative tail just proved makes
the global bracket contribution `O(Mu)` before derivative scaling.

Initial-velocity derivatives have scale `u^(-1/sigma)`: differentiating
the ballistic center contributes `u` times the spatial derivative,
which has scale `u^(-1-1/sigma)`. Second velocity derivatives have
the squared scale. The four estimates EHT9 therefore follow for
the function, first and second velocity derivatives, and first
position derivative, with no coefficient differentiability.

Summing the exact dyadic series gives position exponent
`sigma/(1+sigma)`. This exponent lies strictly between zero and
one, so the position estimate has no critical logarithm. In
velocity it gives ordinary `C^sigma` for `sigma<1` and actual
`C^{1,sigma-1}` for `sigma>1`: the gradient series in the latter
case converges uniformly, and its modulus uses the second derivative
bound. At `sigma=1`, the second difference of each coarse dyadic
term is bounded by `C A |w|^2/u`, while the fine terms sum to
`C A |w|`. This proves the stated Zygmund bound, and hence any
fixed ordinary velocity exponent below one. No false ordinary
Lipschitz assertion at `sigma=1` is needed.

The proof remains local. The coarse term has controlled derivatives;
the local/global split pays all the other terms. Only finitely
many fixed buffers are consumed by the preceding PDE bootstrap
and this analytic lemma.

## 3. Time regularity avoids the critical velocity moment

Choose the noninteger `beta<sigma` in EHT11. Both numbers on the
right of its lower bound are strictly below `sigma`, so such a
choice always exists. A smooth fixed cutoff of the already proved
local phase-regular function has globally controlled spatial
`C^[sigma/(1+sigma)]` and velocity `C^beta` norms. Replacing the
earlier extension by this one costs `O(Mu)` by the actual additive
exit estimate.

The integrated spatial noise has scale `u^(1+1/sigma)`. Its
moment of order `alpha_*=sigma/(1+sigma)` is finite because
`alpha_*<sigma`; its contribution is exactly `O(Au)`. For velocity,
the finite moment of the strictly smaller order `beta` costs
`O(A u^(beta/sigma))`. When `beta>1`, necessarily `sigma>1`, and
the finite zero mean of the exact additive velocity increment
cancels its linear Taylor term. This uses the actual gradient
established above. One can first remove the spatial noise and
then apply this velocity comparison at a fixed spatial point;
independence of the two noise coordinates is not required.

The choice `beta/sigma>alpha_*` makes this velocity error smaller
than the requested time modulus. The deterministic ballistic
position shift costs `O(Au^alpha_*)`. Hence EHT12 and the full
Euclidean endpoint follow. The argument never takes a velocity
moment of order `sigma`.

## 4. The equation inputs and budget scope

For a uniform quadratic discrepancy bound, VBA already supplies
strict local velocity regularity above `sigma/2`. The literal
original coefficient-error integral is bounded, including its
original large-mark exterior values. Its additive stopped formula
therefore gives approximation order one, which is exactly EHT7.

For the linear reference-Kato premise, the previously proved strict
velocity exponent and KIB's original coefficient interpolation give
`|(L_k-L_a)f| <= C A_0 b^q`, with `0<q<1/2`. Reference-time Jensen
gives `E_R int_0^u b^q <= B^q u`; its true stopped restriction is
smaller. This again gives EHT7, with the displayed coarse polynomial
budget constant. All essential-data, null-set-repair and original
classical stopped-formula conventions are inherited unchanged.

Thus the endpoint `alpha_*=sigma/(1+sigma)` is justified in every
dimension and every stable order under either stated additional
budget condition. Combining this unit-budget endpoint with the
abstract SBC scaling calculation yields

    ||f||_(C^alpha_*(Q_inner)) <= C [(1+B) M + H]

for the linear-Kato class (and hence the uniform-quadratic class),
provided the same fixed structural reference horizon convention is
retained. At this endpoint the rescaled forcing power is zero,
which is sufficient. This is a direct corollary of two separately
checked arguments, not a new assumption about general rows.

No endpoint for a merely sublinear power-Kato potential is claimed.
The unrestricted measurable increment-even target remains open.
