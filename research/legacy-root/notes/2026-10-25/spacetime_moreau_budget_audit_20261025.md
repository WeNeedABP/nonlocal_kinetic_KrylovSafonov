# Whole audit of the spacetime Moreau scale budget

Date: 2026-10-25. Reviewer: `/root/phase_capture_audit`.

CANDIDATE_VERSION: `spacetime_moreau_budget_20261025.md`, frozen blob
`1b39ea26e5d1f304a44197615226eef2483f4b09`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate spawned reviewer continuing
in an auxiliary-review context. Procedure, exact target and summary-first
retrieval were completed earlier in this session. I read the complete SMB
candidate, complete MCB dependency and root's existing MCB review, while
independently reconstructing all load-bearing matrix, layer-cake, telescoping
and contact calculations. The candidate discloses root's shared suggestion
of time regularization. No prior SMB verdict was supplied. This is written
LLM scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: SMB1--SMB4's pointwise-in-center budgets for
bounded normalized classical target solutions, compact interior centers,
small scales 0<a<b, and the stated essential source/exterior-data convention.
The envelope may select different original spacetime points at different
scales. There is no contact-map measure transfer, uniform original-fiber
flatness, actual-process occupation estimate or Holder theorem.

VERDICT: **NO_GAP_FOUND in the numbered small-scale budget claims.**

ISSUES: SMB1 allows an arbitrary monotone extension of the time variance
above b. Such an extension need not be locally Lipschitz there. The stated
local Lipschitz regularity, when that arbitrary choice is made, should be
restricted to 0<kappa<b (or the explicit allowed continuation h^sigma should
be selected globally). All derivative arguments and energy budgets use only
[a,b]; above b only bounded monotonicity enters the layer-cake estimate.
This wording precision does not change any numbered estimate. Quantities
at arbitrary contact selections are understood through measurable selections
or their stated measurable upper majorants, not as integrals of an arbitrary
nonmeasurable choice. No further issue was found.

## Matrix geometry, localization and exact time-contact identities

The complete dependency `moreau_contact_budget_20261025.md` was read and
its hash checked as `4ce786bebe89eeb2e6cb79a6a9273a148d2ffe5c`. Put
D_kappa=diag(kappa^((1+sigma)/2)I,kappa^(1/2)I). Then

    A_kappa=D_kappa [[cI,I],[I,I]] D_kappa,
    kappa A'_kappa=D_kappa [[c(1+sigma)I,beta I],[beta I,I]] D_kappa.

Both fixed middle matrices are positive definite, because c>1 and
c(1+sigma)-beta^2=(1-sigma^2/4)/2>0. Their comparison proves
A<=C kappa A', with structural constants. Block inversion gives
(A_kappa^(-1))_vv=c/((c-1)kappa)I. The continuation A_h=(h/b)A_b
retains this inverse-block formula and monotonicity for h>=b.

The central competitor gives W_kappa>=f(t,x,v)>=-1; a contact value
cannot exceed one. Hence its nonnegative penalty is at most two.
Equivalently tau^2/kappa^sigma+d^T A_kappa^(-1)d<=4, where
d=(xi,omega). The coordinate bounds follow by the matrix Cauchy inequality:
|tau|<=2kappa^(sigma/2), |omega|<=2sqrt(kappa), and
|xi|<=2sqrt(c)kappa^((1+sigma)/2). Also y-x=v tau+xi. These bounds
are uniform for centers in the fixed compact set and force all small-scale
contacts into a larger compact equation region when b is small enough.

They also justify existence despite an arbitrary bounded extension: any
maximizing sequence of value at least the central competitor minus a small
error has penalty at most 2 plus that error. It is confined to the same
compact classical region, where f is continuous; taking a limit gives a
maximizer. No regularity of the extension is differentiated.

At a fixed center, differentiate the penalty in the original receiving
variables. Since partial_s xi=-v, one obtains
f_s=q-v dot p_x, grad_y f=p_x and grad_w f=p_v. Therefore
Tf=q+(w-v)dot p_x=q+p^T B A_kappa p, with the exact sign in SMB1.2.
The identity uses the center velocity v in the Galilean coordinate and the
original contact velocity w in T; confusing those would remove a necessary
quadratic term.

