# Uniform logarithmic-to-power conversion for arbitrary signed couplings

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: proved auxiliary interface; independent audit requested. A global negative logarithmic profile has NOT been obtained.
Inputs inspected in full: `coupling_tail.md` (CT, 07a958a9a0716191b46dc0605526fd3804ea91a1), `velocity_dominant_capture_barrier_20261026.md` (VCB, 696f29855ce355822144db395fcabe466c2f6e41), `signed_whole_remainder_transport_20261026b.md` (SWT), `whole_remainder_mass_box_transport_20261026b.md` (MBT), and the classical-domain/essential-norm interfaces in `conditional_holder_bridge.md` and `approximate_profile_bridge.md`. The finite-point exponent check in `unequal_mass_assignment_diagnostics_20261026b.md` is not a uniform all-angle or all-kernel conversion; the present note supplies that missing uniformity for a fixed compact angular region.

Write sigma in (0,2), m=1+sigma. The result is scalar; it does not silently turn the scalar angular search into an all-dimensional target theorem.

## LPE1. The joint class and the original compensation convention

Let Pi be ANY joint Levy measure on (w0,w1) in R^2 minus the origin, allowing one null coordinate, with nonzero coordinate marginals

    K_i(w)dw,  0<=K_i(w)<=Lambda |w|^(-1-sigma), i=0,1.

A lower bound is unnecessary for this conversion. Neither central symmetry of Pi nor an even difference-jump law is assumed. For homogeneity and the subsequent original-kernel use, require the coordinate marginals to be increment-even. Put h=w0-w1 and

    c(w0,w1)=w0 1_(|w0|<=1)-w1 1_(|w1|<=1).

