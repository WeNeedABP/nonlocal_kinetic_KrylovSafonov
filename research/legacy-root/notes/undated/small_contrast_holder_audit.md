# Independent audit of the small-contrast Hölder candidate

CANDIDATE_VERSION: `small_contrast_holder.md`, final frozen Git blob
`4962c5331f142199a498714e2e0ec9a2bd78e2bb`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent written reconstruction
by `/root/proof_route`, requested by root on 2026-10-24. The reviewer
read the complete candidate, reconstructed each step, and discussed
the mechanism with its author while it was being written. In particular
the reviewer suggested direct full-path disintegration and an
alternative nonnegative-test formulation; the final candidate uses
its own signed compact test with a bounded tail source. Two minor
precision repairs requested in review are recorded below. This is a
separate-worker mathematical audit with shared context, not blinded
expert review or formal verification.

VERDICT: **NO_GAP_FOUND in SH1–SH6 at the final frozen version.**

SCOPE: A complete partial Hölder theorem in every dimension for
sufficiently small ellipticity contrast, with unrestricted measurable
base, angular, and radial dependence. The classical domain is exactly
the one stated in SH1: local C1 in time/position and C2 in velocity,
with the indicated derivatives continuous on compact interior sets,
and bounded measurable exterior velocity data. The norms are essential
norms. This audit does not cover arbitrary contrast or enlarge that
classical domain.

## Precision repairs made before the final frozen version

The original SH2.3 paragraph omitted the Fourier normalization constant
of the raw measure \(|w|^{-d-\sigma}dw\). The author inserted
\(c_{d,\sigma}\) in the full reference exponent; all subsequent
estimates already allow dependence on these parameters.

An increasing sequence of block durations whose partial sums are below
\(T_0\) can have total sum equal to \(T_0\). The author changed the
infinite-chain assertion from strict inequality to \(\le T_0\).
The full closed time allowance is strictly above the original initial
time, so the argument needs only this non-strict bound. Neither repair
changes the theorem or the mechanism.

## SH1–SH2: construction and genuine one-block contraction

