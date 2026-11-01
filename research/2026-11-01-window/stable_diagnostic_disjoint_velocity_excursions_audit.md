# Independent audit of disjoint stable velocity excursions

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_disjoint_velocity_excursions.md`.
Verdict: NO_GAP_FOUND for DSE1--5 with their exact characteristic
assumptions. This gives a same-law zero-speed payment for SPC.

## Post-stopping-time estimate

After any actual bounded stopping time, split jumps at r/8. The
conditional expected number of larger jumps is at most C delta r^-sigma
by the upper compensator bound. The smaller compensated jump sum is
square integrable, with conditional bracket trace at most
C delta r^(2-sigma). Conditional Doob inequality gives the asserted
maximal probability. Evenness cancels the annular change of truncation,
and zero canonical drift/no continuous martingale remove other terms.
Large jumps need only their finite count, not a first moment. Therefore
the estimate holds for the actual postjump future with arbitrary
predictable row dependence, without selecting a new Markov law.

## Global disjointness and the order of conditioning

A selected jump from the epsilon-ball and an annulus r<=|w|<2r,
r>=4epsilon, lands at least 3r/4 from its center. On the successful
event it stays at least r/2>=2epsilon away for c0 r^sigma. Its left
limits satisfy the same bound. Thus no later selected source time,
at any of the retained scales, can lie in that interval. Disjoint
annuli ensure that one jump cannot count at two scales. Half-open
intervals handle endpoint coincidences without changing lengths.

The finite number of retained annuli has finite expected count, so
enumeration by stopping times and summation cause no integrability
problem. The success indicator depends on the future and is never
placed inside compensation. Instead one first conditions on each
actual postjump filtration, obtains success probability at least 1/2,
and only then uses compensation for the predictable source count.
This is the crucial valid order of the two operations.

The lower rate in an annulus is
lambda |S^(d-1)|(1-2^-sigma)r^-sigma/sigma. Multiplying by the
successful duration c0 r^sigma leaves the same positive coefficient
at every scale. Total successful length is bounded by b+eta-a because
all intervals fit in that deterministic future-margin interval. The
chosen J=1+floor(log2(r0/(4epsilon))) has exactly J admissible radii.
This verifies the logarithmic bound and its zero-radius limit.

## Projection and scope

Projection of the upper kernel bound gives the one-dimensional upper
stable bound. Restricting the transverse integral to |w_perp|<=|u|
gives the lower bound for |u|<R_*/sqrt(2). The change between vector
and scalar canonical truncations integrates an odd function on a
symmetric domain; it is absolutely integrable because that correction
is supported in |w|>1 with |u|<=1. Thus it is zero. This checks DSE5
without assuming a projected Markov process.

The theorem directly applies to the actual limiting law whenever its
displayed characteristic bounds hold. No assertion about preservation
of endpoint atomlessness under weak convergence is used. The local
lower floor suffices; a global stable lower tail is unnecessary.
The zero-drift and no-continuous-martingale hypotheses are material
to the proof and are explicitly retained. DSE has no bearing by
itself on arbitrary spacetime graph carriers.
