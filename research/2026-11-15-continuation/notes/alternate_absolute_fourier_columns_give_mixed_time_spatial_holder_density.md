# Absolute Fourier columns sharpen the small-contrast spatial density conclusion

Date: 2026-11-15 UTC.
Author: /root/independent_route.
Abbreviation: **AFC**, version 1.
Status: exact corollary of the freshly audited CFR v1.
Provenance: the author extracted the consequence; /root and /root/lag_flux
independently checked the block interpolation formula before this version
was written. CFR's mathematical proof and its frozen version are unchanged.

## 1. Exact statement

Use all hypotheses of CFR1, including the structural small-contrast bound,
the fixed outgoing phase centers, finite physical activity, full stable
tails, full-space globally linear transport, and an arbitrary signed
initial phase measure of total variation at most M. Let rho be the
actual spatial density supplied by CFR. On every strip h<t<2h,

    ||rho||_(L^q_t C^alpha_b(R^d)) <= C_(q,alpha) M            (AFC1)

whenever

    1<=q<1+1/(4d),
    0<=alpha<(d+1/4)/q-d.                                    (AFC2)

At alpha=0, C_b denotes the bounded continuous norm; at 0<alpha<1,
it is the global bounded Holder norm. In particular

    integral_h^(2h)||rho(t,.)||_(C^alpha_b)dt<=C_alpha M,
                         0<=alpha<1/4.                      (AFC3)

The norms are essential in time. No time continuity or pointwise-in-time
uniform bound is asserted. The constants retain CFR's uniformity over
the finite mark/frequency complexity and the initial velocity law.

## 2. Complete calculation

For a dyadic annulus D_N={N<=|k|<2N}, N>=1, set

    A_N(t)=integral_(D_N)|Phi(t;k)|dk.

The FIRST estimate in CFR5, at its small-contrast choice theta, gives

    ||A_N||_(L^1(h,2h))<=C M N^(-1/4).                        (AFC4)

The original conservative Markov law gives |Phi|<=M, hence

    ||A_N||_(L^infinity(h,2h))<=C_d M N^d.

Interpolation of this scalar nonnegative function yields, for q>=1,

    ||A_N||_(L^q(h,2h))
       <=C M N^[d-(d+1/4)/q].                               (AFC5)

Therefore Minkowski's inequality and dyadic summation give

    || integral_(R^d)(1+|k|^alpha)|Phi(t;k)|dk ||_(L^q_t)
       <=C M,                                                (AFC6)

precisely when alpha+d-(d+1/4)/q<0. At |k|<=1 use the bounded
frequency volume and |Phi|<=M; no source moment is needed there.

For almost every time the Fourier transform is absolutely integrable.
Its inverse is a bounded continuous function and equals the actual
spatial density by the measure-identification argument in CFR Section 7.
For 0<alpha<1,

    |exp(i k.x)-exp(i k.y)|<=C_alpha |k|^alpha |x-y|^alpha,

so the full C^alpha_b norm is bounded by the integral in AFC6.
At alpha=0 the unweighted integral supplies the bounded continuous
norm. This proves AFC1--3. No exchange of an L^q_t norm with an
uncontrolled frequency sum occurs: AFC5 is summed by Minkowski only
after its strict negative dyadic exponent is verified.

More generally, any CFR5 parameter theta for which
delta=(d+1)theta-d>0 gives the same result with 1/4 replaced by
delta, namely q<1+delta/d and alpha<(d+delta)/q-d.

## 3. Scope

This is a stronger actual spatial COLUMN upper estimate than ball
nonconcentration. For example, positive data and Holder's inequality
give a mixed-norm Krylov estimate against L^(q')_t L^1_x tests.
It still does not imply lower density bounds, colored overlap,
backward bounded-data Holder smoothing, or the unrestricted target.

AFC is stated in the exact finite-activity CFR class. Any later
extension of that class must justify its own actual-law passage;
it is not included by changing the conclusion's notation.

## Exact bindings

- CFR v1, notes/alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md,
  blob 2e3a9f0d9fbad985aba2f755fc876d95b40967ec.
- Fresh independent CFR audit, audits/lag_audit_common_convex_frequency_time_column_estimate.md,
  blob d364de737e1cfd4dc1c6dacb68d2d269c0e047d7.

This note is newly written and saved directly through the GitHub
connector after executor access became unavailable.
