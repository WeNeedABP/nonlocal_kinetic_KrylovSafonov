# Independent audit of the full-stable singular hitting-time construction

Date: 2026-10-29. Reviewer: `/root/coupling`.
Verdict: **NO_GAP_FOUND at the precise single-curve hitting-time scope.**
The unrestricted classical Holder target is not resolved by this result.

## SHA1. Exact candidate and dependencies

Complete candidate read and reconstructed:
`root_stable_singular_hitting_time.md`,
`02030a9e2c5e1eeaa7c97be22e67663623513bd3` (SHT).
This final version explicitly pays prehit velocity agreement, the absence
of a jump at the predictable level hit, and an all-horizon conservative
continuation. Those clarifications do not alter its kernel construction.

The exact supporting interfaces were read in this research window:

* SEC, `trace_smooth_shell_endpoint_cone_carrier.md`,
  `368f441dc47a034c7d94047e6997b9e4fa907087`; independent audit
  `coupling_audit_smooth_shell_endpoint_carrier.md`,
  `f7112a112e5ebadda75593744510d6aec81b0f14`.
* RCG, `coupling_reciprocal_clock_generator.md`,
  `eb05e2790378d92ae58269a5194d84d2825a52e3`; independent audit
  `trace_audit_reciprocal_clock_generator.md`,
  `e8948da6ba2fcab9999a90da7067d5244d3cf29e`.
* HME, `root_mobius_shell_equivalence.md`,
  `ac020a10563ad91c381e9dd4d28de9ecc72fdbb2`; independent audit
  `coupling_audit_mobius_shell_equivalence.md`,
  `5db9b548acc6de5655a73bd2cde68848bec4abff`.
* PTC, `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
* The controlled-law compactness section OLU3 in
  `binary_original_law_spatial_tag_upgrade.md`,
  `dff516979027fa63cb85d0d789f7e5fd17514f06`, reread directly for this
  audit. Its underlying MRP source was also read in full:
  `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  `24bf43568433987c8b6f000bae1ca60d227d8b25`.

## SHA2. Common carrier, initial product, and the retained exit jump

SEC supplies one Borel null carrier for every earlier start and every
initial phase point, not merely a different carrier for each point.
Its well-posed measurable law family therefore permits SHT's mixture
over the random initial spatial clock. The old physical time is zero
at that start. The resulting original phase law is exactly the
specified independent smooth compact product.

The cone-survival estimate is uniform on the compact reciprocal
initial interval. HME's conditional likelihood has expectation one
given the initial data, so it preserves that full product law. Its
uniform L2 estimate gives the stated total-variation bound and hence
the mass lower bound 1/4 after increasing the first shell frequency.
Strict equivalence, rather than a weak limiting argument, preserves
the common terminal null carrier. Original PTC at age at least H/2
gives no atom at each fixed terminal value before the change of law;
mixture, equivalence, and restriction preserve this non-atomicity.

The reciprocal clock is strictly increasing until its cone exit or
the terminal clock H. Including the actual exit jump is essential:
RCG then supplies all receiving marks of the original even row. A
jump to reciprocal velocity exactly zero has zero compensator mass;
a continuous cone exit has positive reciprocal velocity at its
boundary. Thus the retained post-jump physical velocity is finite
almost surely. HME's paid PV drift is precisely the drift required
by RCG. There is no omitted compensating drift at this interface.

## SHA3. Global even row and its continuity set

On the live cone, the formula in SHT4 is the inverse of the
Mobius-balanced row in SHT3: the two terms are the raw mark and its
original reflected mark. It is therefore literally increment-even.
Each transformed argument belongs to at most one geometric shell,
so the average has amplitude at most one, giving uniform positive
global bounds after the smooth bounded factor g is introduced.