On any scale interval bounded away from zero and contained in (0,b],
active contact displacements are bounded and the penalty derivatives are
uniformly bounded. The envelope is consequently locally Lipschitz in scale.
When it is differentiable, the objective associated to each active contact
touches it from below as a scalar function of scale. Their derivatives
therefore all equal W'_kappa, regardless of contact nonuniqueness. Direct
penalty differentiation gives

    W'_kappa=(sigma/2)kappa^(sigma-1)q^2
                  +(1/2)p^T A'_kappa p.

Matrix comparison and W_b-W_a<=2 yield exactly

    integral_a^b [kappa^sigma q^2+p^T A_kappa p]d kappa/kappa<=C.

This is a fixed-center statement; it does not use center differentiability,
unique contacts or an inverse Jacobian. The right derivative majorants are
measurable and bound every contact at each differentiability scale.

## Independent reconstruction of the positive-collision layer cake

Changing the original receiving velocity w to w+/-l leaves the original
s,y and therefore tau,xi unchanged. The relevant quadratic block is exactly
(A_kappa^(-1))_vv=C_0 kappa^(-1)I. Comparing both competitors at scale
kappa gives delta_l^2 f<=C_0|l|^2/kappa. At any larger scale h, the
entire penalty decreases: both the matrix inverse and the scalar inverse
time variance decrease. Averaging the two competitor inequalities cancels
the linear tilt and gives

    W_h-W_kappa >= (1/2)delta_l^2 f-C_0|l|^2/(2h).

The dropped difference of old and new contact penalties is nonnegative;
no uncontrolled signed term is suppressed.

If delta_l^2 f>u>0, choose h=4C_0|l|^2/u. The first inequality forces
h>4kappa, and the second gives W_h-W_kappa>3u/8. Since the positive
centered difference is at most four, layer cake integrates u over (0,4).
Writing rho=|l| and substituting rho^2=hu/(4C_0) changes
rho^(-1-sigma)d rho into a constant multiple of
h^(-1-sigma/2)u^(-sigma/2)dh. Thus

    P_kappa <= C integral_(4kappa)^infinity h^(-1-sigma/2)
            integral_0^(min(4,4(W_h-W_kappa))) u^(-sigma/2)du dh.

The inner exponent is integrable precisely because sigma<2 and yields
(W_h-W_kappa)^(1-sigma/2). This proves SMB2.1. All exchanged integrands
are nonnegative; Tonelli requires no hidden integrability assumption. The
resulting upper bound is finite for every positive kappa because W is bounded.

For V(l)=W_(exp l), let q_*=1-sigma/2. With h=e^r kappa, the normalized
logarithmic scale integral is bounded by

    C integral_(log4)^infinity e^(-sigma r/2)
       integral_(log a)^(log b)[V(l+r)-V(l)]^(q_*)dl dr.

Monotonicity and oscillation at most two imply the unpowered inner integral
is at most 2r: equivalently integrate the positive Stieltjes measure dV,
whose total mass is at most two, against an interval-overlap length at most r.
This also handles r>L and nonsmooth monotone continuations above b. Jensen
then gives L^(1-q_*)(2r)^(q_*), and the remaining exponential integral
converges. The result is C L^(sigma/2), exactly SMB2.2, at each fixed center.

## Absolute transport and the essential-source negative budget

Write u=kappa^((1+sigma)/2)p_x and z=kappa^(1/2)p_v. Then
kappa^(sigma/2)p^T B A_kappa p is a fixed quadratic form in (u,z),
whereas p^T A_kappa p is a fixed positive definite quadratic form.
Therefore their absolute values obey

    kappa^(sigma/2)|p^T B A_kappa p|<=C p^T A_kappa p.

The scale integral of the right side is bounded by the preceding energy
identity. For the time displacement,

    integral_a^b kappa^(sigma/2)|q|d kappa/kappa
      <= L^(1/2)[integral_a^b kappa^sigma q^2d kappa/kappa]^(1/2).

