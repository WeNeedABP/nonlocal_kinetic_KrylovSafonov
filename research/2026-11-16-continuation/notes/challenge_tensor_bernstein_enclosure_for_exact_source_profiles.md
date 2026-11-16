# Tensor Bernstein enclosures for exact source profiles

Date: 2026-11-16 UTC. Author: `/root/target_challenge`.
Identifier: **TBE26**, version 1.
Status: exact finite-polynomial refinement with implementation calibration;
independent audit requested. No global profile certificate is asserted here.

## 1. The specific gap in the existing enclosure

The inherited full-Cauchy source engine selects a valid full-mark support
at the center of each parameter box. For each of the two signed residual
branches it forms a total-order Taylor polynomial and an outward upper
bound for its remainder. Its old polynomial range bounds every monomial
separately. This can discard substantial cancellation between linear,
quadratic and mixed terms, even when the remainder is already small.

This refinement changes only that finite polynomial range. Full stable
tails, source selector, exact C1 physical-time matching, physical derivative
scaling, fixed-support remainder, receiving-tail norm, oscillation points
and the complete parameter cover retain their existing meanings.

## 2. Exact polynomial identity and uniform bound

Let a box centered at zero have radii `r_i>0`, i=1,2,3, and suppose an
outward interval `D_alpha` contains the derivative of a real branch at
its center, for every `|alpha|<=p`. Its actual Taylor polynomial is

    P(x)=sum_(|alpha|<=p) d_alpha x^alpha/alpha!,
    d_alpha in D_alpha,  |x_i|<=r_i.

Set `x_i=r_i(2u_i-1)`, with `0<=u_i<=1`, and choose an integer `D>=p`.
The one-dimensional Bernstein polynomial is
`B_i^D(u)=binom(D,i)u^i(1-u)^(D-i)`. The exact identity

    (2u-1)^a=sum_(i=0)^D b_i^(a,D) B_i^D(u),
    b_i^(a,D)=sum_(l=0)^min(a,i)
          (-1)^(a-l) 2^l binom(a,l) binom(i,l)/binom(D,l)       (TBE1)

follows by expanding `(2u-1)^a` in powers and using

    u^l=sum_(i=l)^D [binom(i,l)/binom(D,l)] B_i^D(u).

The latter identity follows directly from
`binom(D,i)binom(i,l)=binom(D,l)binom(D-l,i-l)` and the binomial theorem.
No approximation of a trigonometric function is introduced here: those
functions have already supplied the outward derivative intervals.

Taking products in three dimensions gives

    P(r(2u-1))=sum_gamma C_gamma product_i B_(gamma_i)^D(u_i),
    C_gamma=sum_(|alpha|<=p)
          [d_alpha product_i r_i^(alpha_i)/alpha_i!]
          product_i b_(gamma_i)^(alpha_i,D).                  (TBE2)

Every multiplier in TBE2 is rational when the radii are rational. Form
outward intervals `C_gamma^I` by exact rational scaling and interval
addition of the `D_alpha`. The tensor basis is nonnegative and its sum
is one. Consequently, on the WHOLE box,

    min_gamma lower(C_gamma^I)<=P(x)<=max_gamma upper(C_gamma^I). (TBE3)

Correlations between derivative errors are not needed: enclosing them
independently only enlarges the interval. If `[L_old,U_old]` is another
valid enclosure of this same polynomial, intersect it with TBE3. The
intersection contains the polynomial everywhere. Add the unchanged
absolute remainder upper bound to its upper endpoint. This proves the
new branch upper bound and ensures it is no worse on the same box.

This statement compares the SAME boxes. Adaptive splitting may choose a
different complete cover later, so it does not assert monotonicity between
two independently adapted global certificates at the same leaf count.

## 3. Integer arithmetic and implementation interfaces

Implementation:
`../code/challenge_tensor_bernstein_source_certificate.py`.

For a dyadic interval `[l,h]/S` and exact rational multiplier `n/d`, d>0,
the code scales endpoints using integer floor and ceiling. If n is
negative the endpoints are reversed before rounding. There is no binary
floating-point arithmetic in TBE1--3 or in the branch enclosure.