The normalization \(t'=a_0t, x'=a_0x, v'=v\) divides the collision
coefficient and source by \(a_0\), while retaining transport
\(\partial_{t'}+v'\cdot\nabla_{x'}\). The altered fixed domain
margins depend only on \(a_0\), as permitted. With
\(0<\gamma<\min(1,\sigma)\), both \(d_*\) and \(d_*^\gamma\)
are metrics by the triangle inequality and subadditivity of powers
at most one.

For a fixed microscopic cutoff, the full additive stable baseline
plus finite accepted proposals constructs the two actual processes.
The residual proposal rate is finite for every positive cutoff.
Its accepted predictable density is even and bounded by
\(2\varepsilon\nu\), regardless of the measurable state dependence.
Thus truncation to small residual jumps adds no drift. Counting the
large jumps and applying the maximal second-moment inequality to the
remaining martingale yields SH2.1. Integration of
\(\min(1,C\varepsilon\tau u^{-\sigma})\) gives the claimed
moments for every \(p<\sigma\); no nonexistent first moment is used.

Sharing the baseline preserves the actual dependence of the residual
on that baseline. Independence is unnecessary: the predictable
intensity bounds still apply. The velocity difference uses moment
\(p=\gamma\); the position difference is bounded by
\(\tau\sup|R|\) and uses \(p=\gamma/(1+\sigma)\). Both terms
have the time power \(\tau^{\gamma/\sigma}\), with the weaker
epsilon power \(\varepsilon^{\gamma/[\sigma(1+\sigma)]}\), exactly
as in SH2.2.

The weighted derivative estimate SH2.3 is justified by an actual
Fourier argument, rather than an unsupported comparison of symbols.
The bounded-mark exponent is smooth; its first derivative uses sine
cancellation and is at most linear in frequency, while its derivatives
of order at least two are bounded by finite bounded-mark moments.
Subtracting the finite large-mark exponent leaves the lower bound
\(c|(\xi,\eta)|^\sigma-C\). The characteristic function and all
its derivatives are therefore rapidly decreasing. Fourier inversion
gives a Schwartz bounded-mark density and Schwartz derivatives.
The large-mark endpoint law is compound Poisson with finite
\(d_*^\gamma\) moment, since \(\gamma<\sigma\). Convolution and
the metric triangle inequality give precisely the weighted L1
derivative bound, uniformly for baseline intensity in \([1/2,1]\).

For a bounded small translation, the fundamental theorem of calculus
and this weighted derivative estimate control the weighted density
difference by its Euclidean translation size. The explicit maximal
coupling has residual cost bounded by that weighted difference: couple
the common part identically, and use the metric triangle inequality
on the residual product coupling. Kinetic rescaling gives translation
size at most \(CA^{-1/\sigma}\) and cost scale
\(A^{\gamma/\sigma}r^\gamma\). This verifies SH2.4, including its
decaying factor \(A^{(\gamma-1)/\sigma}\).

Gluing with the two actual/reference couplings proves SH2.5. Since
\(\gamma<1\), first choosing a finite large \(A\), then a positive
sufficiently small \(\varepsilon_*\), makes both contributions at
most one quarter. This choice depends only on \(d,\sigma\), and it
allows two different measurable kernels. The contraction is not an
inference from a bare Wasserstein estimate to total variation; the
shrinking-block argument below is essential.

## Full paths and the limited filtration assertion

For each side, the common-baseline construction supplies a joint law
of its whole actual block path and its free endpoint. Disintegrating
this law with respect to the free endpoint, then using the explicit
reference-endpoint coupling, preserves that entire one-sided joint
law. Consequently the glued actual block path has exactly the correct
marginal law conditional on the block-start history, and the
actual/reference endpoint error estimates remain unchanged.

The finite-cutoff construction is measurable in state, absolute time,
and duration. Path space can be taken as a standard Borel càdlàg space
after rescaling each block to unit duration, so parameterized regular
conditional kernels provide the stated measurable gluing. None of
this asserts that the pair is coadapted within the block. The proof
uses only each marginal's own exit functional, whose stopped
expectation is determined by its full marginal path law. It never
applies optional stopping at the other marginal's exit.

## SH3: stage indicators, time budget, and own-exit localization

The event \(A_n\) includes reaching a stage before checking its
termination conditions. Thus it can include a distance-failure
endpoint. Removing nonnegative terminated branches from the
one-step estimate still gives SH3.1. Planned duration is zero on
distance termination; on all other reached stages with positive
duration, \(r_n<\rho\), so
\(r_n^\sigma\le\rho^{\sigma-\gamma}r_n^\gamma\).
This proves SH3.2, including the final planned but unlaunched duration
on a time-failure branch. Distance failure is bounded by summing
Markov's inequality. Time failure implies that the previous actual
durations plus that final planned duration reach \(T_0\), which
justifies the separate time-failure bound.

For ambient exits, the bounded nonnegative Lyapunov function can be
chosen as one minus a product of smooth spatial and velocity cutoffs.
It is zero on the starting box and at least one at every exit state,
including velocity overshoots. Its transport generator is bounded at
pre-exit bases because those velocities are bounded; its jump
generator is bounded by the stable upper bound and its bounded
Hessian and supremum.

In a launched block, apply Dynkin separately at each marginal's own
exit capped by the fixed block duration. On an ambient-failure event,
the sum of these own-stopped potentials is at least one. On the
complement they are exactly the potentials of the synchronized next
endpoints. This proves SH3.3. Summing over launched blocks telescopes
the potentials. Distance/time termination and the finite-stage
remainder leave nonnegative potentials, which can be dropped.
Both initial potentials are zero. This establishes SH3.4 without a
false per-block exit bound from points arbitrarily near the boundary.

On an infinite nonfailed chain, SH3.1 implies summability of
\(r_n^\gamma\) and hence \(r_n\to0\). The maximal stable estimate
for each full marginal gives SH3.5. Its sum is integrable; since
\(\gamma<1\), summability of the fractional block suprema entails
summability of the velocity suprema themselves. The individual
endpoint convergence stated in SH3 follows. Alternatively, the final
comparison needs only \(r_n\to0\), common physical times, and
uniform continuity on the compact interior cylinder. Both arguments
are valid, and no martingale law at the accumulation time is needed.

## SH4–SH5: essential norms and actual block comparisons

Clipping exterior values at the essential bound changes receiving
velocity sections only on an almost-everywhere exceptional base set;
interior continuity preserves every interior value and derivative.
For \(G=\chi f\), all altered receiving velocities are separated
from the compact comparison base velocities. Therefore the operator
tail error is bounded by \(C\Lambda M\), with no derivatives of the
exterior data. The compact velocity support and interior classical
regularity make \(TG\) and both extremal operators continuous on
the comparison region. The almost-everywhere inequalities thus become
pointwise inequalities with \(H_0=H+C\Lambda M\).

The sign-selected maximizing and minimizing coefficients are even
Borel kernels. Replacing increments below the microscopic cutoff by
the baseline changes each operator by at most
\(C_G\delta^{2-\sigma}\), uniformly on the fixed compact region.
The forward-in-parameter process uses backward physical time and
spatial drift \(-V\); its derivative on \(G\) is
\(-TG+L_kG\). Thus the maximizing process gives the required upper
comparison for the first value and the minimizing process gives the
lower comparison for the second, with the signs in SH5 correct.

On ambient failure the two own-stopped values can have different
physical times, but each has absolute value at most \(M\). Charging
their difference by \(2M\) is valid. On success they are synchronized
next endpoints. Distance and time failures also cost at most \(2M\).
Conditional marginal comparisons and the tower property therefore
give SH5.1. Its duration sum may include a final unlaunched planned
block; this only increases its nonnegative source-error upper bound.

On infinite successful chains the remaining endpoint difference
vanishes; on terminated chains its indicator vanishes. Boundedness
by \(2M\) permits dominated convergence. The constants in the
resulting estimate are independent of \(\delta\). Sending
\(\delta\downarrow0\) after fixing the function removes
\(C_G\), so no individual Hessian norm survives in SH5.2. Reversing
the points and extremal roles gives the absolute difference estimate.

## SH6 and final scope

For the short backward time comparison, use a slightly larger compact
interior region on which SH5.2 has already been obtained. Own-exit
probability is at most \(Ch\) from the same initial-zero Lyapunov
function. Stable maximal moments control velocity differences by
\(h^{\gamma/\sigma}\); integrating velocity controls position
differences by the sum of \(h^{\gamma/(1+\sigma)}\) from initial
transport and \(h^{\gamma/\sigma}\) from noise. These estimates
can be applied to the full extended path and then restricted to
nonexit, or directly to its own-stopped path.

On nonexit the equal-time modulus applies; exits and the source term
are bounded by \(C(M+H)h\). Both one-sided comparisons and the
cutoff limit therefore give the time exponent
\(\alpha=\gamma/(1+\sigma)\). Combining with the equal-time
estimate yields the Euclidean norm bound in SH1, uniformly up to the
open upper time endpoint because all comparisons run backward.

The audit establishes the written small-contrast partial theorem in
the explicit classical domain. It does not establish a uniform
contraction at arbitrary contrast: the residual term in SH2.5 must
still be made small after the reference time factor is chosen.