Combining these two terms proves SMB2.3, including the sqrt(L) term and
the additive constant. This bound is genuinely absolute in transport and
requires no integration by parts over centers.

At an original contact, the source inequality must be repaired before it
is used through a possibly singular contact map. On a fixed receiving ball
inside the classical velocity domain, the truncated extremal is continuous,
using a uniform quadratic bound near zero and continuity on compact annuli.
The equation and essential bounds give its one-sided inequality almost
everywhere; continuity extends it to every possible contact. The omitted
positive and negative velocity tails are bounded by constants because the
receiving radius is fixed and f is bounded. This gives exactly

    N <= (Lambda/lambda)P+C(1+H)-(2/lambda)Tf

up to permitted structural constants, at every contact. No original kernel
continuity or pullback of an exceptional set is needed.

Integrate this inequality with weight kappa^(sigma/2)d kappa/kappa.
The positive-collision term costs C L^(sigma/2); the absolute transport
term costs C sqrt(L)+C; and the source/constant term costs at most
C(1+H)b^(sigma/2). Adding P proves SMB3.1. Division by L yields the
stated rate L^(-min(1-sigma/2,1/2)), with the explicitly displayed
lower-order source and constant terms. The displacement energy and absolute
transport can be included in a common good-scale selection by adding their
nonnegative budgets and applying the elementary average bound. None of this
makes every scale good. Applying the same reasoning to -f gives the lower
contacts with the same scope.

## High contacts and their center neighborhoods

If W_kappa>=1-eta, then f at each contact is at least 1-eta and its
penalty is at most eta. Thus kappa^sigma q^2+p^T A_kappa p<=2eta.
Also W_h-W_kappa<=eta. The layer-cake formula immediately gives
kappa^(sigma/2)P_kappa<=C eta^(1-sigma/2). The contact transport identity
gives kappa^(sigma/2)|Tf|<=C(sqrt(eta)+eta). Substitution into the
repaired equation proves SMB4.1 with all its terms and exponents.

The receiving-fiber interpretation is limited but valid: at a base value
at least 1-eta and with all receiving values at most one,
(delta_l^2 f)_- >= (1-f(w+l)-2eta)_+. Thus the normalized negative
integral controls a weighted average deficit in that original fiber, for
example on velocity annuli of radius comparable to sqrt(kappa). It does
not bound the supremum deficit or a different spacetime fiber.

The claimed nearby-center spread can be checked quantitatively. Perturb
the center by delta t, delta x, delta v satisfying

    |delta t|<=C sqrt(eta)kappa^(sigma/2),
    |delta v|<=C sqrt(eta)sqrt(kappa),
    |delta x-v delta t|<=C sqrt(eta)kappa^((1+sigma)/2).

For the same original contact, the new displacements are

    tau'=tau-delta t,   omega'=omega-delta v,
    xi'=xi-(delta x-v delta t)-delta v(tau-delta t).

The final product term has normalized spatial size O(eta), while the
other changes have size O(sqrt(eta)). Matrix scaling therefore bounds
the new penalty by C eta. Keeping that original point as competitor
gives W at the new center at least 1-C'eta. This proves the asserted
eta-dependent center neighborhood without a claim about its image under
the contact map.

The sine-family stress test is explicitly outside the bounded-source
solution class. Its velocity collision is zero, and at exact spatial peaks
its transport derivative vanishes; transitions still carry the equation
defect. It appropriately illustrates why budgets only at selected good
contacts cannot be identified with regularity. No full theorem about its
non-peak contact asymptotics is needed here.

## Exact remaining interface

All load-bearing results were reconstructed from explicit calculations;
no external theorem is used. The pointwise-in-center conclusion is stronger
than MCB's center-averaged full budget, but it remains a statement about
nonlinearly selected original points across scales. Relating those contacts,
their switching and transition regions to a uniformly positive-volume
comparison set is still missing. The target Holder estimate is unresolved.
