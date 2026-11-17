# Independent review of EBD28 v2

Date: 2026-11-17 UTC. Reviewer: `/root`.
Source: `../notes/material_endpoint_bundle_and_uniform_taylor_defect.md`,
Git blob `425147c733c55feb5a38f357770b60d8e8755560`.
Verdict: **NO_GAP_FOUND** in the stated auxiliary counterexample,
external-theorem application and scaling diagnostic. This is not a proof
of the original kinetic estimate or of its negation.

## Correction to the first review

The reviewer initially missed a scope error in the v1 Section 4 sentence:
randomized outgoing velocities gave absolutely continuous fixed-age endpoints,
whereas its deterministic first-order coupling criterion used one fixed outgoing
velocity. At fixed velocity a line source has a translated-line endpoint, which
is not dominated by the displayed measure. Receiving_exit identified this
conflation before this milestone was committed. The exact prior review is
preserved in versions/; its NO_GAP_FOUND verdict did not catch this sentence.

Version 2 separates those constructions and adds an independent age uniformly
in [h,h+h^2] for one fixed u. The line-source map (t,A) to (t+A,uA)
has Jacobian u, giving endpoint density 1/(u h^2); the first-order error
after division by h is at most h |(1,u)| times the finite source mass.
The Gaussian source component stays absolutely continuous. The resulting
defect tends to 2u by the verified external theorem. This repairs the exact
claimed combined example, without supplying a uniform endpoint density bound.
The current verdict is for these corrected v2 bytes.

## Reconstructed geometric example

For the line component, at fixed age a>0 the map (t,u) to
(T,X)=(t+a,au) has Jacobian a. Integrating its density in a gives
EBD3. The interval of possible ages for X>0 is contained in
[X/2,X], so its da/a integral is at most log 2. The Gaussian
two-dimensional component is mapped by nonsingular translations
and has an absolutely continuous descendant. The strictly positive
Lebesgue density in m therefore dominates every positive-age
endpoint and every integrated descendant measure.

The length multiplier is bounded between sqrt(2) and sqrt(5).
Finite source and endpoint masses give a normal integrated current.
Locality of the decomposability bundle on the singular line nevertheless
gives span(1,0), which excludes each outgoing (1,u). Thus every stated
source/descendant assumption holds while endpoint tangency fails.

The full inherited SNC source at blob
`863d8fbc9ef67d17ea20fec401d84488979db066` was read. EBD correctly
retains its bounded acceleration and finite reset activity. Its stronger
source equivalence and actual descendants do not turn it into a
zero-drift full-stable example. Its resting atom is incompatible with
the native velocity anti-concentration premise.

## Primary-source check and exact deduction

The reviewer opened the author PDF of Alberti--Marchese (2016),
including the curve-length definition and Theorem 5.10. That theorem
places the Radon--Nikodym direction of a normal current in the bundle;
it does not identify the direction of a source-sampled curve at its
endpoint. The cited scope distinction is correct.

The reviewer also opened the primary text of Arroyo-Rabasa,
Aussedat and Bouchitte, arXiv:2609.29401v1, and checked its definitions
(4.1)--(4.2), Theorem 4.1(i), and the stated identification with the
decomposability bundle. Its limit is exactly twice the integrated
normal component for an L1 velocity field. This result is an external
dependency; this review does not independently reprove that paper.

For each 1-Lipschitz test, replacing z+h sigma(z) by the actual
endpoint changes the scaled increment by at most epsilon_h. Taking
suprema in both directions proves EBD6 and, using the checked
external theorem, the iff criterion EBD7. Each fixed smooth test has
zero limiting Taylor defect by the integrable bound 2|sigma|;
this does not commute with the supremum. The smoothed absolute-value
witness leaves the two endpoint values and source gradient unchanged,
and its line defect is 2-2h, as claimed.

## Native scaling check and limits

A centered bounded annular mark score has variance proportional to
the mean selected count c. The unconditioned normalized L2 bound is
C/sqrt(c); endpoint conditioning only decreases it. Using this upper
bound to prove an o(r) estimate would require c r^2 to diverge. But
h comparable to c r^sigma tending to zero forces
c r^2=(c r^sigma)r^(2-sigma) to zero for sigma<2. This is a failure
of that particular sufficient bound, not a lower bound on the true
endpoint conditional score.

MAT28's fixed-Borel and total-variation conclusions do not provide
the scale-dependent uniform Taylor estimate. EBD does not use them
as if they did. No target-closing inference is present.

Primary sources:
- <https://pagine.dm.unipi.it/alberti/ricerca/2013-15/alberti%2Bmarchese-LipschitzDifferentiability.pdf>
- <https://arxiv.org/html/2609.29401v1>

The fixed research deadline remains 2026-11-18 04:39:15 UTC.
