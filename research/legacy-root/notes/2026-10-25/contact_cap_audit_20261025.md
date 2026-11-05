# Whole review of the logarithmic contact formulas and physical concave cap

Date: 2026-10-25. Reviewer: `/root/uniform_switching`.

CANDIDATE_VERSIONS:

- `normalized_log_contact_20261025.md`, NLC1--NLC4, frozen Git blob
  `0b378c745cb4c1c5ba81e6a096b7b037f395093a`.
- `concave_velocity_cap_20261025.md`, CVC1--CVC5, frozen Git blob
  `afac3182fdc2eca30773f7b5f6d53a0b18511916`.

DEPENDENCY_VERSIONS: the complete NLE1--NLE6 source
`normalized_lower_envelope_20261025.md`, blob
`d2aae9d0385d3de47c0d55fdeabe2cf20611ce43`, and root's dependency review
`normalized_lower_envelope_audit_20261025.md`, blob
`35a912e21ead5d5769257168fec60d67efca1b61`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: A different agent from the two candidate
authors reconstructed the complete displayed arguments from the frozen
sources, reading the complete NLE source and its existing audit as well.
The reviewer shares the surrounding research context and received the
specific review task from root. The reviewer did not develop either
candidate before this reconstruction. This is a written mathematical
review, not formal verification, a blinded expert report, or a proof of
the target estimate.

SCOPE_CHECKED_AND_NOT_CHECKED: The exact contact drift, small-value local
semiconcavity, one-dimensional monotonicity, smooth coarea identity,
physical concave cap, global auxiliary kernel/source bound, and the
vanishing exterior center-boundary flux. No distributional identity
across contact faces, positive lower bound on the contact Jacobian,
entropy propagation theorem, or Holder conclusion is included.

VERDICT: **NO_GAP_FOUND in both complete auxiliary candidates, with their
expressly stated smooth-contact and unresolved-face limitations.**

## 1. Reconstruction of NLC1--NLC2

The logarithm is increasing, so it commutes with this attained positive
infimum. At every minimizing velocity, holding that velocity fixed gives
a smooth upper support as a function of the center. If q is differentiable
in c, this support has its gradient. The radial map

    z -> 2z/(r^2-|z|^2)

is injective on B_r: its radial magnitude is strictly increasing from
zero to infinity, and it preserves direction. Thus a common center
gradient forces a unique velocity. Solving p=-2z/(r^2-|z|^2) gives

    z=-r^2 p/(1+sqrt(1+r^2|p|^2)),
    phi=2/(1+sqrt(1+r^2|p|^2)),

including p=0 by continuity. This verifies all signs in the actual drift
v=c-a_r(q_c).

At a point differentiable in all variables, holding this minimizer fixed
also identifies the t,x derivatives with those of log U at the contact.
Thus the coefficient-free contact inequality from NLE gives NLC1.4
directly. The source denominator is F phi=U(v*)>=epsilon, whereas
phi^(-sigma)<=(F/epsilon)^sigma. Dropping 1/phi from the nonnegative
receiver term and using these bounds gives NLC1.5 with the correct
directions. The replacement U(y)>=F(y), when those envelopes exist,
and exp(a)>=1+a give NLC1.6; they provide no cancellation by themselves.

On F<=L epsilon, the active barrier satisfies phi>=1/L. Differentiating
-log phi gives the claimed gradient bound and a Hessian bounded above
by 6 L^2/r^2 times the identity. To obtain actual local semiconcavity,
take a sufficiently small common center neighborhood: all its active
velocities retain a fixed fraction of their r/(2L) distance from the
window boundary throughout that neighborhood. The infimum can there
be restricted to that family of active supports. Subtracting their
common quadratic upper bound makes each support concave; their infimum
is concave. This proves the stated upper, rather than lower, curvature
control without imposing regularity on the minimizing velocity map.

For c1<c2 and hypothetical v1>v2, both swapped differences lie between
the smallest and largest original differences, so both competitors
remain admissible. Strict convexity of h gives the strict Monge
inequality displayed in NLC2, contradicting the two minimizing
inequalities. Hence all choices from the contact graph are ordered.
On a smooth unique-contact region this gives J=v_c>=0. It does not give
J>0 or prevent jumps of the graph.

## 2. Reconstruction of the smooth coarea identity

Differentiation of the explicit A in NLC3.1 gives

    A'(p)=r^2 p/(1+sqrt(1+r^2p^2))=a_r(p).

It is also h's convex dual: at z=a_r(p), pz=sqrt(1+r^2p^2)-1 and
h(z)=log((1+sqrt(1+r^2p^2))/2). Since |a_r|<r,
0<=A(p)<=r|p| and |B(p)|<=r^2|p|.

