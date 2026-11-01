# A conditional phase small-ball gain from fresh velocity concentration

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: actual-law auxiliary estimate; independent audit requested.
This uses a fresh short-time conditional velocity PTC input in addition to
a preceding focal PTC input. It does not give conditional concentration
of velocity after freezing the terminal position, nor a phase density.

## CPS1. Exact actual-law and conditioning scope

Let X'=V, with drift-free pure-jump velocity whose actual predictable rows
satisfy the stable upper bound and a retained local stable lower floor,
0<sigma<2. Use the CPC hypotheses and its actual enlarged-filtration
construction in `lower_activity_clock_conditional_power_concentration.md`.
Fix an initial source history and, if present, the complete finite outer
selected Gaussian clock. Subtract the known outer velocity step path and
its kinetic spatial integral. The resulting pair, denoted again X,V for
this proof, is kinetic and has the remaining even actual row with its
retained lower floor. No remaining physical trajectory or future row is
replaced. The removed path will be added back at the end.

Choose a fixed ell_0>0 so that 2ell_0 is within CPC's short-horizon range.
Consider terminal t with t-t_0>=2ell_0 and 0<delta<=ell_0. All probabilities
below may be conditional on the fixed initial labels. Constants are uniform
in their values and in the actual subsequent response of the remaining row.

For a scalar direction e, |e|=1, write X=e.X, V=e.V. The relevant CPC inputs
are, with possibly different positive exponents beta_x,beta_v,

    sup_z P(|X_(t-delta)+delta V_(t-delta)-z|<=r)
                                               <=C r^(beta_x), (CPS1)
    sup_z P(|V_t-z|<=s | F_(t-delta))
                 <=min(1,C(s/delta^(1/sigma))^(beta_v)).       (CPS2)

Here F is the enlarged filtration retaining the initial labels. For CPS1,
apply the focal CPC theorem over the fixed preceding interval of length
ell_0 ending at t-delta, with endpoint coefficients (A,B)=(e,delta e).
Its operational clock is

    integral_0^(ell_0)(delta+u)^sigma du,

bounded above and below by fixed positive multiples of ell_0^(1+sigma),
uniformly in delta<=ell_0. Its initial values and the center are unrestricted.
For CPS2, apply CPC on the FRESH interval [t-delta,t], conditioning on its
actual incoming history, with A=0,B=e. Both estimates use the same law.
Taking smaller exponents than the original CPC exponent is allowed on
bounded small radii; no independence between the two intervals is assumed.

## CPS2. The rectangular product bound

Set Y=X_(t-delta)+delta V_(t-delta). Kinetic integration gives

    |X_t-Y|<=delta sup_(t-delta<=u<=t)|V_u-V_(t-delta)|.

The actual upper maximal estimate therefore yields

    P(|X_t-Y|>r)<=C delta^(1+sigma)r^(-sigma).          (CPS3)

On the complementary event, |X_t-x|<=r implies |Y-x|<=2r. The latter event
is F_(t-delta)-measurable. Multiplying its indicator by the conditional
bound CPS2, taking expectations, and then using CPS1 proves

    P(|X_t-x|<=r, |V_t-v|<=s)
      <=C r^(beta_x) min(1,(s/delta^(1/sigma))^(beta_v))
                              +C delta^(1+sigma)r^(-sigma).  (CPS4)

This is a product obtained through a genuine temporal conditioning step.
It is not the generally invalid statement that terminal velocity conditioned
on terminal X has a uniform Frostman constant. In particular an arbitrary
unconditionally Frostman free-ballistic velocity law would not supply CPS2
on every fresh interval and cannot justify CPS4 by the same proof.

Known outer-clock paths were subtracted before CPS3. Without that subtraction,
fixed conditioned outer jumps would not obey its random maximal bound.
Adding the known paths back at terminal t only changes x,v by measurable
label-dependent translations, so CPS4 holds for the ORIGINAL terminal pair
under the same source/outer-clock conditioning.

## CPS3. Optimized isotropic phase radius

