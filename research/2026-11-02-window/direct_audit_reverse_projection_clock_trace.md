# Independent audit of the reverse projection's continuous-clock trace

Date: 2026-11-02. Auditor: /root/direct_contact.
Frozen source: `current_reverse_projection_clock_trace.md`,
`84762be07f8bfcf9c8ad2f42f0c3289ca86415af` (RCT1--5).

**Verdict: NO_GAP_FOUND in the fixed-h EOS/RTP intrinsic continuous
L2-clock scope.** This checks the elementary averaging proof, which
avoids assigning a raw reverse conditional expectation at exceptional
stopping times. The resulting trace is temporal along an actual path,
not an ordinary Borel off-graph value or a spatial derivative.

RTP's affine source evolution gives its reverse conditional-martingale
formula exactly. Rational-time upcrossing regularization and the
monotone L2 second-moment function provide a regulated version equal
to the raw conditional version at almost every deterministic time.
Reverse Doob and the finite source count pay its fixed-h L2 supremum.
One may use the full finite horizon for existence or glue the local
versions; equality almost everywhere in time fixes their one-sided
limits on overlaps. No exceptional-time filtration-perfection claim
is needed for the argument.

At an ordinary deterministic t, an intrinsic future clock increment
is a legitimate future phase functional. EOS separates it from the
past tag given the current phase. Multiplying by a continuous state
test, integrating t, and applying Fubini converts the increment into
a past time average against the continuous clock dA. The actual tag,
regulated projection, and continuous-test phase evaluation have
regulated paths. Their only discontinuities are a pathwise countable
set, which dA cannot charge. The dominating product of L2 suprema
and A's terminal L2 norm is integrable. This proves RCT3, including
the vanishing initial boundary contribution.

Both time averages of the ordinary Borel a_h are insensitive to any
ordinary occupation-null change of its version. The left average is
past measurable and the right average is an intrinsic future PHASE
functional. They equal the common regulated value outside its
countable jumps, hence dA-almost everywhere. SCF's conditional
past/future independence at this clock makes every bounded transform
of that common value have zero conditional variance given the phase
state. A bounded injective transform, or the indicated countable
family, gives state measurability of the trace.

The state-test equality from the first step then identifies the phase
function with the actual clock conditional mean of the source label.
This is stronger than merely computing one of its averages. It does
not equate pressure and source past bridges: the same proof cannot
be applied to an atomic source count, which can charge projection
jumps and retains the genuine tag increment.

For marked pressure, the bounded partner mark is integrated first and
the resulting first-phase clock is still intrinsic and continuous.
The trace equality therefore holds on the corresponding full marked
pair measure. GCD's phase bridge disintegration, or the trace identities
for a countable determining family, gives RCT8 at a fixed nonzero gap.
No unweighted inverse-gap integrability has been introduced. Conditional
Jensen proves RCT9 with its explicitly required nonlinear clock moment.

The remaining RID frozen-rank test is genuinely different: it evaluates
an ordinary conditional function at a fixed rank while physical time
advances, not along an actual phase martingale path. Neither the
regulated trace nor RTP's time-translation bound estimates that
receiving-rank derivative. This limitation is correctly preserved.
