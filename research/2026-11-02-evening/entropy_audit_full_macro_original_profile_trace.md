# Independent audit: full macroscopic observer and original-profile trace

Date: 2 November 2026. Auditor: `/root/entropy_gate`.
Candidate: `copy_full_phase_macro_noise_original_profile_trace.md`,
blob `de6187d2933f0c5ab344f1c381c3dee87f99bb35`.
Outcome: **NO_GAP_FOUND** in MCT1--5, with the retained observed
velocity and stated fixed reference assumptions.

## Actual source and classification

The lower stable floor makes `omega=c q/K` predictable and bounded by
one for the displayed fixed c. Its compensator rate is exactly c,
without an incoming-velocity cutoff. The cap using the pre-jump flag
has terminal mass at most m+1. Original-martingale clock duality applies
to its actual postvalue, and clipping can only reduce the error from
the binary label. Forward compensation then produces exactly the
independent receiving marginal q. No assumption about independence of
the two reference-noise coordinates is required.

The jump-clock exponential estimate follows from
`exp(theta omega)-1<=omega(exp(theta)-1)` for `0<=omega<=1` and the
deterministic compensator rate. Its optimized Chernoff exponent is
exactly MCT1.4. The discarded cap flag costs the displayed tail times
the fixed time length, absorbed in the constant.

At each observed velocity, the same-time spatial modulus separates the
two threshold sets by

`exp[-(1+sigma)C0]
 *exp[(1+sigma)log(1-2epsilon)/alpha]
 >=c0 exp(-theta/4)`.

The choice of epsilon is small enough for the stated logarithmic
inequality. An observation displacement less than one third of that
separation makes the nearest-level-set classifier correct on the
receiving-profile good event. The classifier is Borel; continuity of
the profile and compact-ball minima give measurable distances, and
empty sets are harmless on this event. A union bound, not conditional
independence of the reference coordinates, pays the spatial-noise tail.

Markov inequality for the receiving error contributes
`C(m+1)alpha/epsilon=C(m+1)/theta`. Bayes optimality for squared error
is bounded by the constructed binary classification error. This proves
MCT2.2 globally, with no unrecorded velocity or spatial localization.

The choice `m` of order `log(theta)/log log(theta)` makes the Poisson
tail at most theta to power minus two for a sufficiently large fixed
constant and threshold. The regularized logarithms handle the remaining
bounded range. The conversion at `h=alpha^p` has the displayed three
iterated logarithms and the correct placement of each.

## The small-amplitude variant

Scaling the fixed velocity density gives `q_b<=C b |w|^(-d-sigma)`.
Thus the unrescaled weight has rate exactly one and jumps bounded by
`J_b=C b`, even when that bound exceeds one. The exponential inequality

`exp(eta omega)-1
 <=omega[exp(eta J_b)-1]/J_b`

proves MCT4.1. Optimizing at
`eta=log(m0/T)/J_b` for the fixed cap level `m0>T` gives MCT4.2.
Its exponent is strictly negative with a positive fixed numerator.
The cap overshoot is at most J_b and is uniformly bounded for the
specified b range, so the original-profile fidelity remains O(alpha).
The same spatial classifier has a uniform moment constant on that range.
Choosing b at most a sufficiently small constant divided by
`log(e+theta)` makes the cap tail at most C/theta and proves MCT4.4.

## Scope

The estimate is for the full observation that retains its noisy
velocity. Data processing does not turn its upper risk bound into an
upper bound for the outgoing or spatial projection. Different h or b
values have not been made into an observation chain, and their clocks
have not been combined into a joint bounded clock. The proof supplies
the actual original-profile input absent from a purely frozen-prior
calibration, but does not supply a vertical energy or a signed-current
bound. MCT5 records these remaining obligations accurately.