Writing a=a_r(q_c), the temporal cancellation is exactly

    (q+A)_t-(a q_t)_c=q_t(1-a_c).

For the other two fluxes,

    [c(q+A)-B/2]_x
      =c q_x+(c a-a^2/2)q_cx,
    [(c a-a^2/2)q_x]_c
      =[a+(c-a)a_c]q_x+(c a-a^2/2)q_xc.

Subtracting yields (c-a)(1-a_c)q_x. This proves NLC3.2 with its exact
minus sign on the center divergence. Multiplication of NLC1.5 by J is
legitimate on this smooth region because J>=0. The bounded time density
and spatial flux follow from the preceding A,B bounds and the gradient
bound; the center flux still contains q_t,q_x and is not bounded by
those amplitude bounds. The candidate correctly keeps it.

The calculation does not justify replacing J by the distributional
derivative of a merely monotone contact map in a viscosity inequality.
Nor does it supply the missing face contribution at a switch. Those
are explicitly excluded rather than tacitly assumed in the candidate.

## 3. Reconstruction of the physical cap

For the proposed symmetric transition profile rho, its integral on
[0,1] is 1/2. Hence the total increase of chi_L after level 2 is
(2L-4)/2=L-2, giving the plateau L precisely at level 2L-2.
The endpoint flatness of rho gives a smooth function, with derivative
in [0,1] and nonpositive second derivative. Scaling by epsilon preserves
these derivative-sign facts.

Inside the equation region, the original almost-everywhere bounds on
the classical u are pointwise bounds. Thus A>=epsilon, and monotonicity
of the cap gives epsilon<=Ubar<=L epsilon. Where |v|<=5/8 and u<=epsilon,
A=u+epsilon<=2epsilon and the cap is exactly the identity. For
|v|>=3/4, A>=epsilon(1+2L) at all interior classical points and at
almost every exterior receiving point. This is strictly past the
plateau threshold. Continuity of the fixed cutoff gives an open annulus
around |v|=3/4 on which the capped interior expression is already
constant. Therefore patching it to L epsilon produces a globally
classical auxiliary function without asking the original exterior
values to be classical.

The supporting tangent inequality for a concave cap has the sign

    chi(A(v'))-chi(A(v)) <= chi'(A(v))[A(v')-A(v)].

Integrating over finite deleted neighborhoods and taking principal
values gives L Ubar<=chi'(A)L A. The local C2 control justifies the
symmetric small-jump limit; bounded exterior values suffice for the
tail at almost every relevant (t,x) fiber. Since the physical cutoff
psi has fixed spatial scale in v, the second-difference estimate gives
|L psi|<=C(d,sigma) Lambda L, with no derivative of u. Consequently

    T Ubar-L Ubar
      >=chi'(A)[-H-epsilon L psi]
      >=-H-C(d,sigma)Lambda L epsilon.

This checks both the sign and the precise order of the added source.
The almost-everywhere original inequality is used only with that scope;
an exceptional exterior fiber is not sampled through a singular contact
map in this argument.

At every base where Ubar is locally the constant L epsilon, its
transport derivative vanishes and its receiving-velocity values never
exceed its base value. Thus L_Kbar Ubar<=0. Extending K by the constant
lambda-stable coefficient outside the original velocity equation
region proves the global auxiliary supersolution inequality, while
retaining the original kernel at all original interior bases. No
equation for u outside B_1 is used.

## 4. Center boundary and limitations after capping

Every center window with |c|>=3/4+r sees only the physical plateau. Its
normalized infimum is attained at v=c and is exactly L epsilon. Thus
q=log L in an open exterior center neighborhood, and all derivatives
appearing in the NLC3 center flux vanish there. For R>3/4+r, the two
endpoints of [-R,R] therefore contribute zero center flux. Subtracting
log L from the time density and c log L from the spatial flux changes
neither of their relevant divergences.

This statement removes the exterior endpoint defect, not possible
internal contact-face defects. The actual logarithmic envelope may
still fail to be globally C2 on that interval. CVC5 explicitly retains
that distinction, as required.

The NLE contact proof applies to Ubar directly with lower bound epsilon,
upper bound L epsilon, and one-sided source H_cap. It does not require
an upper bound on T Ubar-L Ubar. Its normalized source is precisely
H/epsilon+C Lambda L. Moreover all later receiver integrals must use
Ubar. Replacing those capped receiving values by the original larger
u would reverse a needed lower bound and is not part of the reviewed
claim. Both candidates preserve this limitation.

No revision is requested to either frozen auxiliary proof. A subsequent
global entropy argument must still supply the face balance and explain
how coarea weights detect low envelope values; this review supplies
neither missing statement.
