# Independent audit of positive reference padding

Date: 2026-11-17 UTC. Reviewer: `/root/product_current`.
CANDIDATE_VERSION: RPS28 v1,
`notes/receiving_reference_padding_sublinear_sources.md`,
blob `2c59307f40489142159437438eb8b049ea892435`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by
another active agent; no numerical or formal-proof certificate.
VERDICT: **NO_GAP_FOUND in the stated same-prior regularization, source,
endpoint and positive-floor legality claims.**

## Scope of this review

I read the complete frozen source and reconstructed all inequalities,
the actual physical reference compensation, the live-label cancellation,
the OGQ residual pairing, both exponent calibrations, and the unnormalized
product scope. I used the exact LLS28 v2 and NFI28 v1 previously audited in
`product_audit_live_label_source_and_near_bit_interpolation.md`, and
OGQ28 v2 previously audited in
`product_audit_observed_generator_logarithmic_partition.md`.
The finite-mark WFD algebra is separately audited by
`material_audit_weighted_finite_mark_sublinear_current.md`.

This review does not assert a common auxiliary flow, a sign on every
covariance-domain side, a physically differentiated row-label potential,
or a target theorem. Those are explicitly excluded by the source.

## Uniform reference and first variations

The Gaussian variable has a uniformly bounded second moment when
`0<C<=C_max`. A fixed ball consequently has probability at least one
half, uniformly even as C degenerates. On this ball,
`1+|y-G|^2<=2(1+R^2)(1+|y|^2)`; hence its Student density is at least a
fixed multiple of rho(y). This proves RPS4 without a minimum-eigenvalue
constant or an assertion about an actual physical law.

Let T=P+R_C and a=p/2. Both
`epsilon T<=P_i^epsilon<=(1+epsilon)T` and
`rho^(1-p) T^(p-1)<=C` hold pointwise. In
`a w (P_i^epsilon)^(a-1)(P_(1-i)^epsilon)^a`, use the lower bound for
the negative exponent and the upper bound for the positive exponent.
The result is exactly `C epsilon^(a-1)`; its lack of any covariance
floor factor is justified.

For the diagonal Hessian, the same argument gives
`C epsilon^(a-2)/T`. For the mixed entry, both density exponents are
negative, giving `C epsilon^(2a-2)/T`. Since epsilon<=1 and
`2a-2>=a-2`, this is bounded by the displayed common Hessian bound.
All arrays are strictly positive, so these differentiations are ordinary
ones at every positive covariance.

## Exact physical array and its necessary compensator

The augmentation is a literal positive prior. Its mark numerator is
`N_i+epsilon(N_total+lambda R_C)`; applying lambda and Lambda separately
to every positive summand proves the same row interval. In particular the
reference cannot improve the allowed exponent p by changing the actual
CPB ellipticity constants.

The added epsilon mu evolves with the original uncolored physical
generator. The added epsilon rho is static in free coordinates. Assigning
the reference nominal multiplier lambda therefore produces the generator
`epsilon G_s rho`, which must be canceled. RPS9 supplies exactly its
negative in each color. The lower row bound lambda is already in G_s
in RPS8; no second factor of lambda is to be inserted.

The paired translation estimate is
`||J_(L_s,w) rho||_1<=C min(|L_s w|^2,1)`.
It follows from the L1 Hessian at small marks and the total mass at large
marks. Its stable integral is finite because 0<sigma<2. This estimate is
made before Gaussian convolution, whose L1 norm is one. Thus the source
cost is uniformly `epsilon * epsilon^(a-1)=epsilon^a` over the entire
covariance family, and no large receiver is removed. The physical-time
strip length is a declared fixed constant.

If covariance varies, the Gaussian observation of the reference varies
by the same observation derivative as all other arrays. RPS9 compensates
only its nominal physical jump generator; it does not erase that
observation derivative. Keeping the weight and reference in free
coordinates correctly handles the physical transport derivative.

## Live sources and observed-generator partition

