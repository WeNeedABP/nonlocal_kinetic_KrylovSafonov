# Fresh audit of the fixed-degree polynomial transport budget

Date: 2026-10-28. Auditor: `/root/entropy_approximation/square_dini_audit`.
Candidate: `finite_degree_polynomial_transport_budget.md`, FPT1--5, frozen
Git blob `d24b0638e16e91739b274fafc75d14c8d0dcfd07`.

Verdict: **NO_GAP_FOUND** in the stated one-dimensional, bounded-jump,
compact-initial-data, fixed-degree scope with `1<p_tail<sigma<2`.
This supplies no degree-uniform estimate and does not resolve the exact target.

Provenance: this auditor did not supply the root-avoidance argument or write
FPT. The proof below was reconstructed from the candidate, TBR and NVC before
reading the separate `/root/reset_trace` FPT audit. That audit was then read
for comparison; no gap or disagreement was found. The present audit also
checks the separately invoked PDO obstruction against its actual SOC law.

## Sources and exact scope

Read in full in this audit:

- TBR, `temporal_binary_regression_system.md`,
  `5cdf2d3b0e4ad31c7eae853d0fffbc2763effcdb`;
- PDO, `polynomial_degree_observation_floor.md`,
  `a3e5259be7278ba7b97db6908e51f6bcaab92885`;
- SOC, `sublinear_observed_coercivity_free_law_obstruction.md`,
  `765f0b13ebfb46cf04fefff97ab0bd4f795ab44b`;
- OJS, `entropy_approximation_original_jump_skeleton.md`,
  `35fb61390dc56057e8aaf2f48556d44e4186c103`.

NVC, `natural_scale_weighted_covariance_coercivity.md`,
`b64896b6faf6a2e5044ddf9d4c87f6c232829aae`, was reread through NVC6;
its earlier independent reconstruction is also recorded in the PCR audit.
FPT needs NVC's actual-law suppression and conditional small-jump estimates,
not its separate adjoint-current or communication conclusions. TBR's local
polynomial identity, rather than its entire centered hierarchy, is the
load-bearing dependency checked below. No external literature theorem is
newly imported by this audit.

## 1. Original selected marks and polynomial root avoidance

Fix `N>=1`, a deterministic `(t,x)`, and a polynomial P of actual degree
`n<=N`. Write `epsilon=r^(1/(1+sigma))`, `delta=epsilon^sigma` and `s=t-delta`.
For all sufficiently small r uniformly on `[t_0,T]`, `s>=0` and
`3epsilon<R`. The selected even channel
`J=lambda |w|^(-1-sigma)1_(2epsilon<|w|<3epsilon)` has deterministic rate q
with `q delta` fixed and positive.

Deleting intervals of radius `epsilon/(4N)` around each
`Re z_j-V_s` removes at most `epsilon/2` from the positive mark interval.
The surviving mark intensity is at least
`lambda (3epsilon)^(-1-sigma)epsilon/2`. Hence the probability of exactly
one such mark in the first half of `[s,t]` and no other selected mark is at
least a positive constant independent of P, r and the parent state. The
surviving mark set is known at time s. It selects an event of a fixed
deterministic channel; it does not redefine the selected process.

The bounded stochastic exponential suppressing only unselected jumps larger
than `zeta_N epsilon` has conditional mean one given `F_s` and is bounded
by `exp(C zeta_N^(-sigma))`. Its Girsanov change retains the selected
compensator and the small-residual compensator. The removed density is even,
so the symmetric-truncation drift stays zero. OJS preserves the residual
martingale after revealing the full selected skeleton. Its conditional
bracket is at most

    C delta (zeta_N epsilon)^(2-sigma)
       = C zeta_N^(2-sigma)epsilon^2.

Conditional Doob therefore bounds the probability of residual displacement
greater than `epsilon/(8N)` by `C N^2 zeta_N^(2-sigma)`. A sufficiently
small constant times `N^(-2/(2-sigma))` makes this at most one half. The
selected-event probability and this conditional good-noise probability can
thus be multiplied. No independence between the selected marks and residual
path is asserted. The likelihood bound gives the claimed sufficient cost
`exp(C N^(2sigma/(2-sigma)))`.

