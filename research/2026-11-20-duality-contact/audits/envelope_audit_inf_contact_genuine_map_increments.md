# Independent audit of ICG35's genuine inf-contact increment estimate

20 November 2026. Reviewer: `/root/envelope`.

Candidate read completely:
`notes/alternative_inf_contact_curvature_and_genuine_map_increments.md`,
exact blob `a70297b878b12548ae5f27d0ff2e3d3bdaf0851e`.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.**
The review reconstructs I1–I13 and the spatial compression diagnostic.
It does not claim spatial-image density, an ordinary kinetic contact law,
or a bound absorbing the signed level resource in I10.

## 1. Infimum/dual identity and kinetic sign

Completing the quadratic gives
U=q-Phi(Qz), where Phi=(q+Rhat)^*. Thus F=q-U is convex and, at an
a.e. unique minimizer, grad F=Qa and grad U=Q(z-a).

Write y=a-z. At a minimizing contact grad R(a)=-Qy. Danskin gives
U_t=R_t+(1/2)y^TQ'y, while Bz dot grad U=-Bz dot Qy.
The transported identity Q'=-B^TQ-QB then combines these terms into
R_t-Ba dot Qy=YR(a). This verifies I4 with no contact-map derivative.

The displayed equivalence with the positive exponential/feature
conjugate follows by the same completion, including all alpha factors.

## 2. Actual receiver identity and strict baseline

The original receiving competitor a+e_w and center z+e_w have the SAME
penalty q(a-z). The minorant inequality Rhat<=R therefore proves D_w>=0
for all marks, including original exterior receivers. Subtracting the two
values and pairing w,-w gives I6 exactly.

The three increment inequalities in I7 have the correct directions.
At a.e. center, the semiconcave U has an Alexandrov quadratic expansion;
alternatively local convex-Hessian mass and Fubini give the needed
integrability at a.e. centers. Together with the original classical
contact and the explicitly assumed signed-field tails, this pays I8.
No pointwise integrability at every exceptional center is inferred.

Subtract ell L_0R and use I6. The remaining row k-ell is positive and lies
between lambda-ell and Lambda-ell. Splitting the ORIGINAL signed second
increment yields the exact lower estimate in I9, with actual P_R.
Constant-row adjoint pairing then gives I10 with the displayed negative
sign in front of integral U(Ychi+L_ell chi). Its tail qualification and
its real signed endpoint/level term are retained.

## 3. The Fenchel gap is exactly the right one

Since F(z)=Phi(Qz), the invertible symmetric matrix Q gives

    F^*(Qb)=Gamma(b)<=q(b)+Rhat(b)<=q(b)+R(b).

For g_w(z)=F(z+e_w),
g_w^*(A)=F^*(A)-e_w dot A. At A=Q(a+e_w), its Fenchel gap is bounded by

    q(z+e_w)-U(z+e_w)+q(a+e_w)+R(a+e_w)
                         -(z+e_w)^TQ(a+e_w)
      =R(a+e_w)+q(a-z)-U(z+e_w)
      =D_w.

This verifies I11 without identifying any shifted center with a shifted
actual contact. AFG therefore gives I12 in dimension 2d. The affine
correction e_w and the Q factor are both necessary and correctly present.

Integrating the AFG estimate in time and using weighted Cauchy--Schwarz
in w gives I13 precisely for s<sigma/2. It is on the SAME center carrier
as the assumed gap budget. The inverse-Q loss remains if the statement
is converted to an unweighted contact displacement.

## 4. Compression scope

For R=b(x) and block-diagonal Q at the stated fixed time, the minimizing
velocity is exactly v and U is independent of v. Thus all the original
velocity curvature and every receiver gap vanish. The local quadratic
b gives the displayed compression factor c_x/(A+c_x).

The full original kinetic source is v b'(x), so this construction does
not satisfy a zero-source kinetic hypothesis on an open phase region.
The candidate correctly uses it only to rule out dropping that source
from a spatial-image argument.

The supported gain is an averaged fractional velocity increment estimate
for the GENUINE single-contact map. It remains distinct from PND's H1_v
regularity of a filled-envelope spatial mean.
