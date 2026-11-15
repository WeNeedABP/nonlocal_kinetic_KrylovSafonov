# Audit of the signed ballistic lift and its exact age faces

Date: 2026-11-15 UTC. Reviewer: `/root`.

**CANDIDATE_VERSION:** SBL version 2,
`../notes/spatial_signed_ballistic_lift_and_exact_reference_age_faces.md`,
Git blob `a72ca5520e0b3a05b01784a73ebe47ef96b9bea6`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** independent-agent written-proof
review. `/root/spatial_trace` derived and wrote SBL. `/root` checked
the complete identity and source comparison, reopened SVS, and requested
globally bounded derivatives at each smooth approximation stage to
justify the ordinary full signed current. V2 makes that choice explicit;
v1 is preserved in `../versions/`.

**VERDICT:** CHECKED / NO_GAP_FOUND in the exact identity and conditional
reduction. The proposed one-sided native current bound remains OPEN.

## Scope and fragile steps checked

1. The first-birth restriction depends only on original birth variables.
   It retains the product velocity receiver and positive per-color
   source masses. The original natural continuation is complete after
   every retained birth, including every large mark and later exit.
2. The actual smoothed error uses precisely the same common F. SVS17
   and `h_i<=H_i` pay its value term by the conditional native value
   and its `a A_gF` term only after integration over physical time.
   Dividing by the observation interval length L gives
   `E_a<=C_A(1+a/L)d_B`. No pointwise future-curvature bound is used.
3. In the ballistic source face, the exact change of variable is
   `y=x+(t-S)v`, with Jacobian `(t-S)^(-d)`. Source ages are bounded
   away from zero. The retained velocity ball is chosen to contain
   all inverse velocities over the fixed common output compact.
   Positivity of eta, p_a, g, and the denominator gives a common
   lower density for both source colors. Summing the SAME fields
   `F` and `1-F` yields a strictly positive source floor.
4. Holding terminal t fixed, the free-transport lift has derivative
   `(partial_r+nu.grad_xi)Phi=0`. A physical mark shifts its displayed
   coordinates jointly by `((t-r)w,w)`. The original row remains at
   `(r,X_r,V_r)`. The paired ground increment in SBL9 is exactly the
   natural compensated generator after restoration of its canonical
   drift. No receiver-row symmetry is assumed.
5. V2 chooses globally smooth bounded mollifications with global first
   and second x,v derivative bounds at each n. The full paired small
   integrand is therefore bounded by `C_(n,a)|w|^2`; the full natural
   large-mark rate is bounded. This gives global generator domination
   at each fixed n, even when the original first velocity moment is
   infinite. Transport cancellation occurs before estimating either
   linear transport term. Dominated localization justifies the ordinary
   full-time integral in SBL11.
6. Dynkin on each actual birth fiber yields exactly `J_(a,n)=E_(a,n)-B_(a,n)`.
   Integrating fixed births does not differentiate the parent source.
   The literal initial endpoint is B_(a,n), so no source face is absent.
   Bounded locally uniform convergence of the mollifications passes
   both endpoint integrals through the full positive smoothing kernel
   and the finite actual path/source measure.
7. The limiting J_a is a canonical COMBINED signed trace. The argument
   does not establish separate convergence or integrability of its
   positive and negative joint-curvature pieces. The limiting actual
   error bound uses the established native curvature of F, not a
   full-curvature assertion for its approximants.
8. SVS22--23 differentiate only the independent velocity age at the
   actual sender. They give the stated derivative/variation bound
   for E_a. Differentiation of B_a uses its explicit positive kernel
   at fixed F and fixed birth measure. Thus
   `partial_a J_a+partial_a B_a=partial_a E_a` retains the whole
   ballistic source face. It does not give a small derivative of J_a
   by itself.

## Consequence and remaining obligation

The exact native inequality is

    c_a <= C_A(1+a/L)d_B - J_a.

One structural positive reference age suffices if the same-law bound
`J_a>=-o(1)` is proved along the native failure sequence. Such a bound
is not a consequence of the identity alone. The paid curvature is at
`(r,X_r,V_r)`, whereas this current tests the future-time field at
`(t,X_r+(t-r)V_r,V_r)` with joint spatial and velocity mark shifts.
Removing that spatial component, freezing a different row, or dropping
the coarse age face would change the problem being estimated.

Exact supporting inputs checked: BSL `bcd35c4f6fb5c09314a1252887a9dc293855616a`,
BSA `de6a219ccfe3f6e143b45888a8a9f766393c4534`,
SVS `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`,
NLA v2 `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`,
and NCG `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
