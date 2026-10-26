# Actual solution energy pays current-jump color replacement in the clock integral

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

This is a positive solution-specific complement to FPV/CJV. For bounded
current clock sizes, the full auxiliary-h-integrated Palm leverage times
the squared change of a solution color during a frozen-jump interpolation
is paid by its ORIGINAL outgoing Gamma at the start of that jump. Both
the instantaneous physical observable and its terminal-value martingale
interpolation are covered. A remaining prior-location change is stated
explicitly; no overlap or target theorem is inferred.

Complete inputs read: TTC, frozen `3b6ece9789691c29829dfffcb14e6fb679b1f8b0`;
LTB, frozen `7aa3f460d998b45104addb522d2fe085391c19ee`; TCG, frozen
`861db9db54b33cb30c83610f8904eae8525c6709`; relative_variance.md RV1--8,
frozen `854be8fe588980b148089e34f8250469fbaabb62`; and FPV, frozen
`4b7e49783f393cd424866991dc65bc04b9e83907`.

## SCB1. Frozen current state and the two legitimate solution colors

Work in scalar velocity, sigma=2alpha, 0<alpha<1. Fix the physical
time, position and pre-jump velocity (t,x,v). Write f_0=f(t,x,v) and
suppose f is bounded on the receiving states. Let the frozen odd tail
map T have derivative bounds 0<l<=T'<=L. For clock size q, residual
length rho in (0,q), and s=q-rho, put

    M_s^q=P_rho T(B_s),
    F_s^q=f(t,x,v+M_s^q),
    zeta_s^q=E[f(t,x,v+T(B_q)) | B_s].

The current physical position and time remain fixed during this
auxiliary noise interval. zeta is a bounded Brownian martingale, whereas
F is the literal original observable evaluated at the interpolated
velocity. They are distinct and are not silently identified.

The same estimates below allow q-dependent maps with the same oddness
and derivative bounds, such as LTB's linear small-q repair. In that case
Gamma below means the ACTUAL marginal kernel represented by those maps.
Let its stable lower constant be lambda_0>0.

Independently sample the future alpha-stable clock from TCG, with vertical
Schur complement A_h. Its current leverage is (rho+A_h)^(-1). All current
Brownian marks and the frozen state are independent of this future clock.

## SCB2. The h-integrated leverage is an explicit power of rho

Using A_h =_law h^(1/alpha)A_1, Tonelli, and the substitution
y=h^(1/alpha)A_1/rho,

    E integral_0^infinity dh/(rho+A_h)
      =alpha rho^(alpha-1) E[A_1^(-alpha)]
                     integral_0^infinity y^(alpha-1)/(1+y)dy
      =:C_clock rho^(alpha-1).                    (SCB2.1)

The constant is finite by TCG3 and 0<alpha<1. This is a scalar leverage
identity; it is used below only after the color error has been bounded
by a quantity independent of the future clock.

## SCB3. Instantaneous observable colors: a logarithmic-order kernel

The function b->P_rho T(b) is odd and increasing, with derivative in
[l,L]. Hence M_s^q has a density bounded uniformly in q>=s by

    p_(q,s)(w)<=[l sqrt(2pi s)]^(-1)
                                exp[-w^2/(2L^2 s)]. (SCB3.1)

Fix a finite current-size cap Q>0, and use the stable clock density
c_alpha q^(-1-alpha)dq. The weighted color cost

    I_Q(F)=E integral_0^infinity dh integral_0^Q c_alpha q^(-1-alpha)dq
       integral_0^q |F_(q-rho)^q-f_0|^2/(rho+A_h) d rho

obeys

    I_Q(F)<=C Q^alpha Gamma_K(f)(t,x,v).            (SCB3.2)

Here is the full kernel calculation. Apply SCB2.1, change variables
s=q-rho, and use SCB3.1. Extending only the rho integral upwards gives

    integral_0^infinity (s+rho)^(-1-alpha)rho^(alpha-1)d rho
             =s^(-1) integral_0^infinity
                         (1+y)^(-1-alpha)y^(alpha-1)dy
             =s^(-1)/alpha.

Since s<=q<=Q, the resulting receiving density is at most

    C integral_0^Q s^(-3/2) exp[-w^2/(2L^2s)]ds
           <=C |w|^(-1) exp[-c w^2/Q]
           <=C Q^alpha |w|^(-1-2alpha),   w!=0.    (SCB3.3)

