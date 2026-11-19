# Root review of PSD32

Date: 19 November 2026 UTC. Reviewer: `/root`.
Source: `../notes/alternative_posterior_source_selector_exact_dual.md`,
Git blob `8599bc4a6f86d340695f19c5cda88bb15166295b`.
Verdict: **NO_GAP_FOUND in the frozen-prior dual and source interface.**
This is not a feedback-law existence proof or a native-history estimate.

The reviewer read the full source and independently checked its
identities, including all factors of two in the paired convention.

Holding the current optimal squared-loss decision fixed, a phase jump
with its sending label held fixed contributes `Delta H-2F Delta G`.
Conditional expectation and increment evenness therefore give PSD3.
The true change of a live label remains separate; substituting the
new row for the original PDE row in its material tangent would be
incorrect, and the source explicitly forbids it.

Off a=0, the parametrization
`q=q_*+2 r sign(a) theta` gives source cost `r integral |a| theta`
and gain `r integral sign(a)c theta`. Channels of nonpositive benefit
need not be purchased. The scalar threshold inequality yields PSD7;
sorting by benefit per cost and filling a threshold atom by an
intermediate row proves equality without a finite mark assumption.
At a=0 the exact free gain is `r integral |c|/2`. The multiplier
formula has the correct sign on both a>0 and a<0. Integrability and
the zero-budget limiting multiplier are stated explicitly.

For a pointwise source constraint the same threshold must be chosen
state by state, whereas an averaged constraint is a different assertion.
The source identity PSD11 follows by adding the literal excess
generator. The stated reserve allocation leaves the advertised
remaining fraction intact. A single physical row on an age rectangle
must optimize its integrated action, rather than changing independently
with the auxiliary age; this requirement is correctly retained.

For a constant common row, integrating the paired action gives exactly
the nonnegative output squared-increment energy PSD13. Thus the stated
repair of the frozen small-curvature example is a valid frozen cost
comparison. It is not a transfer of that example's future source law.
The proportional conflict example correctly has benefit per source
cost 1/epsilon until its useful channels are exhausted.

No uniform positive native gain follows from this dual alone. The
remaining obligations are the actual full-time relation between a and
c, the complete live correction, and a common self-consistent law.
