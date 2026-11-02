# Root audit: exact-profile selection, binary defect and normalized clocks

Date: 2 November 2026. Reviewer: `/root`.
Status: CHECKED auxiliary statements in the scopes recorded below. The
unrestricted target in `../../launch_message.txt` remains unresolved.

This is an independent written reconstruction, not formal verification.
It follows complete reads of the candidates and their load-bearing displayed
proofs. The original target's hypotheses have not been enlarged.

## Frozen candidate versions and verdicts

| Candidate | Git blob | Verdict in its explicit scope |
|---|---|---|
| `physical_exact_profile_extreme_selection.md` (EPM) | `2fd20078ff6731c29ad0317dff66f41bcafe94cc` | NO GAP FOUND |
| `physical_binary_entropy_defect_measure.md` (BEM) | `7b933e227ccab023df16d8301cfc352ebfca9349` | NO GAP FOUND |
| `covariance_spatial_predictor_current.md` (SPR) | `f9e84092138cfd6075a62fc90b8aabc78c9c1ea6` | NO GAP FOUND |
| `entropy_uniform_normalized_clocks_and_phase_split.md` (UNC) | `7db234b38106f9b63e3518cd2e4763be7ec3e024` | NO GAP FOUND |

EPM also has the separate covariance worker audit, and SPR the separate
physical worker audit. BEM and UNC are being subjected to further independent
source and trace checks. The scope distinctions below are part of the verdict.

## 1. EPM: the exact-profile constraint is preserved by positive pasting

The premise is an actual nonempty class of controlled kinetic laws on a
finite horizon, with a fixed initial joint phase/label law and a prescribed
continuous function U that is a true square-integrable martingale. Its growth
exponent a satisfies 4a<beta<min(1,sigma). MRP is the proposed application;
the selection theorem is also meaningful under this premise on its own.

The smooth generator is bounded and jointly continuous in phase and weak-star
row action. For a converging cadlag phase path and relaxed controls with time
marginal dt, the action integrals converge: away from the countable phase
jumps, convergence is uniform over the compact action space. The common time
marginal controls those exceptional sets. The structural maximal beta moment
gives tightness and uniform integrability of the exact U-martingale tests.
Thus including the U constraint does not destroy compactness.

The occupied image deliberately excludes I. The initial joint law nevertheless
remains fixed in every competing path law. The successive affine-maximizer
faces produce an extreme occupied point without requiring a special
representation theorem. This is an extremum in the full admissible controlled
class, not an extremum in an unproved prescribed-feedback solution class.

At a stopping time, the two normalized H-weighted future segments are genuine
continuations: conditional optional sampling retains the original smooth
martingales and U, whose birth value is fixed by the birth state. The two
displayed perturbed kernels are positive probabilities. The prefix includes
the jump producing the stop; no physical jump is erased or introduced by
concatenation. The midpoint occupied point is exactly the original point,
because unweighted conditional pasting preserves all untagged one-time and
action-occupation averages. Extremality therefore gives the claimed
conditional future marginal identities, including birth-state localization.

Deterministic-time conditioning recursively gives full phase cylinders.
For a random birth, splitting by its position among the cylinder times is
valid. Every intermediate marginal is dominated by the actual marginal, so
no conditional transition is evaluated on an arbitrarily chosen null state.
The rational cadlag cylinders determine the full future phase segment.

The feedback assertion has a separate argument. Conditional future action
averages are functions of (t,Z_t). Their L1 difference from the present action
is bounded by ordinary time-translation differences of its predictable
density, which vanish. The closed state-measurable L1 subspace and a countable
action core then recover the relaxed feedback and its Borel barycenter.

The old marginals, source history and coefficient field are not preserved.
Their replacement is allowed in this auxiliary realization and must be used
consistently afterward. The exact U, initial joint law, original ellipticity
and the near-binary estimates are preserved. No universal right-process
family from every phase point or kinetic communication estimate is proved.

## 2. BEM: finite-time Jensen defects pay the Borel generator passage

The actual common Markov evolution makes B_t=b_t(Z_t) a reverse conditional
martingale in the future phase fields. Thus H(s)-H(t)=E(B_s-B_t)^2. On a finite
partition, the positive receiving measure is exactly

    (b_s^2 mu_s) P_(s,t)-b_t^2 mu_t
       = E[(B_s-B_t)^2 delta_(Z_t)].

