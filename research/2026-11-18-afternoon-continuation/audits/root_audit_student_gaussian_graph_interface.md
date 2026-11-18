# Root audit of the SGB30 Student-to-Gaussian graph interface

Date: 2026-11-18. Source: SGB30,
`7bddf8446f0da8f6241d5a385b9bf5856389ba5e`.
**NO_GAP_FOUND in the new change-of-law interface.**

This review assumes the exact NRS reset-Palm and RGL reciprocal-law
statements quoted in SGB, with their listed inherited audits. It checks
the additional initial Gaussian tilt, finite-channel deletion, and
resulting martingale/covariance assertions. It is not a fresh review of
every earlier CWG/NRS/RGL proof or a proof of no segregation.

After RGL, the incoming record has its original law and the conditional
initial velocity density is r(v)=g(v)/Z_1. A nondegenerate centered
Gaussian divided by this positive polynomial Student density is bounded
and strictly positive. Its conditional integral is one for every incoming
record. Tilting at this initial sigma-field preserves all subsequent
martingale identities, changes exactly the initial velocity to that
Gaussian, and preserves each incoming color mass. A bounded reciprocal
likelihood is neither available nor required for equivalence.

For the original jumps of size greater than one, the predictable total
intensity is bounded by Lambda times the finite stable tail. The
stochastic exponential that sets this channel's intensity to zero is
exactly exp(integral rate) times the event of no such jump. It is bounded
on a fixed finite horizon and is a true martingale conditional on the
complete initial record and velocity. Its initial value is one. Thus it
preserves their joint law and removes precisely that channel. The result
is absolutely continuous, not equivalent, to the preceding law.

The original row is even. Therefore all finite annular drift corrections
vanish. After large-jump deletion the retained velocity is a square-
integrable martingale with predictable covariance bounded between the
stated positive multiples of the identity. Its second moments are finite
because the initial law is Gaussian and the retained jump second moment
is bounded. The kinetic identity follows by stochastic Fubini on this
finite square-integrable horizon. Conditional on the initial velocity,
the martingale increment has mean zero, so its cross covariance with the
initial Gaussian vanishes. SGB's conditional covariance identity is
therefore exact.

Every change is on the same actual finite path space. An event of zero
occupation outside the fixed Borel spatial graph remains null under each
absolutely continuous change. Nothing in this reasoning passes that
graph to a weak limit, gives an inverse-likelihood bound, or gives a
uniform prelimit fidelity estimate as a deletion threshold tends to zero.
Those exclusions are correctly explicit in SGB. The actual no-segregation
theorem for arbitrary Borel graphs remains an independent missing step.
