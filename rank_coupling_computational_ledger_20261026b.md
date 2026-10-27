# Rank coupling: computational evidence and remaining checks

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: research ledger. **No global contraction or target theorem is
established by the numerical results below.** All runs use d=1,
sigma=1.5 and lambda=1. Wall times are measured by the scripts.

## Exact mathematical inputs

The new equal-rank sign control is QSR,
`rankwise_sign_selective_remainder_20261026b.md`, independently audited
in `rankwise_sign_selective_remainder_audit_20261026b.md`. Unlike a
new allocation of floor intensity, it changes the signs used to couple
the whole unequal quantile remainder. SQC,
`sign_selective_scalar_envelope_certificate_20261026b.md`, reduces the
rankwise adversarial maximum to one scalar maximization and proves a
full-rank grid-error bound. Its independent audit found no gap.

QRC, `quantile_rank_coherence_control_20261026b.md`, parameterizes
actual quantiles by the bounded controlled ODE B'=c-B. The clarified
source hash is `94ab255c0179425cde83bb8d95b3142ce1d83699`; it requires
local C2 regularity at the fixed receiving slice point. Its audit and
the endpoint-conditioned refinement QRE are separate files. These are
exact identities and upper-bound schemes, not numerical sign results.

The spline slice is g(z)=(m/2)log(z^2+[1-z^2/9]_+^4)+S(asinh z),
m=1+sigma, with compact cubic cardinal S. Consequently it has exact
m log|z| tails. The normalized infinitesimal log-cost diagnostic is

    z - z^2 g'(z)/m + selected jump action,

compared with the weight (1+z^2)^(-sigma/2). The sign convention below
reports minus the largest weighted generator: positive is favorable.
It is still necessary to pass from the log-cost limit to a positive
homogeneous exponent and an actual stopped coupling argument.

For clarity, with the original BACKWARD transport Y'=-W the numerical
angle is z=-sgn(Y)W/|Y|^(1/m), and the candidate power is
G_beta=|Y|^(beta/m) exp[(beta/m)g(z)]. At |Y|=1 its generator normalized
by G_beta beta/m has transport z-z^2g'(z)/m. A numerical signed
relative mark +d is realized by multiplying BOTH original proposed
velocity marks by -sgn(Y). The original increment-even marginals make
that reflection exact. At Y=0,W!=0 the exact logarithmic profile tails
give G_beta=|W|^beta locally, so there is no coordinate singularity
away from the joint origin.

## Equal-rank searches and the failed extensions

`rankwise_sign_policy_probe_20261026b.py/.json` uses the older Gaussian
family. At contrast 2 it completed 12 iterations in 87.82 seconds:
reconstructed sampled margin -1.167672877. The earlier WRC-only
Gaussian comparison was about -1.176201. This is only a small numerical
gain and does not establish an obstruction to other profiles.

`rankwise_spline_policy_probe_20261026b.py` uses a free cubic spline
profile and alternating floor/sign/adversarial policies. Its initial
contrast-2 run, `rankwise_spline_policy_probe_20261026b.json`, took
238.74 seconds and gave reconstructed sampled margin -0.835268839.
The later bundle LP reconstructs its frozen discrete constraints
directly, reducing numerical primal-feasibility ambiguity.

At contrast 1.2, `rankwise_spline_policy_1p2_20261026b.json` gave
sampled +1.299628168 in 208.23 seconds. A 952-angle reevaluation,
`rankwise_spline_dense_check_20261026b.json`, rejected the nearest-node
extension with margin -3.991271331. This largely reflects the failure
of a fixed annular assignment to follow a moving capture well.

An admissible additional floor plan rescales both stable jump marks by
theta and its flow masses by theta^(-sigma), preserving the stable
marginals on the correspondingly rescaled annulus. Adding this option
improved the same dense diagnostic to -0.059751007; see
`rankwise_spline_scaled_dense_20261026b.json`. This is not a quadrature
certificate for the plan.

Adding the 19 previously violating angles and refitting produced
`rankwise_spline_policy_1p2_adaptive_20261026b.json`, sampled margin
+1.299456422 in 214.53 seconds. Its denser reevaluation,
`rankwise_spline_adaptive_dense_20261026b.json`, used 1771 angles,
rank grid 384, radial log-step .04 and product Gauss order 24. It took
60.924 seconds and gave +0.486945615, or +0.486834111 after the saved
analytic tiny-rank and far-tail bounds. Adding SQC's full rank-grid
bound leaves that worst sampled value unchanged because the worst
point uses the older independent residual scheme. **Radial quadrature,
angular interpolation, product-cell quadrature/flow repair, arithmetic,
the positive exponent, and the global stopped interface remain unpaid.**

