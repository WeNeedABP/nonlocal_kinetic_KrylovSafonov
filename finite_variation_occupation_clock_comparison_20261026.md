# A weak occupation-clock comparison without BV coefficient profiles

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate for 0<sigma<1, self-checked;
independent audit pending.

For additive integrated stable paths, the RANDOM spatial occupation
measure has an expected translation modulus in total variation. This
allows the scalar-amplitude time-change argument of SCD to use arbitrary
bounded measurable clock speeds and arbitrary bounded spatial tests.
The resulting comparison concerns actual spatial occupation measures
averaged over a physical interval, not their joint time-space laws.

Complete input read: SCD `scalar_color_coding_duration_20261026.md`,
frozen `76ab3cacf693f5d23896b96f246996649762488e`. The new argument is
pathwise finite variation and is restricted to 0<sigma<1.

## WOC1. Random occupation measure of an additive kinetic path

Let L be a symmetric scalar sigma-stable process, 0<sigma<1. Fix any
y_*,v_* and put

    V_s=v_*+L_s,       Y_s=y_*+integral_0^s V_rdr,
    eta_s=integral_0^s delta_(Y_r)dr.

For every S<infinity and |Delta|<=1, we prove

    E sup_(0<=s<=S) ||tau_Delta eta_s-eta_s||_TV
                     <=C_sigma(1+S)|Delta|^theta,
    theta=sigma/(1+2sigma).                        (WOC1.1)

Here TV is the total variation norm of finite signed measures and
tau_Delta translates the spatial measure. Constants include the fixed
stable normalization but are uniform in y_* and v_*.

## WOC2. A pathwise BV density after excluding slow velocities

Choose a smooth cutoff chi_epsilon(v) in [0,1], equal to zero on
|v|<=epsilon and one on |v|>=2epsilon. Set

    H_epsilon(v)=chi_epsilon(v)/v.

Then ||H_epsilon||_infinity<=C epsilon^(-1) and its Lipschitz constant
is at most C epsilon^(-2). Since sigma<1, V has finite variation on
every finite time interval almost surely. The composed path H_epsilon(V)
also has finite variation. Define

    eta_s^epsilon=integral_0^s chi_epsilon(V_r) delta_(Y_r)dr.

For every compactly supported smooth test phi, pathwise integration by
parts gives

    integral phi'(x)d eta_s^epsilon(x)
      =phi(Y_s)H_epsilon(V_s)-phi(Y_0)H_epsilon(V_0)
             -integral_0^s phi(Y_r)d[H_epsilon(V_r)].

Thus the distributional spatial derivative of eta_s^epsilon is a finite
signed measure of norm at most

    2||H_epsilon||_infinity+TV_(0,S)(H_epsilon(V)),

uniformly in s<=S. A finite measure with finite distributional derivative
has a BV density: convolve it, use uniform L1 and derivative bounds,
and pass to a BV-compactness limit on its compact pathwise support.
Consequently

    ||tau_Delta eta_s^epsilon-eta_s^epsilon||_TV
      <=|Delta|[2||H_epsilon||_infinity
                              +TV_(0,S)(H_epsilon(V))].     (WOC2.1)

Large stable jumps do not cause an integrability problem here because
H_epsilon is bounded. The stable jump compensator gives

    E TV_(0,S)(H_epsilon(V))
      <=S integral min(C epsilon^(-2)|w|,C epsilon^(-1))
                                              c|w|^(-1-sigma)dw
      <=C S epsilon^(-1-sigma).                   (WOC2.2)

The small-w integral is finite precisely because sigma<1. No compensated
martingale variation is substituted for finite variation.

## WOC3. Slow velocities and optimization

The additive stable velocity density has supremum at most C s^(-1/sigma),
uniformly in its initial mean v_*. Therefore

    E integral_0^S 1_(|V_s|<=2epsilon)ds
      <=integral_0^infinity min(1,C epsilon s^(-1/sigma))ds
      <=C epsilon^sigma.                          (WOC3.1)

The last integral converges at infinity because sigma<1. Since
eta_s-eta_s^epsilon is nonnegative and has mass at most the displayed
slow-velocity occupation, WOC2 gives

    E sup_(s<=S)||tau_Delta eta_s-eta_s||_TV
      <=C[epsilon^sigma+|Delta| epsilon^(-1)
                                +S|Delta| epsilon^(-1-sigma)].

For 0<|Delta|<=1 choose epsilon=|Delta|^(1/(1+2sigma)). This proves
WOC1.1. The case Delta=0 is immediate. Supremum measurability can be
reduced to rational s because eta_s is Lipschitz in total variation
as a function of its upper time limit.