Multiplying the original smooth martingale identity by B_s^2 is legitimate:
B_s is measurable in the physical past. The error in replacing the resulting
piecewise frozen B_s^2 by B_t^2 has time L1 norm at most
2 sqrt(T mesh [H(0)-H(T)]). Since the generator of a compact smooth test is
bounded even for the rough original row, this estimate is sufficient. It
does not use pointwise continuity of the row or an outgoing posterior trace.

For tightness, reverse the grid to obtain a bounded martingale. The discrete
square identity and the martingale-transform isometry yield

    E[sum (Delta B)^2]^2 <= 10 [H(0)-H(T)].

Cauchy--Schwarz with the actual maximal phase moment prevents escape of the
positive defect mass. Its limiting distributional identity uniquely determines
the measure on the CLOSED time strip, with both actual state-posterior faces.
In particular its total mass is precisely H(0)-H(T), not merely bounded above
by that quantity. The label-weighted forward equation uses the same Borel
feedback row; subtracting gives the nonnegative risk source equation.

The resulting measure D is small, O(alpha), for the sharp-profile family.
This does not yet identify D with an ordinary same-time jump density. Nor
does the weak equation alone provide a transition kernel on D's support.
An actual clock/born-path realization is a separate pending result.

## 3. SPR: the stable floor removes velocity labels at an explicit rate

The original martingale bracket bounds every physical receiving increment
of U; clipping decreases their squares. On |v|<=R, the original kernel to
the fixed receiving ball B1 is bounded below by a constant times
(1+R)^(-d-sigma). Jensen's inequality therefore compares the clipped profile
with its UNWEIGHTED receiving-ball average q(t,x). The tail is paid by the
actual beta moment. Optimizing

    eta(1+R)^(d+sigma)+R^(-beta)

gives the stated exponent beta/(d+sigma+beta). The error transfer to a fixed
moderated observation follows by conditional L1 contraction and both
translation inequalities for its positive convolution. The squared-current
difference has only bounded factors and a single shifted conditional error;
no unavailable derivative of q is used.

This proves an approximately spatial predictor and a fixed-scale current
replacement. Its residual covariance Cov(q(X),k|O) can still be nonzero,
because the velocity response can reveal position. The predictor has no paid
transport derivative or forward-martingale property. These limitations are
essential; a positive current is not removed just by instantaneous jump-flatness.

## 4. UNC: uniform normalized moments and a positive source split

UNC is in the INHERITED scalar bounded-jump whole-graph/source setting, not
the all-dimensional EPM setting. The source count is the original marked
Poisson count and the future filtration is the same one as RTP/FPE.

For every h, the normalized posterior hA_h is bounded by the SAME reverse
count martingale E[N_T|G_t]. Reverse Doob gives a uniform supremum bound
without a count of T/h windows. For the integrated ordinary posterior clock,
truncate a_h and use its future tail as a legitimate future-measurable test.
Dual projection transfers its increasing Stieltjes integral to the actual
shot noise, whose integrated mass is at most N_T. Holder then gives the
uniform pth clock moment p^p E N_T^p. This is an integrated-clock bound;
it is not uniform absolute continuity in time or a stopping-time modulus.

The normalized reverse semimartingale identity bounds its martingale part
by the count martingale, the integrated posterior clock and N_T. The resulting
quadratic-variation moments, followed by Ito for
F_h(y)=h psi(y/h)/log(1/h), give all finite uniform moments of the NORMALIZED
full reverse entropy cost. The derivative bound is uniform; the curvature
need not be uniform. The full source jump, including its simultaneous
martingale component, is retained.

In the exact original-row full-phase equation, multiply by h/log(1/h).
The kinetic generator on a compact smooth test is bounded. Its term and the
generic actual entropy faces vanish, using the actual shot-noise Jensen
bound. The difference a log(1+a)-psi(a)=a-log(1+a) has bounded ordinary mass
before normalization. This proves the distributional positive split

    Ehat + Rhat = q beta_source,       0<=q<=1.

The source log densities are uniformly integrable because the same coherent
entrance mass has an integrable logarithm. Fixed physical bands vanish after
this normalization by JRS and interpolation with the higher moments. The
postphase in the split is FPE's actual postphase, not a convenient prephase.