On the successful event and `|V_s|<=B`, the final velocity has absolute value
at most `B+4`. Each bounded root has final real-coordinate separation at
least `epsilon/(8N)`. If `|z|>2(B+5)`, the triangle inequality instead gives
`|V_t-z|/(1+|z|)>=1/2`. Thus, for a fixed sufficiently small c_B,

    |P(V_t)| >= |a_n| product_j(1+|z_j|)(c_B epsilon/N)^n
               >= ||a||_2(c_B epsilon/N)^N.

Here `||a||_2<=||a||_1<=|a_n|product_j(1+|z_j|)` follows by expanding the
root factorization, and lowering the actual degree only improves the bound
because `c_B epsilon/N<=1`. Constant polynomials are covered too.
The entire velocity increment is `O(epsilon)`, hence the difference from
the ballistic parent position is `O(delta epsilon)=O(r)`. The two-sided
polynomial-kernel translation inequality pays this displacement with a fixed
factor. Transferring through the bounded likelihood proves FPT2.3.

Only deterministic polynomial coefficients are needed to use this result at
a fixed observation. If simultaneous versions for all coefficients are
desired, take a common conditional full-probability event for rational
coefficient vectors and extend the quadratic form by continuity; finite
conditional moments justify that extension. No event simultaneous in all
times or all polynomials is being prescribed.

## 2. Global Gram and multiplication estimates

Bounded jumps with compact initial data supply uniform finite-horizon
exponential velocity moments. They also give exponential position moments:
use `|X_t|<=|X_0|+int_0^T|V_u|du`, Jensen in u, and then Cauchy for joint
position/velocity expressions. Uniform compact containment therefore gives
a deterministic B and a parent event of probability at least one half.
On that event the ballistic parent position stays in a fixed compact set.

For `0<r<=1`, the elementary kernel inequalities give

    phi_r(x-y) >= c_B r^p phi_r(x),             |y|<=B',
    phi_r(x-y) <= C r^(-p)(1+|y|)^p phi_r(x).

Averaging FPT2.3 yields its unnormalized Gram bound. Dividing by
`p_r(t,x)<=C r^(-p)phi_r(x)` gives precisely

    E_obs[P(V)^2] >= c_N r^beta_N ||a||_2^2,
    beta_N = 2N/(1+sigma)+2p.

The compact event alone also gives `p_r>=c r^p phi_r(x)`. The opposite
translation inequality and joint exponential moments yield every fixed
posterior tail bound

    E_obs[|V|^k 1_(|V|>L)] <= C_k r^(-2p)exp(-cL).

Consequently the tail of `V^2P(V)^2`, divided by the full polynomial norm,
is bounded by `C_N r^(-beta_N-2p)exp(-c_N L)`. Taking
`L=A_N(1+log(1/r))` with A_N sufficiently large makes this at most one.
The complementary contribution is at most L squared. This proves the
uniform-in-x multiplication bound FPT4.3. No coefficient vector or polynomial
root is hidden in its constant.

The monic competitor `v H_N` gives the norm ratio FPT1.1 by the variational
definition of `H_(N+1)`. If degree zero is included, `H_0=1` and the same
ratio is the posterior variance, bounded directly by the preceding
posterior second-moment logarithmic estimate. No N=0 root deletion is needed.

## 3. Local identity, true collision source, and global integration

For `L_N=I-Pi_N(V)` the normal equations give
`<L_N V^k>=0`, `0<=k<=N`. Apply the actual kinetic generator to `L_N^2`
with the coefficient functions initially viewed as smooth. Time derivatives
of all predictor coefficients disappear by this orthogonality. Spatial
transport leaves only
`-2(b_N)_x<L_N V^(N+1)>`. Since the immutable tag has no jumps, the velocity
generator gives exactly

    L_K(L_N^2)=Gamma_K Pi_N - 2 L_N L_K Pi_N.

The sign of the positive Gamma term is therefore correct. The true
predictable kernel is still inside each expectation, including any history
or initial-color dependence.

For the collision bound, expand `P(v+w)-P(v)=sum_(k=1)^N a_k w^k`.
The stable lower bound gives a positive definite quadratic form in a, while
evenness makes `L_K P` a linear form in only the even coefficients of order
at least two. Its coefficients are uniformly bounded by the upper kernel
and the fixed jump range. Finite-dimensional norm equivalence yields
`|L_KP|^2<=C_N Gamma_KP`. Young's inequality gives the stated half-Gamma
lower bound with a fixed-degree multiple of `L_N^2`.

