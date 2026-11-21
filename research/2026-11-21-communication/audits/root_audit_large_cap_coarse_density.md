# Independent audit of LCD36

21 November 2026 UTC. Reviewer: `/root`.

**Verdict: no gap found in the positive convolution, uniform lower log
remainder, sigma>1 physical-row bound, or polynomial two-jump coarse
lower bound. The complete enlarged copy current remains unpaid.**

Exact complete source reviewed:
`../notes/particle_large_cap_coarse_density_and_uniform_lower_log_remainder.md`,
Git blob `81eba9001a276f2fb7853b41dc5e3156b7d9c4e9`.
The reviewer reread CBF32's exact positive birth measure, HLS32, PKH36,
and the displayed native entrance interface, and reconstructed the
two-jump density calculation without a saddlepoint estimate.

## 1. Uniform lower remainder is legitimate for every larger cap

Increasing the cap increases the positive phase Levy measure. Its
difference with the fixed base cap is a Levy measure, even though its
total activity may be infinite. Therefore the convolution identity C4
holds with a probability law. This is not an application of the signed
NQF factor outside its proved intensity range.

The convolution immediately bounds the density supremum by the fixed
base supremum. Bounded derivatives of the base density justify
differentiation. Under the base-density posterior, the logarithmic score
is integrable: its weighted absolute value is the absolute derivative
of the base density, which is bounded. Applying Jensen to the base lower
log remainder gives C7 with exactly the same constant. Taking the larger
of the fixed quadratic and r-remainder constants gives the stated
minimum of the two powers. Nothing in this argument gives an upper log
Hessian bound for the mixture.

For 1<sigma<2 choose 1<r<sigma. Even pairing cancels the actual linear
score before integration. The radial integral of min(q^2,q^r) against
q^(-1-sigma)dq is finite at both ends and rescales as h^(-1). The original
row upper bound pays its negative part, yielding C8 independently of the
cap, phase, and exponential height parameter. The exact exponential
receiving conjugate is at least the log multiplier, so this is also a
valid lower bound for the full original receiving current. It does not
control the separate copy current.

## 2. The two macroscopic marks and their Jacobian

Use two birth intervals of length comparable to T, separated by a
multiple of T. The map from their two velocity marks to terminal phase
has determinant |s_1-s_2|^d. On a fixed spatial annulus and bounded
terminal velocity, both inverse marks are comparable to T^(-1), uniformly
under the source's declared small phase perturbations. The cap condition
C>=L_* T^(-1-1/sigma) indeed admits their entire selected shells at all
chosen birth times.

The shell components are finite independent Poisson components. Removing
the symmetric shells leaves a positive increment-even remainder bounded
by the original stable reference row. The stable maximal estimate bounds
the probability of a remainder velocity excursion larger than one by
C a_ref T. On its complement the integrated-position error is at most T,
which is smaller than the declared spatial tolerance after decreasing
T_*. This uses no second moment of the untruncated stable tails.

Exactly one selected mark in each interval contributes the unnormalized
density product a_ref^2 |w_1|^(-d-sigma)|w_2|^(-d-sigma), multiplied by
the no-other-selected-mark probability. That probability is uniformly
positive because the total selected intensity is O(a_ref T^(1+sigma)).
After the Jacobian and both birth-time integrals, the power is

    T^(2d+2sigma) * T^(-d) * T^2 = T^(d+2sigma+2).

The lower bound is uniform on every allowed shifted target, so convolving
with the independent remainder event of probability at least one half
proves C10. Smoothness of the positive density extends the resulting
almost-everywhere lower bound to every point in the compact target range.

## 3. Native coarse price and the unclosed term

NAI36 v2 and its direct independent audit provide the zero-anchor
one-time concentration and the exact receiving-power mean. The two
probability cuts in LCD each retain at least 7/8, hence their intersection
retains at least 3/4 without any independence assumption. Multiplying C10
by h^Q and the lower exponential weight gives C14 with

    m=Q+d+2sigma+2=2d+2d/sigma+2sigma+2.

The observer amplitude, cap, and physical channel amplitude are distinct
parameters. The gain price theta*eta*c_ch^(1-a)*T^gamma is retained.
The good entrance can be chosen after these finite parameters, on the
same native current, exactly as NAI permits.

For each fixed cap, the fine upper bound follows from the native phase
barrier and finiteness of the supremum of (1+|z|)^theta p_C(z). Its
constant is allowed to grow with both cap and theta. It is not uniform
in the coarse choice C(T).

Finally, differentiating the kinetic scaling and the exact CBF identity
gives C15 with the negative Q normalization and the extra V.grad_X term
shown in the source. C7 does not bound that expression from above. The
new polynomial coarse value therefore improves a genuine input but is
not a proof of the required coarse-versus-tail comparison. The pending
endpoint-ridge calculation is a material obligation.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
