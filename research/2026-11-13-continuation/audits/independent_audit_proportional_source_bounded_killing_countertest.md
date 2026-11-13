# Independent audit: proportional source and bounded-killing current countertest

Date: 2026-11-13 UTC. Auditor: /root/current_bound.
Candidate: SCK, notes/proportional_source_bounded_killing_current_countertest.md
(the publishing path should follow the author's chosen source-index entry).
Exact audited Git blob: 50cad442adcb060a83a00a09a4b703439b0a8656.
Verdict: **NO_GAP_FOUND in the stated geometric countertest.**
This does not audit a native kinetic counterexample; SCK explicitly does
not provide one.

## 1. Exact densities and domination

The common source measure is dt[delta_0+exp(-|x|)dx], with total mass 3H
and singular part dt delta_0. Integrating an atom along the positive
unit-speed ray gives exp(-2x)1_(0<x<t). Integrating the absolutely
continuous source gives the second term of SCK3. The negative-speed
formula follows by reflection.

I evaluated the stationary envelope directly. For x<0, the absolutely
continuous integral is exp(x)int_0^infinity exp(-3u)du=rho(x)/3.
For x>0, splitting at u=x gives

  exp(-x)(1-exp(-x))+(1/3)exp(-2x)

from the continuous source; adding the atomic-ray density exp(-2x)
leaves exp(-x)+(1/3)exp(-2x). This verifies the envelope and the uniform
upper bound (4/3)rho. The inequality rho(x-epsilon u)>=exp(-u)rho(x)
gives the lower envelope [(1-exp(-3t))/3]rho. Thus each cone measure is
indeed equivalent to the absolutely continuous component on every
positive time buffer, and its failure to dominate m is exactly the
singular line.

## 2. Current, divergence, and actual endpoint measure

The current J_epsilon=(1,epsilon)n_epsilon dt dx has norm measure
sqrt(2)n_epsilon dt dx. The displayed upper domination by
(4sqrt(2)/3)m follows immediately. The two constant directions are
linearly independent and both point forward in time.

The convolution-in-age formula solves
(partial_t+epsilon partial_x)n=mu-2n, with zero initial occupation.
With Div J defined distributionally by minus its pairing against the
gradient of a test, this gives precisely Div J=m-2n dt dx. The right
side is a finite measure on the open strip, so these are normal currents
there. The sign in SCK8 is correct.

The ray construction is also literal: sources at (s,y) have intensity
ds mu(dy), their survival after age u is exp(-2u), and their occupation
at t=s+u has the density just computed. Death intensity is twice the
surviving occupation. Thus the killing measure is exactly 2 times the
time component, and the source coefficient is exactly one. Tests compact
inside the open strip see no exterior time boundary. Retaining the
terminal measure at H, if testing up to H, gives the usual outgoing
endpoint; its omission from an interior test is justified.

For E=(0,H) times {0}, the source mass is H while both current norm
measures vanish, because both have ordinary two-dimensional densities.
Their sum also vanishes on E. This disproves both quantitative lower
domination and qualitative m<<|J| from the isolated SCK1 assumptions.

## 3. Scope is correctly restricted

The prescribed source m is not established as the spatial projection of
one conservative phase population whose velocity transitions produce
both rays and all deaths. Adding a stationary zero-velocity singular
component would introduce an unpaid balance at its resets; SCK explicitly
states this. The fixed-speed rays do not have the target's stable jump
characteristics, and the note constructs neither a native fold profile
nor a common near-bit field.

Consequently the example only parks the proposed implication from
proportional birth, bounded killing, and upper current domination alone.
It does not negate an implication that additionally uses the actual
same-population velocity partition, same-position incoming/outgoing
balance, and full stable or precisely inherited natural dynamics. Those
are retained as genuine missing hypotheses in SCK5. The historical
countertests listed in SCK6 are not re-audited by this note.

No source revision is needed for the proved geometric assertion. The
unrestricted Holder target remains unresolved.
