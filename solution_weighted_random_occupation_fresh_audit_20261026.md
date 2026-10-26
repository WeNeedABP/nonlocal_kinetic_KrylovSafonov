# Complete review of solution-colored spatial occupation

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.

Frozen complete source: `solution_weighted_random_occupation_20261026.md`,
`93d9107e61096a0cdc5d6ee006b8b2463d3dcb94`.

**Verdict: NO_GAP_FOUND in SWO1--SWO4 within the stated actual-process,
admitted-region, and finite-energy assumptions.** This checking pass
read the whole source and reconstructed the product rules and estimates.
The reviewer did not coauthor SWO. The reviewer also read the complete
RTO source at `443131e4a8be125956d5538e43d7340b05f17863` and checked the
strip-martingale argument used here. The earlier SCC and velocity-slab
inputs were already read in full; no new unproved density assertion is
imported through them.

## Source-colored random occupations

For the backward physical law, `S'= -1`, `X'= -V`, the PDE gives
`dC=-h_f dr+dM^f`, including all original jumps. The predictable bracket
is the actual Gamma_K(f). The product with H_epsilon(V) has drift

    C L_K H_epsilon - h_f H_epsilon + Gamma_K(f,H_epsilon).

At a jump, the product increment can be written as
`H_after Delta f + f_before Delta H`. Since f lies in [0,1] and
`||H||infinity<=C epsilon^-1`, its squared jump is bounded by
`C epsilon^-2 (Delta f)^2+C(Delta H)^2`.
This verifies SWO1.1, including the use of the full original kernel.

For the spatial translation primitive A_Delta phi, its sup norm is at
most `|Delta| ||phi||infinity`. The drift terms therefore cost, in order,

    C |Delta| epsilon^(-1-sigma),
    C |Delta| epsilon^-1 E integral |h_f|,
    C |Delta| epsilon^(-1-sigma/2) sqrt(T E_f).

The endpoints cost `C |Delta| epsilon^-1` and are absorbed by the first
displayed term for epsilon<=1. RTO's spatial strip martingale has
integrated maximal L2 norm at most the strip width times the total
bracket. Spatial Cauchy--Schwarz on the fixed bounded path range gives
the remaining terms

    C sqrt(|Delta|) [epsilon^(-1-sigma/2)
                               +epsilon^-1 sqrt(E_f)].

This reconstructs SWO1.2. The low-velocity discarded mass is bounded
by the original slab occupation because 0<=C<=1. The total-variation
supremum is justified by the same parameter-dependent stochastic
integral and countable determining-class argument as RTO; the raw
colored occupation is Lipschitz in its upper time limit in TV.
With bounded source and energy budgets, RTO's positive exponent remains
available, possibly with a larger constant. This concerns translation
of a measure carrying its original color, not evaluation of f at a
different receiving position.

## The same-clock receiving primitive

For fixed receiving velocity u, write
`A=integral_0^Delta g(S,X+z,u)dz` and
`D=g(S,X+Delta,u)-g(S,X,u)`.
Direct differentiation gives

    dA/dr=-(V-u)D-integral_0^Delta (L_K g+h_g)(S,X+z,u)dz.

Thus SWO2.1 has the correct sign and uses the full generator at the
receiving base (S,X+z,u). Since S and X are continuous, A has no
source-velocity jump. Multiplying by H_epsilon(V-u) gives

    d(AH)=[-chi_epsilon(V-u)D
            -H A_Delta(L_Kg+h_g)+A L_KH]dr+dM.

Taking expectations and moving the first term to the other side gives
exactly SWO2.2, with retained actual stopped endpoint values. The
original source generator acts on H, while the receiving generator
acts on g. These operators have not been identified or interchanged.

Multiplication by C adds precisely `-AH h_f+A Gamma_K(f,H)`.
There is no additional jump term involving A. Cauchy--Schwarz against
the original jump measure and then against physical time gives the
cross-current bound SWO3.2. This verifies the complete weighted
identity, including its source signs.

## Receiving averaging and exact remainder

The receiving u range is compact. The original velocity-slab bound is
uniform for its centers, and the inverse-velocity test bounds are
uniform under this translation. Since C and g are in [0,1], replacing
chi_epsilon by one costs at most `C epsilon^kappa` after averaging u.
The bounded primitive, endpoint estimates, receiving source bound,
source-color drift and paid cross current give SWO4.1 with
`J_Delta^C+F_Delta,epsilon^C` on the left. In particular the collision
flux has the sign shown in that sum.

All integrations of L_Kg remain in the admitted spatial segment and
receiving velocity region stated in SWO2. Classical local regularity,
bounded exterior values and the stable upper bound justify the stopped
identities by localization. No regularity of K in its base point is
used.

## Scope conclusion

SWO1 is a valid source-colored extension of random spatial occupation
translation regularity. SWO4 is a valid same-physical-clock identity
with quantitative control of every displayed term except the explicitly
retained interior receiving collision flux. Neither RTO nor the
factorized-kernel time change has been used to remove that flux.
The moving-record and full Holder problems remain unresolved.

## Separate review of the strengthened receiving average

The author subsequently sharpened SWO4, following a parent suggestion.
I read the complete changed section at frozen source
`e0496cc2e8b98198803142abdeaab3224b635acc`. SWO1--3 are unchanged.
**Verdict for this revised version: NO_GAP_FOUND.** The earlier section
of this report records the initial, weaker estimate and is not its
replacement formula.

The near-resonance receiving integral is at most
`4||H_U||infinity epsilon` pointwise for every actual source velocity.
Thus the revised averaged estimate correctly needs no slab exponent.
For H_epsilon(v)=epsilon^-1 H_1(v/epsilon), its second derivative has
L1 norm `C epsilon^-2`. The small-w second-difference L1 norm is
therefore at most `C w^2 epsilon^-2`. When |w|>epsilon, splitting into
|v|<=2|w| and its complement bounds the inner three translates by
`C log(e|w|/epsilon)` and the outer second difference by a constant,
using the integrable `C w^2 |v|^-3` tail. Integration against
`|w|^-1-sigma dw` gives `C epsilon^-sigma` for all 0<sigma<2.

Likewise, `||H_epsilon||2^2<=C epsilon^-1` and
`||H_epsilon'||2^2<=C epsilon^-3` imply the squared first-difference
bound `C min(w^2 epsilon^-3,epsilon^-1)`. Its stable integral is
`C epsilon^(-1-sigma)`. In these integrations the actual source
kernel is fixed while u varies; evenness allows the second-difference
estimate without requiring any u dependence or regularity of K.

The compact receiving support also gives the uniform logarithmic L1
bound on H_epsilon, including arbitrary source-velocity exit overshoots.
Cauchy--Schwarz first in the probability receiving measure and then in
physical time changes the color cross-current cost to
`C |Delta| epsilon^(-(1+sigma)/2) sqrt(T E_f)`.
All remaining endpoint/source signs are unchanged. Consequently the
revised paid error is exactly

    C [epsilon + |Delta| epsilon^-sigma
       + |Delta| log(e/epsilon) T (||h_f||infinity+||h_g||infinity)
       + |Delta| epsilon^(-(1+sigma)/2) sqrt(T E_f)].

The choice `epsilon=|Delta|^(1/(1+sigma))` gives the stated
`C|Delta|^(1/(1+sigma))+C sqrt(|Delta| T E_f)` terms, plus its source
logarithm. The full receiving collision flux remains explicitly on
the left; the improved error does not bound or discard that flux.