An exact-control-only variant retains KP6/KP13/synchronization and QSR,
omitting product floor plans. One default HiGHS attempt returned no
primal with status "Not Set"; the IPM retry succeeded. The saved
`rankwise_spline_exact_policy_1p2_20261026b.json` completed 256.45
seconds with sampled +0.794635387. Its 1771-angle reevaluation in
`rankwise_spline_exact_dense_20261026b.json` took 347.43 seconds and
**failed**, margin -2.674935715 after the analytic core/tail bounds.
The worst sampled point was z=-42.8076; this again rejects the saved
nearest-angle policy extension. Adding the global SQC grid bound is
still looser (-28.0365). The positive collocation margin is therefore
not evidence of a verified exact-control profile.

Returning the favorable 1.2 spline to contrast 2 and optimizing with
the bundle solver gave -0.831785169 in 180.65 seconds:
`rankwise_spline_policy_2_continuation_20261026b.json`. A materially
different tilt-12 initialization and larger spline support gave
-0.831602099 in 187.83 seconds:
`rankwise_spline_policy_2_shift12_20261026b.json`. They reach essentially
the same unfavorable discrete policy basin. Repeating this unchanged
equal-rank search is parked; this is not a no-go theorem.

## Exact rank coherence: first diagnostic

`quantile_rank_coherence_probe_20261026b.py/.json` uses 48 state cells,
log-radius step .1, seven angles and three reserves. It took 13.69
seconds. Center-sampled coherent dynamic programming improves the
independent-rank value by roughly .02--.08 at some positive angles,
but those center samples are not upper bounds. At z=-2,-1,0 the
center-sampled coherent and independent values agree. Every tested
nominal total generator remains positive.

The elementary QRC3 stage enclosure is a mathematical upper-bound
construction, but its floating implementation yields very loose
totals (roughly 32--49) and no favorable sign. QRE's subsequent
endpoint-conditioned refinement is proved and independently audited;
it has not yet produced a numerical certificate in this ledger.

## Changed mechanism: unequal-rank whole-remainder transport

`whole_remainder_rank_permutation_20261026b.md` supplies the formal
mechanism. Finite rank-cell products off diagonal and same-rank QSR
on diagonal preserve the whole residual marginals. The flow row and
column sums are the exact dq cell masses. This spends no additional
homogeneous floor intensity. The nonconvex slice cost is essential;
convex monotone-transport optimality does not prohibit the change.

`whole_rank_transport_probe_20261026b.py/.json` first tests actual
constant radial amplitudes. It used 48 unequal logarithmic rank cells,
Gauss order 4 to choose the flow and order 10 to reevaluate it, five
angles and three reserves (90 cases, 17.44 seconds). For reserve .125,
z=2 and residual amplitudes (.874,1.874), reassignment decreases the
checked band action by .2367069 and the approximate total generator
from -.1368353 to -.3735422. At z=-1 the same pair gains .2174013,
but the approximate total remains +.2879391. Equal amplitudes can also
benefit: at z=2, amplitude 1.874, the band gain is .3734155.
These are actual-kernel scenarios, **not a worst-kernel bound**. Their
quadrature, tails and floating flow residuals are not certified.

`whole_rank_robust_transport_probe_20261026b.py/.json` instead places
an adversarial kernel-amplitude rectangle inside every rank-product
cost. It used 40 cells, 7 amplitude levels/order 2 to choose the flow,
then 13 levels/order 4 for reevaluation (15 cases, 71.09 seconds).
At reserve .125, z=1 and 2, the checked band improvements are .0943298
and .1816827. At z=-2,-1,0 the optimal sampled flow stays diagonal and
there is no improvement. The same profile still fails the sampled
global sign. Sampled rectangle maxima and quadrature alone are not
upper bounds; the formal rectangle/grid error must be added before
calling this robust numerical evidence a certificate.

The next changed action is a spline policy search with whole-rank
assignment active, including reserve c=0 and the fixed shared baseline
.001. Its representative-cell implementation is
`whole_rank_spline_policy_probe_20261026b.py`; results are to be checked
with actual product-cell averages before any positive finding is used.