Differentiating `<L_N H_N>=0` in x is legitimate; terms containing the
derivative of `H_N` vanish because that derivative has degree at most N-1.
The leading coefficient of `partial_x Pi_N` is `(b_N)_x`, so
`q_N(b_N)_x=<L_N H_N s_x>`. Also
`<L_N V^(N+1)>=<L_N H_(N+1)>`. Two Cauchy inequalities and
`|s_x|<=C_phi/r` give exactly the transport bound used in FPT5.

For fixed N,r on a positive-time strip, the predictor's posterior squared
norm is at most `E_obs I^2<=1`. The global Gram bound therefore controls
all its coefficients uniformly in x and t. In particular,

    int <|V| L_N^2> dx
       <= C_(N,r) E[|V|(1+|V|^(2N))] < infinity.

This is uniform in the finite time interval. Bounded jump range and the
same coefficient bound pay all polynomial collision terms. Thus expanding
spatial cutoffs have vanishing flux error, and the bounded transport
remainder is integrable because `int f_N<=1/4`.

The low regularity in t does not require smooth coefficients as an extra
hypothesis. The actual moment equations give locally absolutely continuous
moment functions; positive Gram matrices give locally absolutely continuous
predictor coefficients. Their product/chain rules hold almost everywhere
and reproduce the local identity. Polynomial moment bounds and the coefficient
bound permit the preceding global limit. Equivalently, FPT1.2 is a
distributional inequality with an absolutely continuous global residual
version, yielding its displayed budget at the corresponding endpoint
versions. Fixed deterministic times carry no prescribed jump atom; local
moment continuity and `f_N<=p_r/4` with uniform spatial tightness also identify
these with the actual-moment continuous versions on the strip.

## 4. Check of the residual-floor limitation

PDO's general lower bound is the ordinary conditional-expectation projection:
every predictor based on `(Y,V)` has squared loss at least
`E Var(I|Y,V)`. In the finite-exponential-moment setting, polynomial density
also follows as stated: a polynomial-orthogonal L2 function defines a signed
measure with an exponential moment in a smaller strip, whose analytic Fourier
transform has all derivatives zero at zero and hence vanishes. Conditional
exponential moments hold at every observation with positive density. Monotone
conditional projection and domination by the binary risk then give the
integrated degree limit. The obstruction itself uses only the lower bound.

In SOC the two Bernoulli-digit carriers are singular and each has full
support. With the same independent discrete velocity under both colors,
Fubini along different nonzero velocity differences proves singular colored
occupations over physical time, not merely terminal segregation. In PDO,
retain a single common velocity atom and the common integer-cell component.
For even n, each balanced dyadic cylinder of length `r_n=2^(-n)` has mass
`[theta(1-theta)]^(n/2)` under both colors. A spatial kernel bounded below
on its unit interval gives at least that common cylinder mass times a fixed
constant to the integrated harmonic overlap. There are at least
`c 2^n/sqrt(n)` such cylinders. This gives the claimed
`c r_n^gamma/sqrt(log(1/r_n))` lower bound, with
`gamma=-log_2(2sqrt(theta(1-theta)))`.

Choosing an even dyadic scale in `[r/4,r]` loses at most a fixed factor, and
translation by `t v_j` changes no integrated risk. The bound is thus uniform
in time and applies to every predictor and every choice of degree. Taking
theta close to one half makes `gamma<1`, so this floor divided by r diverges.
SOC has K=0; it violates the stable lower bound and the conditional fresh
renewal estimate. It refutes only the generic degree-approximation payment
step, exactly as FPT states.

## Remaining obligation and fragile step

The most fragile probability step is conditioning the residual after the
entire selected skeleton while retaining the original compensator. The OJS
orthogonality argument and bounded likelihood justify this step; replacing
them with residual independence would not be valid. The most fragile analytic
step is the global high-degree flux limit; the new global coefficient Gram
bound, unlike mere posterior full support, supplies the missing integrability.

No substantive gap was found. Constants can grow rapidly with N, and the
absolute transport payment still has order `(1+log(1/r))/r`. Neither FPT nor
PDO proves a relation between that payment and the positive original-jump
Gamma term strong enough to exclude an all-time Borel label under the actual
stable law. That remains the exact closing obligation of this route.
