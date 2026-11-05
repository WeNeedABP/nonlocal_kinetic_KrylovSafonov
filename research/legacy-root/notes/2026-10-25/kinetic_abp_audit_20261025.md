# Whole written audit of the kinetic Legendre-contact packet

Date: 2026-10-25. Reviewer: `/root/phase_capture_audit`.

CANDIDATE_VERSION: `kinetic_abp_20261025.md`, Git blob
`6d530444482eacf598b0fe22195f4840d23d2feb`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate spawned LLM reviewer, continuing
from a preceding unrelated auxiliary audit. The parent supplied this frozen
packet and requested a whole review without supplying a verdict. In this review
session I had read `SUMMARY.md` first, the complete authoritative procedure,
and the complete checkpoint including the verbatim exact target. I checked the
candidate's actual Git blob hash and read its complete KABP1--KABP6 text. All
proofs used here are contained in that packet; I reconstructed them directly.
The cited primary paper was reopened for its stated interface, not used to
replace a missing argument. An attempted child spot review could not launch
because the agent limit was reached; no child review is claimed. I sent the
author and parent the positive-radius notation clarification below. This is
written LLM scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete scalar auxiliary packet KABP1--KABP6:
the pointwise velocity-contact inequality, its convex-dual gap lower bound,
the smooth local second-order model calculation, the velocity-envelope
commutator example, the joint-affine-contact no-go construction, and the
order-dependent dual-slope-spread deductions. KABP1's vector counterpart is
valid by replacing scalar products/norms and using the radial d-dimensional
tail constant, but the displayed constants and the packet's further deductions
are scalar as stated. No projected integral ABP theorem, construction of
value functions, essential-source extension, or full-target Holder estimate is
proved in this packet or by this audit.

VERDICT: **NO_GAP_FOUND**, with the explicit positive-radius convention and
mollifier choice recorded below.

## Issues and scope precision

1. KABP6 should write `0<r_0<=R-|v_*|`, rather than only its upper bound.
   Positivity is implicit in calling r_0 a radius and is necessary to interpret
   its negative powers and the interval of integration. All the claimed
   nontrivial lower bounds are checked for a positive radius. This is a
   notation/scope precision, not a missing mathematical estimate.

2. In KABP6's below-one example one may, and for an explicit smooth upper
   Legendre contact should, choose an even nonnegative standard mollifier
   positive at zero. This is an allowed choice in the stated existential
   construction. Then the centered maximum is locally strictly concave and
   the Legendre transform is smooth near p=0. An arbitrary even mollifier
   with a gap at its center need not have that property. The construction
   and its obstruction do not require such an arbitrary choice.

3. The source statement at the end is a limited theorem-interface comparison.
   It does not import a nonlocal ABP theorem. The packet correctly leaves
   both the projected measure estimate and the value-function/source
   regularization interface unresolved.

No material error was found in the displayed constants, signs, exponents or
contact-localized counterexample. No proof or index file was changed by the
reviewer.

## KABP1: reconstructing every contact hypothesis and the tail constant

At fixed (t,x,p), compactness in velocity gives a maximizing v. If a smooth
phi touches F from above and F(p+h)>=F(p)-hv for each maximizing v, then
expansion for positive and negative h implies phi_p=-v. Thus all maximizing
velocities coincide. Since u=0 on |v|=R, the velocity-boundary values of
u-pv are at most R|p|. The strict F>3R|p| hypothesis excludes boundary
maximizers and gives an interior contact where the PDE is available.

Keeping this maximizing v fixed while varying (t,x), the function
u(t,x,v)-pv lies below F and hence below its touching test phi, with equality
at the base. Therefore u_t=phi_t and u_x=phi_x at that base. No derivative
of a possibly nonsmooth maximizing-velocity map is needed. This yields
Tu=phi_t-phi_p phi_x.