## Remaining mathematical obligation

No computation here closes the compact angular sign for every allowed
kernel, still less the full-dimensional target. The useful established
outputs are the exact QSR/SQC/QRC/QRE coupling and enclosure statements.
A future positive profile must carry all rank, radial, angle, product,
tail, arithmetic, exponent and stopped-process errors explicitly. A
negative finite profile or policy search cannot refute other controls,
other costs, or the original regularity statement.

## Subsequent signed controls and physical-bin computations

The centrally paired whole-rank spline search,
`whole_rank_spline_policy_probe_20261026b.json`, used 85 angles and
representative rank cells, including reserve c=0. It finished 367.41
seconds with margin -0.749549918. These point cells do not yet implement
the product-cell control; the saved formal RPA construction specifies
how a candidate would have to be reevaluated.

An important enlargement removes CENTRAL JOINT symmetry while retaining
the exact EVEN coordinate marginals. The signed whole-remainder
construction is `signed_whole_remainder_transport_20261026b.md`, source
`12584edf673a58de7eb23fa09bb71c76ce86c514`, independently audited in
`signed_whole_remainder_transport_audit_20261026b.md`. The source has an
exact cubic-cycle example with strict negative action where every
centrally symmetric action is zero. This is an established control
enlargement, not merely a numerical observation.

The actual constant-amplitude test
`whole_signed_rank_transport_probe_20261026b.json` contains 90 cases,
final measured record time 41.2253 seconds. At W=0, c=0 and equal
amplitudes .999, every tested central action is zero while signed
transport gives -.0494039. At amplitudes (.999,1.999) the improvement
is .3084563, but the total still equals +.4912223. At W=1 and 2 with
equal amplitude1.999 the gains are .8721974 and .9392600. The last
record was restored verbatim from completed tool stdout after a
persistence check found only the first 89 records in the local JSON;
the file records that recovery explicitly.

Independent rectangle maximization loses much of this signed gain:
`whole_signed_rank_robust_transport_probe_20261026b.json` uses affine
centering g'(W)(w0-w1), yet its W=0, c=0 total is about +1.376 versus
the central QSR estimate +.800. A signed coarse cell class need not
contain the pointwise central sign control. The mixed search retains
the central alternatives explicitly. With fresh floor reoptimization,
`whole_signed_rank_spline_policy_probe_20261026b.json` finishes 264.08
seconds at -0.749101970 and chooses no signed rectangle controls.

The physical-bin minimax preserves paired positive/negative masses
before taking their worst values. Its exact formal sources are SWT,
MBT and the common-capacity refinements. The solver is the root-owned
`signed_mass_box_duality_probe_20261026b.py`; its finite formulation was
checked separately against exhaustive mass-vertex primal LPs.

`signed_physical_spline_probe_20261026b.py` evaluates the current spline
with both POINT matrices and honest rectangle interpolation enclosures.
For a signed rectangle, its scalar difference interval is used to bound
H(d)=g(W+d)-g(W)-g'(W)d by a uniform grid plus H2*spacing^2/8.
The interpolation inequality is mathematical; floating evaluations and
MILP bounds still require outward arithmetic for a certificate.

The original small tails are retained via TSQ,
`truncated_small_tail_quantile_bound_20261026b.md`, frozen
`4be36c4e832920a6c8699013b26d9a3417465736`, independently audited in
`truncated_small_tail_quantile_audit_20261026b.md`. Its bound is

    H2 epsilon^(2-sigma)
       min{2A/(2-sigma),2D^sigma/[sigma(2-sigma)]}.

When the slice is uniformly concave on the required interval, the
alternative `truncated_small_tail_reflection_credit_20261026b.md`
retains the negative original-tail credit
-4 a m epsilon^(2-sigma)/(2-sigma). The physical checker selects the
better valid small-tail control and includes an explicit logarithmic
large-tail upper bound.

For epsilon=.05,R=25,c=0 at W=0, increasing the positive physical bins
from 6 to12 to24 changes the POINT annulus minimax from .840670 to
.463312 to .409386; the corresponding rectangle values are7.826418,
2.689041 and1.309213. The retained tail upper is .516380 there, so no
version has favorable total sign. The N24 single-angle run took66.28
seconds. See `signed_physical_spline_probe_20261026b.json`,
`signed_physical_spline_refined_20261026b.json`, and
`signed_physical_spline_24bin_20261026b.json`.

