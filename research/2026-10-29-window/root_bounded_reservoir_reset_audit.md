# Independent audit of bounded-reservoir reset source cost

Date: 2026-10-29. Reviewer: `/root`.
Status: **NO_GAP_FOUND in BRS's conditional controlled-law theorem.**

Frozen BRS source read fully:
`binary_bounded_reservoir_reset_source_cost.md`,
`3bf49b58db0d67a6d328049a7b42aff5c2bcff5f`.
The complete original OLU source and the exact FRF/FMCa sources were
reread; their hashes are those recorded in BRS. The original MRP
sharp-field and SMT sign mechanisms had already been reconstructed.

## 1. The new law and its source are explicit assumptions

BRS assumes an actual conservative controlled law, the retained initial
tagged data, and a TRUE semimartingale decomposition of the same
deterministic sharp field. It is a conditional estimate, not an
unproved assertion that every proposed control can be realized or
that an original martingale remains a martingale after changing law.

The finite receiving operator uses raw increments when it is not even.
The finite even removal uses the original convention. Their difference,
multiplied by the initial tag sign, is exactly the field drift.
A prescribed reset that fails the inward sign cannot borrow the
original-law source budget.

A uniform maximal beta moment pays the displayed logarithmic growth,
including the squared overshoot, after taking alpha sufficiently small.
All expectations in this part must be under the NEW law, as stated.

## 2. Sign and positive-drift receiver estimates

For Y=Y0+N-A with A increasing, expectation and the lower overshoot
bound give E A_T<=C alpha. Tanaka applied to Y^- and (Y-1)^+
then bounds both clipping correction variations: the lower correction
is bounded by the lower overshoot, and the upper one also uses E A_T.
This proves the claimed clipped source and near-bit estimates.
The bounded clipped semimartingale and its quadratic entropy give
the O(alpha) bracket, including every reset jump.

Without a sign assumption, optional sampling at tau wedge T gives

    E[1_(tau<=T)Y_tau]
       <=E Y0+E TV^+(B)+E Y_T^-.

Adding the bounded overshoot correction proves BRS3.1. Applying it
separately at each of the first n marked ORIGINAL-channel events
and compensating gives BRS3.2. The constant-rate channel can be
marked inside the retained lower stable bound; it is not removed
from the physical law and its Poisson tail is uniform in q.

The original sharp spatial prefactor exp(C alpha) is retained.
With epsilon=alpha s/(16(1+sigma)), the separated clean level sets
are at distance at least exp(-C-s/4). This gives precisely the
classifier error term and the denominator alpha s. Replacing that
prefactor by a fixed number would invalidate the conclusion;
BRS does not make that replacement.

## 3. Bounded latent velocities and actual overlap

Between two resets, the velocity difference from its last bounded
receiving value is an increment of the original stable component.
The pathwise maximum bound in BRS4.1 follows immediately, including
the initial flight. The original upper stable bound supplies a
uniform maximal beta moment even when sigma<=1; no raw first
moment or martingale assertion is needed at those orders.

In the actual/free comparison, both velocities reset to the SAME
receiving value. FRF's fractional-area proof and FMCa's compensated
reset identity therefore do not depend on Gaussian receivers.
For sigma<=1 choose beta<sigma close enough to sigma so that
1+1/sigma-1/beta>kappa. For sigma>1 use 1<p<sigma and FMCa's
valid FIRST-moment Gaussian translation step. Thus every kappa<1
is paid. No independence of future stable motion and reset duration
is assumed.

For the free flight the only substantial discrepancy from X0+tG
comes before its first reset. The clock is independent of the
initial variables, so its capped exponential moment gives
E[|V0-G|^beta ell0^beta]<=C q^(-beta).
The later compact reset perturbations contribute at most T q^(-2).
Gaussian translation at r=q^(-kappa) gives BRS4.4.

The independent bounded reservoir G is the key: its same value
persists over the path. Since tL>B0+1 on the buffer, both tagged
laws of X0+tG have a uniform density lower bound on B1, even when
X0 has singular conditional laws. Gaussian convolution retains
a lower bound on a smaller ball. The binary risk is at least
half the minimum of its two density arguments and is Lipschitz
in their sum norm. The actual noisy overlap follows.

## 4. The necessary net source and its exact limit

Choose the velocity and fixed-channel count cutoffs only AFTER the
uniform overlap constant is fixed. Both cutoffs remain independent
of alpha and q. Comparing that lower risk with BRS3.3 at
s=kappa log q gives D>=c alpha log q-C alpha under the stated
alpha log q restriction. The lower bound concerns the POSITIVE
variation of the NET drift, so even cancellation between allowed
removals and reset additions has already been admitted.

The result excludes an O(alpha)-source realization of this particular
bounded-moment mixing comparison. It does not bound the original
coefficient-revelation current or prove an original-law energy
lower bound. Selecting only inward reset proposals changes the
full receiving compensator and loses the proved overlap premise.
No such selection is treated as though BRS4 still applied.