The smooth cutoff is supported strictly inside a positive velocity
interval. It removes all divisions by zero at v=0; the reciprocal
poles in a receiving mark have the stated zero extension because
their transformed arguments escape every shell. Fine transformed
shells have original mark size comparable to M_j^(-1), uniformly
on the cutoff support. Even second differences therefore bound
their smooth-test generator tail by C sum M_j^(-1). This summable
uniform tail proves continuity of the full generator wherever all
finite sawtooth heads are continuous. The exceptional set is exactly
the countable family of spatial reset planes, not an uncontrolled
state-dependent exceptional set.

## SHA4. Existence for one state kernel, without an assumed selection

The small-mark approximants retain a positive additive Cauchy
baseline and add only a finite-rate Borel proposal mechanism. This
gives a measurable conservative law from every state and time by
explicit interlacing. Symmetry of each proposal density preserves
zero symmetric-truncation drift. No regularity or general measurable
Markov-selection theorem is being assumed at this construction step.

After the exact stopped prefix, each approximating full law has an
adapted row equal to the final k before the stop and k_n afterwards.
Its discrepancy from the desired smooth-test generator is at most
C_f delta_n uniformly, including states after a possible reentry.
This is why the construction can ultimately identify a single state
kernel; arbitrary additive post-exit pasting alone would not suffice.

Stable compact-containment and stopping-time increment bounds give
joint path/control tightness. The weak-star control-space argument
in OLU3/MRP first identifies the limit as an actual predictable
stable law with the same bounds and no continuous velocity
covariance. It does not yet identify its state row, so it does not
argue circularly when invoking PTC. PTC gives zero time occupation
of V=0. For each fixed spatial level c, absolute continuity of X
and X'=V imply V=0 at almost every time in its level set. Therefore
every exceptional reset plane has zero occupation, simultaneously
by countability.

Now boundedness and continuity of A f away from those planes pass
the integrated generator under Skorokhod convergence. The uniform
C_f delta_n error disappears. Bounded continuous past cylinder
tests give martingality in the natural physical filtration, and a
countable smooth core identifies precisely the single Borel k.
The same approximants exist on all horizons; the stated diagonal
compactness passage gives one conservative global law. There is no
hidden horizon-dependent change of coefficient or initial product.

## SHA5. The singular component survives the limit exactly

The stopped prefix, its terminal time, and its survival flag have
the same joint law for every approximation. They can be retained
as auxiliary coordinates for compactness while remaining excluded
from the past tests used for the physical martingale problem.
Thus no future-dependent enlargement of the physical filtration
is used to claim an unchanged compensator.

Agreement of full and carried continuous position paths through
the carried stop is closed under their uniform convergence and
convergence of the stop. On the carried survival event, this gives
the same strict inequality X_t<H at every earlier time and equality
at the carried stop. Hence the limiting first hit is that exact
carried time. No general continuity of hitting-time functionals is
needed, and no null carrier is passed through weak convergence.

Position agreement gives equality of the velocity derivatives
almost everywhere before the stop; cadlag versions agree at all
strictly earlier times. The first hit of a level by a continuous
adapted position is predictable, announced by lower levels. The
velocity jump compensator is absolutely continuous in physical
time, so there is no jump at that predictable time. Checking marks
larger than 1/l and taking a countable union pays this assertion
for all nonzero jumps. The positive prehit cone, including its
positive left limit at the hit, is therefore retained.

Consequently the fixed measure Q(Y_H in du,E), already positive,
singular, and nonatomic before compactness, is a submeasure of the
final hitting-time law. This proves the exact SHT1 conclusion.

## SHA6. Scope retained

The result concerns one actual full-stable law and a fixed spatial
line, from an independent phase-product initial density. It does
not construct a second independent actual population, an immutable
spatial tag, a vanishing-energy sharp field, or a classical solution
violating the authoritative estimate. Product initial data alone
are not the exact random first-receiver cohort with retained tag
history. These distinctions are explicit and mathematically
necessary; the audit does not promote the trace obstruction into
a counterexample to the unrestricted Holder target.
