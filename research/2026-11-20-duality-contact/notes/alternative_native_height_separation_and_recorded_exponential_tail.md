# HGR35 — Native height separation and the exact recorded exponential tail debit

20 November 2026. Author: /root/duality_alternative.
Scoped source/observer calculation. The unrestricted target remains open.

The quantitative native fine face below reconstructs ZDH32, not a new
untried separation mechanism. The recorded-history construction is LHP.
The useful explicit additional ledger is the large-mark contribution
AFTER the full original height source has been substituted.

Complete sources read for this calculation:

- ZDH32, native_zero_birth_drift_preserving_exponential_history.md,
  5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78;
- LHP v3, lag_observing_large_jumps_v3.md,
  47f27f763fd1cfae249dba6c43cf58dc963b0416;
- NAC, lag_noise_averaging_bounds_the_small_current_at_a_power_cost_in_the_fixed_floor.md,
  c9b0b816d5b5c5f0eb01eca99861205b1e8a981f;
- CGN, lag_changing_gaussian_noise_gives_a_power_clock_but_not_a_critical_kernel_clock.md,
  6de0be396a2b338be2c3f16453d5b474eeb911c4;
- PKC28 v2, product_positive_sublinear_gaussian_kernel_clock.md,
  1a2f08e4b985937f2b112bac7dd6f3323ccc9841.

## H1. The native sublevel separation is exponential in height

Use the literal nonnegative native heights

    alpha H_0=W+G_0+E_j,
    alpha H_1=1-W+G_1+E_j,
    G_i>=-c0 alpha, E_j>=0.                             (H1)

At one time, suppose H_0(z_0)<=M and H_1(z_1)<=M.
Then

    W(z_1)-W(z_0)>=1-2alpha(M+c0).                      (H2)

On a legal native compact the original unit-sharp bound is
|W(z_1)-W(z_0)|<=d(z_0,z_1)^alpha. Classical approximation errors
are removed first at fixed alpha,M and the positive observation floor.
When 2alpha(M+c0)<=1/2, (H2) therefore gives

    d(z_0,z_1)>= [1-2alpha(M+c0)]^(1/alpha)
                         >=exp[-4(M+c0)].               (H3)

The last inequality is log(1-u)>=-2u for 0<=u<=1/2.
If the native metric is compared with Euclidean phase distance on a
fixed compact, retain that structural comparison constant.
This is the quantitative all-source height separation used in PSG35.
There is no claim of a height-independent gap.

For g_i=exp(-theta H_i), let a finite original phase/history population
mu have mass at most M_*. At each history use the actual g_i mu
as the two colour measures and observe corrected phase with a Gaussian
whose maximal covariance eigenvalue is at most C e². Within ONE history
the correction is a known common phase translation, so H3 is unchanged
after reconstructing the original phase.

Classify by the nearer of the two low-height source sets {H_i<=M}.
The weighted high-height mass is at most 2M_*exp(-theta M).
Every low-height mistake requires observation noise of size at least
one half of the separation in H3. Since Brier Bayes risk is bounded
above by the error of this classifier,

    E_e <=2M_* exp(-theta M)
            +C M_* exp[-exp(-8(M+c0))/(C e²)].           (H4)

Summing over histories keeps the same mass bound. Empty or zero-mass
colour fibres cause no problem. Every true box exit and finite-stage
native approximation error is separate and is removed in the original
classical-first order.

Fix 0<eta<1 and choose

    M_e=((1-eta)/4)log(1/e)-c0,                          (H5)

when this is positive and alpha M_e is small. Then

    E_e <= C_theta M_* e^[theta(1-eta)/4]
                          +C M_* exp(-c e^(-2eta)).     (H6)

For e=alpha^K with fixed K>0 the condition alpha M_e->0 is valid.
Thus arbitrarily large fixed theta gives arbitrarily large fine
powers. The source and current of those LIVE exponential weights,
rather than this fine classifier, are the open issue.

## H2. Recording a finite original mark channel

Let the original law have its unchanged even row k in [lambda,Lambda],
and let the two globally nonnegative heights satisfy on its true
sending region

    (D+L_k)H_i<=A_i.                                   (H7)

At a fixed cutoff r0>0 record each ACTUAL mark with |w|>r0, including
its time and increment. Subtract its known velocity and ballistic
position contributions from the observed coordinates, exactly as in
LHP. All these jumps remain in the physical law.

At a recorded jump, the corrected observation centre is unchanged,
while the record is extended. A new history fibre has its own
nonnegative optimized receiving loss. It is not assigned the old
history's decision.

Let K(y|source,history) be the current probability observation kernel
and T_i(history,y) its actual homogeneous Brier first variation.
Thus 0<=T_i<=1. With g_i=exp(-theta H_i),

    E=sum_i integral mu(dsource) integral K g_i T_i dy   (H8)