For |y|<=R, W(y)=F+py-u(y)>=0 by the defining maximum. For |w|<=2R,
the receiving points satisfy |v_* +/- w|<=3R. A receiving point outside
the velocity interval has W(y)=F+py>=F-3R|p|>0. Therefore both gap
terms are nonnegative in this range. For |w|>2R both receiving u-values
vanish, and their sum is the constant C(w)=2(F+pv_*)=2u(v_*).
Individual affine gaps need not be positive in this distant tail; their
sum is positive, which is all that is used.

Consequently C=-Delta_w^2 u>=0 for every w. The local C2 hypothesis
makes it O(w^2) near zero, and its distant value is constant, so the
symmetrized integral converges for every 0<sigma<2. Evenness of k gives
L_k u=-(1/2) integral C k nu. Replacing k by lambda decreases the
nonnegative cost in Tu-L_k u and is therefore legitimate. In particular,
no separate integral of the affine linear tail is taken when sigma<=1.

The exact outer contribution is

    (lambda/2) integral_(|w|>2R) 2u |w|^(-1-sigma) dw
      = (2lambda/sigma)(2R)^(-sigma)u.

Finally u=F+pv_*>=F-R|p|>2F/3. This gives precisely the constant
c_sigma=(4/(3sigma))2^(-sigma) in KABP1.2. The pointwise source remains
g(t,x) at the original base; no supremum or averaging in x has appeared.

## KABP2 and KABP3: duality and the local curvature identity

For every receiving velocity in [-R,R], the maximum defining F(p+q)
gives

    A(q) >= -W(y)-q(y-v_*).

Taking the supremum after rearrangement yields W(v_*+w)>=A^*(-w).
The same maximizing velocity also gives A(q)>=0 and A(0)=0, while
convexity follows from that of F. The restriction r<=R-|v_*| ensures
both receiving velocities remain in the region where this dual bound
was proved. The two signs therefore give KABP2.2 with its stated factor.

Under A(q)<=rho q^2/2 only for |q|<=q_0, the permissible test slopes
q=+/-w/rho require |w|<=rho q_0. Each dual value is at least
w^2/(2rho), so their sum is at least w^2/rho. Integrating only over
|w|<=min(r,rho q_0) gives exactly

    lambda / ((2-sigma)rho) * min(r,rho q_0)^(2-sigma).

This explains why a merely infinitesimal Hessian bound does not justify
using a fixed nonlocal receiving radius.

For KABP3, strict concavity and an interior smooth Legendre map give
p=u_v, F_p=-v, and F_pp=-1/u_vv>0. Also F_t=u_t and F_x=u_x.
Substitution proves the transformed local equation. Writing rho=F_pp,
the identity required after two p derivatives is

    partial_pp(F_p F_x)
      = F_x rho_p + 2 F_xp rho + F_p rho_x
      = partial_p(F_x rho)+partial_x(F_p rho).

The projected source has zero p derivatives. This proves KABP3.2 with
its signs intact, including derivatives of the pulled-back variable
coefficient inside -partial_pp(a/rho). For constant a that term has
positive diffusion form partial_p(a rho_p/rho^2). Its drift field in
(x,p) is (-F_p,-F_x), whose divergence is -2F_xp. No coefficient-free
bound for that divergence follows from this calculation, so the packet
correctly avoids applying a generic divergence-form estimate.

## KABP4: smooth-face commutator and its bounded-amplitude example

On a smooth face write Gamma=p(t,x)v+b(t,x) and let its contact velocities
be v_i. Differentiating the contact identities cancels any derivatives
of v_i because u_v=p at an interior tangency. Thus
u_x(v_i)=p_x v_i+b_x, and the analogous t identity gives
Gamma_t=sum theta_i u_t(v_i). Since sum theta_i v_i=v,

    T Gamma - sum theta_i T u(v_i)
      = p_x(v^2-sum theta_i v_i^2)
      = -Gamma_xv sum theta_i(v_i-v)^2.

This calculation uses precisely the smooth fixed-face assumptions stated
in the packet; it claims no formula across topology changes.

