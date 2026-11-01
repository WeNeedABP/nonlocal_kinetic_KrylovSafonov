# Independent audit of pathwise resolvent averaging

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Candidate: `root_pathwise_resolvent_oscillation.md`, Git blob
`06907a8bb2fccada9904e61ffdec97636470e67a`.
Verdict: **NO_GAP_FOUND** in RPO1--5 under the exact RTA hypotheses.

The earlier RTA second-difference estimate is indeed an L2(dt dP)
estimate before final temporal integration. Minkowski in w and the
actual stable upper row give RPO3 in that stronger norm. Integrating
the drift over the fixed strip then costs only its square-root length.
No expectation cancellation was needed in those drift estimates.

For the martingale, the first difference of F A has L2(dt dP) norm
bounded by both C D and C |w| D(1+L), using the translated unconditional
velocity-projection trace and the exact global-time bounds on A,A'.
Squaring before integrating the mark compensator gives
`E<N> <= C D^2 integral min(1,L^2|w|^2)|w|^(-d-sigma)dw`
`=C D^2 L^sigma`. The equality between expected optional and predictable
brackets and the square-integrable martingale isometry justify RPO5--6.
There is no continuous bracket, no large-jump second-moment assumption,
and no conditional independence claim: the tested jump differences are
bounded for large marks and Lipschitz for small marks.

The localized identity passes in L2. Stopped brackets are bounded by
the integrable global bracket and converge by dominated convergence;
drifts converge by their L2(dt dP) domination; bounded test boundary
values vanish as the localization exits disappear. The exact temporal
endpoints are zero because F has compact time support.

At the balanced scale L^sigma=mu>=1, the new martingale cost
D L^(sigma/2) is no larger than the already paid D mu drift cost.
Thus the exponent is unchanged. Density in deterministic L2 time is
valid using the elementary bounded-amplitude integral estimate.

The fixed-random-label bound follows from Hilbert adjoint duality,
including future-dependent G and choices of G depending on frequency.
The Doob-color observation is an ordinary tower identity at each t.
The operator-norm versus Hilbert--Schmidt distinction is material and
correctly stated: an m-valued label yields at most a sqrt(m) loss by
summing normalized indicators. An arbitrary infinite-label conditional
L2 Fourier bound does not follow from this abstract adjoint alone.

No current entropy estimate, conditional density, raw information
stability, or resolution of the original Hölder target is included
in this audit.