is the Euler identity for the unpadded risk. The total mass of the
underlying joint source/output/index measure is at most 2M_*.

Write beta_r0=Lambda integral_(|w|>r0)nu(dw), finite and bounded by
C Lambda r0^(-sigma). After replacing the material derivative of H_i
using its FULL original source (H7), the recorded large-mark
contribution is the actual large receiving/outgoing current PLUS

    sum_i integral mu integral K theta g_i T_i
                                     L_(k,|w|>r0)H_i.   (H9)

Since all new-history receiving losses are nonnegative, and all true
receiving heights are nonnegative, this combined expression is bounded
below by

    -beta_r0 sum_i integral mu integral K g_i T_i
                                               (1+theta H_i). (H10)

This retains the height term that would be lost by treating g_i as a
passive label. In particular merely citing LHP's passive C E
large-history cost is insufficient for the LIVE exponential weights.

To pay the height factor, put w_i=g_i T_i on the joint base measure
mu(dsource)K dy and use w_i<=g_i<=1. Then

    theta H_i w_i =w_i log(1/g_i)<=w_i log(1/w_i).
\`0 log(1/0)=0\` is understood. Jensen for the concave function
-s log s on a base measure of mass at most 2M_* gives

    sum_i integral mu integral K theta H_i g_i T_i
                              <=E log(2M_*/E).           (H11)

Consequently the full genuine large-mark debit in H9 is at most

    beta_r0 E[1+log(2M_*/E)].                            (H12)

The bound holds for the sum over arbitrarily many existing finite
history fibres. It is a physical-time coefficient when r0 is fixed.
For deterministic output padding the real-source Euler mass must be
used first; the padding contribution is separate. This note does not
silently replace it by a conserved particle population.

## H3. A physical logarithmic clock is compatible with a power floor

For clarity, suppose all other terms of an actual decreasing-age
comparison have already been proved and yield

    (partial_t-kappa partial_h)E
       >=-(C/h+theta A)E
         -beta E[1+log(K_*/E)],                         (H13)

with fixed beta,K_*, and no remaining source/exit debts.
On h=H-kappa t>0, put L=log(K_*/E). Then

    L'<=C/h+theta A+beta(1+L).

An integrating factor gives a bound of the form

    L(t)<=C_T[1+L(0)+theta A T+(C/kappa)log(H/h)],        (H14)

where C_T can depend exponentially on beta T but is independent of
h and theta. Hence H13 would give a polynomial fine floor whose
power is independent of theta. Together with H6 it could be contradicted
by a sufficiently large fixed theta.

This is a CONDITIONAL comparison. H12 supplies only its fixed-cutoff
large-mark part, not the missing Gaussian live current or covariance
derivative.

## H4. The actual cutoff and covariance obstruction is still present

For a Gaussian of velocity inverse covariance comparable to e^(-2),
the full logarithmic small-mark kernel action has the lower bound

    L_(k,|w|<=r0)log rho_e
                          >=-C Lambda e^(-2)r0^(2-sigma). (H15)

For an actual positive Gaussian-mixture decision kernel, log
semiconvexity gives the same valid lower certificate.
At the fractional kinetic age h=e^sigma its cost is

    (C/h)(r0/e)^(2-sigma),                              (H16)

not C/h at a fixed cutoff r0. Recording instead above r0=e makes
H16 of order 1/h, but H12 then has coefficient of order 1/h too:
its logarithmic risk term is no longer a bounded physical-time clock.

There is an independent Gaussian covariance obligation. The exact
scalar Fenchel inequality is

    R exp(-theta Delta H)-1+theta Delta H >=log R.      (H17)

The minimum occurs at theta Delta H=log R. It is correct on the
original receiver and source, but replaces the paired Gaussian
receiving ratio by its logarithm. The positive velocity score square
in PKC's cosh lower bound is thereby lost.

For the SFM35 full Gaussian, the transport commutator matrix has
zero vv block, while a genuinely shrinking Gaussian covariance has
a positive vv age derivative. Without an additional positive
receiving/source reserve, their difference has a negative vv
direction. Thus the changing Gaussian contribution cannot simply be
bounded by the logarithmic semiconvexity certificate H15. A positive
Gaussian-mixture first variation does not remove its true covariance
derivative.

PKC already proves the positive PAIR-RATIO clock for frozen tags, and
CGN already combines a changing Gaussian with the actual passive
small current. Neither proves the LIVE exponential version H13.
The precise unresolved tasks are that combined live covariance
current, the displayed cutoff balance, and the actual source/exit
ledger. No unrestricted theorem or new Hölder exponent is claimed.
