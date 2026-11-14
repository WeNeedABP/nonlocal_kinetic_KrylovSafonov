# Compact feedback remains critical even for its actual posterior

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **CFC**, version 1.
Status: scoped auxiliary calibration. This is NOT a native kinetic
counterexample or a counterexample to the target.

Root's constant-loss calibration of CRF already gives
ell_b C_fb>=sigma for a density-level feedback estimate. The example
below shows that retaining the lower face, and requiring the predictor
to be the unrestricted posterior, does not remove this lower bound for
an inequality asserted for arbitrary frozen priors. The genuine native
chronology is absent, explicitly.

## 1. The pointwise estimate being tested

Use CRF's compact reference phi, the native radial Student ground g,
and its fixed smooth original-even additive density b. Write
ell_b=int b and use CRF's quantities C_phi,L_phi,S_b^phi,R.
Consider any proposed uniform bound of the form

    C_phi-c_face L_phi
       <=C_fb S_b^phi+C_R tau z R
              +C_D tau z D_sm+C_L tau z R_lg,             (CFC1)

where all displayed constants are fixed and finite. The physical
negative forms are included only to make the scope of the calibration
clear: their natural coefficients in a risk derivative become tau z
after multiplying by the critical face denominator.

If CFC1 is to hold for EVERY finite colored frozen prior with its OWN
posterior, then already in d=1,

    C_fb int b(w)g(w)dw >=sigma g(0),
    hence ell_b C_fb>=sigma.                            (CFC2)

The conclusion concerns such a generic pointwise estimate. No bound
using the actual fixed-future native field or a signed chronological
prefix is excluded.

## 2. A scale-separated spatial stripe prior

Let tau decrease to zero, z=log(tau_*/tau), a=A tau and
l=a^(1/sigma). Choose a stripe period delta=1/z in the RESCALED
spatial coordinate. Let chi_delta(s) be the periodic bit equal to
one on the first half of each period and zero on the second half.

First calculate with the locally finite parent

    V=0,       M(dx,dv,di)=dx delta_0(dv)
                                  delta_(chi_delta(x/tau))(di).

The observation has finite mass because h is integrable. This is only
a convenient calculation: compact spatial truncation at each FIXED
positive tau and epsilon approximates every displayed weighted loss
and current, and supplies finite parent priors. The truncation limit
is taken before tau decreases. The actual source b and every receiving
mark remain full as in CRF.

Take a positive Gaussian floor with epsilon/tau=l^2, for example.
It can subsequently be replaced by any sufficiently small positive
floor by fixed-parameter continuity. Set

    m_a=int K_a(y)phi(y)dy=log(1/a)+O(1),
    omega_a(y)=K_a(y)phi(y)/m_a.

For the translation-invariant parent, h cancels from the posterior
ratio. Thus u(F) is exactly the convolution of
chi_delta(F/tau) with omega_a and the scaled Gaussian. The total
output density is g(0)(m_a/z)h(F).

This posterior tends in mean per period to chi_delta. To see this,
split the reference at |y|=delta^2. The normalized outer mass is
O(log(1/delta)/z), while the mean stripe disagreement under a shift
of size at most delta^2 is O(delta). The scaled Gaussian is smaller
than l and contributes a vanishing term. Hence

    mean_period |u-chi_delta|
            <=C delta+C log(1/delta)/z+o(1) ->0.         (CFC3)

The same estimate with h-weighted physical output follows by dividing
the line into periods of size tau delta. The bounded logarithmic
derivative of h compares its maximum and minimum on each such period.

## 3. Exact limits of the reaction, source, and lower face

