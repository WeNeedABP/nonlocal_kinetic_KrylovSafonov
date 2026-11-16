# IFC reachability provenance check against earlier steering work

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Version 2. Status: targeted source comparison; not a claim of exhaustive novelty.

The frozen IFC v1 note remains unchanged:

- `challenge_iterated_forecast_corrections_and_weighted_spatial_reachability.md`,
  blob `5adba58800b2772c59c101b9b80e2585390e0561`.

The following earlier complete notes were read after a targeted search
of the repository tree and code index. This comparison narrows the new
claim to IFC's quantitative statement rather than attributing general
adaptive steering or polynomial likelihood to this window.

## Earlier methods that must receive credit

1. **AGS, 26 October.**
   `../../legacy-root/notes/2026-10-26/adaptive_geometric_steering_20261026.md`,
   blob `3ce1e73f215c91d92e7b49488c38193406ff8f12`.
   Already gives repeated actual finite-rate controlled resets, all
   original noise retained, a common positive observation age, and
   full-dimensional near-meeting. A global noise event keeps successful
   paths inside a fixed phase box. Its controlled probability is uniform
   in proximity and its entropy cost grows quadratically in the number
   of geometric stages.

2. **OCG, 26 October.**
   `../../legacy-root/notes/2026-10-26/one_coordinate_geometric_steering_20261026.md`,
   blob `0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`.
   Already improves this to one controlled coordinate, supergeometric
   correction stages, a fixed velocity compact, O(log log(1/l)) resets,
   and O(log(1/l)) entropy. It produces same-time common-velocity records
   with full spatial separation at most l. The controlled success
   probability is bounded below uniformly. This is an earlier compact
   steering cascade, even though its displayed objective and exponents
   differ from IFC.

3. **SLR, 26 October.**
   `../../legacy-root/notes/2026-10-26/steering_likelihood_rates_20261026.md`,
   blob `d263c16848ce7fe5350c42a29ea1678e6433c9bc`.
   SLR1 derives the deterministic product bound A_l<=C l^(-p) for OCG's
   likelihood and an L2 likelihood bound. In particular polynomial
   original-probability lower bounds for its successful controlled record
   follow from Cauchy--Schwarz. Thus neither polynomial likelihood nor
   compact-velocity geometric steering is first supplied by IFC.

4. **PBO, 30 October.**
   `../../2026-10-30-window/cutoff_polynomial_terminal_open_box_support.md`.
   Already gives original-law terminal FULL-phase ball support with the
   explicit exponent Q=3[sigma(d+sigma+1)+d+1]. Its three final impulses
   can have size r^(-sigma), so its successful velocity path need not
   remain in a radius-independent compact. Its source section explicitly
   acknowledges OCG, SLR, and earlier short-flight large-excursion work.

5. **SFC, 24 October.**
   `../../legacy-root/notes/undated/sequential_focusing_cascade.md`,
   blob `cba41bb72c4f2bfd346ec8b9dc3972ec08f6b58f`.
   Proves exact limiting coalescence for a PROPER closed-focus coefficient
   class using scalar couplings and a geometric switching schedule. Its
   coefficient closure premise is absent in IFC. IFC does not claim a
   new general focusing-coordinate idea or duplicate SFC coalescence.

6. **FBC, 3 November.**
   `../../2026-11-03-window/alternative_buffered_forecast_actual_crossing.md`,
   blob `ee723d4514d6f402be562c20b5dc028f3d1e1d34`.
   Uses actual conditional maximal bounds to turn a buffered scalar
   ballistic forecast into a future crossing. It retains the proper
   earlier history tag and exact crossing/death multiplicity. It is not
   a prescribed-target ball-probability cascade.

## Distinct quantitative conclusion found in IFC

Among the checked sources, none states the following combined conclusion
for EVERY existing predictable full-row law:

    for each delta>0,
    P(|X_T-y|<r, sup_t |V_t|<=R_delta)
                       >=c_delta r^(d+sigma+delta),

uniformly for compact initial phase, compact target positions, and
positive ages. The exponent d+sigma+delta and radius-independent velocity
compact together remove the one-jump Student endpoint-weight power.
The proof uses a constant-ratio late forecast correction whose success
cost is c rho^[(d+sigma)(1+1/sigma)], then chooses rho small enough to
absorb the fixed per-stage constant into delta.

The precise contribution is this near-d+sigma compact-path exponent,
and its conditional actual-native convolution lower bound
epsilon^(sigma+delta). It is not the first adaptive cascade, the first
compact steering protocol, or the first polynomial support argument.

## Search scope and limitation

The repository tree was searched by names containing forecast, cascade,
geometric steering, polynomial support/reachability, compact support, and
adaptive jumps. The default-branch code index was additionally queried
for the exact string `d+sigma+delta` and for combinations of
`d+sigma`/reachability, polynomial/velocity compact, and
geometric/original-law/support. The exact-string search returned no
matches; neighboring hits were inspected as above.

This is a targeted provenance check, not proof that no equivalent
statement exists elsewhere in the repository. If another exact source
is recovered, its prior contribution should be recorded and IFC's
status narrowed accordingly. None of these comparisons changes the
mathematical scope of IFC or its independently checked proof.

## Heavy-tail noise comparison

IFC25--28 assume only a positive core of the spatial smoothing kernel.
Their epsilon^(sigma+delta) lower bound therefore applies to compactly
supported and Gaussian smoothing, as well as to heavier-tailed kernels.
For a specified stable/Student spatial kernel with

    k(z)>=c(1+|z|)^(-d-sigma),

there is an earlier, stronger floor that does not require reachability.
If NCM supplies positive mass of each ORIGINAL endpoint-grounded color
on one fixed compact spatial set, then for compact x and output y and
0<epsilon<=1,

    k_epsilon(y-x)
      >=c epsilon^sigma (epsilon+|y-x|)^(-d-sigma)
      >=c_K epsilon^sigma.

Integrating the retained compact color mass gives

    k_epsilon*mu_(i,t)(y)>=c'_K epsilon^sigma,

and hence common noisy overlap at least c''_K epsilon^sigma on a fixed
positive-volume output compact. Thus for this SAME heavy-tailed kernel,
IFC's epsilon^(sigma+delta) is not an improved noise floor. The gain of
IFC is compact-path original-law ball reachability and the resulting
positive-core/Gaussian/compact-kernel conclusion. The native comparison
must retain the actual chosen observation kernel; one may not change
from stable noise to Gaussian noise merely to use a better-looking
bound.

Version 1 is preserved at
`../versions/challenge_ifc_reachability_provenance_check_v1.md`,
blob `e9c55022e5510a98c4ea279ea31fabc89bffc634`. This addition changes
provenance and comparison scope only; IFC v1 remains frozen.
