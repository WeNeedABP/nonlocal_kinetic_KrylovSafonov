# The rational observation has an exact positive Markov scale channel

Date: 2026-11-02. Author: `/root/direct_route`.
Status: direct kernel identities and an actual channel inclusion. No
physical-current bound is inferred from scale monotonicity alone.

## RMC1. A positive Levy density behind the rational flux

Use the normalized d-dimensional Cauchy density and its exponential
resolvent

    C_R(w)=c_d R/(R^2+|w|^2)^((d+1)/2),
    J_R(w)=integral_0^infinity exp(-a) C_(Ra)(w) da.

Their Fourier transforms are exp(-R|eta|) and (1+R|eta|)^(-1).
For every w!=0 define

    nu_R(w)=c_d R |w|^(-d-1)-J_R(w).                 (RMC1)

This is NONNEGATIVE: pointwise
C_(Ra)(w)<=c_d Ra |w|^(-d-1), and integral a exp(-a)da=1.
Both terms in RMC1 are finite off zero; the difference is not an
informal subtraction of two infinite total jump rates.

The exact exponent is

    integral (1-cos(eta.w)) nu_R(w)dw
       =R|eta|-1+(1+R|eta|)^(-1)
       =R^2|eta|^2/(1+R|eta|)=:Psi_R(eta).          (RMC2)

The Cauchy normalization fixes the first equality. Let L_R be the
translation-invariant symmetric Markov generator with this Levy measure.
It has Fourier symbol -Psi_R. In particular it has zero drift and
finite covariance rate

    integral w tensor w nu_R(w)dw=2R^2 I.           (RMC3)

There is a direct global density bound, not just an asymptotic:

    0<=nu_R(w)<=C_d R |w|^(-d-1)
                              min(1,R^2/|w|^2).    (RMC4)

Indeed substitute RMC1's integral and use
1-(1+z)^(-(d+1)/2)<=min(1,C_d z), then integrate a or a^3
against exp(-a). Thus its small-mark order is one and its large-mark
tail order is three. RMC3 also follows by differentiating RMC2 at zero;
RMC4 licenses that differentiation.

## RMC2. Exact scale evolution of the SAME rational observation

Write the rational degree-three Student density from RDG as

    p_R(w)=(d+1)c_d R^3/(R^2+|w|^2)^((d+3)/2).

Its transform is (1+R|eta|)exp(-R|eta|), so

    partial_(log R) p_R=L_R p_R.                    (RMC5)

For 0<R_1<R_2, the nonnegative Levy measure
integral_(R_1)^(R_2) nu_a da/a defines a probability convolution
kernel K_(R_1,R_2), and

    p_(R_2)=p_(R_1)*K_(R_1,R_2).                    (RMC6)

This follows by integrating RMC2, since
integral_0^R a^2|eta|^2/(1+a|eta|) da/a
 =R|eta|-log(1+R|eta|). The integral from zero is also admissible:
its second moment is finite by RMC3 and it gives precisely p_R.
Consequently relative entropy, convex homogeneous pair entropies,
and absolute powers with gamma>=1 decrease with the rational scale.
This is a genuine common-channel data-processing assertion, not a
comparison based on similar widths of unrelated kernels.

For observed f=p_R*mu and Z=(w p_R(w))*mu, differentiation of the
Fourier transform, or the Cauchy identity in RDG, gives

    Z=-R^2 grad_v(J_R*f),
    -div_v Z=L_R f.                                (RMC7)

Thus, for an observed pair n=r m, the ordinary relative entropy
dissipation of this genuine Markov generator is

    D_R=-DH(m,n)[L_R(m,n)]
       =-integral (Z_n-r Z_m).grad_v log r >=0.      (RMC8)

Use positive regularization when taking a zero-ratio limit. For the
distinct regularized perspective psi(r)=(1+r)log(1+r)-r used in FCC,
the exact corresponding formula replaces grad_v log r by
grad_v log(1+r); its sign is likewise nonnegative.

The physical rational transport current instead has grad_x log r in
RMC8. The positivity of the vertical pairing does not assign a sign
to that cross pairing.

## RMC3. This can be an ORIGINAL physical channel for sigma>=1

For 1<=sigma<2, RMC4 implies

    nu_R(w)<=C_(d,sigma) R^sigma |w|^(-d-sigma).     (RMC9)

To verify it, divide into |w|<=R and |w|>R. The remaining dimensionless
powers are respectively (|w|/R)^(sigma-1) and
(|w|/R)^(sigma-3), both bounded by one in their stated regions.

Therefore every GLOBAL lower row lambda |w|^(-d-sigma) contains the
constant channel kappa_R nu_R(dw), with
kappa_R=lambda/(C_(d,sigma)R^sigma). It may be selected by fresh
independent thinning of the original actual jumps. A fixed strict
fraction of the lower floor can be left in the residual row. No state
or trajectory is altered by that marking.

For the GMS bounded-jump law, only nu_R restricted to its admitted
mark ball can be selected. The omitted large-mark part has finite
rate. It cannot be silently retained as an actual channel, although
RMC5--8 still hold for the mathematical observation kernel.

For 0<sigma<1, the small-mark bound in RMC9 fails: the order-one
channel is too active at zero. No such inclusion is asserted there.

RMC is a new useful matching identity but does not close the research
gate. In particular the available rate kappa_R is fixed at fixed R;
its scale identity does not by itself give a strict physical-current
bound on arbitrarily short recent-birth ages.
