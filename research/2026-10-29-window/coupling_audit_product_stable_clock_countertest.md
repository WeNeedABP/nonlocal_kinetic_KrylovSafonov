# Independent audit of the product-source stable clock countertest

Date: 2026-10-29. Reviewer: `/root/coupling`.

**Verdict: NO_GAP_FOUND in the final finite-horizon statement.**
The fixed kernel and product initial probability are independent of
the horizon; an actual law is supplied for each prescribed finite
horizon. A single simultaneous infinite-horizon realization is not
part of the audited conclusion.

## APC1. Exact sources and scope correction

Candidate read in full, with its final quantifier correction checked:

- `root_product_stable_clock_countertest.md`, Git blob
  `d46f609cccc8f5a9d765dbf68a9d2db7ea0aa23b`.

The following were read in full for this composition audit:

- EAR, `binary_exact_coefficient_axis_repair.md`,
  `193aa435ced23002ff839a5eb5f6b88a41834c1e`;
- FST, `trace_nonlocal_finite_source_tempering.md`,
  `5467103a2bc346823b2f575a3c63c6cad3cccdfe`;
- FRA, `../../finite_rank_nonlocal_adjoint_entropy_20261027a.md`,
  `2f510031b18ab0f23d485fe1b806a6c45185c454`.

NSR, NSA, NSH, OCE and SCC were also read and reconstructed in this
window. SCC's mathematical composition was independently audited at
blob `c05a0d2b85664f2e27d80967b8ed46dfe43be87e`; its current blob
`723aae583bf43261d87ae67aad14032ccf389fea` changes only the concluding
scope paragraph. PCK correctly records that distinction.

The stationary-solution clarification is
`coupling_stationary_solution_scope_erratum.md`, Git blob
`6330f1b09a9869fa4f5317f522778c42b5fe4156`. No step in this audit
infers time-dependent Holder regularity from autonomy of a coefficient.

## APC2. Exact coefficient retention is genuinely paid

The NSA scalar coefficient is continuous on {x!=0}; the translated
angular numerator and reconstructed positive denominator are both
continuous, including the angular second-derivative junction. The
FST density and its scalar flux are positive continuous functions
there and globally integrable. EAR's Gaussian split therefore gives
uniform convergence of the sheared flux quotient to the exact a
on every compact off-axis set, uniformly on finite time intervals.

The order of the limiting argument is correct. NSR first produces an
actual relaxed scalar law with the required stable characteristics.
PTC then applies to this already constructed law and gives zero
occupation of x=0. On its joint Skorokhod representation, almost-every-
time path convergence and the off-axis uniform quotient convergence
pin the limiting control to a(Z_(t-)). Boundedness of the scalar
interval permits the integrated passage. This uses neither a density
of the limit nor continuity on the axis.

EAR's complementary-law construction uses smooth approximations of
the same a, the same actual-limit/PTC order, and an initial finite
sub-sigma moment. It consequently supplies a law under that SAME
coefficient from the complementary probability. This is the exact
point needed to retain the NSH superharmonic and hitting inequalities
after the initial mixture.

## APC3. Product domination and receiver admissibility

The NSA profile bound and the two elementary polynomial inequalities
in EAR5 give

    q<=C |x|^(-gamma/p)(1+x^2)^(-m/2)
                              (1+v^2)^(-pm/2).

The first factor is integrable at zero because gamma<p. A sufficiently
large m pays its tail, the velocity tail, the FST source hypotheses,
and any specified finite list of positive initial moments. Separate
normalization gives a literal product probability dominating q up
to a finite constant. Subtracting a sufficiently small multiple of q
leaves a nonnegative complementary probability of the same finite
moment class.

Both component laws use the same a, so their convex mixture is an
actual law for that deterministic state coefficient, with precisely
the product initial law and the retained lower marginal measure.
No hidden coefficient changes at the branch selection.

The velocity factor is proportional to (1+v^2)^(-pm/2). Its relative
first and second derivatives are bounded. If pm>=1+sigma, multiplication
by |v'-v|^(1+sigma) is bounded uniformly for bounded departures v.
Thus a positive finite multiple of this density is a genuine stable
receiving subkernel on those departures. The statement does not
identify its spatial factor with a sharp-family first-receiver history.

## APC4. FRA supplies exactly the occupation density needed

The product law is already an existing conservative actual law with
zero symmetric drift, no Brownian velocity component, and a finite
initial beta moment for 0<beta<min(1,sigma). Its multiplier is scalar,
so it has FRA's one-factor representation with a finite factorization
bound. Adjusting the fixed normalization of the stable Levy measure
only rescales this finite scalar bound.

FRA1/FRA7 therefore give an absolutely continuous SPACETIME phase
occupation and its spatial projection. PCK correctly does not claim
phase density at every deterministic time from FRA. The lower measure
in PCK3.1 passes to a dt dx lower bound for that spatial occupation
density. Its null exceptional set is also null for the actual spatial
occupation, which is exactly what is needed to evaluate the inequality
along almost every actual path.

## APC5. Direct hitting and pathwise divergence

The product source gives positive mass to every sufficiently small
phase neighborhood. Because the whole mixed law has the exact a,
NSH's finite-horizon hitting estimate applies directly to it, without
conditioning on which branch supplied that lower marginal. Restricting
only initial information gives a positive probability of a hit strictly
before T/2 (use a smaller subhorizon if desired).

The OCE condition is the already checked strict inequality
sigma-3/8<7/4<1+sigma. Its stopped cutoff argument makes the spatial
power clock infinite immediately after the actual hit. The dt dx
lower bound is valid along paths by APC4, yielding the self-density
clock divergence. Gaussian-clock divergence follows directly from
the marginal lower measure, convolution positivity and pathwise
Fatou; that part would survive even without FRA's density conclusion.

The event is an event of the unchanged original law. No future event
is used to change the law while retaining its old compensator.

## APC6. Supported research implication

The final statement rules out deriving PCC's clock premises solely
from a fresh independent velocity, receiver score bounds, the ordinary
moment assumptions, ellipticity and occupation absolute continuity.
It is a genuine fixed-order nonlocal product-source countertest.

It has no classical nearbinary sharp family, vanishing color-energy
budget, immutable spatial tag, or proved identification with the
literal selected source history of such a family. Consequently it
does not obstruct a clock estimate using those additional premises,
and it does not refute the exact Holder target or PCC's conditional
rank theorem.