Adding exact synchronous floor capacities to the N12 rectangle problem
lowers its W=-1,0,1 annulus values from4.393356,2.689041,.730872 to
3.464082,1.874813,.285880. Conditioning the guaranteed overlap on the
actual mass pair lowers the latter to3.464082,1.867810,.254488.
These are `signed_physical_spline_sync_20261026b.json` (7.41 seconds)
and `signed_physical_spline_adaptive_sync_20261026b.json` (3.16 seconds).
All total generator upper diagnostics remain positive.

## Physical point-model profile/scenario iteration

`signed_physical_scenario_policy_20261026b.py` uses the paired-mass
MILP as an adversary oracle, accumulates its actual mass vertices,
reoptimizes signed primal couplings for every stored scenario, and
updates the spline by a linear policy subproblem. The microscopic
truncated-tail QSR envelope and large independent channels are included
by quadrature. The physical annulus is represented by points, so this
remains a diagnostic even when every finite mass oracle is solved.

The first 43-angle/41-coefficient probe hit the artificial eta cap100
and put28 coefficients at +/-100 in 9.79 seconds. It is rejected as
coarse angular overfitting, not reported as a favorable profile:
`signed_physical_scenario_policy_20261026b.json`.

Using all170 angles, coefficient bound5 and N6 instead gives margin
-1.228273786 in44.96 seconds:
`signed_physical_scenario_fullgrid_20261026b.json`. With N12 and old
independent/QSR controls retained as pointwise alternatives, the margin
improves to -.566602049 for reserve .125 in503.51 seconds, and to
-.505063563 for reserve0 in294.52 seconds. The latter coefficient
range is approximately[-.86,1.77], so coefficient saturation is not
the cause. The files are
`signed_physical_scenario_12bin_mixed_20261026b.json` and
`signed_physical_scenario_12bin_reserve0_20261026b.json`.

The next running changed test widens the actual coupled annulus to
[.025,250] times max(1,|W|), with20 bins, allowing longer asymmetric
compensation cycles before assigning exterior channels. It uses raw
point costs for numerical conditioning: with paired +/- representative
marks the affine term cancels exactly. Three current-spline point tests
at W=-1,0,50 confirmed raw and centered paired-mass oracle values agree
to the printed precision. Honest rectangle checks continue to use
affine centering.

The widened run has now been stopped after four completed iterations:
the last two serialized coefficient vectors are bitwise identical.
The last pre-update oracle therefore verifies that exact accepted
profile, with point-model margin -.196455199. The final JSON records
this reason and its SIGINT termination explicitly; measured time
876.67 seconds covers the completed iterations and excludes an
interrupted subsequent oracle pass. It is
`signed_physical_scenario_wideband_20261026b.json`.

The finer run uses spline step .125 (81 coefficients) and379 sampled
angles, including40 floating-point near duplicates. Its slightly shorter
support is not a nested refinement. It was stopped after four completed
iterations and accepts the exact preceding coefficient vector checked
by the last completed pre-update oracle: margin -.1782324353, measured
completed-iteration time707.18 seconds. No sign claim follows. The JSON
`signed_physical_scenario_fine_angle_20261026b.json` records the accepted
vector, SIGINT boundary and excluded interrupted subsequent pass.
Independent mass oracles run in three worker processes. The six-angle
parallel smoke-test is infrastructure-only, without sign significance.

The next run restored nested support (85 columns), deduplicated to339
angles, and added the existing KP11 favorable tail as a nonnegative LP
column A psi_3. Its accepted last-oracle profile has margin -.1778740782,
with A=0, after641.22 seconds of completed iterations. This stable
negative basin was stopped explicitly; no background continuation is
claimed. See `signed_physical_scenario_favorable_tail_20261026b.json`
and `favorable_tail_profile_implementation_20261026b.md` for the
regularity, derivative bounds and actual-backward convention.

At z=0 its mass adversary selects the constant (.999,1.999) marginal
pair (or its swap), so the next changed test isolates actual known
stable shapes. `constant_pair_physical_refinement_20261026b.py/.json`
compares point-bin OT with product lifts under the known stable
conditional laws, including exact synchronous common-bin capacity.
At N20,40,80,160 the point costs are .156558,.090964,.064301,.053897;
the quadrature8 product costs are .217248,.118109,.075821,.058457.
The total12-case run took18.25 seconds. Quadrature4 and8 agree closely,
but no outward integration certificate is claimed. Original exterior
channels remain unpaid by these ANNULUS numbers; the existing profile
has about+.02127 outside cost at z=0. Thus refinement matters but does
not yet yield a favorable global cost. A40-bin fixed-constant-pair
profile iteration is active separately; it is expressly weaker than
the all-kernel mass oracle and cannot certify the original target.