The reaction kernel is

    c_a(y)=K_a(y)[-y phi'(y)],

supported in 1<=|y|<=2. It converges in L1 to c_0 there. The exact
divergence identity gives

    int c_a(y)dy=sigma int p_a(y)phi(y)dy ->sigma.        (CFC4)

For a periodic half-bit stripe, the period-averaged disagreement
chi_delta(s-y)!=chi_delta(s) tends weakly in y to 1/2 as delta->0.
Every fixed L1 kernel can be tested against this bounded periodic
function. Using CFC3--4 therefore gives

    C_phi -> (sigma/2)g(0) int h(F)dF.                  (CFC5)

For the lower face, p_a is concentrated on the much smaller scale
l<<delta. The mean disagreement after its shift tends to zero:
split |y| at a small multiple of delta and use stable scaling, or
bound the period disagreement by C min(|y|/delta,1). The difference
between u and chi_delta is already paid by CFC3. Consequently

    L_phi ->0.                                         (CFC6)

In the additive source, the total rescaled shift is w+y. Its kernel
is b(w)g(w) convolved with kappa_a(y)=K_a(y)phi(y), divided by z.
Since m_a/z->1 and omega_a is an approximate identity, this effective
kernel tends in L1 to b(w)g(w). Its stripe disagreement again has
mean 1/2. Therefore

    S_b^phi ->(1/2)[int b(w)g(w)dw] int h(F)dF.           (CFC7)

These are losses of the ONE unrestricted posterior u. No posterior
is separately fitted to the source or lower-face measure.

## 4. The retained physical forms do not alter this calibration

The risk R is bounded uniformly. The full large receiving form is
also bounded, since the parent velocity is zero, g(w) is bounded,
all shifts preserve the integral of h in X, and the original large
mark measure is finite. Thus tau z R and tau z R_lg tend to zero.

For the small form, use the rescaled periodic posterior u(s). Positive
convolution contracts total variation, so its variation per period is
at most two. The kernel derivative bound also gives

    ||u'||_infinity<=C/(z l),
    mean_period |u'|^2<=C/(delta z l).

For every shift w its mean squared increment is therefore bounded by

    C min(|w|/delta, w^2/(delta z l),1).                 (CFC8)

The first bound follows by contraction from the bit stripe itself;
the second follows by integrating its squared derivative. Ground and
output-weight ratios for |w|<=1 are structural. Integrating CFC8 against
|w|^(-1-sigma)dw proves

    D_sm <=C delta^(-sigma),                         sigma<1,
    D_sm <=C delta^(-1)[1+log(delta/(z l))],         sigma=1,
    D_sm <=C[delta^(-sigma)
                    +delta^(-1)(z l)^(1-sigma)],    sigma>1,

with harmless positive-part conventions on the logarithm. In all
three cases delta=1/z and l=(A tau)^(1/sigma) give

    tau z D_sm ->0.                                    (CFC9)

The positive Gaussian convolution only decreases the unweighted
periodic increment energy; bounded output-weight ratios preserve the
estimate. At each fixed tau and positive epsilon, compactly truncating
the parent X measure gives the same limits as the locally finite
calculation. For the paired small form, first restrict |w| away from
zero, pass the spatial truncation there, and then use the fixed-floor
Gaussian relative-score/Fisher bound to remove the small cutoff.
Thus the calibration can be realized by finite priors.

## 5. Consequence and exact scope

Taking limits in CFC1 using CFC5--9 proves the first inequality in
CFC2. Since the radial native Student ground is maximal at zero,

    int b(w)g(w)dw<=g(0)ell_b,

which proves its second inequality. In particular the feedback
exponent of a generic CRF source domination cannot be made arbitrarily
small merely by retaining the favorable lower face and the standard
physical negative forms, or by insisting on the true posterior.

The parent stripe pattern, its scale, and its label are chosen anew at
each frozen tau. They are NOT continuations of a common first-source
law, and no synchronized native F^+,F^-,U or fixed future reward is
constructed. This leaves open precisely a native chronological bound,
including a signed-prefix mechanism using information absent here.

Exact dependencies: CRF v1 90f2be565b9fe8606ec2d598baac9f15fae9e9c3;
RKP v1 d2e192bdf1acc218c770f314434f07260a7b53a8. Root supplied the
constant-loss version of CFC2; the stripe argument above adds the
actual-posterior, lower-face, and retained-form calibration.
