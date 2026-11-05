# Independent audit of the shared original observation channel

Date: 2026-10-26. Reviewer: `/root/flatness_all_dimensions`.

CANDIDATE_VERSION: `shared_original_reset_observation_20261026.md`, frozen
Git blob `654fa6062df76f8c2486359953d6faf76ab69f91`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate actual LLM worker with inherited
parent context. The entire candidate, SCI actual-law interface, and FWP
proof were read. Relevant OCG probability and compensation arguments were
read, and the new common-channel, density, coupled-reference transfer,
and terminal-label arguments were independently reconstructed. The
reviewer separately audited the SCT dependency. This is not formal
verification or a fresh-context expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: SOR1--6 under their actual-law, stopped
classical-test, and OCG/FWP initial-geometry hypotheses. The audit checks
the changed geometry interface, not every earlier OCG geometric
calculation anew. It does not certify the missing spatial upper estimate,
uniform positional density or translation regularity, or the target
Holder theorem.

VERDICT: NO_GAP_FOUND at the frozen source.

## Common channel and original marginal generators

The two deleted radius-2e balls occupy at most the fraction 2(4e)^d
of B_(1/2), which is less than one half for e=1/1024 and d>=1.
Thus H is a Borel probability density bounded by 2/|B_(1/2)|. At an
alive source |v_i|<3/4, every receiver is at distance at most 5/4 and
at least 2e from either source. The choice q=kappa_0 |B|/8 gives

    q H<=kappa_0/4<=K_i/4.

Both residual kernels are nonnegative, at least 3K_i/4, and unchanged
for |u-v_i|<=2e. Their finite large-increment parts need not be even.
For a test depending only on coordinate i, adding the common channel
to its individual residual channel restores precisely K_i. This
identity holds even though the common receiving law depends on both
states. For a coordinate-1 test, coordinate-0 added steering jumps
contribute zero. Thus coordinate 1 retains its original marginal test
generator under the actual controlled coupled law.

No conditioning on an entire coordinate path is used in these statements.
The common jump changes both coordinates; it is included in both
marginal generators and both square identities.

## Actual construction and occupation absolute continuity

For each fixed microscopic epsilon, the independent additive noises
restricted to |w|<epsilon supply the exact lambda baseline there.
All individual updates above epsilon have finite proposal intensity;
acceptance probabilities (K_i-j_c)/(Lambda nu) lie in [0,1]. The
independent common clock has finite rate and uses independent input
marks to sample H at the pre-event state. Controls have finite bounded
proposal rates for every fixed l. Interlacing is therefore an explicit
actual construction with the stated predictable channel compensators.

The truncated additive exponent satisfies

    psi_epsilon(eta)>=c lambda |eta|^sigma
                         -C lambda epsilon^(-sigma).

For an elapsed duration h>0, its kinetic exponent is the integral of
psi_epsilon(eta-r xi) over r in [0,h]. The homogeneous full-stable
part is bounded below by a positive h-dependent multiple of
|(xi,eta)|^sigma; the finite tail error adds only an h-dependent
constant. The resulting Fourier characteristic function is integrable.
Thus each additive kinetic endpoint, and the independent additive pair,
have densities at every positive duration. No uniform bound as epsilon
tends to zero is obtained or asserted.

The complete schedules of finite dominating proposals and their
independent INPUT marks may be conditioned upon. Their last proposed
time before a fixed endpoint is strictly earlier than that endpoint
almost surely. The state after that proposal depends only on the
additive past; the remaining positive-duration additive increment is
independent. Mixing yields fixed-time densities for the unrestricted
globally extended continuation, hence occupation absolute continuity.
This applies equally after adding the finite steering proposal clocks.
Restricting to pre-stop occupation preserves absolute continuity.

Conditioning instead on realized accepted marks, receiving velocities,
or only the last accepted proposal would not prove this claim; the
candidate explicitly avoids those conditionings. Freezing at the
common stopping event before the density argument could also create
atoms, so the candidate first continues and then restricts occupation.
It claims no terminal density at a random stopping time.