`current_spline_c_transform_timing_20261026b.py/.json` compares the
new exact dual difference constraints at the current20-bin W=0 cost.
No tightening, adjacent constraints, and all constraints agree at
.174457471593879 to1.4e-15. Their measured times are4.54,8.46,10.48
seconds; the tighter formulations are slower on this example. They
remain optional and are not enabled in the next profile run.

For this specific physical family, radius admissibility is explicit:
R0(Y,W)=max(|W|,|Y|^(1/m)) satisfies rho/2<=R0<=rho, and every
numerical physical band is [epsilon,R]R0. Thus on ell<rho<R_* the
choice eta<epsilon ell/2 makes every finite bin original-exact,
including Y approaching zero. A fixed SCI clock dominates all residual
masses at that eta. This verifies the scaling-comparability portion
of the localized implementation interface, but supplies no generator
sign, positive exponent or full target conclusion.


The40-bin fixed-constant-pair profile iteration converged to sampled
margin +.357821228 in about106 seconds (see its final measured field).
This is NOT an all-kernel candidate: exact full paired-mass point
oracles already give positive generator values +.0651585,+.246744,
+.335944 at z=1,2,4. Their maximizing mass vectors are both lower at
small radii, then one coordinate upper beyond a threshold. At z=-2,-1,
60-second MILP limits leave positive global upper bounds while their
incumbents have negative generator; those gaps are kept explicit and
are not needed to reject this fixed-pair candidate. Files are
`signed_constant_pair_40bin_policy_20261026b.json` and
`signed_constant_candidate_full_mass_20261026b.json`.

A separate known-shape product-lift check on339 angles also shows
large angular-tail failures (worst normalized diagnostic about-7.55
near z=-77). This is `signed_constant_candidate_product_dense_20261026b.json`.
The quadrature is not certified, and these failures do not prove a
no-cost theorem. The changed next computation includes a finite family
of actual radial one-switch amplitude pairs. Its restricted scope is
recorded in every output; it is not silently substituted for the full
paired-mass box.

Assignment supplied an exact c-transform chord inequality, implemented
in the separate optional `mass_box_chord_tightening_20261026b.py`.
The20 exhaustive point/rectangle comparisons in `mass_box_chord_checks_20261026b.json`
preserve optima within1.43e-14. On the difficult40-bin z=-2 example,
60-second baseline/adjacent/multiscale runs return global bounds
5.5380/6.0705/5.7101; the best incumbent is3.50631. These valid extra
constraints do not improve this run's bound. They remain optional;
no numerical upper certificate is claimed from an incumbent.


The40-bin finite one-switch family converged at margin -.08957977465
(`signed_one_switch_40bin_policy_20261026b.json`). It adds actual radial
amplitude threshold pairs to the fixed-constant pair, but does not exhaust
the kernel mass box. The profile search is parked again: this remains
negative even in that restricted adversary class, and neither the
sampled numerical basin nor its sign is a universal no-cost theorem.

## Conditional-bin quantile upper matrices (new exact refinement)

`conditional_bin_quantile_transport_20261026b.md`, Git
85c2329e97d1683578fa4c34095ac354dd0ef8f9, derives sharp normalized
conditional quantile bounds from the density ratio and lifts every
physical-bin transport block by actual common/reversed conditional ranks.
The finite-u union construction supplies honest upper matrices independent
of the unknown bin masses. It retains the original paired-mass minimax.
Its optional partial stable-floor synchronization uses widened SHAPE ratio
(A-theta*a)/((1-theta)*a), with the ORIGINAL mass bounds and fixed
capacity theta*a*mu; these parameters are deliberately distinguished.
The full derivation review is
`conditional_bin_quantile_derivation_review_20261026b.md` (2a2c0c9...).
The independent code reconstruction is
`conditional_quantile_implementation_reconstruction_20261026b.md`
(17177050...). Both identify their scope; no full generator sign follows.

