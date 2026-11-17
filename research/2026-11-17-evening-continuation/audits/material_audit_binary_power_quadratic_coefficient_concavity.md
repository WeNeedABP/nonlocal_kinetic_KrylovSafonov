# Independent audit of the degree-one quadratic coefficient correction

Date: 2026-11-17 UTC. Auditor: `/root/material_time`.
Identifier: **ARQC28**, version 1.
Verdict: **NO_GAP_FOUND in the two sharp concavity constants.**

Audited source: `../notes/root_binary_power_quadratic_coefficient_concavity.md`,
RQC28 v1, exact blob `35435e1b5910b09b08fff3457643ef8870ab779a`.
The complete source was read. The result is a finite-dimensional
calculus theorem and was reconstructed directly, without relying
on the external PDE method mentioned in its motivation.

## 1. Perspective and one-color Schur complement

The original domain is convex and both functionals are homogeneous
of degree one. Restricting to P=1 gives the normalized convex domain
in (u,b_i); the usual perspective extension in P therefore preserves
and reflects concavity. This justifies the reduction to RQC3.

For `f=C phi-b^2 h`, the coefficient Hessian is -2h and the mixed
entry is -2b h'. Its Schur complement is

    C phi''-b^2 h''+2b^2 h'^2/h.

Since phi''<0, its nonpositivity is exactly RQC4. With
`e=u phi'/phi`, direct logarithmic differentiation gives

    phi''/phi=-D/u^2,
    h'/h=(e-2)/u,
    h''/h=[u e'+(e-2)(e-3)]/u^2.

Thus `2h'^2-hh''=h^2 N/u^2`. As b=uA and h=phi/u^2, the
condition reduces exactly to `C>=A^2 N/D`.

For the binary power, `e=p(1-2u)/(1-u)` and
`e'=-p/(1-u)^2`. Substitution gives the positive D in RQC5 and
the exact identity

    (2-p)D-pN=2p(1-2p)u^2/(1-u)^2.

N is positive because e<=p<=1/2 and e'<0. Therefore
`sup N/D=(2-p)/p`, with the asserted limit u down to zero;
at p=1/2 the identity makes the ratio identically three.
This proves the first sharp constant.

Necessity uses coefficients strictly inside their allowed bounds,
then a sufficiently small positive u. Failure of the Schur
condition occurs at an interior point and hence on a genuine
short line segment in the domain. It is not an inadmissible
boundary-direction test. If M=0, the least admissible C is zero,
as obtained directly from the concavity of C R.

## 2. Two-color complement and its exact maximum

For f_2, the coefficient Hessian block is diagonal and negative
definite. Taking its Schur complement adds the two one-color
thresholds without a cross term, giving exactly

    C>=A_0^2 r_1(1-u)+A_1^2 r_1(u).

Because both ratios are positive, the uniform worst coefficient
values are approached by |A_0|,|A_1| increasing to M. Adding the
two identities from Section 1 gives RQC8. In terms of z=u(1-u),
the derivative of its displayed rational quotient is exactly

    -2p/[1-p-2(1-2p)z]^2.

The denominator is strictly positive for the entire allowed range.
Thus the sum is maximal at z=1/4 and its value is
`2(1+p)/p`. At p=1/2 it is constant, so u=1/2 is still a valid
maximizer and the value is six. Choosing both coefficients strictly
inside their bounds at that posterior proves necessity on the
original convex domain. This establishes the second sharp constant.

## 3. Scope of the small-p conclusion

Multiplying by p makes the coefficient-square curvature proportional
to pR, but the least required pC tends to 2M^2 in both families.
Thus this particular jointly concave potential is not uniformly of
size O(p)R while retaining that curvature. The conclusion concerns
the two explicit quadratic families and their full mass/numerator
variables; it neither rules out different nonlinear corrections
nor contradicts the independently proved DFG clock.

The source correctly distinguishes this family from QLC28 and does
not claim that arbitrary finite priors realizing the coefficient
means satisfy the native classical time-strip constraints. No
target-level conclusion follows from this auxiliary obstruction.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
