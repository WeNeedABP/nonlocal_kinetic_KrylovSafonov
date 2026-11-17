# Independent audit: critical Gaussian sector and characteristic moments

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.
Verdict: **NO_GAP_FOUND**, scoped to GCM27 version 1.

Reviewed complete source:
`../notes/joint_current_gaussian_critical_sector_endpoint_moments.md`,
Git blob **363be5a2fd9d59a73bbaab31f29aaa0328a4774b**.

The critical weighted endpoint moments and the theta=1/2 Student
force interpolation are correct under the displayed STRICT dimension
thresholds. They do not remove the Student boundary debit or imply
a maximal exponential moment at exponent 2a.

## 1. Mixed endpoint and maximal tail

GEL gives the deterministic-time tail
`P(|V_t|>r)<=C r^(p_0+2)exp(-2ar^2)`. GLG gives the separate maximal
tail `P(V_*>r)<=C exp(-ar^2)`. Both statements were independently
audited before this review, and their different scopes are retained.

For fixed b>=0 and L>sqrt(2), split the weighted endpoint event by
V_*<=Lr and V_*>Lr. The first part is bounded by
`C r^b P(|V_t|>r)`. Integrating the GLG tail bounds the second by
a polynomial times exp(-aL^2r^2), which is strictly faster than
exp(-2ar^2). This proves GCM3 without any independence assumption.

For sufficiently large r, the function
`Phi(r)=exp(2ar^2)<r>^-rho` is increasing and its derivative is at
most `C r^(1-rho)exp(2ar^2)`. Weighted layer cake therefore leaves

    int^infinity r^(p_0+b+3-rho)dr.

It converges precisely under the sufficient strict inequality
rho>p_0+b+4. The compact region is controlled by the maximal
polynomial moment. The source does not claim divergence of the
actual expectation at equality; it only says that this upper-bound
argument does not establish equality. That distinction is correct.

## 2. Every displayed threshold is accounted for

The GAC bounds give the following polynomial denominators after
squaring at the critical exponential exp(2a|V_t|^2):

| Quantity | Denominator power rho | Sufficient threshold |
|---|---:|---:|
| K squared times <V_*>^b | 2p_0 | p_0>b+4 |
| full drift squared times <V_*>^b | 2p_0-2 | p_0>b+6 |
| full bracket trace squared times <V_*>^b | 2p_0-4 | p_0>b+8 |
| K squared times <V_t>^q <V_*>^b | 2p_0-q | p_0>b+q+4 |

These are exactly GCM6 and its stated additional endpoint factor.
The quantities are the full natural drift and full receiving
bracket, not truncated characteristics. No dimension is allowed
to vary with a limiting native defect. The fixed dimension must
satisfy the stated inequality before that use.

## 3. Anchoring and the critical posterior input

The BAM comparison was reread. Its numerator at a true birth
anchor is bounded by epsilon^-m times the SAME anchored unit-width
Student kernel, using a mixed displacement moment of order beta.
The matching denominator is bounded below by epsilon^(beta-m)
times that same kernel, using a bounded-displacement event of
positive uniform probability. The ratio is therefore epsilon^-beta.

Since the actual displacement is at most H V_*, GCM6 with b=beta
pays the K squared numerator when p_0>beta+4. The additional
endpoint factor |V_t| squared requires p_0>beta+6. Integrating
those two anchored bounds before quotient preserves the original
source mixture and does not disclose X_birth or S to the observer.
The proof uses no source spatial moment.

The sector K may depend on the physical state and actual row; its
uniform GAC pointwise majorant is all that is needed in this
conditioning argument. No particular constant-q model is substituted.

## 4. Endpoint interpolation and powers

GEL's original-color conditional means have squared size at most
C ell, ell=1+log(1/epsilon). Thus, for Z=b.(V-mu_i), GCM7 implies

    E_i[K^2 Z^2|Y]<=C epsilon^-beta ell |b|^2.

After mixing the same original colors, Cauchy--Schwarz gives

    E_y[K Z_I^2]
       <=C epsilon^(-beta/2)ell^(1/2)
                                  |b|(b^T W b)^(1/2).

The actual last-reset floor W>=c epsilon ell^(-1/2) Id then gives
`|b|<=C epsilon^(-1/2)ell^(1/4)(b^T Wb)^(1/2)`. The resulting
factor is exactly

    epsilon^(-(beta+1)/2)ell^(3/4).

Multiplying by b^T Wb<=R_y pays the slope part. The binary part
uses E_i K<=C epsilon^(-beta/2) and tau^2 r<=R_y, and is no larger
than the displayed common bound. Integration gives GCM8 linearly
in the ACTUAL affine risk R.

The conclusion is the theta=1/2 endpoint of the earlier strict
interpolation, with a new fixed-dimension hypothesis. The all-m
accelerated schedule can use the new exponent and logarithmic
power, but its exact (beta-m) Delta z cost is unchanged. Nothing
in this review converts the critical moment into a zero-noise
lower face or a joint Gaussian force cancellation.

Sources checked: GEL27 v2 `486f6907661add1641c6785cfb8a856c9f8c3af7`,
GLG27 v1 `6b1c9bd46e05b4bc651b473158e90b86c73b57b8`, GAC27 v1
`c5ed7b56f27c1e7e12edbe338dce85758e9c38df`, and BAM27 v1
`411ff2a60d1f636cd59959d7b51bb281222bd43a`. The inherited endpoint,
full-sector, and birth-anchor statements remain within their
previously audited scopes.