Write the original live-color extra sources as S and -S. The added
epsilon mu in either color has source epsilon(S-S)=0. Hence the exact
live-label pairing is against `g_1^epsilon-g_0^epsilon`, as in RPS12.
Equivalently, differentiating the padded functional with respect to the
unaugmented arrays would add the same
`epsilon(g_0^epsilon+g_1^epsilon)` to both color derivatives, and this
common term cancels against the opposite sources.

Gaussian back-projection of a bounded function has both its range bound
and a translation bound proportional to
`||(2C)^(-1/2)L_s|| |w|`. Their minimum gives exactly the hypothesis
needed in NFI. The predictable finite-variation contribution pays
`C epsilon^(a-1) Delta`; the full even-row paired jump contribution pays
the three stated NFI regimes. These reconstruct RPS13. The native
clipped-curvature premise is retained, and the rough LLS alternative is
accurately distinguished.

For OGQ, the reference row lambda is represented exactly by every cell
average and by the complement. The remaining residual is the original
colored residual plus epsilon times the uncolored residual. It therefore
has the stated original-mass bound, uniformly epsilon<=1. Pairing this
literal signed observed source with the bounded padded gradients proves
RPS16. This is a same-law source payment, not a new-law approximation and
not an assertion that the original q was almost constant on the cells.

## Exponent checks

For Delta=O(alpha), K<=C alpha^(-b), b<1, the NFI expression is bounded
by a fixed logarithmic factor times
`alpha^[gamma(1-b)]`, gamma=1/max(1,sigma).
Choosing epsilon equal to that power gives both the reference error and
the live source at the power `a gamma(1-b)>0`. At sigma=1 the recorded
logarithm remains.

For epsilon=Z^(-u), the partition payment has power
`Z^[u(1-a)+1-r min(1,sigma)]`, up to its critical logarithm.
Thus RPS17 is the correct strict inequality. If Z=alpha^(-b), the live
source has positive exponent precisely when
`gamma(1-b)>bu(1-a)`, giving RPS18. These source inequalities can be
met simultaneously. The proof correctly does not claim they absorb a
later arbitrary rank cost N^m.

## Endpoint and product normalization

Concavity of x^a separately in each factor gives RPS19's three explicit
nonnegative error terms. Each term is integrated by generalized Holder
with exponents corresponding to powers a,a,1-p; these sum to one.
The masses of T, P_i and rho are uniformly bounded. The epsilon^(2a)
term is at most a constant times epsilon^a. Thus the endpoint error is
uniform in the covariance and in the original color mass.

The unpadded estimate can be checked directly as
`E_0<=B^a mass(P)^a<=B^a`. Consequently each factor in a separately
parameterized product is at most `B_max^a+C epsilon^a). Expanding or
using the finite-sum power inequality gives
`C_k(B_max^(ka)+epsilon^(ka))`; when ka>=1, B_max and epsilon are at
most one, giving RPS21.

This is pointwise at the same one-copy prior before any outer averaging.
For live labels, the already audited Brier endpoint discrepancy is at
most Delta for each coordinate with the same total prior, so replacement
by the stated immutable-bit bound is legal. Products of live factors are
expressly unnormalized. No fixed conditional color probabilities are
silently differentiated or reused after the color mass evolves.

## Separate full-mark legality at positive floor

At a fixed positive Gaussian floor, every numerator is a convolution of
a positive finite measure whose mass is uniformly bounded in its mark.
Thus its paired translation has L1 norm at most a floor-dependent
constant times min(|w|^2,1), uniformly in that mark. The same holds for
the positive density arrays.

The affinity's density gradients are bounded. The potential
`int w sum_i N_i R_i(P)` has N-gradients equal to those same affinity
gradients. Its P-gradients are bounded by the Hessian estimate times
`sum_i N_i<=C T`, hence by `C epsilon^(a-2)`.
The separate physical and auxiliary mark pairings therefore have
absolutely integrable stable tails at each fixed positive floor.
This justifies ordinary finite integrals at that stage.

This final statement does not bound derivatives of q in physical time;
it is not used for that purpose. It also does not exchange a zero-floor
limit with an unproved common-current or boundary construction. The
source explicitly reserves the complete uniform integrated ledger for
future work. No repair is requested at these frozen bytes.
