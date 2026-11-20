# Restricting the residual transfer leaves a scale-invariant clock-shape weight

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **RSW34**.
Status: exact restricted transfer weight and stable-clock tail theorem.
The covariance-dependent physical action is not factored from the clock.

Input RGT34 is `mollification_residual_bridge_common_gaussian_transfer.md`,
exact blob **5ef555784a4c9e931ff6b33cbfbfe58f4a7588c7**. Its independent
audit is `challenge_audit_residual_common_gaussian_transfer.md`, exact
blob **864a25ad460c84e720e6ce50721444fcc237cba9**.

## W1. Restrict before changing the original mark scale

Retain the notation a=sigma/2, Q'=m(s)Q, q=Q(1-s),
`m_min<=m(s)<=m_max`, and the original future-clock quantities

    S_j=int_0^r u^j dS_u,
    c0=S0-S1^2/S2,
    kappa_q=1/[2b(q+c0)].                            (W1)

In the genuine stable-clock case c0>0 almost surely. The arguments
first hold on that set, or with an honest positive regularization.

Restrict the residual history to its future-dominant part q<=S0 BEFORE
using RGT's endpoint comparison. Its finite common-Gaussian action has
the exact weight

    w_small(Q',c0,S0)
      =int_0^1 [m(s)^a Q'/[2b(Q'(1-s)+m(s)c0)]]
           1_(Q'(1-s)<=m(s)S0) ds.                  (W2)

Because the event implies `1-s<=m_max S0/Q'`,

    w_small
      <=[m_max^a/(2b)]
          log[1+min(Q',m_max S0)/(m_min c0)]
      <=C/b log(1+S0/c0).                           (W3)

All physical Gaussian scales Q'>0 remain available. In particular the
right side no longer grows as log Q' for arbitrarily large original
current marks. The estimate does NOT say that this random factor is
bounded or independent of the Gaussian finite action.

The base-overlap term is integrated on its own unchanged carrier.
The scalar Palm identity gives

    int nu_a(dQ)int_0^1 Q kappa_q 1_(q<=S0)ds
      =[c_a/(2ba)]int_0^S0 q^(-a)/(q+c0)dq
      <=[c_a pi/(2ba sin(pi a))]c0^(-a).            (W4)

For q>S0 the corresponding scalar bound is C_a,b S0^(-a). Both
E_base and the physical finite action still depend on the same
clock-built observer; neither may be detached from these weights.

## W2. A direct deterministic lower bound for c0

Let

    U=int_(r/8,r/4] dS_u,
    V=int_(3r/4,r] dS_u,
    W=S0-U-V.

The regression representation gives

    c0=inf_h int_0^r (1-hu)^2 dS_u
                         >=(1/4)min(U,V).           (W5)

Indeed, if hr<=2 then on the first interval `hu<=1/2` when h>=0,
and h<0 makes the absolute residual even larger. That entire interval
contributes at least U/4. If hr>2, then hu>3/2 on the second interval,
which contributes at least V/4. This argument uses neither a finite
full stable first moment nor a largest-mark selection.

## W3. Uniform exponential tails for the logarithmic shape

Let S be the original exogenous a-stable subordinator, with any fixed
positive intensity multiplier, as for the residual branch clock.
U,V,W are independent stable increments. If S_t has Laplace exponent
`kappa t lambda^a`, then

    P(S_t>x)<=C kappa t x^(-a),
    E S_t^(-a)=1/[Gamma(a+1)kappa t].                (W6)

The tail follows by testing `1-exp(-S_t/x)` and using its exact Laplace
transform. The negative moment follows from the Gamma-integral formula
and the change of variable kappa t lambda^a. Their product is invariant
under the clock's intensity/time scaling.

For two independent stable increments whose interval lengths are fixed
positive fractions of r, W6 gives, for z>=1,

    P(U/V>z)<=C z^(-a),
    P(V/U>z)<=C z^(-a),
    P(W/U>z)+P(W/V>z)<=C z^(-a).                     (W7)

For example condition on V, apply the first W6 bound to U, and then
use the second. The constants depend only on a and the fixed interval
fractions. Since

    (U+V+W)/min(U,V)
       <=2+U/V+V/U+W/U+W/V,

W5--7 prove the scale-uniform tail

    P(S0/c0>z)<=C_a z^(-a),  z>=1.                  (W8)

Consequently the actual clock-shape logarithm

    L_shape=log(1+S0/c0)

satisfies

    P(L_shape>ell)<=C_a exp(-a ell),
    E exp(eta L_shape)<=K_(a,eta)<infinity,
                                    0<eta<a.        (W9)

This holds uniformly over r>0 and over the fixed residual clock
intensity. It concerns ONLY a future-clock shape. It does not imply
that an observer-dependent entropy/action is independent of that shape.

## W4. What the bounded channel gap permits

FCH's finite common-Gaussian action is A_G=B_G+C_G. Its channel gap
has the uniform bound

    0<=C_G(Q';C)<=E_G^+(Q';C)<=M_parent,              (W10)

since the capped or uncapped inverse-power features lie in [0,1].
The height Bregman B_G does not have the same cap-independent bound.

Fix the actual physical past and one original common scale Q'. Average
only its independent future residual clock, and set

    barC=E_future C_G(Q';C_future).

The entropy variational inequality applied to the genuine density
`C_G/barC` and W9 gives the exact allowed estimate

    E_future[L_shape C_G]
      <=(barC/eta)[log(M_parent/barC)+log K_(a,eta)],
                                          0<eta<a.  (W11)

For barC=0 use the value zero. To check W11, divide by barC and use
`eta E_rho L<=Ent(rho)+log E exp(eta L)`; W10 gives
`Ent(rho)<=log(M_parent/barC)`. No correlation between the action and
its observer is removed. The parent mass can be conditioned on before
the future clock is drawn.

W11 yields a risk-log payment for the bounded finite CHANNEL gap.
It does not yield a uniform multiple of barC, and it does not apply
to the full unbounded B_G without an additional integrability argument.
For abstract bounded random weights a logarithmic loss can be real:
concentrating such a weight on large L_shape incurs exactly this kind
of entropy factor. That observation is not a native counterexample.

## W5. Consequence for the next calculation

Use the common-receiver classifier on the separate region q>S0 rather
than charging all of it to endpoint entropy. On q<=S0, RGT and W3
replace the large-current logarithm by the scale-invariant future shape
L_shape. The remaining task is a SAME-OBSERVER estimate for its B_G
part, and a strict use of the channel-gap risk-log bound or of the finer
Gaussian bridge profile. Its exponential clock tail alone does not
finish the native history absorption.
