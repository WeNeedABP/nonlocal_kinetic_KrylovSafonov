# Independent audit of the native tail regression-square reduction

Date: 20 November 2026. Auditor: `/root/duality_bridge`.
Candidate: NTR34,
`../notes/challenge_native_tail_regression_square_and_parallel_payment.md`,
exact Git blob **3b46e22df72dd6ae53dce9107407bc1a080b4ef9**.
Verdict: **NO_GAP_FOUND in the declared finite-tail, same-carrier scope.**
The remaining uncoloured adjoint sign and optimal dual-multiplier
bound are not proved by the candidate and are not supplied here.

## 1. Full source reconstruction

Read the candidate in full. Reopened and read the COMPLETE ODP32
source **9edd85a43b8cd33bbb186cfeefc1c6de509875ac**, and fetched/read
the COMPLETE prior QSD source
**b2a3a73f191efa766fc21411a36ad74e2e478f8c** at frozen main
**67f603ab7a78ef6122432a831a8f25b6057f6be6**. The current complete
TNF34 conservative-carrier note and HLC34 signed-tail note were
also read before this review.

ODP12 gives clipped native fidelity on the actual selected law.
ODP13 gives the full original squared-jump budget O(alpha), including
the true receiver of a crossing mark. The conservative extension
changes neither assertion before the true source stop. After that
stop only boundedness is used. No density, absolute curvature bound,
or source estimate imported from a different original law is needed.

## 2. Tests, regression square, and exact signs

With the actual passive posterior pi, the two backprojected
quadratic tests are B=K^*(pi^2) and 1-2A+B, A=K^*pi.
Therefore the exact passive tangent is

    Tail=E[L_tail B-2 I L_tail A].

Constants are killed by the finite generator, so this identity keeps
the complete receiving-minus-sending action. All A,B values are in
[0,1]. Replacing I by u=clip W costs at most
2 r_tail E|I-u|, since |L_tail A|<=r_tail.

For R=B-2uA+u^2=K^*[(pi-u)^2], positivity and R<=1 are literal.
Expanding L(uA)=u LA+A Lu+Gamma(u,A) and
L(u^2)=2u Lu+Gamma(u) gives exactly

    LB-2u LA
       =LR-2(u-A)Lu-Gamma(u)+2Gamma(u,A).

In particular the signs of both square terms in NTR R6 are correct.
The calculation takes no time or velocity derivative of the clipped
field and is valid for bounded measurable u under this finite kernel.

The joint experiment also gives
E[(pi(Y)-I)^2]=int a pi(1-pi). Its difference from
E[(pi(Y)-u(Z))^2] is bounded by 2E|I-u|, verifying R3 without a
change of classifier or an observation-posterior replacement.

## 3. Original source domination and weighted prices

Cauchy under the same finite tail kernel gives

    |Lu|<=sqrt(r_tail Gamma_tail(u)),
    |Gamma_tail(u,A)|<=sqrt(r_tail Gamma_tail(u)).

The second bound uses |Delta A|<=1. Because clipping is one-Lipschitz
and the residual tail is a positive subkernel of the full original
row, Gamma_tail(u)<=Gamma_original(W). Also W-clip W is one-Lipschitz
as a scalar function of W, so the optional replacement of Lu by LW
has the stated same squared-work price. This pays only its explicitly
bounded multiplier; no assertion about an arbitrary ODP dual
multiplier follows.

For R=kappa h^(1/sigma), the rate is at most C kappa^(-sigma)/h.
The plain Gamma term integrates with
int_e^H (H/h)^delta dh<=H/(1-delta). The two square-root terms
integrate with

    int_e^H (H/h)^delta h^(-1/2)dh
                            <=sqrt(H)/(1/2-delta),

followed by Cauchy in ORIGINAL physical time. These reproduce the
first two terms of NTR R8, including its distinct inverse-kappa
powers and its condition delta<1/2. The fidelity term has the
genuine critical-age factor J_crit, not the square-root age factor.
Beyond the source stop both the passive tangent and LR have their
bounded finite-rate estimates, giving precisely the displayed exit
correction. At every finite parameter tuple that correction vanishes
only after the prescribed first j limit.

The resulting O(alpha), sqrt(alpha), and exit errors vanish on the
declared slow native age diagonals. Restricting to a time/age wedge
preserves all absolute bounds. No unweighted source is silently
charged at infinitely many ages.

## 4. What remains unproved

The remaining quantity is int L_tail R dmu on the ORIGINAL
uncoloured conservative carrier. R is nonnegative and has mass close
to the actual observed overlap, but this supplies no sign for its
adjoint pairing with a nonstationary measure. Its physical-time and
auxiliary dependence would have to be included in any later Dynkin
calculation. The candidate states that restriction correctly.

The complete square cancellation resembles the prior QSD mechanism,
which the candidate credits. Here it is genuinely on the current
finite tail with no shear or changed ground. This narrower exact
carrier improves the interface, while leaving the same type of
uncoloured adjoint obligation. No complete target regularity result
or native coarse contradiction is certified by this audit.
