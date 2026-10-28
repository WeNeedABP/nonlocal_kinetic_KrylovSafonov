# Fresh audit of actual-prior additive martingale replacement

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** against the complete frozen source
`reset_trace_additive_actual_prior_replacement.md` (AAP1--5),
`db4cac5f09cca4d6ff20c7517e386da316290ff0`.

The AMV estimate is the input proved separately by this auditor and
independently audited in `reset_trace_additive_vanishing_audit.md`.
This audit freshly reconstructs the new arbitrary-prior, actual-color,
bounded-jump and deterministic-time interfaces rather than treating
them as consequences of an unspecified smoothing theorem.

## 1. Uniform actual terminal lower density

The chosen constant density on a sufficiently small ball is dominated
by every allowed actual jump density, including for finite retained
radius. It is a finite even channel, so splitting it from the
deterministic independent-increment process leaves a legitimate
independent remainder with the same symmetric drift convention.

The N-fold convolution of a uniform ball density is strictly positive
on the interior of its N-times enlarged ball: at each interior sum one
can integrate over an open set of admissible increment tuples.
Convolution of two bounded compact densities is continuous, by
translation continuity in L1; further convolutions retain continuity.
Choose N so the entire closed fundamental cube lies in that interior.
Compactness then gives a positive minimum. Multiplying by the positive
probability of exactly N channel jumps yields a uniform torus-density
lower bound. Convolution with any independent remainder and any initial
probability preserves it. The constants can be very small at short
horizons, but are structural for each fixed positive T.

Thus the actual terminal color error e bounds the Haar quantity m by
m<=c_T^(-1)e, without a density or moment assumption on the initial
velocity. This is the necessary direction of comparison; no inference
from an upper density bound alone is being made.

## 2. Upper density and the first half of physical time

For the lower truncated stable channel, its full stable completion adds
a finite tail. The inverse compound-Poisson convolution is the signed
exponential exp(qs) exp(-s J*), with total variation at most exp(2qs).
It is therefore legitimate to write the positive truncated transition
as a full stable convolution followed by that bounded signed
convolution. The remaining actual channel is a probability convolution,
also for deterministic measurable time-dependent k(t,w).

For duration at least T/2, the torus full-stable Fourier sums and their
second derivatives converge absolutely and uniformly. Applying an even
stable-upper-bounded generator to that kernel is bounded in sup norm
by integrating the minimum of its sup norm and its Hessian bound
times |w|^2. The integral converges for exactly 0<sigma<2.
The signed finite-tail factor contributes only its already bounded
total variation.

This proves both the upper density D_T at actual times t>=T/2 and the
uniform L1(Haar)-to-Linfinity estimate for the comparison generator
applied to the remaining transition when t<=T/2. The latter pays the
early interval directly by C m, with no regularity of the initial
law. Constants annihilate, so the input is g-i as required.

## 3. Late-time bound and time-dependent kernels

On the late interval Holder's inequality against the actual probability
density bounded by D_T gives E|F(V_t)|<=D_T^(1/p)||F||_p. The current
actual generator has the same stable upper bound at every good time.
The future transition from t to T factors into a free stable channel
of duration T-t, the bounded finite-tail inverse if necessary, and a
probability convolution. AMV's annular-kernel estimate is therefore
uniform at every t, without stationary increments or differentiability
of k in time. A common Fourier multiplier in space is retained because
the actual coefficient is deterministic and independent of state.

The adaptive scalar is bounded pointwise before applying these norms;
no derivative or frequency regularity of that scalar is assumed.
Integrating the dyadic exponential bounds and using AMV's Lp
square-function/packet estimate gives the stated late-time bound in
terms of m and K. The previously proved lower density then replaces
m by the actual terminal e. This proves AAP1.2 and its O(alpha^(1/4))
consequence at e=O(alpha), K=O(1), p=4/3.

## 4. Conditional and target scope

Independent future increments after a deterministic restart make the
argument uniform over the conditional initial law on any positive
past event. Event rarity introduces no constant. The remaining horizon
must stay bounded below by a positive physical length, as stated;
the proof explicitly allows deterioration as that length vanishes.

The terminal field is still periodic and velocity-only. State- or
history-dependent actual generators are not covered: the independent
channel convolution factorization and commutations would fail there.
The scalar comparison can be adaptive because it is treated by a
pointwise bound. The theorem is thus an actual-law positive calibration
with arbitrary priors and deterministic time dependence, not a
resolution of the spatial two-anchor sharp-profile replacement problem.