In particular, for EVERY bounded measurable b,

    E sup_(s<=S)|integral_0^s [b(Y_r+Delta)-b(Y_r)]dr|
        <=C_sigma(1+S)||b||_infinity |Delta|^theta. (WOC3.2)

This is a signed occupation-primitive bound. It does not require b to
have bounded variation or even a translation modulus of its own.

## WOC4. Arbitrary measurable scalar amplitude: actual clock construction

Let a:R->(0,infinity) be any Borel function with fixed bounds
0<a_min<=a<=a_max. Consider the full kernel

    K(x,w)=a(x)^sigma c|w|^(-1-sigma).

Set phi(x)=integral_0^x a(z)^sigma dz and
g(y)=a(phi^(-1)(y))^(-sigma). The function phi is increasing and
bi-Lipschitz; g is bounded above and below. As in SCD, from additive
paths Y_s^i=y_i+v_*s+integral_0^s L_rdr, y_i=phi(x_i), define

    t_i(s)=integral_0^s g(Y_r^i)dr,
    tau_i=t_i^(-1),
    X_t^i=phi^(-1)(Y_(tau_i(t))^i),
    V_t^i=v_*+L_(tau_i(t)).

This is an actual time-changed law with kinetic generator
v partial_x+a(x)^sigma L_stable. For measurable a, the coordinate chain
rule is valid almost everywhere. The exceptional spatial set has zero
occupation time: each Y_s for deterministic s>0 has a density by SCD4,
so Fubini removes any fixed null set. Bi-Lipschitz phi preserves null
sets. The coefficient's pointwise representative on such a set has no
effect on this actual-law construction.

The two operational paths are translates by
Delta=phi(x_1)-phi(x_0), with |Delta|<=a_max^sigma|x_1-x_0|.

## WOC5. Weak clock comparison and actual spatial occupation TV

Fix a finite physical horizon T. Both inverse clocks up to T lie in
[0,S], S=a_max^sigma T. Apply WOC3.2 to the arbitrary bounded clock speed
g. Since t_i' >=m=a_max^(-sigma), the inverse comparison gives

    E sup_(t<=T)|tau_1(t)-tau_0(t)|
      <=m^(-1) E sup_(s<=S)|t_1(s)-t_0(s)|
      <=C_T |Delta|^theta.                         (WOC5.1)

Now take ANY bounded Borel spatial observable beta and put
b(y)=beta(phi^(-1)(y))g(y). For I=[t_0,t_1] subset [0,T],

    integral_I beta(X_t^i)dt
      =integral_(tau_i(t_0))^(tau_i(t_1)) b(Y_s^i)ds.

Compare the two integration intervals using path 0's endpoints. The
integrand difference on that random interval equals a difference of
TWO values of its signed primitive, so is bounded by twice the supremum
in WOC3.2. The two endpoint errors are bounded by ||b||_infinity times
the corresponding inverse-clock errors. WOC3.2 and WOC5.1 therefore give

    E |integral_I [beta(X_t^1)-beta(X_t^0)]dt|
                   <=C_T ||beta||_infinity |x_1-x_0|^theta. (WOC5.2)

For distances larger than a fixed constant the trivial bound 2T||beta||
extends the estimate after increasing C_T. Let nu_i^I be the actual
spatial occupation measure integral_I Law(X_t^i)dt. Taking expectations
and then the supremum over ||beta||_infinity<=1 gives

    ||nu_1^I-nu_0^I||_TV
                   <=C_T |x_1-x_0|^(sigma/(1+2sigma)).      (WOC5.3)

This is uniform over the measurable scalar amplitude a and over the
common initial velocity v_*. It controls spatial occupation averaged
over I. It is NOT integral_I ||Law(X_t^1)-Law(X_t^0)||_TV dt and is NOT
total variation of the joint (t,X_t) occupation measure.

## WOC6. Scope

For this position-only scalar-amplitude subclass with sigma<1, a
same-sign semigroup gap for one fixed bounded spatial observable cannot
persist over a physical interval longer than the power in WOC5.3.
Unlike SCD, no BV norm of a or of the observable appears.

The exact scalar time change still does not cover a general kernel with
independent increment-radius dependence, velocity dependence, or physical
time dependence. The pathwise BV proof also stops at sigma=1; for
sigma>=1 the velocity path has infinite variation and WOC2.2 cannot be
used. A weak clock comparison for the full class, or a same-time colored
overlap estimate, remains unproved. No full-target conclusion is made.
