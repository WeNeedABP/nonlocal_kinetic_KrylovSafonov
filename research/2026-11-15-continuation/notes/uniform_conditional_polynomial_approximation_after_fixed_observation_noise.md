# Fixed observation noise gives uniform conditional polynomial approximation

Date: 2026-11-15 UTC. Author: `/root`.
Abbreviation: **UPA**, version 2. Version 1 is preserved at
`../versions/uniform_conditional_polynomial_approximation_v1.md`, blob
`aeabed7bc4c9b3ca783ae22ea85b66f984e56315`.
Status: proved auxiliary approximation statement; independent audit requested.
It strengthens LHP's approximation order. It does not pay the small-jump current.

## 1. Statement with an arbitrary observed history

Let a finite measure on `(H,I,A,B)` have history marginal `eta(dH)`,
where `H` is any standard Borel observation, `I in {0,1}`, and
`A,B in R^d`. Suppose, for fixed positive constants `c_0,M_0,M_1`,

    eta(1)<=M_0,
    int exp(c_0(|A|+|B|)) dmu<=M_1.                 (UPA1)

No independence of `H,I,A,B`, no conditional density of `(A,B)`,
and no pointwise-in-history moment bound are assumed.

Let `Z` be a standard Gaussian and let `Y` have the fixed density
`rho(y)=c_d exp(-sqrt(1+|y|^2))`. They are independent of one another
and of the entire original measure. For a fixed `epsilon>0` observe

    U=(U_1,U_2)=(A+epsilon Z,B-Y).                 (UPA2)

Let `R_infty` be the homogeneous Bayes squared-error risk for predicting
`I` from `(H,U)`. Let `R_N` be the infimum over polynomials in the `2d`
coordinates of `U`, of total degree at most `N`, whose coefficients are
arbitrary measurable functions of `H`.

For every `delta>0` there is a finite

    N=N(d,c_0,M_0,M_1,epsilon,delta)

such that, SIMULTANEOUSLY for every original finite measure satisfying
UPA1,

    0<=R_N-R_infty<=delta.                         (UPA3)

The choice can be uniform for `epsilon` in any fixed compact interval
`[epsilon_*,epsilon^*]` with `epsilon_*>0`. The statement is deliberately
not uniform as `epsilon` tends to zero.

## 2. A common exponential dominating measure on good histories

Disintegrate the finite measure over `eta`. Conditional distributions
are probabilities for eta-almost every history of nonzero mass.
Fix `kappa>0` so small that `2kappa<c_0` and `2kappa<1`. Put

    m(H)=E[exp(2kappa(|A|+|B|)) | H].

Then `int m d eta<=M_1`. For any `K>=1` let `G_K={m<=K}`. Its
complement has eta-mass at most `M_1/K`.

The conditional density of `U` is

    p_H(u)=E[gamma_epsilon(u_1-A)rho(B-u_2) | H].

The Gaussian is bounded above by a fixed multiple of
`exp(-2kappa|z|)`, and rho satisfies the same upper bound. Therefore,
with the probability density

    w(u)=c_(d,kappa) exp(-2kappa(|u_1|+|u_2|)),

one has the pointwise estimate

    p_H(u)<=C_(d,kappa,epsilon) m(H) w(u).          (UPA4)

The estimate follows from the ordinary triangle inequality in each
coordinate block. Its constant is uniform on the stated compact
epsilon intervals. In particular `p_H<=C K w` on `G_K`.

## 3. The posteriors on good histories form a compact family

Let

    n_H(u)=E[I gamma_epsilon(u_1-A)rho(B-u_2) | H],
    b_H(u)=n_H(u)/p_H(u).

The denominator is strictly positive everywhere, and `0<=b_H<=1`.
Both `p_H` and `n_H` have globally bounded first derivatives, with
a bound depending only on the fixed noise parameters: the noise
kernel and its first derivatives are bounded, and the conditional
prior has total mass one.

For `H in G_K`, choose `R_K` with `K exp(-2kappa R_K)<=1/2`.
Then the conditional prior gives mass at least one half to
`|A|+|B|<=R_K`. On each fixed observation ball `|u|<=R`, positivity
and continuity of the two noise densities give

    inf_(H in G_K, |u|<=R) p_H(u)>=c_(K,R,epsilon)>0.   (UPA5)

The quotient rule now gives a uniform Lipschitz bound for `b_H`
on each such ball. Let `C_K` be the class of functions taking values
in `[0,1]` with these local Lipschitz bounds. The family of posteriors
on good histories lies in `C_K`.

The closure of `C_K` in `L^2(w du)` is compact. Indeed, a diagonal
Arzela--Ascoli subsequence converges uniformly on every compact ball.
The functions are uniformly bounded by one, while `w` is an integrable
probability density, so the tail outside a common large ball is uniformly
small in `L^2(w)`. Local uniform convergence and this tail bound give
strong `L^2(w)` convergence. This is compactness of the posterior
family, not compactness of the unobserved phase law.

## 4. A single polynomial degree works on that compact family

