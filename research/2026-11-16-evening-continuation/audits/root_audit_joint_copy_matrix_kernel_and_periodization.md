# Audit of joint-copy kernel floors and periodic matrix scores

Date: 2026-11-17 UTC. Reviewer: `/root`.
Status: CHECKED as the stated kernel and algebraic estimates.

Frozen source: JMK26 v1,
`../notes/fourier_joint_copy_matrix_kernel_floor_and_periodic_scores.md`,
blob `f3a922b215c404ab35fd4a441ea00b07f0941200`.
The complete proof and all displayed exponents were reconstructed.
The source correctly discloses Native's periodic-observation proposal.

## Joint lower measure

The full copy Levy density dominates a fixed finite Student density
because its ratio to <w>^(-2m) is proportional to (<w>/|w|)^m.
The two prescribed compound-Poisson jump times have area tau^2/144,
and their linear map to (S,W) has determinant (t-r)^d with
t-r comparable to tau. Each inverse mark is bounded in magnitude
by C(|s|+|z|/tau), proving the product polynomial lower weights.
The no-extra-jump probability is bounded below uniformly tau<=1.

For the independent symmetric residual, no large jumps and a bounded
small-martingale path have fixed positive joint probability. Integration
by parts gives the claimed O(tau) bound on its weighted integral.
Convolution preserves both polynomial weights, so JMK3 is a lower
absolutely continuous COMPONENT of the complete law. Nothing requires
its complement to be absent. Integrating the feature matrix over a
full trig period gives a diagonal strictly positive matrix independent
of the actual velocity. This verifies the strong uniform-in-v floor.

## Absolute Fourier derivatives and periodicity

The finite trig expansion has exactly bounded finitely many frequencies.
Independent Levy increments give the joint characteristic exponent
int_0^tau Psi(b+r xi)dr. The small-mark stable lower bound implies
-Psi(zeta)>=c A0|zeta|^sigma-C A0; the elementary power inequality
then yields decay at scale a_tau=tau^(1+1/sigma), uniformly over
those finite b. Fourier inversion and its weighted integrals prove
all absolute output derivatives. Relative joint scores are not inferred.

The periodized matrix measure has the specified discrete Fourier
coefficients. Absolute convergence with every derivative follows
from the same exponential decay and the lattice-shell bound. Its
constants are uniform in R>=1, including the zero mode when j=0.
Thus there is no unjustified sum of pointwise derivative tails.
The continuous density agrees with the positive periodized measure.

One actual phase box bounds the focal center x+tau v. Keeping the
unperiodized lower summand on the central torus cube gives
lambda_min M>=c tau^(4m+2-d)<R>^(-4m) globally. This uses the
total uncolored mass, never an assumed nonrare color probability.
The fixed-mollifier version follows by its positive central mass.

## Sylvester powers and full-mark refit

With kappa_j=(1+1/sigma)(d+j), the first inverse gives exponent
u0=b_*+kappa_0. Differentiating once adds b_*+kappa_1,
giving u1=2b_*+kappa_0+kappa_1. Differentiating twice is
dominated by the term with two first matrix derivatives,
u2=3b_*+kappa_0+2kappa_1. Its excess over the competing
2b_*+kappa_0+kappa_2 is b_*+kappa_0>0. The R powers grow
by 4m at each inverse, as displayed. These are deliberately
nonoptimal but valid polynomial upper bounds.

For small physical marks, the exact covariant difference costs
C|w|(||E||+tau||DE||). The full natural small-mark second moment
and large-mark rate are uniformly bounded. This proves JMK14,
including all far receiving marks. Global periodic derivative
control removes any need for an incoming-tail localization step.
It remains an algebraic same-law estimate until actual fidelity
and time/birth integration are supplied by the companion proof.

## Information lost in the quotient

Periodizing coarsens the observation, so its admissible predictor
class is smaller and optimized risk increases. Extend a fine
optimizer periodically from the central cube. It has identical
loss there and loss at most one elsewhere, because F in [0,1],
0<=W<=I and |Psi|=1. This proves the exact upper error by the
outside probability for matrix, live, and scalar risks. A stated
actual p-moment pays it by C R^(-p); the moment is not assumed
for arbitrary input measures.

No material gap was found. These results justify the proposed
periodic auxiliary geometry and polynomial refits. Native counted
work, limit order, source sign, and communication still require
their separate arguments. No target resolution follows here.
