# Adversarial audit of the single-kernel singular hitting-time composition

Date: 2026-10-29. Reviewer: /root/binary_current.
Status: **NO_GAP_FOUND in SHT's actual-law single-curve conclusion.**
This is a scoped composition audit; the source's explicit exclusion of
an independent-pair or classical Holder conclusion is essential.

Candidate read completely:
`root_stable_singular_hitting_time.md`,
`02030a9e2c5e1eeaa7c97be22e67663623513bd3`.
The preceding composition was read fully; this frozen revision explicitly
adds the prehit cadlag agreement, predictable-hit no-jump argument, and
all-horizon diagonal. Those additions were separately checked below.

The complete RCG, SEC and corrected HME sources were also read:

- `coupling_reciprocal_clock_generator.md`,
  `eb05e2790378d92ae58269a5194d84d2825a52e3`;
- `trace_smooth_shell_endpoint_cone_carrier.md`,
  `368f441dc47a034c7d94047e6997b9e4fa907087`;
- `root_mobius_shell_equivalence.md`,
  `ac020a10563ad91c381e9dd4d28de9ecc72fdbb2`.

HME's independent audit
`coupling_audit_mobius_shell_equivalence.md`,
`5db9b548acc6de5655a73bd2cde68848bec4abff`, was read completely.
The SEC and RCG specialist audits listed by SHT remain the independent
checks of those individual construction modules. Here the delicate
composition, product start, continuation, and first-hit claims were
reconstructed directly.

## Initial product data and the common terminal carrier

The reciprocal process is started at clock s0=X0 with its new position
Y_s0=0 and velocity R_s0=1/V0. This exactly describes an original
physical phase start at time zero with the prescribed independent
smooth densities for X0 and V0. Randomizing the reciprocal STARTING
CLOCK is not the same as randomizing physical initial time.

SEC's carrier A_H is common to all earlier deterministic starts, so
mixing over this product start preserves its probability-one endpoint
property. No start-dependent null set is being united over an
uncountable family. The uniform positive cone-survival estimate holds
because the initial reciprocal velocities stay a fixed distance from
the boundary and every available clock duration is at most H.

Corrected HME changes the compensator with the predictable pre-exit
indicator that INCLUDES the exit jump. Its likelihood has conditional
mean one given the initial variables, so it preserves the independent
physical product law. Strict positive likelihood gives equivalence on
the whole fixed clock horizon, preserving both the common carrier and
positive survival probability. Its L2 estimate also pays the stated
uniform survival lower bound after the first shell is small enough.

Nonatomicity is separately justified: PTC applies under the original
even reciprocal law at each deterministic age at least H/2. Thus for
each fixed real number y the endpoint event Y_H=y has probability
zero under every component, then under their mixture, then under the
equivalent changed law. Restricting to survival cannot introduce an
atom. This is stronger than merely observing a Lebesgue-null carrier.

## The inverse clock retains the genuine first hit and exit mark

Before reciprocal cone exit, Y is continuous and strictly increasing,
with derivative bounded between two fixed positive numbers. Its inverse
therefore gives the original position X and physical time change. The
actual reciprocal exit jump is transformed as a receiving velocity;
it is not discarded when the new clock stops. Landing exactly at R=0
has probability zero by the absolutely continuous jump compensator.

For compact original velocity tests, composition with 1/r causes no
unpaid singularity at r=0: the compactly supported test is identically
zero at sufficiently large |1/r| and extends by zero near r=0. The
stopped smooth-test identities can therefore retain the full exit tail.

RCG's transformed mark formula and HME's retained PV drift give exactly
the Borel physical row v^3 aM, with original increment evenness. On the
survival event, physical X starts below H and increases strictly up to
the clock level H. Its elapsed physical time is Y_H. Consequently it
is its FIRST hit, lying in the stated fixed positive time interval;
this assertion does not depend on post-hit continuation.

## The global row and the preliminary stable limit

SHT4 uses the same mark expression at w and -w, so literal evenness is
preserved. Each transformed argument occupies at most one smooth shell;
their average has amplitude at most one. The smooth positive bounded
factor g supplies fixed global lower and upper constants, and the row
equals the exact inverse-clock row on the live cone.

On the compact support of chi, a sufficiently fine transformed shell
has |w| comparable to M_j^-1 uniformly in the base velocity. Original
evenness permits a centered second-difference estimate, giving the
summable Cauchy tail sum M_j^-1 on every smooth compact test. Thus the
generator is continuous away from the countable spatial clock-reset
planes, even though those planes may be dense. Uniform generator-tail
convergence is the reason dense clock resets cause no hidden remainder.

The mark-cutoff k_n retains a positive additive Cauchy baseline and adds
only finitely many proposals on every finite physical interval. This
constructs measurable conservative continuations from every exit state
without requiring phase continuity. Their generator error is uniformly
O(delta_n) on compact smooth tests. Pasting the EXACT prefix before the
continuation therefore gives an approximate martingale problem for the
same global k, not a claim that the pasted laws already use k everywhere.

Original stable tightness and the retained relaxed controls identify a
preliminary limiting stable law before k is identified. Under that law,
PTC implies zero occupation of V=0. For an absolutely continuous path
X'=V, the derivative vanishes at almost every time in a fixed level
set {X=c}. Hence every clock-reset plane has zero occupation, and so
does their countable union. This pays the discontinuity set needed for
dominated convergence of the integrated generator. No spatial density
or arbitrary Borel-coefficient stability theorem is assumed.

The martingale identities are tested only in the natural physical
past (and, for preliminary control identification, the adapted control
past). The future survival flag and carried prefix are not disclosed
at time zero. Their bookkeeping role does not invalidate this argument.

## Carrying the prefix avoids a discontinuous hitting-time limit

The joint law of the stopped position prefix, its terminal time and
its survival flag is fixed for all approximations. In a joint Skorokhod
representation, continuous position paths converge uniformly and those
auxiliary coordinates keep their fixed distribution. The nonnegative
bounded distance integrated from zero to the carried terminal time is
zero before passage and remains zero. Continuity then gives equality
of the full and carried position paths throughout that interval.

On the retained survival event the carried position is strictly below
H before its terminal time and equals H there. Equality of prefixes
therefore identifies the limiting first hit with that SAME random
time, regardless of the behavior of a general hitting-time functional
under weak convergence. Its fixed singular nonatomic submeasure is
dominated by the full hitting-time distribution.

For completeness, equality of the continuous prefixes and X'=V implies
equality of their velocity derivatives almost everywhere before the
hit; cadlag paths then give velocity equality at every strictly prehit
time. The level-hit time of a continuous path starting below H is
predictable (announce it by levels increasing to H). A jump measure
with a dt compensator has no jump at such a predictable time. Thus the
uniformly positive prehit cone also supplies the claimed transverse
crossing at the hit itself, without revealing the future survival flag.

SHT5 first constructs a conservative law on a fixed physical horizon
exceeding the hit window and then explicitly uses the same k_n laws and
fixed prefix on increasing horizons with a diagonal tightness subsequence.
All generator and prefix arguments above are local to a finite horizon
and pass unchanged, giving the asserted law on all nonnegative times.

## Exact scope

The conclusion is an actual full-stable SINGLE Borel state kernel with
a smooth independent product INITIAL law and a singular component in
the first hit of one fixed spatial line. The line is not a second
independent stable population. The product initial law is not silently
identified with FSR's tagged random receiver source. No immutable
spatial partition, sharp nearbinary classical martingale family, or
classical Holder failure is supplied. These exclusions in SHT7 are
mathematically necessary and are respected by the construction.