The center derivatives and radii are those supplied by the frozen local
engine. The subclass first obtains the inherited support-specific result,
then encloses that SAME finite Taylor polynomial with TBE2. It intersects
the two polynomial intervals, adds the SAME remainder, and retains the
old adaptive scores. A complete leaf records both old and new polynomial
upper bounds and the unchanged remainder.

The degree is a fixed input option, checked to satisfy `p<=D<=20`. Higher
degree is ordinary exact Bernstein degree elevation, not an increased
Taylor order. Cached transformation weights depend only on p and D.
Center derivatives, radii and physical time data are never cached under
an incomplete key.

The inherited budgeted wrapper stops only between complete covers and
finishes both children of every split. Its module-local engine factory is
temporarily substituted in one sequential call and restored in `finally`.
No inherited file is modified. A factory-restoration receipt is included
in the resulting certificate.

## 4. Executed checks and their actual scope

`../results/challenge_tensor_bernstein_algebra_calibration.json` records
62 exact rational monomial reconstruction checks at two rational points
for each of three degree configurations, including degree zero; a
negative-rational endpoint-order check; and the mixed quadratic
`-(x-y)^2` on `[-1,1]^3`. Its tensor polynomial upper bounds are respectively
2, 2/3 and 2/7 at Bernstein degrees 2, 4 and 8. The exact maximum is zero.
These are implementation checks; the all-box enclosure is justified by
TBE1--3, not by checking finitely many points.

A second calibration used four genuine physical-time boxes of the saved
f32 v4 rational C1 profile. It compared the old and new enclosures using
the same order-5 Taylor polynomial, same full-mark support and same
support-specific remainder, at 96-bit outward precision and tensor
degree 10. The resulting source upper bounds were:

| Physical t | Normalized position u | Velocity v | Old upper | New upper |
| --- | --- | --- | ---: | ---: |
| [7/8,1] | [0,1/16] | [-1,-3/4] | 114.549594 | 84.042390 |
| [5/8,3/4] | [0,1/16] | [0,1/4] | 99.783925 | 34.338597 |
| [3/4,7/8] | [1/4,5/16] | [1/2,3/4] | 34.437960 | 12.431248 |
| [15/16,1] | [0,1/32] | [-1,-7/8] | 12.175500 | 0.696909 |

Decimal entries in this table are rounded upward. Exact scaled integers,
all support and remainder records, and execution times are in
`../results/challenge_tensor_bernstein_same_box_calibration.json`.
The executable calibration is
`../code/challenge_compare_tensor_source_boxes.py`.

These four boxes do not cover the cylinder. The result is an exact
same-box improvement, and supplies NO global source upper bound yet.
The next executable action is a complete budgeted cover of a dynamically
separated f32 profile, followed by independent audit of the resulting
exact input, code version and output.

## 5. Frozen dependencies and target boundary

- Full Fourier outward arithmetic: prior code blob
  `f82b53607d2d8549cc31904563852b8c3db4ddef`.
- Full-Cauchy inverse selector arithmetic: prior code blob
  `7cc77cbaf9e5bb08ba9429445855c837db9fee0f`.
- Local full-mark support engine: prior code blob
  `38fe10c51cab7cbf7d18bd3e65a5aa83157622b6`.
- Exact C1 physical-time wrapper: prior code blob
  `f73572c65751adf52bcf097202ca2db44beba5b1`.
- Fixed-support/restricted-time remainder: prior code blob
  `a17655cb91db86ee17b95d03756702ab61d47f47`, with its read independent
  audit `073316b2351a6dc94293c39fdaa97b374c2c0bc3`.
- Safe budgeted complete-cover wrapper: prior code blob
  `a988a6c9de1cf10cd3d19499c8b2b2694814f4a4`.
- Calibration input f32 v4: prior exact input blob
  `2f09c41a5fe396054721f1b050bf9da54f80acb5`.

This improves finite-profile verification only. A rigorous finite-profile
lower normalized oscillation is not a fixed-parameter all-exponent
counterexample. The authoritative problem remains unchanged.
