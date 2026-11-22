# Independent audit: periodic stripes and contact-only information

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `notes/challenge_contact_source_periodic_stripe_diagnostic.md`,
exact Git blob `5e725280243de5c1231d067dda214b3901bbbec3`.
Review mode: independent mathematical reconstruction by a separate agent.
The complete candidate and its envelope input were read. This is a written
review, not formal verification.

**Verdict: NO_GAP_FOUND in the stated auxiliary counterdiagnostic scope.**
It does not contradict the full-source target or the new envelope theorem.

## Most fragile step reconstructed

In coordinates zeta=v+(b/c)x, q-f=c zeta^2/2+(e x^2/2-f).
The sum of the first convex quadratic and the scalar convex envelope is
a convex minorant. Any barycentric representation has expected quadratic
zeta cost at least c zeta_bar^2/2; an optimal scalar contact representation
attains this cost by keeping zeta identical at every contact. Therefore
S1 is an exact full-phase envelope, not merely a separated-variable guess.
The cancellation in U=q-Gamma makes U independent of v. At a contact x,
the entire actual receiving velocity fibre is consequently contact, so D=0.

At a scalar contact x, the supporting line has slope e x-f'(x).
Testing it at x+L gives f'(x)>=-e L/2; testing at x-L gives
f'(x)<=e L/2. This proves the estimate at every genuine contact.
Choosing adjacent periodic maxima for a barycentric representation gives
quadratic variance theta(1-theta)L^2<=L^2/4 and hence S4 with factor1/8.

For F=-(2/alpha)log G, contact differentiation gives
|F'|<=2 exp(1/2)|G'|/alpha<=exp(1/2)e L/alpha.
The full collision term and exponential birth vanish because the original
fields have no velocity dependence. Similarly, the full receiving envelope
gap vanishes by the exact fibre identity just reconstructed. The logarithm
bound applied to S4 gives S10 with factor exp(1/2)/4.

The transported matrix in S5 has Schur complement q/(1+t^2), as claimed.
Its eigenvalues are positive and uniformly comparable to q on a fixed
compact time interval. Thus all contact source and displacement estimates
have the declared fixed-q, fixed-time scope.

## Failure boundary and actual scope

For H=(1-cos(2 pi x/L))/2, |H'|=pi/L at the stated quarter-period points.
Hence the original height source there is exactly pi|v|/(alpha L), while
the bounded exponential source is of order |v|/L. Taking L=alpha does
give the asserted divergence outside the contact regions.

The source bounds in the theorem being diagnosed are therefore absent
away from contacts. The candidate correctly does not call these fields
admissible normalized classical target solutions. What it excludes is
closure from bounded/complementary exponential fields, own-contact source
and height, and the favorable contact birth/receiving terms ALONE.
Actual original trajectories through noncontact regions, or another
quantitative use of the full original PDE, remain necessary.

No further change to the candidate is requested. A later version would
require a version-matched review; this verdict refers to the exact hash
above.