Polynomials are dense in `L^2(w du)`. For completeness, if `f` is
orthogonal to every polynomial, the signed measure `f w du` has a
positive exponential total-variation moment by Cauchy--Schwarz.
Its Fourier transform is analytic in a neighborhood of the real
space, and all derivatives at the origin vanish. The resulting zero
power series, followed by analytic continuation along real line
segments, makes the transform zero everywhere. Fourier uniqueness
(or convolution with Gaussian approximate identities) gives `f=0`.

Let `Pi_N` denote the orthogonal projection in this ONE fixed `L^2(w)`
space onto polynomials of total degree at most `N`. Its norm is one,
the spaces increase, and density gives strong convergence `Pi_N->Id`.
Consequently convergence is uniform on the compact posterior family:

    e_N(K):=sup_(b in C_K) ||b-Pi_N b||^2_(L^2(w)) ->0.  (UPA6)

One direct proof chooses a finite small net in the compact closure,
uses strong convergence at its finitely many centers, and uses the
uniform operator bound on the net error.

For good histories use the predictor `Pi_N b_H`; for bad histories
use the constant `1/2`. These coefficients are measurable in `H`:
in a fixed orthonormal polynomial basis they are integrals of the
jointly measurable function `b_H(u)` against fixed integrable basis
functions. Their number is finite.

Conditional Bayes orthogonality identifies excess risk exactly with
the conditional mean of `(predictor-b_H)^2`. By UPA4--6 and the bad
history bound, the displayed candidate has excess risk at most

    C_(d,kappa,epsilon) K M_0 e_N(K)+M_1/(4K).       (UPA7)

Choose `K` first to make the second term at most `delta/2`, and
then `N` to make the first at most `delta/2`. Taking the infimum over
all allowed degree-N predictors proves UPA3. No bound on a history-
conditional Gram inverse is used. The same compactness argument with
uniform noise constants gives the asserted compact-interval epsilon
uniformity.

## 5. Consequence for the actual recorded-jump construction

Apply the theorem to LHP with

    H=the complete actual postbirth record of |w|>1 jumps,
    A=X_t^o+tau V_t^o,       B=V_t^o,

and the same immutable bit. Use LHP v3's explicit causal first-birth
gate `1_{S in [a,b], X_S in K_x}` as well as its exponential receiver
thinning. Compactness is required only at that original birth; every
later path and exit remains in the same natural law. This gate and its
uniform corrected exponential moment give UPA1 uniformly over the
native smooth rows, classical indices, and fixed bounded time strips.
All physical large jumps remain in H and in the actual continuation.
They have not been discarded or replaced by a different law.

For each FIXED positive observation epsilon and desired error, one
finite degree therefore approximates the unrestricted recorded-jump
Bayes risk uniformly over that entire native family. The degree can
be chosen BEFORE taking a native low-work or classical limit.

In particular, on any fixed finite logarithmic fine interval of
length M and fixed positive epsilon, choosing UPA error `delta/M`
gives integrated polynomial excess risk at most delta, uniformly
over that interval and the native family. This removes a possible
degree-after-native-index circularity in the approximation step.

It does not bound LHP's small-row current independently of N or epsilon.
If the only current estimate has a rate C_(N,epsilon), its reverse
clock may deteriorate as the degree/noise needed for the fine floor
changes. UPA supplies no permission to ignore that dependence or to
choose the fine floor after the clock.

## 6. Why positive fixed noise is material

Uniform approximation over all UPA1 laws cannot be extended unchanged
to epsilon tending to zero. For example in one dimension, let A be
uniform on `[-1,1]`, let B=0, let H be constant, and let
`I_k=1_{sin(k pi A)>0}`. At epsilon=0, U_1=A reads the bit exactly,
so the unrestricted Bayes risk is zero. For every fixed degree N,
the moments `E[(I_k-1/2)A^j]` tend to zero for `j<=N` by direct
integration of the rapidly alternating intervals. The polynomial
Gram matrix is fixed positive definite; the additional independent
U_2=-Y does not improve prediction. Thus the degree-N minimum risk
tends to `1/4`.

The same obstruction persists with positive epsilon_k=o(1/k).
Classifying by the sign of `sin(k pi U_1)` makes an error only within
a small neighborhood of the finitely many cell boundaries or when
the Gaussian displacement exceeds that neighborhood. Choose a
neighborhood radius `r_k` with epsilon_k<<r_k<<1/k`; its A-mass is
O(k r_k), and the Gaussian exceptional probability tends to zero.
The unrestricted risk therefore tends to zero. For fixed N the
finite observation moments and cross moments converge to the same
limits as at epsilon=0, so the polynomial risk still tends to `1/4`.
All latent exponential moments remain uniformly bounded.

This is only an approximation-order example. It is not a kinetic
solution or a counterexample to the target estimate.

## Dependencies and next obligation

- LHP v3: `lag_observing_large_jumps_restores_polynomial_density_but_loses_the_uniform_current.md`,
  blob `47f27f763fd1cfae249dba6c43cf58dc963b0416`.
- Native law and first-birth source: NLA v2,
  `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- The positive-envelope obstruction PTE is not contradicted: this
  approximation is made AFTER recording the large jumps and removing
  their known ballistic contribution, with fixed positive full noise.

The next mathematical obligation is still a useful integrated estimate
for the complete small natural row in LHP14--15, including its canonical
drift and the correct epsilon/fine-clock order.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
