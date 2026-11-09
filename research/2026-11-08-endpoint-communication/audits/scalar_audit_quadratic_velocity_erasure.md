# Independent audit of critical-tail quadratic velocity erasure

Date: 2026-11-09 UTC. Reviewer: `/root/scalar_endpoint`.

Reviewed candidate:
`notes/quadratic_velocity_erasure_and_critical_tail.md`,
frozen Git blob `ae6486a799a14bd0bbc48131d3a8719e0e87e778`.

Result: **NO_GAP_FOUND in the stated auxiliary scope.**
There is no upper bound on the original spatial current and no
resolution of the unrestricted target.

## Independence and exact inputs

The reviewer authored BVS, the weaker sub-sigma predecessor, and
checked the author's proposed Hellinger improvement and archival
provenance before the candidate was frozen. This is a fresh
line-by-line reconstruction of the complete frozen argument; it is
not blind independence from its component discussion.

I read the full QVE candidate, the exact STP source and its temporal
faces, and the complete archived OLU statement. I reread RTC section
4 and its original/cohort decoder estimates. The QVE note correctly
distinguishes its uniform positive-copy information estimate from
RTC's already available square-root native spatial-decoder error.

## 1. Conditional binary algebra

At a fixed observed X with both conditional tag masses positive,
the posterior displacement from pi_1 is

\[
 b(y)-\pi_1=\pi_0\pi_1[Q_1(y)-Q_0(y)]/
                                  [\pi_0Q_0(y)+\pi_1Q_1(y)] .
\]

Its squared expectation is exactly QVE3. Factoring
\(Q_1-Q_0=(\sqrt{Q_1}-\sqrt{Q_0})(\sqrt{Q_1}+\sqrt{Q_0})\)
and bounding the denominator below by
\(\min(\pi_0,\pi_1)(Q_0+Q_1)\) gives the first constant in QVE4:
\(\pi_0^2\pi_1^2/\min(\pi_0,\pi_1)
=\pi_0\pi_1\max(\pi_0,\pi_1)\).
The degenerate conditional tag cases contribute zero.

The Student square root has an integrable squared gradient.
The \(L^2\) translation estimate and the universal Hellinger bound
two prove QVE5, with the stated \(H^{-2}\) scale. Pointwise
Cauchy--Schwarz proves mixture convexity using the conditional
product coupling of the two velocity laws. The truncated triangle
inequality is valid also when either displacement exceeds H.
After multiplication by \(\pi_0\pi_1\), each conditional colored
expectation is bounded by its original tag weight. This proves
QVE2, including arbitrary measurable centers and singular X laws.

No conditional moment or independence of copied X and copied V
has entered the proof. In particular the actual joint kinetic-copy
correlation is not factorized.

## 2. The weak-critical tail

I reconstructed QVE6 directly with the actual compensated jump
measure. For a threshold larger than the initial velocity support,
the expected number of marks outside a fixed fraction of that
threshold is \(O(Tu^{-\sigma})\). The compensated retained small-jump
martingale has predictable bracket \(O(Tu^{2-\sigma})\), so its
maximal \(L^2\) bound has the same \(O(Tu^{-\sigma})\) probability.
On the event with no large mark, it accounts for every velocity
increment. The even finite-annulus compensator is zero; the
small-jump limit is taken in \(L^2\). Large-jump absolute first
moments are not used, which matters when \(\sigma\leq1\).

The fixed reflected copy has the required stable marginal tail.
The union bound gives QVE7 without altering its joint observation
law. The layer-cake identity in QVE8 is exact, with the integral
from zero to one costing \(O(H^{-2})\) and the rest bounded by
\(CH^{-\sigma}/(2-\sigma)\). Since sigma is fixed below two,
this proves QVE9 uniformly over the complete structural row class.
It is an information estimate, not a colored total-variation
bound; the candidate correctly makes that distinction.

## 3. Currents and faces

The exact same-law derivative is

\[
 D[r_X-r_H]=T_q^H+W_H-W_X.
\]

Since \(D r_X=-W_X\) and \(D r_H=-T_q^H-W_H\), the logarithmic
identity in QVE10 has precisely the stated signs. The absolute
\(T_q^H\) estimate is BVS7: apply the full even row to the bounded
binary perspective test, with its vertical Hessian controlled by
\(H^{-2}\), and integrate
\(\min(1,|w|^2/H^2)\nu(dw)\). It includes both the full actual
incoming-history row and the reference-copy subtraction.

For \(Dw=0\), the divergence formula has the physical initial and
terminal faces and both copy faces. The resulting face terms are
bounded by QVE9 or by QVE9 divided by eta. On a characteristic
strip the two fixed-total-time sides have zero directed flux and
the fine/coarse endpoints retain their actual different physical
times. Therefore QVE11 controls only the signed integrated
difference, uniformly in the fine copy floor. It provides no
absolute-current or positive-part estimate.

The existence and output-cutoff removal for the actual spatial
current are inherited under BVS/CST's compact initial law and
local observed velocity moment assumptions. QVE does not enlarge
those realization hypotheses.

## 4. Native parameter choice

The actual native jump budget gives QVE12 through the literal
receiver predictor, as in STP19. Adding the conditional information
loss gives QVE13. With \(H^\sigma=\alpha^{-1/2}\), both terms are
\(O(\sqrt{\alpha})\); division by \(\eta=\alpha^\theta\) vanishes
for every \(0<\theta<1/2\). The law and H are fixed at each alpha
before choosing the fine copy floor. The direct structural TSC
margin, rather than a potentially growing likelihood bound,
supplies the needed uniform native estimates on SCS laws.

RTC16 already gives \(C[R^\sigma\alpha+R^{-\sigma}]\) for the
ordinary raw TSC spatial decoder. Its optimization has the same
square-root rate. OLU's earlier result has a different capped
source-count argument and fixed-spatial-noise rate. The candidate
credits these correctly in substance. The new estimate is the
uniform positive-copy quadratic erasure and the improved exact
signed-current comparison.

## Remaining obligation

QVE transfers STP's necessary logarithmic pressure to the same
original spatial current with a vanishing error. It does not bound
that pressure from above, prove communication, or supply a common
semigroup for conditioned relaxed rows. Those distinctions are
retained throughout the frozen candidate.