For f(v)=-(v^2-1)^2, its least concave majorant equals zero on [-1,1]
and f outside that interval in [-2,2]. Indeed the outside second derivative
is negative and its first derivative joins zero continuously at +/-1.
Adding a linear velocity function commutes with taking this majorant.
For the proposed u_n, at x=v=0 the transport of the envelope is zero;
at each contact v_i=+/-1 the transport of u_n is -an. Their weighted
average is -an, so the defect is +an. The functions remain bounded by
9+2a on the compact rectangle. Reversing the sine reverses the defect.
This verifies unbounded commutation error without claiming a PDE
counterexample.

## Most fragile no-go step reconstructed: all joint affine contacts

For KABP5 fix n>=1 and an upper global affine contact at a point where
u_n>0. Its support forces |x|<1/(4n) and |v|<1/4. Let (q,p) be the
supporting slopes. Compare with (x',v), where x'=-sign(q) is at a zero
spatial boundary value; when q=0 the desired slope bound is immediate.
The maximum property yields

    u_n(x,v)-qx-pv >= -qx'-pv = |q|-pv,
    u_n(x,v) >= |q|+qx >= |q|(1-|x|).

Since u_n<=1 and 1-|x|>=3/4, |q|<=4/3. The contact is smooth and
interior, so u_(n,x)=q. Therefore |v u_(n,x)|<=1/3 even though u_(n,x)
is generally of order n away from the selected contact set. Together
with |u_(n,t)|<=||eta'|| this is the uniform transport bound needed
at **every positive contact**, not just at the central maximum.

The scalar prefactor eta(t)phi(nx) lies in [0,1]. For each contact base,
evenness and the upper bound for k give

    |L_k u_n| <= (Lambda/2) integral |Delta_w^2 psi(v)| nu(dw).

The inner portion is controlled by ||psi''|| integral_0^1 w^(1-sigma)dw,
and the outer portion by ||psi|| integral_1^infinity w^(-1-sigma)dw.
This proves a bound uniform in n, base point and allowed coefficient.
No spatial differentiation enters the collision operator.

At a zero contact, smooth nonnegativity makes all first derivatives zero
at interior points. At box boundary points the function vanishes in a
neighborhood, so the same conclusion holds. Because the receiving values
are nonnegative and the base value is zero, L_k u_n>=0 there. The
subsolution inequality therefore holds with source zero at all zero
contacts. This checks the full contact set, including its boundary.

A fixed nonnegative chi equal to one on [-1/4,1/4] covers every positive
contact after scaling. Thus g_n=C chi(nx) works everywhere required.
Its projected support has measure <=1/n and

    ||g_n||_p <= C n^(-1/p) ||chi||_p

for every fixed finite positive p, with the standard norm interpretation
when p>=1. Meanwhile sup u_n=1, and the initial and spatial/velocity
boundary values vanish as required. The same bound for a fixed local
second-order collision coefficient follows from the unchanged velocity
profile. The transformation (x-tv,v) is linear and invertible at each
time, so it does not alter the set of functions affine in (x,v).

This refutes the specifically claimed contact-only integral maximum
principle premise. The functions fail the uniformly bounded-source PDE
away from that contact set: choose a time with eta=1, a nonzero v with
psi(v)>0, and a fixed argument z with phi'(z)!=0; at x=z/n the transport
term is n v phi'(z)psi(v), while the other terms stay bounded. This
separation of scopes is essential and is made correctly in the candidate.

## KABP6: exact constants, endpoint, margin and the below-one example

Assume 0<r_0<=R-|v_*| and let S=A(q)+A(-q). Using the two test slopes
+q and -q gives C(w)>=max(0,2qw-S). Since C is even, for
0<S<q r_0, integration over S/q<=w<=r_0 yields

    B >= 2q integral_(S/q)^(r_0) w^(-sigma) dw.

The factor two comes from the two signs of w; on this interval
2qw-S>=qw. If S=0, the lower integral diverges for sigma>=1 and
contradicts finite B, so this case is excluded before dividing.

For sigma>1 rearranging the preceding estimate gives

    (S/q)^(1-sigma)
      <= r_0^(1-sigma)+(sigma-1)B/(2q).

Because 1-sigma is negative, inversion gives exactly KABP6.3. If
S>=q r_0, the same lower bound follows since its right-hand side is
at most q r_0. On 0<q<=B r_0^(sigma-1), the bracket is at most
((sigma+1)/2)B/q; thus one admissible explicit constant in KABP6.4 is

    c_sigma = ((sigma+1)/2)^(-1/(sigma-1)).

The exponent of q is 1+1/(sigma-1)=sigma/(sigma-1), as stated.
At sigma=1 integration is logarithmic and yields
S>=q r_0 exp[-B/(2q)], including the S>=q r_0 case. These estimates
are second differences; they do not assert a pointwise Hessian lower bound.

For the boundary margin let d=R-|v_*|<R/2. On an outward displacement
of magnitude 2d<=w<=R, the receiving point is outside the velocity
interval and has norm at most 2R. Its gap is at least F-2R|p|>F/3.
The companion gap is nonnegative by KABP1. Accounting for both signs
of w proves exactly

    B_full >= (2F/(3sigma))[(2d)^(-sigma)-R^(-sigma)].

In particular a uniform valid quantitative lower bound is

    d >= (1/2)[R^(-sigma)+3sigma B_full/(2F)]^(-1/sigma),

also when d>=R/2. If phi_t-phi_p phi_x>=0, the complete nonnegative
contact inequality gives B_full<=2g/lambda. The required transport
sign is an additional hypothesis at this contact, not automatic.

For sigma<1 choose the symmetric standard mollifier positive at zero,
with support [-epsilon,epsilon], and take epsilon small. The smoothed
tent U_epsilon has support strictly within [-2,2], is nonnegative and
1-Lipschitz, and has a centered maximum. Near zero its second derivative
is -2 rho_epsilon, hence negative there. Thus its Legendre transform
has an actual smooth upper contact near p=0, satisfying the KABP1
height hypothesis at p=0 and with boundary margin 2.

At that maximum,

    0<=C_epsilon(w)<=2 min(|w|,1),
    B_full <= 4[(1-sigma)^(-1)+sigma^(-1)].

The height tends to one and is bounded away from zero. Uniform convergence
of U_epsilon to the tent implies uniform convergence of their restricted
Legendre transforms, since taking a maximum changes values by at most the
uniform error. Direct maximization over [-2,2] gives the limit
max(1,2|p|). Therefore for every fixed 0<q<1/2 the centered second
difference tends to zero. This rules out any strictly positive uniform
small-q spread modulus from this contact-gap budget alone, even with
fixed height and margin. It does not rule out finite-scale mechanisms or
regularity of actual PDE solutions below order one.

## Source and remaining-interface check

I reopened the primary text [An Aleksandrov estimate for kinetic equations
with rough coefficients, arXiv:2610.13921v1](https://arxiv.org/html/2610.13921v1),
dated 9 October 2026, and inspected Sections 1, 3 and 7. Theorem 1.1 concerns
a local second-order kinetic operator. Its stated proof route passes to
an adjoint integrability estimate; Section 7 uses an auxiliary heat flow
and entropy control. These facts support the packet's limited comparison.
They do not furnish the missing nonlocal contact measure estimate, and
none of the calculations audited above depends on that paper's theorem.
This is a source-interface check, not a whole-paper correctness audit.

The remaining obligation is correctly isolated: a quantitative projected
maximum/measure estimate for the (t,x,p) equation with its nonlocal
dual-gap term, followed by the necessary value-function and essential-source
interfaces. The ordinary joint-contact shortcut has been excluded only
in its exact stated scope. The original all-kernel Holder target is still
unresolved.
