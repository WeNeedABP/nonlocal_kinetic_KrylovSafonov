# The local spacetime velocity-moment threshold is sharp

Date: 2026-10-30. Author: `/root/age_entropy`.
Status: written exact construction; independent audit requested.
This checks the limit of LVM's moment improvement. It is not a
counterexample to the target regularity theorem or to spatial density.

## Statement

For every `d>=1`, `0<sigma<2`, and `T>0`, let `L` be the additive
isotropic symmetric sigma-stable Levy process with jump measure
`|w|^(-d-sigma)dw dt`. Set

    V_t=V_0+L_t,       X_t=int_0^t V_s ds,

where `V_0=0`, or `V_0` is an independent standard Gaussian. Then

    E int_0^T 1_(|X_t|<1/2)|V_t|^p dt = infinity
                                    for every p>=1+sigma.    (LMT1)

Together with LVM, this shows that the general local moment range
`p<1+sigma` cannot be extended to its endpoint using only the stated
stable bounds and Gaussian birth data. In particular local second
moments can fail when `sigma<=1`.

## Proof by isolated large impulses

Choose `T0>0` so small that `2T0<T` and

    inf_(0<=t<=T0) P(|X_t|<=1/4, |V_t|<=1/4)>c0>0.  (LMT2)

For `V_0=0`, this follows from the stable maximal estimate
`P(sup_(s<=T0)|L_s|>r)<=C T0 r^(-sigma)` at fixed small `r`, and
`|X_t|<=t sup|V|`. For Gaussian `V_0`, first restrict to a fixed small
initial-velocity ball of positive probability, independent of `L`, and
then use the same event. Thus no pointwise stable density formula is
needed.

Fix a large `A` and put `h_A=c/A`, with a fixed sufficiently small
`c>0`, for example `c=1/32`. Call a jump time `tau<=T0` successful if

1. `A<=|Delta L_tau|<=2A`;
2. `|X_(tau-)|<=1/4` and `|V_(tau-)|<=1/4`;
3. `sup_(0<=h<=h_A)|L_(tau+h)-L_tau|<=A/4`.

By the independent stationary future increments of this additive law
and the same maximal estimate, the conditional probability of item 3
given the jump and its past is at least

    1-C h_A A^(-sigma) >=1/2                       (LMT3)

for all sufficiently large `A`. The annular jump intensity in item 1
is `c_(d,sigma) A^(-sigma)`. Compensation for the predictable pre-jump
condition in item 2, followed by conditioning the future event in item 3,
therefore gives

    E[number of successful jumps at scale A]
                                      >= c1 T0 A^(-sigma).   (LMT4)

This use of compensation may be justified by first listing the finite
number of annular jumps on `[0,T0]`, conditioning at each such stopping
time, and then applying the ordinary annular compensator. The future
indicator itself is not called predictable.

For a successful jump, throughout `[tau,tau+h_A]` and for large `A`,

    A/2<=|V_t|<=3A,
    |X_t|<=1/4+3A h_A<1/2.                         (LMT5)

Two successful intervals at the SAME scale cannot overlap. If a second
annular jump occurred during the first successful interval, its size
at least `A`, together with the preexisting increment of norm at most
`A/4`, would make the future increment's norm exceed `A/4` at that jump.
This contradicts item 3 for the first interval. Endpoints have zero
length and cause no issue.

Consequently the actual occupation in the indicated velocity annulus
obeys, by positivity and (LMT4)--(LMT5),

    E int_0^T 1_(|X_t|<1/2, A/2<=|V_t|<=3A)|V_t|^p dt
          >= (A/2)^p h_A E[number of successes]
          >= c2 A^(p-1-sigma).                     (LMT6)

The intervals lie inside `[0,T]` for all large `A` because
`T0+h_A<T`. Choose `A_n=8^n`. Their velocity bands
`[A_n/2,3A_n]` are pairwise disjoint. Summing (LMT6) over `n` is
therefore legitimate without overcounting any phase occupation. For
`p>=1+sigma` the resulting geometric series diverges, proving (LMT1).

The example is fully additive and has the original even, two-sided
stable kernel. Its well-behaved spatial regularity does not help the
moment integral at the threshold: a large velocity has probability
of order `A^(-sigma)` and spends time of order `A^(-1)` crossing a
fixed spatial region. The proof records those factors directly.