The weighted entropy measures can concentrate from the ordinary Borel graph
onto a source trace outside it. Testing their weak convergence by that graph
indicator would be invalid. The split therefore does not prove Ehat=0.
Even that conclusion would pay only the leading logarithm; the required
additive-constant dissipation bound remains strictly stronger.

## Interface at the first audit

Exploit EPM/BEM on their ONE selected full-row law, while retaining the exact
continuous U for microscopic observation limits. A genuine forward-adapted
clock for D would supply legal source-born continuations; the later BQC
audit below pays this step. The essential
unpaid step is still a positive, structural communication gain from kinetic
transport and the lower stable floor. All observations, labels, rows and
time/exit faces must belong to that same law.

## 5. Subsequent root reconstructions: actual clocks and full-floor calibration

The following additional complete proofs were read and independently
reconstructed before the second milestone. Verdict: NO GAP FOUND in their
explicit auxiliary scopes.

| Candidate | Frozen Git blob |
|---|---|
| BQC, `covariance_binary_defect_clock_representation.md` | `524284a912dfcebb358b3c0db9a0af5ae3272e8f` |
| SHC, `covariance_shannon_defect_clock.md` | `953efcd947d914079f3c6a2d50c69839c128d0c3` |
| OVR, `physical_observation_variance_source_response.md` | `159a21989afd5bfb10c89d7ff5b854475d0e77bb` |
| FFC, `covariance_full_floor_short_time_calibration.md` | `031aa3c6852da8bcf87ebdf32628998edf10ae25` |
| CRC, `entropy_canonical_reverse_source_compensator.md` | `5161053d37eb2bb9dba8def98b154da97496bd6f` |

For BQC, the raw future fields satisfy G_t=join_(s>t)G_s by cadlag phase
paths. This makes the actual posterior L2 right-continuous at deterministic
times. Reverse usual completion requires the physical-left version, so the
possible terminal information jump is added explicitly. Realized bracket
prefix sums prove forward adaptation of the reflected optional clock; its
reverse formula alone would not. The physical postphase is a predictable
reverse test, which pays the weighted bracket limit. The exact conditional
risk identity and one exponential inverse-level stop then provide a genuine
source-born continuation without any unsupported receiver value.

For SHC, bounded-curvature convex approximants have increasing remainder
differences. Their finite terminal means imply uniform path convergence of
the actual clocks. The jump is KL(B_pre||B_post) in physical time, with that
specific orientation. The entropy source is not merely a curvature multiple
of quadratic variation. Its total mass bounds and its domination of twice
the quadratic source follow from explicit convexity, including endpoint
limits. This supplies an actual entropy clock and its own born-path kernel.

For OVR, n-q^2/p is exactly the variance of the latent ordinary posterior
under the one observation. Its integral changes by the negative frozen
current and the actual defect mass. Hence the two observation-variance faces
are indispensable. State-only feedback gives exact equality of I and B
currents; conditional contraction permits the bounded terminal harmonic
predictor replacement. The chronological response bounds pair the real
terminal predictor with a genuinely compensated finite-annulus score. They
do not identify its continuation defect with zero.

FFC is a genuine full-floor countertest of an OVERSTRONG intermediate bound.
Convolved density derivatives hold in L1 because sigma>1 pays the first
velocity moment. Student moderation pays every shifted quotient. Strong L1
convergence of p_t(beta_t-beta_0)/t controls the quadratic error and the
integrated current derivative. The transport term cancels by the stated
parity, while the surviving term is strictly positive by the stable
Dirichlet form. The spatial sign classifier gives L(T)<=C T^(1+sigma).
Thus the frozen current of order T^2 exceeds any uniform short-time linear
or rare-entropy source payment. Duration tends to zero; normalized geometry
is not fixed. The target theorem is not refuted.

For CRC, the reverse PREmartingale value is a strict marked-future
functional. The continuous projected clock permits its dual pairing, and
the actual pressure-age layers approach each source from the physical
right. This identifies the canonical reverse predictable compensator by
all L2 tests. The ordinary-age proof independently yields the same limit.
Predictable compensation of the already proved source-event jump identity
then extends the entrance-atom formula to every compensator jump and
separates its continuous sector. Neither this classification nor its
moments pay the logarithmic entropy balance.

FSC and SCB are root-authored new results and therefore use their separate
physical-worker audit receipts, rather than treating this root reconstruction
as independent review of its own proofs. Their precise receiver colors and
disjoint-category scope remain part of their statements.
