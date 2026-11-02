# A common cubic transform pays both row energies at extreme contacts

Date: 2026-11-02. Author: `/root/direct_route`.
Status: exact direct classical/Pucci contact inequality. A geometric
contact-orientation step remains open; no Holder estimate is claimed.

## CCE1. Same target class and the elementary nonlinear identity

Use the exact equation in `../../launch_message.txt`, write sigma=2s,
and normalize the bounded classical solution to -1<=f<=1 on its entire
admitted velocity fibers. Keep its actual even measurable row K at each
base. No continuity of that row is used below.

For epsilon>0 take ONE common increasing function

    Phi(a)=a+epsilon a^3,       g=Phi(f).

For any a,a' in [-1,1] its exact Bregman remainder is

    Phi(a')-Phi(a)-Phi'(a)(a'-a)
                      =epsilon (a'-a)^2(a'+2a).     (CCE1)

Consequently, if a>=3/4 the remainder is at least
(epsilon/2)(a'-a)^2 for EVERY receiving a'. If a<=-3/4 it is at
most -(epsilon/2)(a'-a)^2 for every receiving a'. These are global
receiving-value statements, not a local convexity approximation.

The full jump integral of the remainder is finite at a classical base:
near zero, the paired or unpaired square increment is O(|w|^2), and
the large-mark tail is bounded. Define

    Gamma_K(f)(z)=integral [f(z+(0,0,w))-f(z)]^2 K_z(w)dw.

The exact chain identity is

    T g-L_K g=Phi'(f)h-integral R_Phi(f',f)K_z(w)dw. (CCE2)

It follows that at every high base f>=3/4,

    T g-L_K g<= (1+3epsilon)|h|-(epsilon/2)Gamma_K(f),

and at every low base f<=-3/4,

    T g-L_K g>=-(1+3epsilon)|h|+(epsilon/2)Gamma_K(f). (CCE3)

Thus a HIGH-minus-LOW doubled equation pays BOTH actual row energies
with the same favorable sign. A globally convex transform alone would
give opposite signs after subtraction. The cubic avoids that issue by
using the extreme-value regions where its global tangent remainders
have opposite signs.

## CCE2. An exact doubled-contact inequality

Let z_i=(t,x_i,v_i), i=0,1, be a positive localized maximum of

    g(t,x_0,v_0)-g(t,x_1,v_1)-P(t,x_0,x_1,v_0,v_1),

where P is a smooth comparison cost on the contact neighborhood, with
the receiving comparison interpreted wherever the original velocity
values are used. Suppose additionally f(z_0)>=3/4 and f(z_1)<=-3/4.
The same Phi is used at both points, so there is NO diagonal offset:
the transformed difference is zero when the two points coincide.

Choose at this contact ANY legitimate instantaneous joint Levy measure
Pi(dw_0,dw_1) with the two actual rows as marginals, using the original
coordinate compensation conventions. It need not generate a global
coupled process. The maximum gives, for every receiving pair,

    delta g_0-delta g_1<=delta P.

Write T_pair=partial_t+v_0.grad_(x_0)+v_1.grad_(x_1), and let L_Pi
be the coupled jump generator with the original separate-coordinate
compensations. At a maximum over a backward time interval, including
its terminal face, the contact derivatives give T g_0-T g_1>=T_pair P.
Combining this fact with CCE3 yields the exact inequality

    0 <= (L_Pi-T_pair)P+2(1+3epsilon)||h||_infinity
               -(epsilon/2)[Gamma_(K0)(f)(z_0)
                                      +Gamma_(K1)(f)(z_1)].  (CCE4)

All localization and time penalties are included in P. Their contribution
may be estimated separately only after their derivatives and full jump
tails have been paid. There is no unrecorded constant bounding an
uncontrolled spatial derivative. The substantive new term is the final
negative sum, which is computed with the TRUE two rows before any
common-floor or residual decomposition.

For any paired jump, 1<=Phi'<=1+3epsilon gives

    (delta f_0)^2+(delta f_1)^2
       >=[(delta g_0)^2+(delta g_1)^2]/(1+3epsilon)^2
       >=(delta g_0-delta g_1)^2/[2(1+3epsilon)^2].   (CCE5)

Thus CCE4 also retains a quantitative negative square of the paired
transformed increment. Under synchronous jumps it can retain additional
common-mode energy that a cost depending only on phase separation does
not see. The first inequality, with the separate squares, is stronger
and should not be discarded prematurely.

The classical/essential-norm passage can use the inherited continuous
truncated extremal envelopes, exactly as DFM2 or the direct-contact
bridge does. CCE1--3 are pointwise identities before that passage;
they introduce no new measurable-kernel evaluation assumption.

## CCE3. A quantitative velocity-fiber alternative

At any such source z_i and any measurable receiving set A contained
in a fixed velocity annulus r<=|w|<=R, the actual lower floor gives

    integral_A |f(z_i+w)-f(z_i)|^2 dw
                 <=lambda^(-1) R^(d+sigma)Gamma_(Ki)(f)(z_i). (CCE6)

In particular, if a contact argument bounds the sum of these energies
by eta, Chebyshev gives an explicit small exceptional receiving volume
outside which BOTH high and low fibers retain their respective values
up to delta, with loss at most C eta/delta^2. This is a pointwise source
fiber statement obtained from the original equation, not an occupation
regularity assertion. It is precisely the kind of extra solution
information omitted by arbitrary static pair-cost tests.

What is NOT yet paid is that CCE4 bounds those energies while also
forcing a useful orientation of v_0-v_1 relative to x_0-x_1. The inherited
scalar doubled-flatness proof can exploit favorable separated velocity
centers only after it knows flatness strongly enough to move the contact
there. CCE6 supplies receiving-volume flatness, not that pointwise
relocation, and the transport term can be large at an unfavorable
contact. No circular use of a spatial modulus is allowed to repair it.

## CCE4. Why this is not an automatic repair of a small-scale pair barrier

If one replaces the separate energies by only the last square in CCE5,
then for a homogeneous comparison A rho^alpha at a vanishing-separation
contact, its paired increment is of order A rho^alpha after rescaling.
The resulting extra negative term is of order

    epsilon A^2 rho^(2alpha-sigma),

whereas the leading cost generator is of order A rho^(alpha-sigma).
The relative gain tends to zero with A rho^alpha. This cannot simply
reverse a strict leading-order safe-generator obstruction by taking
alpha small. A nonlinear convex transform of the PAIR GAP alone only
changes the comparison cost by its scalar inverse and has the same
limitation; it does not retain the separate common-mode energy.

Accordingly the useful next question is fixed-amplitude oscillation
reduction: use CCE's separate energies at high/low contacts to derive
a velocity-spreading/contact-relocation step before shrinking the
oscillation and iterating. The current note proves the exact analytic
inequality for that question, not the missing geometric step.

Inspected inherited limitations: velocity-only ABP contact countertest
`../2026-10-29-window/coupling_velocity_contact_abp_obstruction.md`, blob
`851f90dde9e46e2445e625e5118e1fe98ebcd57b`; scalar flatness contact proof
`../../scalar_flatness_doubled_maximum_proof_20261026b.md`, blob
`e3e5c849177c59fec7a4d9a92aea23062f129b68`; and the all-profile safe
Cauchy coupling obstruction, blob `34e0af28bd36562ed5fc662799e431d71dc8cc28`.
CCE neither contradicts those scoped obstructions nor treats them as
counterexamples to the exact classical Holder target.