Using the current85-spline profile, N12 at z=-1,0,1 reduces rectangle
annulus upper diagnostics7.12894,3.95957,2.20437 to
2.47708,.874403,-.0334449. N24 reduces3.37157,1.45121,.420996 to
1.63509,.412063,-.392755. The latter took73.89 seconds. These include
finite-u and H2*h²/8 interpolation errors mathematically, but floating
function evaluations and MILP bounds are not outward-arithmetic proofs.
They exclude both exterior components and transport. The corresponding
JSON files are `conditional_quantile_current_spline_20261026b.json` and
`conditional_quantile_refined_current_spline_20261026b.json`.

Optional theta=.5 with the sharp widened ratio gives N12 values
2.72557,1.04348,.127037; this is worse than theta0 in these cases.
`conditional_quantile_half_sync_current_20261026b.json` retains the result.
The fractional-capacity helper was checked against all64 mass vertices
on30 saved point/interval cases; max discrepancy3.56e-15 in3.08 seconds
(`fractional_sync_mass_checks_20261026b.py/.json`).
All current range-maximum queries additionally match direct grid maxima
on32 deterministic random intervals per angle exactly in floating
arithmetic. An initial inactive-interval RMQ error was corrected before
these retained outputs; no erroneous large values are used as evidence.


The cheap conditional-rank orbit refinement is proved separately in
`conditional_quantile_orbit_selection_20261026b.md` (ad4f289...).
At the SAME128 u-cells, N12 z=-1,0,1 global-mode bounds
2.441195,.850445,-.053468 become2.438347,.846540,-.057102.
At N24,z=0 it reduces.41206255 to.41067966. This is a modest valid
improvement, not a sign certificate. The separate orbit probe retains
the frozen base CBQ code. Its full kernel/action/exterior limitations
are unchanged.

`all_dimensional_conditional_cell_transport_20261026b.md` (f0e3a523...)
extends the exact conditional-shape interface through Borel triangular
quantiles in every dimension. It distinguishes conservative Lebesgue
shape bounds from exact stable cell masses. Both this source and the
orbit lemma are reviewed in
`conditional_quantile_vector_orbit_review_20261026b.md` (7d50ffac...).
This is an all-dimensional CONTROL interface, not an all-dimensional
contracting cost.

A distinct exact continuous-dual outer-envelope reduction is saved in
`continuous_dual_semiconcave_envelope_20261027.md` (92fc84f...). It
normalizes null potentials, obtains simultaneous Lipschitz/semiconcave
extensions, preserves original paired signs, and uses exact stable
moments with the diagonal relation Phi+Psi<=0. The repaired prototypes
are audited in `semiconcave_continuous_dual_code_audit_20261027.md`
(7c0d8f97...). Their sigma=1 mean branch is fixed; all numerical runs
here use sigma1.5. The refined positive-curvature bound is.939387 rather
than the crude absolute derivative bound14. The N24,z0 prototype still
has only global outer upper1.198956 (incumbent.780191 after60s), worse
than CBQ's.412063. No incumbent is interpreted as a true action bound;
this numerical branch is parked.

## Active fixed-order obstruction probe, 2026-10-27 01:13 UTC

A genuinely changed analytic action now investigates high-contrast
phase-origin polarity at FIXED stable order, rather than more angular
profile sweeps. The previous Brownian-limit warning about finite velocity
capture is addressed by an odd spatial transport corrector. The additive
potential core is already proved in
`stable_backward_kernel_singular_potential_20261026b.md` (8f5091c...)
and independently audited by clock_hessian (8dcfac136...). Its weighted
backward heat-kernel construction works for every0<sigma<2 and
0<p<min(1,sigma), giving P~rho^(-p) and L0P=-phi~−rho^(-p-sigma).
I independently checked the whole proof and the exact primary time-one
Hou--Zhang derivative estimate.

The proposed all-joint perturbation bound with a small marginal epsilon
is C[r |Y|^(-p/(1+sigma))+r^(1-p)], r=epsilon^(1/(1+sigma)). It follows
from radial large-small-marginal splitting, compensated Cauchy at the
source, and the finite dominant-marginal density near capture marks.
A homogeneous transport corrector cancels the first singular term on
both sides ofY=0. Tube_adjoint is writing the independent derivation;
clock_hessian owns the finite-coordinate-cutoff cap/Dynkin and no-cost
interface. The intended bound is OFF theY=0 axis; it must NOT be stated
as a finite pointwise all-joint generator inequality there. At this
entry's timestamp the combined polarity/no-cost theorem remains under
construction and is not claimed here.