Take r=s=epsilon, 0<epsilon<1. Assume

    0<beta_x<sigma^2,       beta_v>0.

Choose delta=epsilon^gamma, shrinking the upper epsilon range if necessary
so delta<=ell_0, where

    gamma=(beta_x+beta_v+sigma)/(1+sigma+beta_v/sigma).

Then gamma<sigma exactly when beta_x<sigma^2. Hence
s/delta^(1/sigma)=epsilon^(1-gamma/sigma) tends to zero, so the nontrivial
branch of the minimum in CPS4 is legitimate. The two exponents in CPS4 are

    beta_x+beta_v-gamma beta_v/sigma,
    gamma(1+sigma)-sigma.

They agree and equal

    theta=[(1+sigma)beta_x+sigma beta_v]
                                      /(1+sigma+beta_v/sigma). (CPS5)

Therefore

    sup_(x,v) P(|X_t-x|<=epsilon, |V_t-v|<=epsilon)
                                              <=C epsilon^theta. (CPS6)

The gain over beta_x is

    theta-beta_x
       =beta_v(sigma-beta_x/sigma)/(1+sigma+beta_v/sigma)>0.

For beta_x=beta_v=beta, this is

    theta=beta(1+2sigma)/(1+sigma+beta/sigma),
    gamma=(2beta+sigma)/(1+sigma+beta/sigma).

One may first choose a sufficiently small inherited CPC exponent beta to
ensure beta<sigma^2. The assertion is an improvement over that chosen
baseline; it is not a claim of improvement for every possible exponent.

## CPS4. Exact phase-energy consequence and bootstrap limitation

The two-dimensional law of (e.X_t,e.V_t) has the uniform ball bound CPS6.
It follows by layer cake that its Riesz q-energy is finite for every
0<q<theta, uniformly on the stated interior strip and under the stated
initial/outer-clock labels. The near-diagonal integral is bounded by
C integral_0^1 r^(theta-q-1)dr; the far part is bounded by total mass.
The full phase law also has this q-energy bound because a full Euclidean
phase ball projects into the scalar rectangle in CPS6.

This conclusion is compatible with a singular phase law, and does not
contradict HPS. It provides no uniform terminal-X conditional velocity
trace: division of CPS4 by the mass of a spatial event would lose control.
Nor does a better joint phase exponent automatically improve concentration
of every spatial projection. A possible next use is a frequency-band or
averaged-projection estimate using this new phase energy, with the actual
kinetic evolution retained. Such a step is not included in this lemma.

## CPS5. The first anisotropic resolvent substitution does not bootstrap

For general radii, balancing the two nontrivial terms in CPS4 gives

    delta=[r^(beta_x+sigma)s^(beta_v)]^(1/D),
    D=1+sigma+beta_v/sigma,
    P(rectangle)<=C r^A s^B,
    A=[(1+sigma)beta_x-beta_v]/D,
    B=(1+sigma)beta_v/D.

This balanced formula is legitimate only when delta<=ell_0 AND the velocity
concentration branch is active, namely s<delta^(1/sigma). The latter
condition is exactly

    r^(beta_x+sigma)>s^(sigma(1+sigma)).              (CPS7)

Constants and endpoint equality can be accommodated by fixed enlargements;
the strict power-scale distinction is the point. A can be negative for
unequal exponents, in which case this is not a separate positive power
Frostman estimate in the spatial radius.

At the usual optimized RTA resolvent scales, a spatial frequency K and
mu=K^(sigma/(1+sigma)) give spatial localization r=K^(-1) and velocity
localization s=mu/K=K^(-1/(1+sigma)). Then the two sides of CPS7 are
K^(-beta_x-sigma) and K^(-sigma), respectively. For beta_x>0 the required
inequality fails at large K. Thus the new rectangular product cannot simply
be inserted as an improved trace at those optimized kinetic scales: its
fresh velocity factor has already saturated at one there. This rules out
that direct substitution only, not every possible frequency-band argument.
