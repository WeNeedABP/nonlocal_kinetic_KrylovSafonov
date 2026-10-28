# Independent audit of log-periodic original-classical realization

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Result: **NO_GAP_FOUND** in LPR1--LPR6's compactness and actual-law
realization interfaces. The separate positive-period entropy theorem is
not proved or assumed by this audit.

Frozen source: `original_classical_log_periodic_realization.md`, blob
`7c4c13f36ccfd97fc72d37da0fc283f02020e3ac`.
The auditor read the complete source and independently reconstructed all
period-closure and paired-remainder steps. The scalar OCM dependency and
its angular delta were already separately audited; their frozen sources
remain unchanged.

## LPA1. Positive and vanishing periods

Weak-star convergence in the finite-m multiplier space tests every
compact logarithmic strip against L1(dq dtheta): multiply the test by
dmu_c/dm to obtain its L1(m) representative. No global translation
invariance of m is asserted or needed.

If P_j->P>0, the period identity tested against psi(q-P_j,theta)-psi(q,theta)
passes to the limit. Replacing P_j by P costs at most Lambda times the
L1 translation error, while all supports stay in a fixed finite strip.
This proves the period-P identity of the limit.

If P_j->0 through positive periods, choose integer multiples ell_j P_j
converging to any prescribed h. Repeated invariance is legitimate for
each finite integer ell_j, including negative integers; its magnitude
need not be bounded. The same test argument gives invariance under h.
Using countably many rational h avoids any uncountable-null-set claim.
Convolution in q, Fubini, and continuity of each convolved section show
that the limit is constant in q for almost every theta. Approximate
identity convergence then yields the angular field. Its radial mean on
[0,1] is a measurable bounded representative. Subsequences already at
P_j=0 have the same conclusion directly.

Thus the union graph C with the angular zero fiber is closed and compact.
Each individual fiber is closed and convex, but the full period/kernel
graph need not be convex. The source keeps this distinction throughout.

## LPA2. The genuine cutoff is uniformly close in the right topology

STF normalization commutes with multiplication of increments by exp(P_j),
so it preserves the SAME global period. Bad or exterior bases can be
assigned the constant lambda row, which belongs to every fiber. The
almost-everywhere period condition is Borel-detectable by countably many
compact-strip tests; increment-null repairs preserve it.

OCM's fixed-lambda cutoff can destroy exact periodicity. Nevertheless its
difference from the original row is supported on |w|<delta_j and bounded
uniformly. Against any L1(m) test this difference tends to zero uniformly
over every base row. A summably weighted countable dual metric converts
those bounds into uniformly vanishing weak-star distance. Since C is
closed in a compact metric product, the ACTUAL cutoff controls have
uniformly vanishing distance from C. No relationship between delta_j
and P_j is used.

The actual process is still OCM's additive small-jump baseline plus finite
proposals. Its positive-time phase density pays the original PDE null
sets; the original smooth test's own Hessian pays its cutoff error.
The unchanged stopped martingale, actual overshoot, moment and UI
arguments then apply. No periodic state-dependent SDE is introduced.

## LPA3. Deterministic period fibers survive both limits

The period P_j is a deterministic scalar, constant over time and history
for each entire approximating law. After extracting P_j->P, the limiting
relaxed control has period marginal dt delta_P. Its support lies in C
by the uniformly vanishing distance. Hence its predictable disintegration
is supported on ONE fiber U_P. Barycentering within this closed convex
fiber preserves its defining linear translation identities. When P=0,
radial averaging gives the predictable angular representative.

This does not average unrelated periods. Without the deterministic
global-period premise, that step would fail; the source explicitly avoids
such a claim.

The generator depends only on k and retains OCM's bounded joint
continuity on compact smooth tests. Thus the exact actual characteristics,
tagged martingale identities, and exact-u martingale pass as before.
The period extraction has no effect on the stable moment or small-alpha
clipping constants.

The fixed-alpha inner construction is completed first. In the outer LSP
limit the deterministic periods are extracted once more, while retaining
the ORIGINAL kernels. Closedness of C and the same single-fiber argument
apply again. The removed channel remains the explicit deterministic
correction -j; it is not incorrectly declared periodic. At zero limiting
period this matches ARE. At positive period the analytic entropy input
remains separate, exactly as stated.

## LPA4. Periodic references with a central-window remainder

In LPR6 the reference itself is never cut off, so every actual triple
(P_j,a_j,k_cutoff) lies in the closed periodic-reference graph. For each
fixed finite annulus, eventual containment in the growing central window
and eventual agreement of k_cutoff with k_j give its cost <=B. The
squared difference is jointly weak-L2 lower semicontinuous on that
annulus. Countable annulus exhaustion therefore yields a global budget
for the limiting relaxed controls.

The period marginal is again one deterministic value. Its reference
fiber and the residual sublevel sets are convex in the remaining two
coordinates, so predictable barycenters preserve BOTH periodicity of
the reference and the SAME residual budget. The identical argument in
the outer LSP limit gives a_t-j+r_t, with a_t periodic or angular and
global remainder B. Only the actual full kernel supplies ellipticity.

The reference's measurable construction from a prospective coefficient
class is an explicit additional input in LPR6, not silently provided by
a selection theorem. Taking a_j=k_j correctly recovers the exact-period
case with zero remainder and any artificial sequence L_j->infinity.

All checked conclusions are preservation/realization statements. They
neither prove an entropy bound for a positive-period reference nor imply
that arbitrary stable multipliers admit the required common period or
remainder structure. The unrestricted target is unaffected by this audit.