The original coordinate-compensated action on a slice phi at z is

    J_Pi phi(z)=integral [phi(z+h)-phi(z)-phi'(z)c]dPi.  (LPE1)

This is the convention preserved by SWT. A finite signed annulus with even coordinate marginals has integral c dPi=0, so its raw signed cost is exactly this action. In an infinite signed coupling one must NOT delete c merely by asserting symmetry of the difference law.

For smooth tests with growth exponent below sigma, (LPE1) is absolutely integrable. Where both coordinates have magnitude at most one, its Taylor remainder is bounded by a local Hessian times h^2. The remaining region has finite Pi mass, and the stable marginal bounds control its growth and the bounded coordinate compensation. This also verifies the logarithmic case below.

## LPE2. A quantitative uniform exponential second-moment bound

Fix Z>=1 and g in C^2(R) with exact tails

    g(u)=m log|u| for |u|>=R0,

where R0>=1 is fixed. Define the finite constants

    C0=sup_u |g(u)-m log(1+|u|)|,
    A=2C0+m log(1+Z),
    L=sup_(|u|<=Z+1)|g'(u)|,
    a0=sigma/(2m),
    D=2^(sigma+2)Lambda/sigma.

Let N be the pushforward of Pi by h, omitting its mass at zero. Its tail satisfies for every r>0

    N(|h|>r)<=D r^(-sigma),                       (LPE2)

because |w0-w1|>r requires one coordinate to exceed r/2, and each marginal has two-sided stable tail at most 2Lambda(r/2)^(-sigma)/sigma.

For |z|<=Z put Delta=g(z+h)-g(z). On |h|<=1, |Delta|<=L|h|. On |h|>1, the definition of C0 and the elementary inequality 1+|z+h|<=(1+Z)(1+|h|) give

    |Delta|<=A+m log(1+|h|).                       (LPE3)

The negative part is bounded by A, while the positive part obeys the displayed logarithmic bound. Consequently, uniformly over ALL such Pi, |z|<=Z, and 0<=a<=a0,

    integral Delta^2 exp(a Delta)dPi<=C_*,        (LPE4)

where the following explicit finite constant is permissible:

    C_* = 2D L^2 exp(a0 L)/(2-sigma)
          +D exp(a0 A) 2^sigma
             sum_(n=0)^infinity
                [A+m(n+2)log2]^2 2^(-n sigma/2). (LPE5)

Indeed, layer cake and (LPE2) give integral_(|h|<=1)h^2dN<=2D/(2-sigma). On the dyadic annulus 2^n<|h|<=2^(n+1), (LPE3) bounds Delta^2 by [A+m(n+2)log2]^2, while exp(a Delta)<=exp(a0 A)2^((n+2)sigma/2). Its mass is at most D2^(-n sigma). This proves (LPE5). The geometric sum and its first two differentiated sums can be evaluated explicitly if a numerical constant is needed.

In particular the bound remains uniform for signed finite-band policies whose pairing, bin masses, or null marks vary arbitrarily with the actual kernels and angle. It uses the COMPLETE marginal upper bounds, so reserved floors and remainders cannot be charged twice.

## LPE3. Exact cancellation of the compensation and the O(alpha) error

For alpha>0 define the normalized exponential action

    Q_alpha(Pi,z)=integral [ (exp(alpha Delta)-1)/alpha
                                             -g'(z)c ]dPi,
    Q_0(Pi,z)=J_Pi g(z).

Both integrals are absolutely defined for alpha m<sigma. Their difference is exactly

    Q_alpha-Q_0
       =alpha integral_0^1 (1-theta)
                  integral Delta^2 exp(theta alpha Delta)dPi dtheta.  (LPE6)

The coordinate compensation cancels pointwise; no symmetry of Pi is used. Formula (LPE6), which follows from Taylor's integral remainder, is also valid when Delta is negative. Replacing the remainder by Delta^2 exp(alpha Delta)/2 without justification for negative Delta would be incorrect.

Tonelli and (LPE4) therefore imply for 0<alpha<=a0

    0<=Q_alpha(Pi,z)-Q_0(Pi,z)<=alpha C_*/2        (LPE7)

uniformly in Pi and |z|<=Z. This is the required quantitative error for arbitrary signed whole-remainder controls. No derivative or continuity of the selected coupling policy is involved.

## LPE4. A compact logarithmic margin survives one fixed positive exponent

Use the forward kinetic convention Y'=W and z=W/Y^(1/m) for Y>0. For

    F_alpha(Y,W)=Y^alpha exp(alpha g(z)),

the transport normalized by alpha exp(alpha g(z)) at Y=1 is exactly

    T_g(z)=z-z^2 g'(z)/m.

Suppose for EVERY allowed pair of original kernels and every |z|<=Z a specified admissible joint control Pi is available with

    T_g(z)+Q_0(Pi,z)<=-eta omega(z),               (LPE8)

where eta>0 and omega has a fixed positive lower bound omega_* on this compact interval. The same actual control, without reoptimization, satisfies

    T_g(z)+Q_alpha(Pi,z)<=-(eta/2)omega(z)         (LPE9)

whenever

    0<alpha<=min[a0,eta omega_*/C_*].             (LPE10)

If C_*=0 the second restriction is unnecessary. The usual diagnostic weight omega(z)=(1+z^2)^(-sigma/2) has omega_*=(1+Z^2)^(-sigma/2). An unweighted compact margin corresponds to omega_*=1. The premise is a genuine uniform all-angle, all-kernel upper bound with every numerical and tail error paid; sampled optimizer values do not meet it.

For general Y!=0 set r=|Y|^(1/m), z=sign(Y)W/r, and define the same positive homogeneous cost

    F_alpha(Y,W)=r^(m alpha) exp(alpha g(z)).       (LPE11)

Reflecting and rescaling both jump coordinates preserves the admissible marginal class. A change from the physical coordinate truncation threshold to the normalized threshold one changes the generator by finite annular coordinate first moments, each zero by EVENNESS OF THE COORDINATE MARGINALS. Thus the actual homogeneous generator is

    A_c F_alpha
       =alpha r^(m alpha-sigma) exp(alpha g(z))
                                      [T_g(z)+Q_alpha(Pi_normalized,z)].
                                                               (LPE12)

For backward transport Y'=-W use the reflected cost F_alpha(Y,-W). This is a sign convention, not a change to the original marginals.

## LPE5. Joining the established tail, and what is still conditional

Put f=exp(g/m), beta=m alpha. Then f is positive and smooth with exact f(z)=|z| tails, and (LPE11) equals the KP/CT cost r^beta f(z)^beta. Therefore CT1's EXISTING exact-tail reset estimate applies outside its explicitly computed cutoff Z_CT, uniformly for beta<=beta_CT. This uses the established reset/common-marginal alternative in that cone; the signed policy need not be extended there. If implementation reserves a smaller common floor, use that positive floor in CT's constants and synchronize the unused common part. The residual positive-tail budget is still included exactly once.

A proposed compact certificate must cover ALL |z|<=Z for a Z at least Z_CT. Choosing Z smaller and citing eventual tail negativity leaves a real unchecked angular gap. Once this coverage holds, also impose alpha<=beta_CT/m. Compact and tail estimates then give a global strictly negative generator for one fixed homogeneous exponent beta in (0,sigma), with constants depending on the fixed profile and its proved margin.

The cost is comparable to (|Y|^(1/m)+|W|)^beta, extends continuously by zero at the kinetic origin, and is C1 in Y and C2 in W away from that origin. Near Y=0 with W!=0 it is EXACTLY |W|^beta because the profile tail is exact, so there is no hidden angular seam there. The two sides use the sign(Y) convention in (LPE11); no evenness of g itself is required.

For actual SCI laws, arbitrary signed state-dependent infinite-activity couplings are not inferred from an instantaneous joint measure. The new finite signed annulus/mass-box controls must retain the finite proposal implementation and localized cutoff order recorded separately in `signed_whole_remainder_classical_interface_20261026b.md`. In particular, a compact difference-annulus consistency estimate alone does not prove SK1's endpoint contraction uniformly down to zero separation. The direct classical contact implication, if used, must also be proved separately.

No global margin satisfying (LPE8) on the required compact angular interval is presently known for the unrestricted target. This note removes only the joint-central-symmetry restriction and finite-point limitation from the logarithmic-to-positive-exponent step. The genuine remaining certificate obligations are the uniform compact sign, its certified arithmetic/shape/angular/tail errors, a measurable implementable policy where a process is used, and the stated classical comparison interface.

Provenance: `/root` requested this interface for the newly enlarged arbitrary signed whole-remainder class. The author derived the coupling-independent difference-tail moment bound and exact compensated Taylor identity. Existing CT/VCB and one-point exponent calculations are used within their original scopes, not presented as new results.
