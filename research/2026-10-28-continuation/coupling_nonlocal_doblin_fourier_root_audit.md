# Root reconstruction of nonlocal Fourier contraction

Date: 2026-10-28. Reviewer: `/root`.
Source: `coupling_nonlocal_doblin_fourier.md`, blob
`0f184cb691962419934f90accfa723bed27e1a36`.
VERDICT: NO_GAP_FOUND for the stated consistent Markov velocity family
independent of position. The finite reset idea was also obtained by this
reviewer, so this is a reconstruction rather than an independent-authorship
claim. A separate independent audit is saved by `/root/counter_new`.

The actual maximal estimate uses an even large/small increment split.
No conditional law after suppression is used in it. The proposed receiver
density is a legitimate finite subchannel even when its increment support
includes zero; the stable lower density increases there, and the selected
channel itself has finite mass and finite truncated first moment.

Before the FIRST selected reset, the probability of confinement and no
reset is bounded below by one minus two original-law probabilities: an
exit estimate and the expected selected count. First-jump compensation
then produces a fixed receiver/time minorant. Common Markov continuation
from that receiver is retained literally as a killed transition measure.
It need not have a density. This avoids any compensation error from a
noneven selected receiver channel: the original law was never changed.

The blockwise tube construction has enough margins. The initial error
eta/4, pre-jump fluctuation eta/8 and center displacement eta/8 stay
within the enabled ball. The receiver error eta/8 plus post-jump
fluctuation eta/8 returns the endpoint to the next block's eta/4 ball.
The first-half selected-time integral gives a positive uniform block
probability, and a finite iteration suffices at every stable order.

Each tube submeasure is at most the original law. Multiplying both by
at most one half makes their sum dominated even if they overlap. After
common killed continuation, trimming by terminal-velocity Radon--Nikodym
derivatives gives exactly the same velocity marginal for both portions.
Their central phases differ by pi, and the retained path confinement
pays the complete phase error. The remaining measure is positive, so
its Fourier total variation is at most its mass. This proves the strict
unit-frequency contraction without an endpoint-density premise.

The common transition family yields the complex-kernel composition
identity; position independence is essential in that identity and in
the common continuation. Kinetic scaling gives frequency exponent
sigma/(1+sigma). Scaling V and X by lambda^(1/sigma) gives precisely
lambda^(1/(1+sigma)) in the decay rate. All polynomial Fourier weights
are integrable for positive elapsed time, yielding the stated spatial
derivative bounds. Initial position/velocity/tag mixtures are allowed
because only their modulus-one initial-position factor enters.

Weak convergence of tagged spatial marginals preserves the same Fourier
majorant, and hence spatial smoothness. It does not preserve or assert
the Markov property of the limiting full law. The separate XIH argument
must retain this bound after the LSP finite-channel removal, which is
why its prelimit marked construction matters. No conclusion for arbitrary
position-dependent coefficients follows from NDF.
