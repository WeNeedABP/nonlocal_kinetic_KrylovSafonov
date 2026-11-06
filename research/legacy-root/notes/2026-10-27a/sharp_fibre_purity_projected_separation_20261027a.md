# Quantitative projected separation from sharp small-exponent fibre purity

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: CHECKED by written derivation; the author of ZEP independently
reconstructed the key estimate and confirmed it by message.
This is an auxiliary consequence of the explicit ZEP hypotheses, not a
Liouville theorem or a resolution of the original target.

Input: `zero_exponent_contact_fibre_purity_20261027a.md`, ZEP1--4.
The conclusion improves the initial ZEP5 limitation: its linear-in-alpha
purity error is enough to give a positive time/spatial separation, because
the Holder seminorm is normalized to the sharp constant ONE.

## QPS1. Statement

Fix d,sigma,lambda,Lambda and the cutoff used in ZEP.
Let u_alpha and z_*=(t_*,x_*,v_*) satisfy ZEP1.2 and ZEP2.2:

    [u_alpha]_(C^alpha_rho)<=1,
    u_alpha(0,0,0)=0, u_alpha(t_*,x_*,v_*)=1,
    rho(0,z_*)=1, t_*<=0,

with the smooth central gauge

    rho(z,z')^8 =
        |t-t'|^(8/sigma)+|v-v'|^8
        +|x-x'-(t-t')(v+v')/2|^(8/(1+sigma)),

and the two compensated absolute fibre integrals bounded by C_Z alpha,
with the compensating slopes bounded by C_Z alpha.

There exist c>0 and alpha_0>0, depending only on the stated structural data,
such that every such profile with 0<alpha<=alpha_0 satisfies

    |t_*|+|x_*| >= c.                                  (QPS1.1)

Thus a sharp extremizing pair at vanishing exponent cannot become purely
velocity-separated even in the limit. The conclusion does not separately
bound |t_*| or |x_*| below.

## QPS2. Common absolute receiving velocities

Normalization gives |v_*|<=1. Use the fixed annulus

    A={a in R^d: 2<|a|<3}.

Both a and a-v_* stay in fixed annuli away from zero. Therefore their Levy
weights are bounded above and below by structural positive constants.
The cutoff-affine terms are also bounded on these annuli by C alpha.
Consequently ZEP2.2 implies

    average_A |u_alpha(0,0,a)| da
      + average_A |u_alpha(t_*,x_*,a)-1| da
          <= C_1 alpha.                               (QPS2.1)

The fact that the SAME absolute velocity a occurs on both fibers matters.
For the second integral its ZEP receiving increment is w=a-v_*.

The triangle inequality now gives

    average_A |u_alpha(t_*,x_*,a)-u_alpha(0,0,a)| da
          >= 1-C_1 alpha.                             (QPS2.2)

No pointwise velocity flatness has been inserted. The two averaged errors
are sufficient for this estimate.

## QPS3. Cancellation of the deteriorating exponent

Write D=|t_*|+|x_*|. If D>=1 there is nothing to prove. For D<=1 and a in A,

    rho((0,0,a),(t_*,x_*,a))
      = (|t_*|^(8/sigma)
             +|x_*-t_* a|^(8/(1+sigma)))^(1/8)
      <= C_0 D^(1/(1+sigma)),                          (QPS3.1)

where C_0 is structural. Indeed |x_*-t_*a|<=4D and
D^(1/sigma)<=D^(1/(1+sigma)) for 0<D<=1.

The sharp Holder bound and QPS2.2 therefore imply

    1-C_1 alpha <= [C_0 D^(1/(1+sigma))]^alpha.         (QPS3.2)

Choose alpha_0 so C_1 alpha<=1/2. Taking logarithms, and using
log(1-z)>=-2z for 0<=z<=1/2, yields

    log C_0 + log D/(1+sigma)
       >= log(1-C_1 alpha)/alpha >= -2C_1.

Thus one can take

    c = min(1, C_0^(-(1+sigma))
                     exp[-2C_1(1+sigma)]).            (QPS3.3)

This is strictly positive and independent of alpha.
The cancellation of alpha is legitimate precisely because the purity
error is O(alpha), not merely o(1).

## QPS4. Sharpness of the normalization requirement

A fixed seminorm constant L>1 in place of one would only yield

    1-C_1 alpha <= L [C_0 D^(1/(1+sigma))]^alpha.

After logarithms, the term -log L/alpha diverges to minus infinity.
The preceding proof would then allow D to tend to zero exponentially in
1/alpha. Thus ZEP1's sharp almost-maximizing normalization is load-bearing;
a half-maximizer or an unexplained fixed comparison factor cannot replace it.

The general abstract form is useful: if two fibers have averaged purity
error E_alpha and a sharp C^alpha seminorm, then

    log D >= -(1+sigma) log C_0
                  +(1+sigma) log(1-E_alpha)/alpha.

Uniform E_alpha/alpha bounds are enough for projected separation.
Qualitative E_alpha->0 alone is not.

## QPS5. Remaining obligation

The endpoints are now separated in the projected variables by a structural
amount and stay in the fixed compact normalized box. This helps localize
the remaining comparison problem. It does not supply:

* positive physical spacetime thickness of either pure fiber;
* a lower bound for their original-process hitting or overlap;
* a uniform modulus on fibers near either endpoint;
* a full nonlocal viscosity Liouville theorem.

In particular the smooth receiving-hole construction in VFC6 of
`actual_power_contact_velocity_flattening_20261027a.md` still prevents
upgrading the same C^alpha information to pointwise fiber flatness.
A next concrete action is to exploit the now-macroscopic projected
separation to build a one-sided PDE transfer between the two actual
fibers, retaining the O(alpha) error rather than paying a fixed error.

## Review provenance

The ZEP author `/root/viscosity_approximation` independently checked the
common-annulus change of variables, the O(alpha) affine corrections, and
the logarithmic inequality, and confirmed QPS1.1. Its ZEP5 statement is being
updated to point here. This is separate written scrutiny, not formal
verification or an external expert review.

