# Independent audit of buffered focal restart construction

Date: 2026-10-28. Auditor: `/root/entropy_approximation`.
Source frozen: `counterexample_probe_focal_restart_obstruction.md`,
Git blob `504442f6b83ac9594dddb5b5fa74ddca3934197a`.
Verdict: **NO_GAP_FOUND** in FRC1--9 at the stated scope.

This audit read the complete source and reconstructed its new interfaces.
KES was authored by this auditor and independently audited separately;
KPD's exact preterminal density proof was read and independently audited
in `label_rigidity_kes_preterminal_density_audit.md`. The inherited
nonkinetic entrance construction is used at the scope recorded in KES
and its separate source audit; this is not a new audit of every inherited
Riesz-product shell lemma.

## 1. Conditional densities at the first focus

The identity in FRC2.1 is an actual joint-law integral. Conditional on
one unshifted nonkinetic path and integer shift, the final velocity is a
translation of a variable with density proportional to
`g(v) P h(r+nP-Tv)`. Thus the phase measure is absolutely continuous
relative to its spatial marginal times velocity Lebesgue measure: a
measurable set with null velocity fibers for almost every spatial point
has zero integral. Exceptional spatial fibers have zero mass by the
marginal definition. Disintegration gives the claimed conditional
velocity density. Consequently `X+delta V` is absolutely continuous for
all nonzero deterministic delta, without requiring a spatial density
for X. FRC1 correctly integrates the logarithm of the density bound
against a probability density, giving an integrable logarithmic endpoint
singularity, rather than integrating the density bound itself.

## 2. Entrance disintegration and two foci

A countable determining family of martingale tests and past cylinders
allows deletion of one Haar-null entrance set. Absolutely continuous
reweighting, periodic real lifting, and conditional-independent addition
of the incoming velocity all preserve the actual martingale identities.
For every operational time in the universal full-measure carrier set,
the conditional carrier assertion holds for Haar-almost every entrance
point. The exceptional entrance set may depend on that chosen time;
this does not impair reweighting at a fixed chosen time. Thus the good
pulse duration can be chosen before applying its actual entrance law.
The deterministic clock map has a strictly positive derivative on every
compact subinterval of positive durations, so its preimage of a null set
is null. The inverse kinetic lift starts at precisely the old phase
point. Its compensated small jumps have finite quadratic variation and
its big jumps have finite activity, giving finite endpoint velocity even
when the incoming velocity is only finite almost surely. Concatenation
at deterministic times requires no Markov selection.

The obstruction in FRC5 is exact: conditional on `Y=X+delta V`, a null
spatial carrier A forces V into `delta^-1(Y-A)`. This conditional law is
singular and cannot be treated as the smooth transverse reserve used by
KPD. The note does not incorrectly infer that the second projected
coordinate itself is singular.

## 3. Free buffer and conditional-independent focal pulse

The free joint characteristic exponent is a positive homogeneous
function comparable to the Euclidean sigma power in `(xi,eta)` at every
fixed positive time. Its exponential times every polynomial is
integrable, giving a bounded smooth density. Full support follows by two
finite steering jump channels at different times, suppressing the other
large jumps, and controlling the independent small-jump martingale.
The two steering marks may be chosen nonzero by arbitrarily small
perturbation. A continuous density with full support is positive on an
open dense set. Splitting time into two free pieces and intersecting the
two transported open dense positivity sets proves strict positivity of
the kinetic convolution at every phase point. Averaging this positive
kernel over any initial probability gives a bounded smooth strictly
positive phase density; no initial moment is hidden here.

After the shear `(x,v)->(y=x+delta v,v)`, the positive phase density gives
an ordinary conditional velocity density q(y,v), positive almost
everywhere in v. Sample the new nonkinetic future conditionally
independently of V given Y0. Conditional on that entire new path, V
still has q(Y0,.) and the preterminal spatial coordinate is its
nondegenerate affine image. Thus the spatial law is equivalent to
Lebesgue measure before the focus. At the focus, the fiber argument of
Section 1 applies again and gives conditional velocity absolute
continuity. No independence of V and Y0 is assumed.

## 4. Finite and increasing countable schedules

Each prescribed chronological gap contains a positive free buffer and
a positive pulse length belonging to the full-measure good-duration
set. The piecewise coefficient is shared by both tags and retains the
same stable comparison constants and evenness. The branch entrance
kernels may differ while their generator remains common. For a
strictly increasing countable schedule with one finite accumulation,
there are only finitely many stages before every strictly earlier time.
Uniform stable bounds give finite total big-jump count and bounded
expected small-jump quadratic variation up to the accumulation; hence
V has a finite endpoint limit almost surely and X extends continuously.
Bounded smooth-test martingale identities extend by localization and
the uniform generator bound. This does not require finite first moments
of the big marks. No carrier conclusion at the accumulation is asserted.

At every non-focus time the spatial laws are equivalent to Lebesgue
measure; interval endpoints that begin a pulse retain the preceding
positive free density, and deterministic fixed jumps have probability
zero. Fubini therefore gives occupation equivalence to `dt dx` away
from the countable focus times. An increasing sequence cannot prescribe
an order-dense interior schedule. The final warning about weak limits
of Borel carrier membership and the absence of positive-time segregation
is necessary and correctly retained.

## 5. Scope

The source establishes arbitrary finite prescribed singular spatial
foci, and increasing countable foci with one final accumulation, for
actual laws of one common stable even kinetic coefficient. It proves
that these constructions nevertheless have overlapping, indeed
Lebesgue-equivalent, full spatial spacetime occupations. It is neither a
counterexample to the classical Holder target nor an all-time immutable
spatial-label construction. No repair was requested.
