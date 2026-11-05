# Smooth-test parameter continuity and a precise endpoint criterion

Date: 2026-10-27. Author: /root.
Status: direct written derivation; complements TVA, FVO and QOC.
It does not assert uniform endpoint bounds for the target.

## PEC1. A quantitative smooth-test bound

Fix a compact parameter range

    a<=sigma<=b<2,  a>0,  0<lambda_min<=lambda<=Lambda<=Lambda_max.

Use normalized extremals M_p^± with factor(2-sigma)/2, where
p=(sigma,lambda,Lambda). If g is bounded and has a bounded continuous
velocity Hessian on the whole receiving strip, then

 ||M_p^±g-M_q^±g||_infinity
 <=K_P (||g||_infinity+||D_v^2g||_infinity)|p-q|_1.       (PEC1.1)

The same bound holds uniformly over any compact base region if the
Hessian is bounded on all receiving velocities there. One may instead
split at a fixed receiving radius and use local Hessians plus the
bounded exterior tail; this gives the corresponding radius-dependent
constant.

Proof. Write delta_j g=g(v+j)+g(v-j)-2g(v). Then

 |delta_j g|<=min(||D_v^2g|| |j|^2,4||g||_infinity).

The scalar extremal is linear in lambda,Lambda on the positive/negative
parts of delta. Its coefficient variation is therefore bounded by the
right side of this inequality times|delta lambda|+|delta Lambda|.
For the order variation, differentiation of the radial weight gives

 d/dsigma[(2-sigma)r^(-d-sigma)]
 =-[1+(2-sigma)log r]r^(-d-sigma).

For 0<r<1 dominate by C(1+|log r|)r^(-d-b), and for r>1 by
C(1+log r)r^(-d-a). After radial integration the four elementary
integrals are

 int_0^1 r^(1-b)dr=1/(2-b),
 int_0^1 r^(1-b)|log r|dr=1/(2-b)^2,
 int_1^infinity r^(-1-a)dr=1/a,
 int_1^infinity r^(-1-a)log r dr=1/a^2.

Multiplication by the sphere area, ellipticity bounds and1/2 proves
(PEC1.1), with K_P bounded by a fixed multiple of the sum of these
four quantities. No regularity of g in the base variables is used in
this estimate. A bounded positive coefficient k(z,j) can be retained
instead of a Pucci selection; the identical radial domination applies.

## PEC2. Parameter-varying two-sided approximation

Let p_n->p_0 in the preceding compact range. Suppose u is a bounded
continuous viscosity sandwich for p_0 with source size H, on the TVA
strip and phase region. Then, after passing to a subsequence n_j if
needed, there are classical functions w_j at parameters p_(n_j), with

 w_j->u locally uniformly, ||w_j||_infinity<=||u||_infinity+o(1),
 |h_j|<=H exactly on the desired fixed interior cylinder.             (PEC2.1)

All exact coefficient and receiving-velocity conclusions of TVA hold.

Proof. For tolerance tau_j->0 first form TVA's two smooth ordered,
patched barriers for the p_0 inequalities. Freeze these functions,
including their finite velocity Hessian norms. By PEC1 choose n_j large
so their extremal values at p_(n_j) differ from those at p_0 by at most
tau_j. Now perform the finite-jump smoothing and semilinear trapping
construction at p_(n_j). Include the additional tau_j error in the
opposite affine-time corrections. They change neither velocity operator
and tend uniformly to zero on the fixed time slab. Thus the interior
source bound remains H exactly. All other TVA arguments are at a fixed
j and do not require their derivative constants to be uniform. Uniform
parameter compactness controls the harmless tail normalizations.

This is a genuine approximation theorem, but not a quantitative rate:
its diagonal parameter choices may depend on the smooth-barrier jets.
QOC obtains structural jets only because its normalized blowup profiles
have a known modulus on a fixed finite box.

## PEC3. Uniform estimates pass to an interior parameter endpoint

Suppose p_n->p_0, and there exist one beta>0 and C<infinity such that
the normalized target-shaped classical estimates at p_n hold uniformly,
on the needed fixed nested cylinders. Then p_0 is a good parameter.
The continuous viscosity estimate also transfers by PEC2 and local
uniform convergence, including both source signs and the full tail.

For the original classical target, an elementary direct argument avoids
TVA. Fix one classical solution f at p_0 on a slightly larger compact
cylinder than the desired interior core. Its velocity Hessian there and
on a fixed bounded receiving neighborhood has a finite bound A_f;
no uniform bound in f is claimed. Its far receivers are bounded by M.
Clamp the original measurable coefficient k_0(z,j) into
[lambda_n,Lambda_n], preserving evenness. The clamp changes the coefficient
by at most|lambda_n-lambda_0|+|Lambda_n-Lambda_0|. The split version of
PEC1 yields

 ||L_(p_n,k_n)f-L_(p_0,k_0)f||_infinity
 <=C(A_f+M)|p_n-p_0| ->0.                               (PEC3.1)

Thus f itself is a classical solution at p_n, with source
h_n=h_0+L_(p_0,k_0)f-L_(p_n,k_n)f. Its essential source norm is bounded
by||h_0||_infinity+o(1). Apply the uniform beta,C estimate and let n->infinity.
Distances converge on the fixed phase box. Covering the original core by
finitely many strictly interior cylinders gives the original estimate;
their geometry is uniform near p_0. If necessary first work below a cap
strictly before the endpoint and then let that cap increase; no derivative
bound at the original time cap enters the uniform estimate.

Consequently a genuinely bad positive lower endpoint must lose the
available uniform exponent/constant pair. This is a precise criterion,
not proof that such loss cannot occur. Joint openness plus PEC3 does
not establish that every compact path has these uniform bounds.

## PEC4. Why smooth-test continuity alone cannot close the project

The multiplier in PEC1 contains the smooth-test Hessian. For a general
continuous viscosity function, the one-sided regularized barrier Hessians
can grow arbitrarily rapidly as the approximation error decreases if no
modulus is supplied. Therefore the argument that first chooses barriers
and then chooses p_n only yields an existential neighborhood or a
diagonal sequence. Reversing these choices without a structural modulus
would be an unjustified uniformity claim.

The normalized weighted profiles do supply a structural C^alpha modulus,
which is why QOC gives explicit local continuation bounds. Their powers
deteriorate as alpha decreases and do not, by themselves, imply a lower
endpoint cannot occur. The remaining substantive obligation is still
an all-order nonlocal growth/Liouville estimate or an endpoint exclusion.
