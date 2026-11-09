# Independent audit: natural reflected source kernel

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.

Frozen source: `notes/natural_student_reflected_kernel_collision_bound.md`
(SRK), blob `d436e6f147bc89ef977885ed574c64fdc2d9f424`.

Verdict: **NO_GAP_FOUND in SRK1--11 and their stated operator scope.**

I read the complete source and reconstructed the elementary kernel
bounds, the even reservation, and the copied-loss pairing. I authored
the complementary product-source ledger RPT and use related natural-
tail estimates there; I did not write SRK's reflected three-factor
proof. This overlap in subject matter is disclosed.

## 1. Rates, evenness, and full-tail bounds

Both unhalved gains have rate `epsilon_s r(v)`. Substituting the
receiver `y=v+w` makes their half-sum exactly

    epsilon_s r(v)[r(v+w)+r(v-w)]/2,

which is even in the physical increment. The product bound by a
multiple of `r(w)` follows because either the original or receiving
velocity has size at least a fixed fraction of `|w|`. Choosing
`epsilon_s` as in SRK3--4 therefore leaves the claimed strict
increment-even residual. The loss in that split is exactly
`kappa Id`, not twice that loss.

The three-point inequality SRK5 is valid with the displayed sum of
the two remaining factors. Its convolution consequence has the
correct scaled Jacobian `2^(-d)`. To check the crucial SRK7, apply
SRK5 to `z-v` and `-z`; their sum is `-v`. This gives the factor
`r(v)` times `r(z-v)+r(z)`. After multiplication by `r(2z-y)`,
the first term is the scaled convolution at `y-2v` and the second
is that at `y`. Thus the right side is exactly a multiple of
`r(v)[r(2v-y)+r(y)]`. No missing receiver region or moment is used.

The small-mark proof of SRK8 uses genuine relative derivatives of
both factors in the reflected kernel, including the factors of two
from `2v-y`. Bounded translation ratios on `|w|<=1` permit Taylor
estimation at the original state. The resulting `|w|^2` bound is
integrable for every `sigma<2`. On the full complementary mark set,
the stable density is bounded by a multiple of `r(w)`, so SRK7
pays both shifted reflected terms. The original-state term has the
finite `1/sigma` tail cost. The product kernel uses the ordinary
natural convolution bound. This proves the absolute centered
estimates exactly as stated.

## 2. Operator orientation and current loss

Holding the receiver `y` fixed, multiplication of the centered
difference by the original source-row value `q(t,x,v,w)` and the
upper bound `Lambda` give SRK9. The proof never moves `q` through
an integral or differentiates it. Absolute integration permits the
bounded-test statements for `L_q J_+` and `L_q J_-`; smoothing in
the starting velocity is supplied by the displayed gain kernels.

For the copied squared-loss tests `F_i=C[(i-u)^2]`, positivity
and the triangle inequality give SRK11 under the SAME colored
actual source measure. If `u` is the posterior of `MC`, the usual
conditional-variance identity splits each receiving loss into its
own Bayes risk and its refit to this current posterior. The two
receiving measures are `MJ_+ C` and `MJ_- C`; no original-prior
square has been substituted.

The resulting coefficient is a structural `C Lambda`. It is not
claimed to be bounded by the reserved factor `1/2`, so the source
does not silently turn compatibility of measures into absorption.

## 3. Explicit limits of the result

The reverse composition `J_- L_q` has the original row evaluated
at the fresh receiving velocity. SRK9 does not apply to it. The
source correctly retains that distinction and makes no adjoint
integration through the measurable coefficient.

The proof is entirely a centered collision-kernel calculation.
It does not need, and does not create, a first velocity moment at
low stable orders. It also proves no sign for a transport
commutator. Mean preservation of the paired receiver, when that
mean exists, does not imply preservation or dissipation of spatial
Bayes risk. These restrictions are correctly stated.

The full physical collision BEFORE the reflected gain is therefore
controlled in the asserted receiving-kernel cone. Any application
to the target current still has to retain the reverse composition,
the transport action, and the precise reserved source coefficients.
