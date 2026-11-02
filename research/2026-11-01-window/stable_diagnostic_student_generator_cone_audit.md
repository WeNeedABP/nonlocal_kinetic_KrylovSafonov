# Independent audit of the Student positive-generator cone

Date: 2026-11-02. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_student_positive_generator_cone.md`,
Git blob `76032b5e48abb017b311ac74d7272e4b63326aef`.
Verdict: **NO_GAP_FOUND in SPCG1--4**, including the restricted
block-diagonal rate obstruction and its stated limitations.

Differentiating the Poisson resolvent twice gives its radial Hessian
as a positive scalar times
`(D+3)R(r) theta tensor theta-I`. After a=ru, the quotient R is the
expectation of `(1+u^2)^(-1)` under the stated exponentially tilted
probability. Its covariance with u is nonpositive, so minus that
covariance, the r derivative, is nonnegative and is strictly positive
for positive r. The two endpoint values follow from the elementary
beta integral and concentration at zero. All integrals used here are
finite for r>0; the endpoint value at zero needs no differentiated
first moment.

The smallest-eigenvalue test as r decreases gives the necessary
condition `tr B<=(D+1)lambda_min(B)`. If the least eigenvalue were
negative, `tr B>=D lambda_min(B)>(D+1)lambda_min(B)`, an immediate
contradiction. The condition thus forces B positive definite or zero,
and the minimum radial coefficient then proves positivity of the
entire jump kernel. The already justified compensated representation
has no unrecorded off-origin term, so positivity is also sufficient
for a common Markov generator. A negative off-origin kernel would
violate the maximum principle with a test localized there.

For the radial tangent, the positive kernel can also be written as
a positive constant times

 int_0^infinity a exp(-a)
   [|z|^(-D-1)-(a^2+|z|^2)^(-(D+1)/2)]da.

Restriction to a in [1,2] gives the asserted small- and large-distance
lower bounds (and compact intermediate radii are harmless). This
confirms domination of every signed tangent kernel by the positive
radial one with factor C_D||B||. The relative perspective generator
identity has the correct orientation: moving the translated density
back onto m leaves `D_psi(r(z)||r(z+w))` after using evenness.
The integrand is nonnegative, so signed-kernel domination indeed
implies the entropy-dissipation bound in SPCG5.

Finally the eigenvalues of each d-fold block of
`diag(aI,bI) +/- [[0,cI],[cI,0]]` are
`(a+b +/- sqrt((a-b)^2+4c^2))/2`. Substitution into the exact cone
condition gives SPCG6, including its factor 2d+1. It forces positive
comparable normalized rates in both physical coordinate blocks.
It rules out the specified fixed-velocity block-diagonal absorption
mechanism, not an arbitrary covariance path with off-diagonal motion.
Such a path still has its separate observation and time boundary
faces, as the source correctly states.
