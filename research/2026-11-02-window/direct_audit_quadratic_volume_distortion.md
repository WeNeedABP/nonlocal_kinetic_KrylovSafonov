# Independent audit of the multidimensional common-potential volume identity

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Candidate: `root_quadratic_common_potential_volume_distortion.md`,
exact blob `9573d3a50dd5d3e1c13c146b02df0a8659a812f5`, QVD1--5.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate child reconstruction of
the parent's matrix extension. The auditor authored scalar QFD, so
this is independent verification of the multidimensional extension,
not independent discovery of its scalar starting identity. No formal
certificate is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: the cubic Hessian estimate, matrix
orientation, scalar trace identity, spatial-flow determinant bounds,
measure-component transport and exact restrictions. No operator-norm,
switching-parameter or unrestricted original-kernel conclusion.

VERDICT: NO_GAP_FOUND.

## AQV1. Cubic derivative bound

For fixed physical (t,x), q is cubic in the velocity coordinates.
Restricting q to v+he gives a scalar cubic in h. The odd linear and
cubic terms cancel in the symmetric second difference, so the
candidate's central-difference identity is exact, without a remainder.
When |v|<=V/2 and h=V/2 the three points lie in |v|<=V. The numerator
has absolute value at most 4M, yielding 16M/V^2. Since q_vv is a
symmetric matrix, the maximum absolute unit quadratic form equals
its operator norm. This is dimension independent as claimed.

## AQV2. Matrix orientations reconstructed componentwise

The convention is A_ij=partial_(x_j) beta_i. Differentiating
D beta=2Bz+b gives

    sum_k D_ik A_kj
       =partial_(x_j)b_i+sum_k partial_(x_j)C_ik beta_k=G_ij.

For the cubic term (1/2)sum_lij v_l partial_(x_l)C_ij v_i v_j,
two velocity derivatives with indices r,s give

    sum_l v_l partial_(x_l)C_rs
       +sum_j partial_(x_s)C_rj v_j
       +sum_i partial_(x_r)C_si v_i.

Adding the lower-degree pieces proves
q_vv=C_t+(beta.grad_x)C+G+G^T. Since C and D are symmetric,
G+G^T=D A+A^T D. Along X'=beta, D'=-C_t-(beta.grad_x)C.
Thus D'=D A+A^T D-q_vv has the correct signs and orientation.

Multiplying by D^(-1) and taking the trace gives

    (log detD)'=2 tr A-tr(D^(-1)q_vv),

because cyclicity yields tr(D^(-1)A^T D)=tr A. It would be wrong
to infer a matrix cancellation for a general spatial-flow metric
from this trace identity; the candidate does not do so.

## AQV3. Determinant and transported density

The classical spatial-flow derivative satisfies J'=A J. Its
determinant is positive and equals exp(integral tr A), since J(s)=I.
Substituting the preceding trace formula gives QVD5 exactly. The
endpoint determinants of D lie between d0^d and d1^d, while
|tr(D^(-1)q_vv)|<=d Q/d0. These prove both constants in QVD6.

On the actual flow domain, smooth spatial uniqueness gives an
injective C1 map. For a measurable initial set whose trajectories
remain buffered in that domain, the area/change-of-variables formula
therefore gives the two volume bounds. Pushing a density at least c
on that set divides by the flow determinant; its upper bound C_T
gives the lower density c/C_T on the actual image. This does not
make the image contain a prescribed ball or rectangle.

The bounded Borel center path causes no jump of D, because the
quadratic velocity Hessian C(t,x) depends only on the continuous
physical position and time. Its composition with the absolutely
continuous physical path is absolutely continuous. This justifies
the deterministic chain rule even when the center has infinitely
many jumps.

## AQV4. Scope and general-dependence debt

For d>1 a determinant bound can coexist with arbitrarily large
singular values and compensating contractions. Accordingly QVD
does not replace MSM's Lipschitz bound in switching-time variables,
and it does not control the geometry of an image set. The candidate
explicitly preserves both restrictions.

The sufficient original-PDE payment in QVD5 is also correctly scoped:
bounded log height and a fixed velocity region of exact quadratic
dependence give bounded polynomial coefficients and a bounded
symmetric small-mark collision; the fixed receiving tail and h/U
need their stated bounds. One contact alone supplies none of the
interval-wide premise automatically.

For general F, two velocity derivatives of T_vF yield T_v F_vv plus
the two mixed derivatives G+G^T. Differentiating F_vv(t,X,beta)
along a moving beta adds its third-velocity contraction with beta'.
The displayed general debt therefore has the right sign. If the
center jumps, that velocity-Hessian composition can jump as well;
the exact stochastic and jump terms are genuinely additional.
Bounded q alone never pays its Hessian outside the polynomial class.
No change is required to the frozen candidate within its scope.
