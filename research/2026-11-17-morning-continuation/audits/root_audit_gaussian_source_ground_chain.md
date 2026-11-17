# Independent audit of the rebuilt Gaussian source and ground chain

Date: 2026-11-17 UTC. Reviewer: `/root`.
Source: `notes/joint_current_gaussian_source_ground_and_native_moment_chain.md`,
GSN27 version 1, Git blob `52f55be84a1069fdd195627714488a30d665ca57`.

**Verdict: NO_GAP_FOUND at the stated forward-law, native-source,
martingale-reward, and moment scope.** The whole candidate was read and
the Gaussian calculations reconstructed. NLA v2 Sections 1--4 and the
complete FPC source ledger were reread at the precise changed interfaces.
This verdict does not assert the classical adjoint or affine-current
conclusions explicitly withheld by the candidate.

The Gaussian receiver is chosen BEFORE the actual first source. The
product of two Gaussian values is bounded by a constant times
`exp(-a|w|^2/2)`, so the displayed even source fits the original lower
row after one structural amplitude choice. Its first-event compensator
contains the incoming hazard and keeps the full receiving value. The
compact-sender lower rate and bounded original total rate reproduce
FPC's per-color source lower bound. The true gate, discarded first
event, source-time record, and normalization are retained.

The Gaussian paired second difference gives a uniform LOWER bound on
`H_g=L_qg/g`, not a two-sided bound. For each fixed original initial
velocity, the forward likelihood is a bounded local martingale on a
finite horizon. Its potential integral is finite on each actual cadlag
path because the potential is uniformly bounded on velocity compacts.
Mixing the original product receiver against its initial `g/a_*` tilt
gives exactly the new `eta` receiver and prefix likelihood GSN12. The
marked product channel consequently has the exact constant reset rate
under THIS transformed law. The small canonical drift and unbounded
large-mark rate remain present.

At the critical exponent, `g W_a` is constant. The receiving exponential
therefore cancels before the large-mark integral, making GSN13 legal.
Retaining the endpoint `g` in the stopped likelihood gives GSN14 at
every bounded stopping time, including actual exit overshoots. Exit
localization then gives the maximal tail and each strictly subcritical
maximal exponential moment. No critical maximal exponential moment or
larger endpoint exponent is claimed.

For the stronger occupation estimate, the small paired negative part
is bounded below by `-C g`; the far outgoing losses have the same
bound, while receivers in one fixed ball contribute
`c<v>^(-D-sigma)`. Thus `L_qg>=c<v>^(-D-sigma)-Cg`. In the reciprocal
generator, the intervening positive `exp(a|v|^2)` term is absorbed by
the negative `exp(2a|v|^2)<v>^(-D-sigma)` term outside a compact set.
Stopped Dynkin and nonnegativity of the actual endpoint give the
uniform linear-time occupation bound. The initial eta moment is finite.
The full quadratic jump-rate and full velocity-drift estimates follow
from the stated Gaussian convolution split; their integrability uses
the stronger occupation estimate, rather than the endpoint estimate
at exponent `2a`, which is unavailable. In particular the stated
integrated drift moments of order less than two are justified.

The bounded-test estimate uses `g L_Q F=L_q(gF)-F L_qg` before taking
expectation. Original evenness bounds both original generators by
the full bounded second-derivative test norm. The endpoint likelihood
then cancels the remaining reciprocal g. There is no uniform
pointwise natural-generator claim hidden in this argument.

The conditional-moment comparison is done on each TRUE birth record
and against its same spatial anchor. Exponential path tails control
the displacement-weighted numerator. The positive denominator is
bounded using the same record and one fixed displacement ball. Both
are mixed against the same finite birth measure BEFORE division.
Their ratio is `C epsilon^(-beta)` for a conditional exponential
moment, and integration of the resulting truncated Gaussian tail
gives logarithmic conditional polynomial moments. This needs no
compact birth-position hypothesis and does not reveal a new record
to the observation.

NLA's counted folded calculation requires a bounded ORIGINAL source
intensity, the actual receiving value, and its sharp gray overshoot.
Those facts remain true for the new source. The receiving decoder
inequality uses `eta<=C r`; its incoming factor g is paid by the
undiscarded endpoint likelihood. The full post-gray contribution is
controlled by NLA's counted gray probability and the bounded prefix
density. This verifies the linear native fidelity for the new decoder
under its own new law. It does not import a Student-law posterior.

The bounded future reward is rebuilt on the same common Gaussian
Markov family. Its Doob martingale and counted error follow from the
new fidelity and the deterministic reset compensator; a future
increment of the count is used only through its conditional mean.
The actual receiving trace and all physical jump squares are kept.
An arbitrary Borel representative is not identified at exceptional
receivers. The note correctly leaves global classical regularity
open because the Gaussian log derivatives and rates do not satisfy
NLA4's bounded-flow premises.

Finally, the logarithmic pressure improvement is algebraic and is
properly separated from the physical force payment. For constant
original q, the displayed drift-squared / jump-bracket ratio grows
like `exp(a|v|^2)<v>^(-D-sigma)`. The old uniform sector proof cannot
be copied. Neither the stronger occupation bound nor the forward
source reconstruction alone resolves the complete affine current,
the zero-noise face, or the unrestricted Holder target.

GLG27 independently supplies the reciprocal change for ANY actual
conservative natural law at the same Gaussian ground; it is a
separate result, and is not needed to justify the forward GSN chain.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