Consequently SCI's essential-source and exact exterior-value stopped
test argument applies to both marginals of these actual coupled laws.
The common receivers are inside B_(1/2), and separated from both source
velocities, so the new common channel introduces no singular receiving
null-set problem. Other velocity exits retain their actual exit values.

## Residual geometry and the first common event

FWP's good-noise argument uses compensated original increments at
thresholds no larger than e, together with upper bounds on the count
of larger original jumps. The residual kernels coincide with the
original even kernels on |w|<=2e and have smaller large-jump rates.
The large residual part is treated as actual finite uncompensated
jumps. On its no-large-jump event it contributes no path increment;
there is no uncompensated drift secretly inserted into the small part.
Thus the exact small-martingale and tail estimates needed by FWP
remain valid. Independence between the two coordinates or between
stage events is not needed for those union bounds.

Preparation occurs before the common channel is active. During
maintenance the reset clocks, receiving geometry, and deterministic
transport identities are unchanged. Hence the residual law retains
the FWP event of probability at least 11/16 with no exit and spatial
separation below l throughout the fixed observation window.

The rate-q common clock can be supplied independently of the full
residual-law construction. Its first active event sees exactly the
residual law before that event. On the good event any clock ring in
the window succeeds; this gives (11/16)(1-exp(-qH_*)). The common
event itself is not required to satisfy the residual no-large-jump
condition. Its increments exceed 2e, and both are retained as the
actual terminal jumps. Positions are continuous there and U lies
inside B_(1/2), so the successful event remains within the comparison
region after the jump.

## Coupled-reference first-crossing transfer

The SCT first-crossing proof uses a marked original jump space and its
compensator, not a product-coordinate property. Before the first
added tag the joint path is an original joint path killed at its
added hazard. A test Z that is a nonnegative supermartingale for the
joint original generator obeys the same original maximal inequality.
An added first-crossing jump dominated by M times that original joint
jump measure is bounded by M times the expected original first-crossing
count. That count is at most one. These facts reproduce SCT1 exactly.
Conditional mean iteration and stopped square identities use the same
joint generator and retain the same conclusions.

Here the marked original channels are first-only, second-only, and
common. Steering occupies only the first-only channel, where

    j_steer/(K_0-j_c)<=(4/3)j_steer/K_0<=2j_steer/K_0.

It is zero on the other original channels. This is a domination on
the actual joint jump space. For g_0 the joint original square form
equals its marginal Gamma_(K_0), including its common jumps. For
g_1, steering changes neither the test nor its original generator.
All original comparison jumps, including the common observation
or failure exit, are retained by the common stopping convention.

The total added tag cap remains O(1/l); common original observations
are not added tags. The aggregate ratio is still polynomial in 1/l,
with a harmless fixed factor. SCT at l=L^(-a), 0<a<1, therefore yields
actual low gap and energy exp[-L+o(L)]. The high gap is bounded directly
by delta under the actual coupled law.

## Terminal labels and remaining scope

On success both actual post-jump velocities equal U. Therefore the
signed spatial difference equals 1-g_1-g_0 there. Nonnegativity of
the gaps and the unconditional stopped estimates give SOR5.2 directly.
There is no off-path receiving-value replacement and no associated
square-root energy loss. The physical-time/receiving-velocity marginal
is bounded by the observation compensator q H; this does not imply
a bound on positional densities or on the time law conditioned on
the entire successful spatial record.

The small-jump replacement parameter is selected after l to pay a
prescribed classical consistency allowance. All constants used for
success, ratios, and transfer are uniform in that parameter. No
rough limiting stochastic process is invoked.

Frozen supporting inputs checked: SCI
`764547c3adad09528467d3acd4cd30ac93844a29`; FWP
`93b273ec4bf598c9ff8e1c2d9c026871eccfac9e`; relevant OCG arguments at
`0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`; SCT
`dbcf1cf2d2c66c96b5ee5a4b9eb797e272f1f053`, with its separate complete
audit `4b507e31aaf9796b5b9f447d7276770216da49dd`.

ISSUES: No material issue found at the frozen candidate. In particular,
the coupled reference is explicitly constructed rather than assumed
to remain a product, and the auxiliary residual law is used only for
geometry. The same-record signed spatial UPPER comparison remains
unproved and is not a consequence of this sharper lower bound.
