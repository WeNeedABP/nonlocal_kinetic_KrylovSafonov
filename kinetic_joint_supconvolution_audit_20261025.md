# Review of the transport-compatible joint sup-convolution

Date: 25 October 2026. Reviewer: root.

CANDIDATE_VERSION: KJS1--KJS5 in
`kinetic_joint_supconvolution_20261025.md`, frozen Git blob
`c138d366c25797fb5c68015a3078ba1e7ede0c2b`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Root whole reconstruction after
receiving the separate author's synopsis. Shared project and contact
geometry context is disclosed. This is a written mathematical check,
not formal verification or a fresh-context audit.

SCOPE_CHECKED_AND_NOT_CHECKED: The stated attained interior classical
contacts, semiconvexity, exact differential identities, and area formula
on C1 contact-map pieces. The source explicitly leaves nonsmooth
viscosity and singular area-measure interfaces open. Those are not
included in this verdict, nor is an ABP or Holder estimate.

VERDICT: **NO_GAP_FOUND in the stated smooth-contact auxiliary scope.**

At fixed time, expanding the quadratic penalty gives the displayed
positive matrix A_t and determinant (epsilon_x epsilon_v)^d.
Adding z A_t^(-1) z/2 to F leaves a supremum of affine functions,
proving the full joint semiconvexity. Coercivity and the stated input
continuity give attainment. In a target application with only bounded
measurable exterior values, one must use the stated small-parameter
interior localization: continuity at exterior maximizers is not supplied
by the original hypotheses. The asserted formulas concern interior
contacts and do not require such exterior differentiability.

Put psi=x-y-tau(v-w). Stationarity gives f_y=-psi/epsilon_x.
The explicit time derivative of the negative penalty is
(v-w) dot psi/epsilon_x. Thus F_t+v dot F_x=f_t+w dot f_y,
with exact cancellation. Shifting output v and input w by the same
increment preserves both penalties, so the same competitor proves
the centered-difference inequality. Integrating it against the pulled
back positive even kernel gives the asserted classical subsolution
inequality wherever both principal values exist. The coefficient is
never frozen or differentiated.

At a differentiability point of F, all contacts have the same phase
gradient, hence the same z'=z+A_t grad F. Input stationarity also gives
z=z'-A_t grad f(z'). Therefore distinct differentiable outputs cannot
have the same differentiable input contact. On a C1 branch the
Jacobian is I+A_t D^2F; it is similar to a nonnegative symmetric
matrix by semiconvexity. Direct two-by-two expansion gives KJS3.3.

The ordinary area formula on measurable C1 pieces, together with that
injectivity, gives the stated weighted source identity with multiplicity
one. The image velocity bound then costs at most |B_R|. Countable
pieces can be made disjoint in the domain, and injectivity makes their
images disjoint as well. This is a weighted statement: a small or
vanishing Jacobian cannot be replaced by a uniform unweighted lower
bound. Essential source traces outside the area-formula scope are
properly left as an additional interface in the candidate.

No part of this check supplies the missing maximum estimate with this
Jacobian weight. The full target remains unresolved.
