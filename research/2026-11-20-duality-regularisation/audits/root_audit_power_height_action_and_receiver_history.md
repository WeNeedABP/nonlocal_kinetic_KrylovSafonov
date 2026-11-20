# Independent root review: height action and receiver history

Date: 20 November 2026. Reviewer: root.

CANDIDATE_VERSION:

- notes/duality_power_height_gaussian_matrix_action.md:
  076a97884a643ba0305a2eb5b7e09314bca12545.
- notes/duality_height_bridge_endpoint_classifier.md:
  3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33.
- notes/duality_power_height_native_entropy.md:
  initial mathematics 13e674b5622671006d849520c148cfacbeca39c2; current
  d5609347bbddf7baef85ad219a5af987d42c9116 adds the common-carrier
  application guard. Initial bytes are preserved in versions/.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate agent from the author read
the complete candidates and reconstructed the derivatives, matrix
completion, endpoint estimate and classifier. Root also independently
derived observed-height convexity and the finite frame mechanism.
This is written review, not formal verification.

VERDICT: NO_GAP_FOUND in the stated finite-classical/conditional scopes.

SCOPE_CHECKED_AND_NOT_CHECKED: exact local matrix action, constants and
current/source pairing; direct receiver history under its declared
sharp-field, box and carrier premises. The inherited native law itself,
a complete physical rectangle, all exit limits and the strict coarse
comparison have not been established by this review.

## Most fragile step reconstructed: the matrix/source match

Put beta=n1/(n0+n1), r=beta(1-beta), S=beta^k+(1-beta)^k and
c=(k+1)r^(k-1)/S^(2+1/k). Differentiation gives

    D T0=beta c D beta,    D T1=-(1-beta)c D beta.

In sum_i n_i (D T_i)^T A_i D T_i/T_i, division by (k+1)n c gives
the coefficient (1-beta)^k/S on A0 and beta^k/S on A1. Thus the
source-current square has EXACTLY the stated A_eff, without replacing
it by the upper ellipticity bound.

One integration by parts gives the original matrix action

    (Q/2) int n c r(V1-V0).D beta.

Subtract A_eff(s1-s0), using D beta=r(s1-s0), to obtain its positive
principal part and complete score remainder. No derivative of A_eff
or of an original coefficient occurs.

The exact ratio c r^2/phi=(k+1)r^k/S^2<=(k+1)/4, together with
phi<=min(beta,1-beta), bounds both per-colour Gaussian weights. Their
mean is twice int n c r^2/M. Integrating the Gaussian tail yields the
stated kappa E log(eM/E) remainder. A bound of order kappa E alone
has not been substituted.

For the actual height current, F'^2/F''=p F/(p+1), so conditional
Cauchy--Schwarz gives

    |current|<=sqrt(2Q chi S_T F_A),    chi=1-delta.

Completing the square leaves rho S_T-Q chi F_A/[2(1-rho)].
With rho=eps=delta/4 the remaining matrix coefficient is

    1-eps-chi/(1-rho)
       =(delta/2+delta^2/16)/(1-delta/4)>=delta/2.

The Gaussian convention makes the decreasing-copy action exactly
-b Q F_0. Hence b<=delta lambda_*/8 retains
delta lambda_* Q F_0/8 and delta S_T/4. This reconstructs G21 with
its real parameter dependencies and no unweighted bracket debit.

## Direct receiver history reconstructed

Convexity gives U_s^(-p)<=E[(1+tau H_post)^(-p)|Stein information].
The current observation kernel is measurable in that information and
the independent Gaussian, so the inequality survives pointwise in the
output density. Monotonicity of Phi and Phi<=min justify using the
endpoint-weighted classifier.

Undoing the forecast shear gives precisely

    observation=Z_post+E_v(W_s-W_1)
                 +G_(b[Sigma_r+Q(1-s)E_v E_v^T]).

The original martingale bracket bound gives
E|W_1-W_s|^ell<=C[Q(1-s)]^(ell/2) for 0<ell<sigma<2.
This is before endpoint conditioning. The mirror carrier is
clock/fraction measurable and retains this bound. Its u moment is
finite for ell<sigma. All inverse-Gramian moments, combined by Holder
with a slightly higher positive clock moment below sigma/2, justify
the stated mixed moment. The kinetic noise moment is therefore
C r^(ell/sigma). Applying the same argument to W_1 pays EVERY receiver
outside the enlarged velocity box by C d_B^(-ell)r^(ell/sigma).

For 2b0 alpha z<=1/2,

    (1-2b0 alpha z)^(1/alpha)>=exp(-4b0 z).

Thus the sharp modulus separates the low/high endpoint sets by the
claimed distance. Bad endpoint features are bounded by
(1+tau b0 z/2)^(-p). These facts give all three terms in E15, including
the receiver tail. The perspective risk-log integral is finite for p>1
and retains the factor 1/b and the finite-native-window order.

## Source and hypothesis checks

PH4 is the exact minimization of
T' a^(-p)-(p+1)T+pTa, a=u'/u>0. PH6 is Jensen for
eta=(k+1)/(k(p+1))>=1. A native interpretation needs transformed
heights or one shared carrier which factors out; identical row kernels
alone do not provide that carrier. The updated source states this.

The height product current has coefficient Q and its birth coefficient
Q/2. Expanding the forward density product and backward height equation
reproduces both. The interior birth plus finite scalar entrance
remainder counts the transformed source once. The linear height
generator is signed and still needs actual Palm compensation.

## Issues and remaining application obligations

No material issue found within the above scope. The history theorem is
summability, not a strict coarse lower-versus-upper comparison. Its
noise exponent does not improve merely by raising p. The generic
strict Fisher absorption remains unproved. All fixed-alpha floors,
true exits, full receiving extensions and classical-first/native-second
limits must remain in the complete application. Neither the exact
unrestricted theorem nor a target counterexample is certified here.