For the first inequality substitute y=|w|/sqrt(s) and use the elementary
Gaussian tail bound, decreasing c if needed. For the second use the
boundedness of r^(2alpha)exp(-c r^2). The stable LOWER bound of the same
actual kernel now proves SCB3.2. No derivative of f or of the kernel,
and no spatial modulus, occurs in this estimate.

## SCB4. Terminal-value martingale colors and their difference from F

Conditional Jensen gives, for every 0<s<q,

    E|zeta_s^q-f_0|^2
                    <=E|f(t,x,v+T(B_q))-f_0|^2.

By SCB2.1 and integral_0^q rho^(alpha-1)d rho=q^alpha/alpha,

    I_Q(zeta)
       <=C integral_0^Q q^alpha c_alpha q^(-1-alpha)
                      E|f(t,x,v+T(B_q))-f_0|^2dq
       <=C Q^alpha Gamma_K(f)(t,x,v).              (SCB4.1)

The final equality/comparison uses the exact marginal Gaussian-tail-map
representation of the ACTUAL kernel, including its baseline repair when
present. It does not replace that kernel by an additive process.
Consequently

    I_Q(F-zeta)<=2I_Q(F)+2I_Q(zeta)
                     <=C Q^alpha Gamma_K(f).       (SCB4.2)

The notation I_Q(F-zeta) means the same nonnegative weighted integral
of |F_s^q-zeta_s^q|^2, with zero reference value.

If the frozen state is sampled from an actual pre-jump law and the result
is integrated in physical time, the clock compensator and Tonelli give

    total current-color replacement cost
          <=C Q^alpha E integral Gamma_K(f)(t,X_t,V_t)dt.
                                                        (SCB4.3)

Thus an original near-extremal solution-energy budget pays this cost.
At fixed Q the bound vanishes with that energy. Stops, killing, or
restriction to admitted current events only decrease the nonnegative
cost, provided the original Gamma budget and its exit convention are
those of the same actual law.

## SCB5. A rigorous two-amplitude variance replacement inequality

For any one current prior Z and two Gaussian covariance amplitudes
0<sigma_0<sigma_1, realize Y_1=Y_0+G_extra with
Y_0=Z+G_(sigma_0 C), and the extra covariance
2(sigma_1-sigma_0)C independent. For a square-integrable label L define

    D_C(L)=Var(E[L|Y_0])-Var(E[L|Y_1])
          =E|E[L|Y_0]-E[L|Y_1]|^2.

This is a quadratic seminorm in L, and D_C(L)<=E|L|^2. Therefore for
labels L,L_0 on that SAME current prior,

    D_C(L)<=2D_C(L_0)+2E|L-L_0|^2.                 (SCB5.1)

Apply this conditionally at each q,rho with current location
Z=(x,v+M_(q-rho)^q), with L=F or zeta and L_0=f_0. The start color f_0
is a random variable when the pre-jump state is random, and remains
attached to that same sample. SCB3--4 show that the full Palm/leverage
integral of the error term in SCB5.1 is at most the actual energy cost
in SCB4.3. This is a legitimate color replacement in the variance
difference; no coefficient-color covariance estimate is inferred merely
from small energy.

## SCB6. The remaining prior-location interface

After SCB5, the color has been replaced by the fixed start color f_0,
but the observation prior still has location

    (x,v+M_(q-rho)^q),

whose conditional transition depends on the pre-jump state, q and rho.
FPV's fixed-prior theorem therefore still cannot be applied directly.
The finite-step data-processing identity RV1 says that this current
channel cannot increase the UNSMOOTHED information about a start color.
It does not compare the difference between TWO subsequent Gaussian
smoothing amplitudes with that of the original start-location prior.
The latter would require a further channel/covariance comparison that
retains the actual state-dependent map.

The cap q<=Q is also substantive in the proved Gamma estimate. Large
q has finite clock intensity, but its contribution to a particular
colored entropy identity must still be handled with that identity's
normalization and stopping terms. No large-clock deletion is hidden
in SCB3--5.

The positive result is thus an exact, energy-paid replacement of current
solution colors by start colors in the full weighted covariance-loss
integral. It does not yet remove the current prior-location dependence,
prove colored spatial overlap, or resolve the target.
