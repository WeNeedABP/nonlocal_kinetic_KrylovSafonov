# Independent audit of the tensor Bernstein source enclosure

Date: 2026-11-16 UTC. Reviewer: `/root`.
Verdict: **CHECKED / NO_GAP_FOUND** in the new finite-polynomial refinement
and its connection to the inherited exact source engine.

## Bound versions and review scope

I read the complete new proof and implementation:

- TBE26 v1, `../notes/challenge_tensor_bernstein_enclosure_for_exact_source_profiles.md`,
  blob `2a918084dde7406a4c9f92e0e5afe6affceffcea`.
- `../code/challenge_tensor_bernstein_source_certificate.py`,
  blob `c51e86210619ea58737f7edb43101d1f5be8a8fe`;
  SHA-256 `88a8aa05897f616fbc067e5bc9724d24c5917a512ad780ac81cb0dd1466fbff2`.
- Saved exact algebra calibration,
  `../results/challenge_tensor_bernstein_algebra_calibration.json`,
  blob `a181367e5e9ca7e67c483a5c7210f353f232e65f`.
- Four-box calibration,
  `../results/challenge_tensor_bernstein_same_box_calibration.json`,
  blob `ab545fbe078bc89b756e24849a965fc8942a90d8`, and its complete driver.

I also reopened the relevant `center_derivatives`, `bound_branch`, and
`leaf` methods in the inherited local and support-specific engines; the
complete scheduling/cover loop in the budgeted wrapper; and the prior
independent remainder audit
`../../2026-11-15-continuation/audits/alternate_audit_fixed_support_physical_time_remainder.md`,
blob `073316b2351a6dc94293c39fdaa97b374c2c0bc3`.
Those inherited full-Cauchy and physical-time results retain their own
audits. This review does not claim a fresh reconstruction of every
historical trigonometric arithmetic routine or every earlier theorem.

## Exact polynomial argument

The power-to-Bernstein identity follows by the binomial coefficient
identity stated in TBE1. Expanding `(2u-1)^a` first, then using
`u^l=sum_i binom(i,l)/binom(D,l) B_i^D`, gives exactly the signs,
factor `2^l`, and index range used by `transform_weights`.
Taking products supplies the tensor coefficients on the complete
centered box, including all mixed terms with total order at most p.
The radii and factorial factors appear once, in `polynomial_range`.
The change to tensor degree D does not increase the Taylor order.

Every tensor basis function is nonnegative on the unit cube, and their
sum is one. The smallest lower coefficient endpoint and largest upper
endpoint therefore bound the entire polynomial, not just a sampled
set. Repeated derivatives or correlated coefficient errors do not
invalidate this argument: each interval encloses its actual coefficient,
and separate interval arithmetic can only enlarge the enclosure.

I checked both rational multiplication sites. Positive rational factors
preserve endpoint order; negative factors swap it. Python integer floor
division supplies the lower endpoint, and the inherited `ceildiv`
supplies the upper endpoint. The first outward rounding of each scaled
derivative and the later rounding of its Bernstein multiplier are both
safe. No floating-point evaluation enters these bounds.

Both the inherited termwise interval and the new coefficient convex
hull contain the same actual Taylor polynomial. Their intersection is
therefore valid. An empty intersection is correctly treated as an
error, rather than silently accepted. Adding the unchanged nonnegative
remainder to the selected upper endpoint gives a valid branch upper
bound, no larger than the inherited one on that same box.

## Engine and complete-cover interfaces

The inherited center method forms all mixed derivatives through the
specified total order. The subclass receives those same dictionaries,
the same physical-time and velocity radii, and the same fixed mark
support. It does not differentiate a support selector or alter the
physical-time scaling. Its call to the parent `bound_branch` first
obtains the already audited support-specific remainder. Only the
finite polynomial interval is then tightened.

The two branch calls retain their existing order. The tensor record
list is reset for each center, and the leaf requires exactly two
records before attaching them to the corresponding signed branches.
The old splitting scores remain a scheduling heuristic; their retention
cannot invalidate any leaf enclosure. Because the scores and upper
bounds can change which box is subsequently split, the theorem correctly
claims improvement only for the same box, not monotonic improvement
between different adaptively selected covers.

The engine factory is replaced only for one sequential call and restored
in `finally`. The inherited wrapper constructs all initial boxes before
honoring a stopping budget, and completes both children of each split.
Thus a routine budget stop retains a complete partition. The new code
does not change the exact C1 matching, the receiving-tail norm, the
oscillation-point checks, or the physical domain of that partition.

## Executed verification and limits

I independently executed the new `--self-test` successfully at 96-bit
outward precision. It reproduced all 62 exact rational monomial
identities, the negative-rational endpoint check, and the mixed quadratic
ranges with upper endpoints enclosing `2`, `2/3`, and `2/7` at tensor
degrees 2, 4, and 8. These finite checks test the implementation; the
all-box guarantee follows from the polynomial identity and positivity.

The four-box driver explicitly checks unchanged center lower bounds and
unchanged remainder records while comparing old and new bounds on the
same boxes. Its recorded improvements are local calibration evidence.
Four boxes do not cover the target cylinder, and this audit certifies no
global source norm for the optimized f32 profile. Any completed adaptive
certificate must separately bind its exact input, code, complete cover
and returned source upper bound.

No correction to TBE26 v1 or its implementation was requested. This is
an improvement to rigorous finite-profile verification, not a proof or
counterexample for the all-exponent mathematical target.
