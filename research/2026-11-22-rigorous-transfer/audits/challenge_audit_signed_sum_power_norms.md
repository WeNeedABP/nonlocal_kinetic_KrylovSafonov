# Audit of the signed sum of conditional power norms

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

Exact source: `../notes/contact_signed_sum_of_power_norms_and_gray_boundary.md`,
Git blob **4ecf79fe9a8d8b3228c8e5a10491035b24c0ef3a** (PNS35).
Verdict: **NO_GAP_FOUND in the stated functional, scalar-source,
parameter-variation and calibration scope**.

The reviewer authored SCW35 and participated in the related FPC/VPC
discussion; no independent origin of the shared power-dual machinery
is claimed.

## 1. Signed boundary and coarse value

At exact zero-gray anchors the two observed colored masses sum to P,
and their conditional probabilities are strictly between zero and one
under a nondegenerate Gaussian. The strict positivity of N2 follows
because p<1. For general initial gray states this identity is not
available; the source explicitly preserves that distinction.

At zero observation scale, u_i^c<=u_i for c>=1 gives N3, including its
negative gray contribution. For the upper fine-face estimate, a_i<=b_i,
q_0+q_1<=1 and max(q_0^p,q_1^p)<=1 give the first two comparisons in
N4. The smaller of two nonnegative numbers is at most their geometric
mean, giving the last comparison. Gaussian support classification
therefore proves the stated upper bound for the signed functional,
without requiring a decay rate for its negative part. The varying-p
condition p/lambda_max(Gamma)->infinity is the appropriate one here.

## 2. Scalar source and parameter derivative

The conditional power Jensen inequality gives the source integrand
`P theta_i^(p-1/k)`, theta_i=a_i/P. Since k=c/p, Holder with exponent
1-1/c gives exactly N6. Each integrated R_i is at most M, so the sum
is bounded by 2cCM/H. This does not pay any receiving, coefficient,
or covariance term.

Differentiating `log R_i=log P+p log m_i(c/p)` at fixed prior,
observation and fields gives `log m_i-k m_i'/m_i`, which is exactly
minus the displayed relative entropy. The sign of the decreasing-p
variation is therefore correct. The adverse derivative of the
individual u_i^k is already included in this joint differentiation.

## 3. Full-mark and local calibrations

The scalar dual N10 follows by unconstrained minimization at
`r=s^(-1/(k-1))`. The same-kernel perspective inequality has the
direction required for the negative term of this lower bound.
It leaves the source row inside its actual conditional coefficient
array. It does not assert equality of the base and colored arrays.

For equal arrays, the output Euler ratios are exp(p d) for the base
term and exp(-(1-p)d) for the colored test. The dual exponent on the
second is therefore b=(1-p)/(k-1), with the minus sign and factors
shown in N11. Since b<=p when kp>=1, monotonicity of
`(exp(td)-1)/t` for either sign of d proves nonnegativity. Equality
for c=1 is literal. For unequal arrays this cancellation is absent,
as the source states.

The ordinary two-slot diffusion Fisher coefficient is p(1-p)R_i.
The unconstrained completed negative colored score has the ratio
`[k/(k-1)](1-p)` to it. The retained fraction is thus exactly
`(kp-1)/(k-1)`, proving N12 and its order-p behavior at fixed c>1.
The omitted cap and backprojection reserves are nonnegative only
where asserted; no additional Fisher reserve is inferred.

## 4. Remaining gate

The source correctly keeps F_p signed and retains the gray boundary.
It does not replace F_p by N_p in a relative clock, identify the two
conditional row arrays, or claim that its order-p local reserve
controls the complete Gaussian copy. A current bound respecting
these features remains necessary for a native conclusion.
