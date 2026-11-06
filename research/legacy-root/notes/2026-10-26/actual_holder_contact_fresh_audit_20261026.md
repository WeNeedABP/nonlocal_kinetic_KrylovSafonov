# Fresh whole-file review of the actual doubled contact lemmas

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack/parabolic_fiber`.

SOURCE: `actual_holder_contact_20261026.md`

INITIAL_SOURCE_HASH: `bc5260b610de18eae704d9c4d82ef5662e1b0c59`.

FINAL_REVIEWED_SOURCE_HASH: `8722b80e982a3512edae778e9dc0968d0c35c42e`.

VERDICT: **NO_GAP_FOUND in the complete final AHC1--5 and its stated missing
comparison, after repair of the initial AHC4 tail-limit inference.** The
initial version had the precise scope gap recorded in Audit4 below. The
final source makes matching logarithmic tails an additional hypothesis,
supplies the counterexample, and explicitly separates the two transport
orientations. These are auxiliary contact and profile statements, not a
proved Holder bootstrap.

## Provenance and scope

I had no role in discovering the contact argument, the alpha factor, or
the initial profile calculation. The parent assigned the frozen source for
a fresh complete review. I read it in full, independently reconstructed all
sections, identified the small-alpha/tail issue, and supplied the cutoff
counterexample used in the author's repair. I also requested explicit
bounded all-velocity data and transport-sign conventions. The authors made
those changes. The author subsequently added AHC5's diagonal-collapse
identity. I then reread the ENTIRE final frozen source, including AHC5,
not merely its changed paragraphs.

A separate child checker, `/root/fresh_target_attack/parabolic_fiber/ehs_fresh_audit`,
independently confirmed the tail counterexample and the orientation issue
during this review. That component assistance is disclosed; it is not a
second blind whole-file audit. The final-source review necessarily follows
my repair contribution and is not presented as blind to it.

The argument is reconstructed directly from the stated original PDE and
kernel bounds. No unproved velocity comparison or external regularity
theorem is imported. Pointwise classical testing, bounded all-velocity
values, and interior spatial maximizers are part of the reviewed scope.

## Audit1. The actual maximizing-pair inequality

The fixed compact pair set and continuity give a winning pair. Its interior
location permits separate differentiation with respect to x and y. Writing
d=x_*-y_*, the two first-order conditions are

    grad_x f(t_*,x_*,v_*)=alpha M|d|^(alpha-2)d,
    grad_x f(t_*,y_*,u_*)=alpha M|d|^(alpha-2)d.

Both signs agree. No derivative of either actual kernel is involved.

Hold that winning pair fixed and call its smooth velocity/time function g,
as in the source. For all velocities g<=F, with equality at the contact.
Thus any local upper test Phi for F is also an upper test for g. At an
interior two-sided time contact their time derivatives agree. A one-sided
parabolic upper contact would instead give the corresponding derivative
inequality in the direction needed here; the stated interior local contact
does not need that extension.

For every sufficiently small splitting radius epsilon, the exact tested
claim is

    Phi_t <= A_epsilon[Phi,F]-p dot(v_*-u_*)+h_x-h_y,

where the two kernels are frozen at the winning original prestates, Phi
is used on |w|<epsilon, and the ACTUAL envelope F is used outside that
ball. The inequality direction is correct in both velocity blocks: the
second block of g is minus the second original solution value, so its
generator is minus that solution's original collision operator.

For large jumps, pointwise domination F>=g and equality at the contact
give the required increment inequalities. For small jumps, upper contact
gives the symmetric second-difference inequalities. Evenness cancels the
linear terms, and the local classical/test regularity justifies the small
jump integrals. Bounded f at every required velocity makes F bounded in
its velocity variables, since the spatial penalty is bounded on the fixed
compact pair set. Therefore the large-jump stable integrals are finite.
No equation at the jumped-to velocity is used in this comparison.

Subtracting the two actual equations gives

    g_t=L_x f(t_*,x_*,v_*)-L_y f(t_*,y_*,u_*)
                         -p dot(v_*-u_*)+h_x-h_y,

which proves the tested inequality. The pointwise source hypothesis is
essential to its stated contact interpretation: an a.e. bound alone has
not been evaluated at an arbitrary exceptional maximizing point.

The source correctly retains a sum of two coordinate-block stable
generators. It does not replace this singular block jump structure by an
isotropic stable kernel on the full 2d-dimensional pair space. Nor does
the one-contact calculation construct a global measurable choice of
winning kernels or prove a two-sided equation for F.

## Audit2. The exponent factor and localization

For |d| between r/2 and 2r and 0<alpha<1,

    |p|<=2 alpha M r^(alpha-1).

Multiplication by rho^sigma, using |v_*-u_*|<=A_0 rho and
rho^(1+sigma)=r, proves AHC2.1 with a constant uniform in alpha.
The pointwise source difference is at most 2H, so its rescaled cost is
exactly bounded by 2H rho^sigma.

This is a genuine local alpha gain, but only at admitted interior winners
whose spatial separation stays in the specified annulus. The source
expressly leaves a neighborhood comparison, movement of the maximizer,
spatial boundary terms and velocity tails unpaid. The local upper test
cannot silently supply any of those missing estimates.

## Audit3. Position-dominant cost and transport orientation

For the displayed standard cost with Y nonzero and W=0, D(Y,W) is at its
global minimum as a function of W. Every velocity jump of a coupling has
a nonnegative cost increment; positions do not jump. The transport term
vanishes. The velocity derivative also vanishes there, so compensation
cannot introduce a negative first-order term. Thus there is no strictly
negative generator at that state for this particular time-independent cost.
If its large-jump generator is infinite for a chosen exponent, the jump
contribution remains nonnegative in the extended sense; finiteness is not
needed to refute a strict negative inequality.

The final source now explicitly distinguishes AHC3--4's forward relative
transport Y'=W from AHC1's upper-contact drift -p dot W. This matters:
a negative-z well is favorable for +W partial_Y, but not for the literal
operator A-W partial_Y. To use the corresponding well idea for the latter,
one must reverse transport or reflect the profile. The source makes no
profile comparison across these conventions without that adjustment.

## Audit4. Homogeneous scaling, shifted tails, and the repaired limit issue

Differentiating z=W Y^(-1/(1+sigma)) gives

    W partial_Y(Y^alpha phi(z))
      =rho^((1+sigma)alpha-sigma)
                      z[alpha phi(z)-z phi'(z)/(1+sigma)],

so AHC4.1 is exact. At a negative-z minimum of phi its bracket is positive
and z is negative, giving the stated favorable sign for the expressly
chosen +W partial_Y orientation.

For the smooth shifted power with eta,epsilon>0, put p=1+sigma and
beta=p alpha. Direct differentiation gives

    z[alpha phi-z phi'/p] ~ alpha eta |z|^beta

at BOTH infinities, not opposite signs. The epsilon term is lower order.
For beta<sigma the stable tail integral is finite. Splitting stable
increments at a fixed fraction of |z| gives the usual scale
O(|z|^(beta-sigma)): the local part uses the second derivative and the
tail part uses growth |z|^beta. This is lower order than the displayed
transport term. Reversing the transport convention also requires reflecting
which shifted well is favorable, as explained in Audit3.

On each compact z set the C1 expansion of phi_alpha gives AHC4.2.
The INITIAL source, however, inferred matching constants in psi's two
logarithmic tails from fixed-alpha continuity of the full homogeneous
cost. That inference is invalid without a uniform tail expansion.

Here is the explicit counterfamily supplied during review. Let p=1+sigma,
a be nonzero, and chi be smooth, even, compactly supported and equal to
one near zero. Define

    phi_alpha(z)=(1+z^2)^(p alpha/2)
                          exp[alpha a tanh(z) chi(alpha z)].

On each fixed compact set its first-order C1 profile is

    psi(z)=(p/2)log(1+z^2)+a tanh(z),

so c_+=a and c_-=-a. Yet for every fixed alpha both power-tail constants
of phi_alpha are one. Defining the cost for negative Y by the stated
simultaneous-reflection symmetry gives a continuous extension across
Y=0 at fixed nonzero W, with limit |W|^(p alpha). One may choose alpha
small enough that p alpha<sigma, so stable-tail integrability does not
remove this counterexample.

The FINAL source correctly repairs the inference: matching logarithmic
tails of psi are now an ADDITIONAL hypothesis, the noncommuting limits
are stated explicitly, and the counterfamily is included with provenance.

## Audit5. Principal-value balance

Given the additional tail hypotheses, the PV identity is correct. On
[-R,-epsilon] union [epsilon,R],

    T_psi(z)/z^2=1/z-psi'(z)/(1+sigma).

The symmetric 1/z integrals cancel. The fundamental theorem of calculus
reduces the other integral to the two inner and outer endpoint differences.
Continuity at zero cancels the inner limit; the stated logarithmic tails
give the outer limit -(c_+-c_-)/(1+sigma). It is zero precisely under the
additional matching-constant assumption. No absolute-integrability claim
for this signed PV integrand is needed or implied.

The resulting weighted sign balance is a constraint on that restricted
linearized profile class. It does not exclude all profiles, particularly
families with nonuniform alpha-dependent tail transitions such as the
counterexample. The final source explicitly leaves construction of a
suitable collision/transport profile open.

## Audit6. Diagonal collapse and exact remaining scope

AHC5's identity is exact under its stated spatial modulus hypothesis.
For every x,y in Omega,

    f(t,x,v)-f(t,y,u)-M|x-y|^alpha
      <=f(t,x,v)-f(t,x,u).

Taking the supremum proves the upper bound. Choosing y=x proves the
reverse bound. Neither differentiability, compactness of Omega nor
attainment is required. If the supremum is attained, a diagonal pair
attains the same value; otherwise a sequence of diagonal pairs approaches
it. This does not claim that every maximizing pair is diagonal.

The assumption is that the actual spatial modulus is already bounded by
the chosen M. It is not a proof of that bound, and the identity is not
being used circularly to establish it. At diagonal choices the penalty
|x-y|^alpha is not differentiable in the way used by AHC1, so the
separated-pair gradient formula and its scale r cannot simply be invoked.
Keeping a scale annulus restores separation but leaves genuine artificial
boundaries for a neighborhood comparison, exactly as the source states.

Finally, the stated missing comparison is indeed missing from AHC1--5:
there is no proved velocity contraction at the actual spatial contacts,
no opposite envelope inequality, no boundary/tail closure, and no
position-dominant contraction. Consequently the alpha factor cannot yet
be combined with a spatial-from-velocity estimate to assert the displayed
bootstrap or full Holder regularity. The final note accurately limits its
conclusion to the verified local identities and conditional diagnostics.

No remaining substantive gap was found in the final frozen version.
The source was revised by its author; this reviewer edited only this audit.
