# Research checkpoint — second 30 October 2026 window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour research window CLOSED at its fixed deadline. No complete unrestricted proof or admissible counterexample.

## Repository and fixed execution window

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; GIT_SYNC COMMIT_AND_PUSH. Recovered head 6dfe5ae886692242db39612787ae69063262c6ec, complete 3270-entry remote tree; base tree 00665cc0bc24614000d6522439b82abd25d3aea5. Local selected-source workspace: /workspace/scratch/150e915656ec/nonlocal_kinetic_KrylovSafonov. No initial local checkout or unrelated work. Direct clone failed at configured proxy; authenticated GitHub connector reads and complete-base-tree commits are available. Preserve all unmaterialized entries and use expected-head non-force updates. No AGENTS.md exists in recovered tree.

EXECUTION: AUTO. New PROJECT_WINDOW_BUDGET 8 hours, including orientation. OBSERVED START 2026-10-30T14:32:40Z; FIXED DEADLINE 2026-10-30T22:32:40Z (Etc/UTC). Keep this deadline fixed across resumptions of this run. The explicit eight-hour authorization supersedes legacy four-hour wording and all earlier expired windows.

CURRENT_RESUME_POINTER: Read the Final mathematical state below and research/2026-10-30-second-window/root_final_continuation_obligations.md. RAC/RDG now share one labeled actual-law current gate. ZTD proves zero-temperature diagonal conversion has critical coefficient one; FAD shows the missing strict gain must use lower small-jump activity. Corrected ABV requires inward row-box admissibility and still lacks scalar coercivity. Final execution timing is recorded at the boundary below.

## Exact authoritative target

Source: launch_message.txt at recovered main, exact marked block:

<TARGET_PROBLEM_BEGIN>

```latex
Fix $d\geq 1$, $s\in(0,1)$, and $0<\lambda\leq\Lambda$.
Write $B_r=\{z\in\mathbb{R}^d:|z|<r\}$ and set
\[
&#x20;   D=[0,1]\times B_1\times\mathbb{R}^d,
&#x20;   \qquad
&#x20;   Q=(0,1]\times B_1\times B_1.
\]
Let $K(t,x,v,v')\geq 0$ be a measurable kernel satisfying
\[
&#x20;   K(t,x,v,v+w)=K(t,x,v,v-w)
\]
for every $(t,x,v)\in Q$ and $w\in\mathbb{R}^d\setminus\{0\}$,
together with the ellipticity bounds
\[
&#x20;   \lambda |v'-v|^{-d-2s}
&#x20;   \leq K(t,x,v,v')
&#x20;   \leq \Lambda |v'-v|^{-d-2s}
\]
for every $(t,x,v)\in Q$ and $v'\neq v$.
No continuity or small-oscillation assumption is imposed on the
dependence of the kernel on $(t,x,v)$.

Suppose that $f:D\to\mathbb{R}$ is bounded and is a classical solution of
\[
&#x20;   \partial_t f(t,x,v)+v\cdot\nabla_x f(t,x,v)
&#x20;   =
&#x20;   \operatorname{P.V.}\!\int_{\mathbb{R}^d}
&#x20;   \bigl(f(t,x,v')-f(t,x,v)\bigr)
&#x20;   K(t,x,v,v')\,\mathrm{d}v'
&#x20;   +h(t,x,v)
&#x20;   \qquad\text{in }Q,
\]
where $h\in L^\infty(Q)$ and the principal value is taken at $v'=v$.

Do there exist constants $\alpha\in(0,1)$ and $C<\infty$,
depending only on $d,s,\lambda,\Lambda$, such that every such solution
satisfies
\[
&#x20;   \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
&#x20;   \leq C\left(
&#x20;       \|f\|_{L^\infty(D)}
&#x20;       +\|h\|_{L^\infty(Q)}
&#x20;   \right)?
\]
Establish or refute this estimate uniformly over all kernels satisfying
the stated hypotheses.
```

<TARGET_PROBLEM_END>

## Contract

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, uniformly for every stated measurable increment-even stable-comparable kernel and bounded classical solution; constants depend only on those parameters. Disproof requires one fixed parameter tuple for which every alpha in (0,1) and finite C fails. Increment evenness is not source-receiver symmetry. Add no regularity, factorization, density, contrast, moment or geometric premise. Preserve the inherited classical interface: local C1(t,x), C2(v), compact-continuous derivatives, and bounded measurable exterior velocities; no broader conditional-PV convention is certified.

Critical interfaces: actual original classical realizations; same-law estimates; fixed structural constants; both ancient anchors and sharp spatial classifier; finite-mark removal; coupled cutoff/alpha limits; exact forward-generator identification; retention of physical time and position.

## Recovered evidence and next action

Previous complete checkpoint: research/2026-10-30-second-window/initial_checkpoint.md. README.md is the established overview. Consult research/2026-10-30-window/README.md and SOURCE_INDEX.md, and its root_final_continuation_obligations.md before using inherited conclusions.

Strong inherited facts: NCF/SSN common sharp-field law and O(alpha) curvature/source/energy budgets; Gaussian-born positive-source system; exact recent-cohort entropy and age equations (RTE/RAD); local all-order absolute spatial flux (LFX). All are conditional reductions or properly scoped partial results, not a solution of the unrestricted target. Remaining bridge: spatial communication or same-law tagged scalar forward identification.

NEXT_ACTION: reconstruct the actual recent-cohort age-direction entropy equation and estimate its transport commutator using full ancient common-field dynamics, retaining age damping, physical-time traces, local boundary flux and source histories through smoothing removal.

ALTERNATIVE_ACTION: exploit the exact positive fractional-potential mass equation or a geometric regularity consequence of fresh-source dynamics to exclude the readable physical-time spatial label.

## Work and persistence

Root owns checkpoint, overview, summary and upstream publication. Independent workers receive precise mathematical obligations and write in research/2026-10-30-second-window/. Initial target and timing recorded before substantive route work. Research remains active; auxiliary results below do not resolve the unrestricted target.


## First mathematical milestone — active second window

- USP: one exact 2-W weighted population is uniformly equivalent to the original prior, with bounded positive Gaussian self-source from time zero and total birth mass at most one. Both colors share its row. Nonzero initial data and distinct age-conditioned history rows are retained. Proof geometry_bounded_source_uniform_prior.md; independent reconstruction root_audit_uniform_source_and_positive_potential.md.
- LVM/LMT: local spacetime moments p<1+sigma are paid at every order with the exact stated initial/source moments; sigma>1 includes the local second moment. An additive stable law with zero or Gaussian initial velocity makes p=1+sigma sharp. Independent reconstruction root_audit_local_moments_and_observed_covariance.md.
- VOC: retaining a finite-variance velocity observation pays the transport covariance without original velocity moments. Removing that observation is not justified.
- DSP/PRC: in d=1 a stable-tail positive potential gives a bounded phase reaction relative to the SAME potential, while keeping the exact nonstandard current. A sigma<1 static auxiliary example shows the coefficient bounds and zero reaction mass alone cannot yield communication; it is not an original law. Independently reconstructed.
- CBP: a time-dependent finite-rate scalarization plus one weighted Brownian observation compares the ENTIRE observed birth path in both entropy directions, with cost C epsilon^(-sigma) T^(1+sigma-sigma H) for 1<H<1+1/sigma. It retains the initial right velocity derivative. Positive-age observation and Borel label stability remain unpaid. Independent audit geometry_audit_coherent_birth_path_entropy.md.
- EPD: a positive singular source forces superlogarithmic signed age-integrated transport commutator PLUS spatial cutoff flux, with smoothing removed at fixed positive age cutoffs first. This creates a precise at-most-logarithmic upper-bound success criterion, not such an upper bound. Independent reconstruction root_audit_entropy_production.md.

All new paths are under research/2026-10-30-second-window/. The current SOURCE_INDEX.md freezes exact source hashes and review scopes. No complete unrestricted proof or admissible counterexample has been obtained.

UPDATED NEXT_ACTION: use the full actual jump/ancient-field source relation to bound EPD's signed production at most logarithmically, retaining the physical-time and spatial boundary terms. The globally bounded USP denominator removes the previous n-dependent population approximation. Separately test whether CBP's coherent observation has a trace event stable enough to exploit scalar communication. Neither raw density nor Borel-label stability may be assumed.

## Upstream persistence receipt — first active milestone

The first new-window milestone was committed and main was updated by an expected-head non-force operation: 0a2a01c2d7cb9fe614f22b09a4f7be3bfe9db387, tree 16000c64070746751b5b2665a8e52df6e436a15f. Complete-tree comparison verified 3290 entries, every one of 22 snapshot files, and no unrelated upstream blob changes. Research continues within the unchanged 22:32:40 UTC deadline.

## Second mathematical milestone — active at 15:53:47 UTC

Elapsed wall time at this observed clock: 1 hour 21 minutes 7 seconds. The fixed deadline remains 22:32:40 UTC. Research continues; this is a persistence milestone, not an execution boundary.

- **GMS/QOC:** The exact spatial bit can be retained under fixed-horizon large-jump suppression and compact initial conditioning. The actual 2-W population then has global moments, bounded positive base source, a compact increment receiving matrix of full rank, and postbirth coverage at every stable order. GMS pays EPD's spatial infinity. QOC uses the actual lower jump intensity to prove stretched-exponential inverse old-cohort densities, allowing entropy transfer from the original prior to a fixed positive-age cohort with only an additive log of the prior entropy.
- **SCD/LTC:** Above sigma=1, centered linear tests give a sharper local second moment for short Gaussian-born cohorts. On GMS at every sigma, exponential original velocity moments reduce the transport-covariance coefficient to O(log^2(1/h)), uniformly through arbitrary common observation. The spatial logarithmic gradient remains unpaid.
- **OCE/OBE:** The signed observed collision remainder is at most C R^(-sigma) times recent mass even when conditional rows differ; its common-row entropy term is kept nonpositive. Fixed-scale receiving-source entropy is bounded using only the bounded BASE self-source and logarithmic moments. The exact Shannon subtraction H_phase-H_base is the conditional velocity entropy; its signed source term must be retained, without an infinity-minus-infinity operation.
- **FVO/IMO:** One explicit isotropic finite-variance rational observation is ordered by convolution as its scale increases, has the bounded log scores needed by OCE, and is itself a stable-dominated actual finite jump channel on full-tail laws. Its compact matched alternative applies to GMS. At R(h)=h^(1/sigma), the simultaneous collision bound is C/h and the covariance coefficient is O(h^(2/sigma-1)); only the common OBSERVATION-scale derivative has favorable sign.
- **ACS/ACE:** The averaged counting weight A_t=integral_0^t 2^{-(N_t-N_u)}du gives population 1+t-A_t, uniformly comparable to the original prior, and actual source qA_t/2 at the receiving state. Uniform exponential moments of qA pay matched observed phase-source entropy. The exact recent weight is 1+(A_(t-h)-A_t)/h, whose raw entropy is at most C+log(1+1/(qh)). At fixed q the path-space entropy can diverge logarithmically; at qh bounded below the changing-source family is uniformly integrable. Neither statement substitutes for fixed-source RSE.
- **CLO:** The entire-path comparison extends to a critical logarithmic velocity-observation profile. Its first log-power threshold is sharp for that protocol: at and below it two distinct additive scalar laws have mutually singular observed continuous paths. Conditioning on no fixed large jumps preserves this negative result. This is not a counterexample to the Holder target.

Independent frozen-scope audits are recorded in the current index, including root_audit_source_moments_and_observed_entropy.md, age_audit_critical_logarithmic_observation.md, flux_audit_finite_variance_scale.md, age_audit_isotropic_observation.md and age_audit_exact_counting_entropy.md. Exact source hashes, rather than these summaries, identify reviewed versions.

CURRENT_NEXT_ACTION: On a FIXED full-rank source law, derive an actual signed phase-minus-conditional-velocity cancellation or another kinetic estimate for EPD's unblurred spatial production. Keep physical-time traces. Do not replace fixed-age smoothing removal by a radius/age diagonal, differentiate a changing source as if only its observation changed, infer density from phase potential coefficients, or assume global monokineticity from a singular-part normal. A generic phase-entropy closure is ruled out by inherited genuine phase-singular laws; spatial structure must enter any valid argument.

SECOND_MILESTONE_PUBLICATION: committed and verified on upstream main at 15:56:41 UTC as 5b641c645ac782cbae6b9cf57043e87f16ee2932, tree 7bf5ed9025265bae9027e16f59a825ddeb4c88c2. The expected-head non-force update advanced the first milestone. Complete-tree verification checked all 39 snapshot files, 3307 entries, and no unrelated blob changes. This receipt was appended locally after verification and enters the next ordinary milestone.

## Third mathematical milestone — active after 17:02:39 UTC

The observed clock at 17:02:39 UTC gives elapsed wall time 2:29:59.
The fixed deadline remains 22:32:40 UTC. This is a persistence milestone;
the research window continues, with the exact target unchanged.

- **HSC/CSV:** On the old singular-base hyperplane, the common rational
  velocity-observation factors cancel in the source log ratio. A bounded
  receiving normal density pays the remaining logarithmic singularity.
  The whole positive phase birth cost is uniform in velocity scale and
  age, and on a compact Lusin source carrier it tends to zero. The full
  source logarithm can tend to negative infinity; it is not split into
  undefined infinite terms. Base smoothing is removed at fixed positive
  age and velocity scale, including fixed-age-interval integration.
- **RSC/TSE:** All retained births on a fixed source set give positive
  recent coverage there as spacetime measures, without a quantitative
  lower bound. A DIFFERENT fixed transverse subsource has bounded
  incoming and receiving velocities, a fixed normal gap, and a uniformly
  full-rank receiving matrix. Actual upper stable maximal bounds and
  continuity of the Lusin hyperplane give recent carrier mass at most
  C h. Its positive logarithmic and small-power birth terms divided by
  age are integrable. Zero recent carrier mass is admitted; coverage
  from the all-mark source is not transferred to the transverse one.
- **PCE/WPP:** One fixed structural power p>1 makes the different-row
  collision at R=h^(1/sigma) at most C p(p-1)H_p/h and absorbs it into
  age damping. The inverse-age cap pays the weighted initial trace.
  The remaining ordered production I(b) satisfies
  I(b)>=b^(p/2)H_p(b)-C b^(p/2+p-1), with H_p(b) tending to infinity.
  Therefore I(b)/b^(p/2) tends to positive infinity. An upper bound by a
  constant would close this singular-source contradiction; it is open.
- **CEP/NCT:** The conditional entropy has a positive kinetic current
  plus an L1 observation error; Gaussian noise cancels that error exactly.
  A finite free-flight example nevertheless has a negative singular
  boundary trace, even where old and recent conditional velocities agree.
  Positivity of the current or smallness of its error is not a trace theorem.
- **SMR/PCH/OCL:** Small actual marks reduce to finite bounded posterior
  diffusion matrices with a pointwise fourth-order error and an absorbable
  entropy cost at the chosen age scale. Recent and old coefficient heat
  potentials have different coercivities. The exact linear old potential
  retains an O(p-1) endpoint and O((p-1)^2) Fisher debit. Finite covariance
  faces and parameter derivatives remain part of its obligation. A new
  full-matrix covariance formulation is under active derivation; it is
  not included as an established rectangle result.
- **GHO/KOU:** A Gaussian convolved with a small infinitely divisible
  polynomial-tail noise has globally proved derivative and shift bounds,
  favorable increasing-observation signs, integrable fixed transverse
  birth costs, and an exact Gaussian current plus an arbitrarily small
  heavy current. The shifted fourth-derivative remainder was corrected
  during audit and is paid by the chosen positive age power. Separately,
  a positive stationary-OU full-phase observation gives an EXACT standard
  kinetic current at the natural age scale and pays collision entropy.
  Its position blur is genuine; its source budget is still unproved.
- **AJO/FLC:** Actual counterdiagnostics delimit these routes. FLC uses
  an inherited genuinely phase-singular law to rule out unconditional
  separate conditional-source cancellation. AJO uses an actual constant
  compound-Poisson law and first transverse births: raw recent carrier
  mass is zero, yet source entropy diverges under IMO/GHO/KOU joint blur.
  AJO lacks the stable lower bound and is not an admissible target
  counterexample. It proves that the remaining joint-source estimate
  cannot follow just from HSC/TSE geometry and upper bounds.

New independent reconstructions include
root_audit_singular_source_and_power_interfaces.md,
root_audit_gaussian_bridge_and_power_requirement.md,
geometry_audit_kinetic_ou_observation.md, and the precise source/escape/
power/current audits in the current index. The index freezes current
Git blobs; audit files retain their explicitly reviewed versions.

CURRENT_NEXT_ACTION: Use the STABLE LOWER BOUND to pay WPP's ordered
transport production or to derive a valid covariance rectangle at a
fixed coarse velocity observation. A fixed-velocity relative power
bound would imply base uniform integrability by data processing, and
RSE would contradict recent carrier escape despite the newborn source
being base-dominated. Its proof must keep the physical-time edges,
auxiliary covariance faces, small-mark error and source order of limits.
Alternatively prove the genuinely new joint-source bound for KOU using
additional lower-noise information. Neither the finite matrix nor the
exact standard current alone supplies this bound.

TARGET_STATUS: UNRESOLVED. No complete unrestricted proof or admissible
counterexample. The new fixed eight-hour authorization remains active.

THIRD_MILESTONE_PUBLICATION: main was advanced by expected-head non-force
update and verified at 17:10:20 UTC as
94ce533855d00683fb3f81a63b712d89f5087cbc, tree
641364e6242cff016a81ff464c1333ae3013d860. All 63 snapshot files and
3331 full-tree entries were checked; no unrelated blob changed.
This post-publication receipt is local until the next milestone.


## Fourth mathematical milestone — active at 18:06:44 UTC

Observed elapsed wall time: 3 hours 34 minutes 4 seconds. The fixed
22:32:40 UTC deadline remains unchanged. This is an intermediate
persistence milestone; research continues and Target v1 is UNRESOLVED.

- **HPR/MCF/SLR:** The primary local Hao-Zhang heat rectangle is now
  reconstructed through its exact amplitude difference, logarithmic
  telescope, physical traces and fine edge. Relative Gaussian
  same-lag comparison fails even after amplitude averaging (GAE).
  SLR repairs that particular step by a smaller-lag recursion terminated
  by the actual fixed-age cap. Full covariance flux MCF has favorable
  lower Loewner faces. None pays a complete nonlocal rectangle.
- **SMT/FHD/SOL:** A genuine full elliptic row has normalized small-mark
  matrices with bounded logarithmic derivative yet a divergent
  amplitude-difference telescope under a static prior (SMT). This is
  not an actual occupation counterexample. FHD separates the integrable
  shrinking Taylor error from the remaining tail and label-derivative
  Hardy costs. SOL shows that freely sheared coarse noise can reveal
  hidden velocity at the fine edge; a fixed-background entropy limit
  cannot be substituted. RPC improves the moment coefficient in the
  spatial Fisher debit but does not pay its source trajectory.
- **GTC/SLC:** Bounded Gaussian endpoint tilts have uniformly elliptic
  continuous martingale bridges in every velocity dimension. A scalar
  tail map turns their size mixture into ONE fixed stable Poisson clock.
  SLC marks an EXISTING canonical actual law, proves Poisson future
  independence, and disintegrates it causally given that clock. Its
  Mecke/Palm insertion identity gives the exact product endpoint
  compensator for conditional iid replicas. Thus this coupling now
  retains the COMPLETE original law at infinite activity, without
  uniqueness or a measurable-coefficient weak-limit passage. Independent
  reconstruction found no gap. This does not identify a scalar forward
  equation for the original tagged population.
- **JKE/KRE/FSC/OBC:** The simultaneous replica kernel is stable-comparable
  in the full joint dimension, with explicit constants. Actual inverse
  velocity-spread moments exclude all clock-dependent affine hyperplanes;
  conditional pair energies and all-order kinetic inverse energy follow.
  A radial corrector pays a full-position convex crossing test, giving
  spatial pair energy. OBC fills all actual jumps, proves a continuous
  operational martingale with uniform ellipticity, and derives exact
  physical endpoint Gaussian-barrier bounds and all required negative
  clock moments. Its base Palm identity is exact. These are positive
  concentration exponents, not spatial density/UI or common-position
  conditional spread. Physical kinetic transport uses the singular
  inverse-clock measure, while bridge covariance uses operational time.
- **BPF/PMR:** Bounded conditional velocity support pays the determinant
  pressure third flux without inverse-weighted fourth moments, but
  hard velocity killing produces an uncontrolled positive reaction;
  an actual killed constant-coefficient test proves this obstruction.
  Bounded projective moment observables avoid killing, retain exact
  affine-hyperplane kernel detection, and have a strictly positive
  full-rank collision source with bounded loss. A scale-resolved and
  compact-test determinant continuation is active. Its spatial flux and
  zero-heat boundary are not declared paid.

Frozen independent reconstructions are in
root_audit_covariance_rectangle_and_relative_edges.md,
root_audit_actual_clock_and_kinetic_energy.md,
root_audit_projective_reaction_and_pressure_killing.md,
geometry_audit_same_law_clock_lift.md, and
geometry_audit_joint_clock_kernel_and_spatial_crossing.md, with the
additional exact-source audits linked in SOURCE_INDEX.md.

CURRENT_NEXT_ACTION: exploit the new SAME-LAW common clock or bounded
positive moment-matrix reaction to obtain an actual spatial trace or
relative uniform-integrability bound. The clock/endpoint estimates
must not be conditioned on an exact common position without proof.
The compact matrix route must use all stable scales, since a single
fixed positive receiving source is compatible with finite-activity
no-jump singular occupation. Independently, test a projected terminal-
time amplitude rectangle with its exact clock/Palm weights; the
critical Hardy term and changing projection must be retained.

PUBLICATION_STATE_FOR_THIS_MILESTONE: local snapshot preparation after
verified upstream main 94ce533855d00683fb3f81a63b712d89f5087cbc.
A separate receipt will record the actual commit and verified update.


FOURTH_MILESTONE_PUBLICATION: verified on upstream main at 18:09:44 UTC
as 952bdb76cf7f44ba3d6aaf1e2b9a2f49c1be936a, tree
e5698fb53922c2913f57c8fd2b3572a7c3eb7cfe. The expected-head non-force
update preserved all unrelated upstream blobs. All 91 snapshot files
and 3359 complete-tree entries were checked. This post-publication
receipt enters the next milestone. Elapsed wall time at verification:
3 hours 37 minutes 4 seconds. Research continues to the SAME fixed
22:32:40 UTC deadline; no execution boundary is asserted here.


## Fifth mathematical milestone — active at 19:07:19 UTC

Observed elapsed wall time 4:34:39. The original 22:32:40 UTC deadline
remains fixed. This is an intermediate preservation milestone; research
continues and the complete target above is unchanged.

- **ABR/GPR:** Actual constant-row stable reference laws satisfy the full
  projected quadratic clock rectangle. GPR handles every deterministic
  phase starting point and bounded history labels independent of the
  terminal parameter. Conditional Gaussian regression, rotating Gaussian
  observation subspaces and two separated past clock windows pay the
  band sum. The theorem is not transferred to arbitrary evolving rows.
- **PHR/GNI/WOR:** Genuine admissible rows with artificially frozen priors
  defeat the geometry-only projected telescope; global slab/ellipsoid
  concentration is insufficient. The full operational Gram matrix and
  a finite weighted operational fine edge also do not repair that
  frozen-prior defect. None is an actual-law target counterexample.
- **CMR/CTR/RPA/RPE:** Compact positive matrix gain, a convex corrected
  temperature defect and small rank-power entropy have exact source and
  Hessian budgets. The naive temperature defect is nonconvex in dimension
  at least three. The higher-power rectangle pays its physical and
  temperature faces, leaving its raw spatial heat derivative.
- **CGR/GHT/FCM:** One coherent actual full-stable Gaussian moment family
  gives exact mass normalization, mixed current, source coercivity,
  higher-power temperature payment and scale identities. Full covariance
  transport retains the signed mixed derivative without an absolute
  debit. Its Gaussian Schur variance R2, rather than retained velocity
  variance v, controls the source. On the ordered face R2/v tends to zero.
  A proposed scalar Young shortcut had the wrong heat sign and was
  withdrawn immediately; only its valid kinetic-cone conclusion remains.
  The full-stable family projects only x onto a torus, avoiding unassumed
  velocity moments without suppressing large jumps.
- **Scalar and feature diagnostics:** A coherent scalar boundary layer
  satisfies the paid positive-heat inequalities but retains raw defect
  one. A free-flow Cantor example shows that moving sheared-feature rank
  entropy can tend to zero while raw base singularity remains. These
  disprove those trace inferences, not the exact target.
- **DGC:** Actual exponentially discounted transverse-source cohorts obey
  h n_h<=mu, an exact damping equation, linear carrier escape and all
  finite source-ratio moments at ONE fixed Gaussian velocity width.
  The direct even-row Gaussian collision bound and ordered spatial
  passage give H_h<=(2h/p)P_h^*+C[h^(p-1)+h^(2-p)], while H_h diverges.
  Thus h P_h^* diverges. The sufficient signed upper bound P_h^*<=C/h
  remains open. This route needs no derivative in the age parameter.
- **BIE:** For every bounded positive endpoint tilt, the exact critical
  energy is integral E|J-I|^2/(1-u)=2 Ent-|b_0|^2. The terminal Jacobian
  tends to I in L2 for merely measurable tilts. Its intrinsic gradient
  energy is at most 4(M/m)Ent. Scaling to actual bridge coordinates and
  mixing arbitrary prehistories at fixed position yields integrated
  velocity Fisher and projected covariance-gradient bounds. The latter
  use the ACTUAL position marginal and do not supply a spatial density.
  An unweighted infinite sum still diverges; the q-dependent baseline
  and changing physical directions remain part of the obligation.

Proofs and frozen independent audits are listed in the current source
index, including root_audit_projected_clock_rectangles.md,
root_audit_rank_entropy_matrices.md, and
root_audit_temperature_cohort_bridge_operational.md. These audit exact
auxiliary scopes, not a complete proof of the target.

CURRENT_NEXT_ACTION: exploit actual evolving-prior structure in a signed
coefficient-potential/current identity, or the exact matrix-source
Bregman cancellation, to pay the ordered spatial face. A weighted
operational bridge estimate must control its changing q-dependent
baselines and retain the same physical source. The current three workers
are operational_clock_rectangle, bridge_intrinsic_energy and
matrix_source_trace; each has its precise unresolved interface.

ALTERNATIVE_ACTION: combine the full-covariance source identity with
posterior compatibility, keeping its exact 00-entry cancellation and
conditional variance. Do not replace that variance by v, infer spatial
uniform integrability from endpoint concentration, or interchange the
fixed-observation and vanishing-age limits.


FIFTH_MILESTONE_PUBLICATION: verified on upstream main at 19:11:42 UTC
as 7d6851ff8dc81915f6f078cb65b61700a12557de, tree
55b11588e29b4d789fbcc4d4962ef95be7b8316a. Complete-tree comparison verified
all 114 frozen snapshot files and 3382 tree entries, with no unrelated
upstream blobs changed. The expected-head non-force update succeeded.
Elapsed wall time 4:39:02; research continues within the fixed deadline.
This receipt was appended after verification and enters the next ordinary
milestone.


## Sixth mathematical milestone — active at 20:04:04 UTC

Observed elapsed wall time 5:31:24. The fixed deadline remains
22:32:40 UTC. Research continues; the exact target remains UNRESOLVED.

- **SDK/SDR (new actual representation):** Every normalized even bounded
  Gaussian tilt p=f g has an explicit uniformly positive bounded Stein
  kernel. Split off epsilon g; the remaining centered density has the
  positive secant stress M_r, div M_r=-z r, and M_r<=C g I. Adding
  epsilon g I gives ell I<=tau<=L I and div(tau p)=-z p. Smooth stationary
  reversible OU laws, ONE joint parameter-law subsequence, exact stationary
  occupation domination and endpoint disintegration realize the dilation
  Y_u=sqrt(u)Z_logu as an actual continuous martingale with covariance
  tau(Y_u/sqrt(u))du. Weighted actual-atom and endpoint Palm measures pay
  both parameter and endpoint exceptional sets. Attaching these paths
  preserves every original physical endpoint and the entire physical law.
  The combined flux is EXACTLY -(v-v_pre)p/(q u), with ZERO remainder.
  Root's frozen independent audit found no gap in this representation scope.
- **RSB:** Reversibility gives E[Y_v|Y_u]=(v/u)Y_u for v<u. Conditional
  on the actual endpoint w, the reverse process has drift -Ybar/(1-r)
  and bounded covariance; Cov(Y_u|w) lies between ell u(1-u)I and
  L u(1-u)I, with uniform conditional sub-Gaussian tails. Original-future
  observables retain the linear interpolation identity. A Gaussian
  observation depending on the auxiliary current coordinate is not such
  an observable; its incoming posterior has not been eliminated.
- **UFS/BIF/BPR/BCG/WCE:** For the original GTC bridge, the universal
  combined score, its entropy-paid remainder and both fraction endpoints
  are checked. Centering plus Poincare gives an actual Gaussian-observation
  gain min(1,q leverage), leaving a critical matched-scale 1/h. An extra
  small-q weight pays the full power remainder but creates a genuine
  terminal-start spatial trace in chronological integration. SDK/SDR now
  remove this particular error altogether, so that weight is not needed
  merely for error payment. The earlier formulas and diagnostics remain
  valid for their original bridge choice.
- **FPR/FPM:** The actual constant-row reference rectangle now holds for
  its FULL absolute-power coefficient potential, any initial phase
  probability measure, and bounded current/history labels. The condition
  is gamma=d(p-1)(1+1/sigma)<1 and the bound is C T^(1-gamma). A mixture
  derivative calculation, rather than separate Jensen bounds on endpoint
  potentials, pays arbitrary singular or heavy-tailed initial laws.
  The required Gaussian prior after the restart is explicit; unrestricted
  evolving rows are not included.
- **SBC/PMP:** The matrix-source tangent deficit has an affine-invariant
  O(alpha) bounded-tilt cost and exact finite-annulus translated cancellation.
  Separately the Stein kernel yields an EXACT positive matrix potential
  for the nonlocal generator, uniformly comparable with one finite-variance
  velocity-observation kernel, plus its retained finite-rate complement.
  No small-mark Taylor error is used. The full Riesz form requires
  d+sigma>2. The actual equation still transports mu while its elliptic
  flux acts on a velocity potential of mu; this is not a local Brownian
  equation. A Gaussian moment deficit cannot be paid by true bounded-tilt
  information alone, as the audited rare-satellite diagnostic shows.
- **SCF/CCL/FCD/CSI:** Fixed smooth correctors preserve both anchors and
  all sharp budgets with their stated constants. A summably weighted
  countable mixture retains one ORIGINAL clipped-field classifier and
  yields ONE label shared by every fixed component on one subsequence.
  Raw-U BV/curvature is not asserted. Ordinary finite-probe duality still
  has an O(1/alpha) multiplier bound and no global-minimizer identification.
  Static Cantor diagnostics show that common labels, Frostman control and
  logarithmic noisy readability alone do not guarantee approximation under
  the matching corrected law. The actual terminal-transported corrector
  comparison is newly written; its baseline-time trace and common-past
  hypotheses are explicit.

Key new audit files include root_audit_actual_stein_dilation.md,
root_audit_universal_flux_and_weight_edges.md, bridge_audit_bounded_stein_kernel.md,
bridge_audit_reverse_conditionals.md, bridge_audit_reference_power_rectangle.md,
bridge_audit_reference_initial_mixtures.md, bridge_audit_positive_matrix_potential.md,
and the exact source/corrector audits listed in SOURCE_INDEX.md.

CURRENT_NEXT_ACTION: use the zero-error Stein dilation in the UNWEIGHTED
chronological identity and pay the incoming-velocity posterior while
retaining actual prestate evolution. In parallel, the exact positive
matrix potential is being tested under a finite-activity equivalent
variance-clock tilt that may yield a Bessel potential without a tail
remainder; no such closure is yet claimed here. The corrector worker is
checking bounded Doob path-martingale corrections at finite cutoff,
where source cost may depend only on the bounded payoff and not its
spatial derivatives. Each route still must preserve the original
O(alpha) classification precision and the exact target's quantifiers.

## Sixth publication receipt — 2026-10-30 20:14:42 UTC

Verified upstream main: `7678a0c9a202fa38d13489b3e2dae47beeda76e5`. Complete tree: `367e49bb94cdc3150260c5b50e2d5c6159f19f5a`. All 146 frozen snapshot files and 3414 complete-tree entries were checked; 39 task-owned blobs changed and unrelated blobs were preserved. Non-force update used the exact expected fifth head. This receipt was written after the sixth publication and will enter the next milestone. Exact target remains unresolved; research continues to the fixed 22:32:40 UTC deadline.

## Material dependency correction — ancient profile regularity

At approximately 20:44--20:50 UTC the root and independent auditors read
MRP in full and identified an unsupported premise in some newly written
variational/corrector notes. The authoritative ancient U_alpha is
CONTINUOUS, not known C1/C2. Its original-law martingale can have a
continuous part even though physical velocity has none. Exact source:
sharp_profile_relaxed_martingale_realization_20261027a.md, Git blob
24bf43568433987c8b6f000bae1ca60d227d8b25, especially MRP1/MRP5.

The correct repair is now explicit in the sources. SCF uses the actual
MRP martingale plus Ito only for the smooth added corrector. KTC uses
synchronized finite-annulus changes of one MRP reference, preserving the
selected baseline past. TRC uses finite-annulus Girsanov and a full-law
supermartingale limit, retaining any continuous field martingale and BV
source defect. GVR is a value over full EXISTING actual laws with a
bounded receiver cost and needs no derivative of U. GCV is restricted to
ENRICHED actual laws carrying the field's martingale/BV decomposition,
and its cost explicitly includes source variation and its square.
Raw curvature alone is not claimed to manufacture that decomposition.

PMC is repaired through root_classical_cylinder_corrector_repair.md:
separate globally bounded classical W_alpha approximate U_alpha on large
cylinders; forcing, finite-cutoff omission, exit overshoot and far receiver
errors are paid before using the original U_alpha sharp classifier.
Renewed independent audits of PCR and corrected PMC found no gap in
their stated scope. Older audit verdicts on the
unsupported classical input are superseded by the revised source/audit
pairs. No target theorem was inferred from that gap, and the Stein kernel,
Markov bridge, information, exact matrix-potential and actual source-clock
identities are independent of the unsupported regularity premise.

## Seventh mathematical milestone — active at 21:14:19 UTC

Observed elapsed wall time: 6:41:39. The fixed deadline remains
22:32:40 UTC. This is a persistence milestone; substantive execution
continues. The exact authoritative target above remains UNRESOLVED.

### Completed constructions and their audited scopes

- **PCR/PMC correction:** The classical-cylinder repair and corrected
  bounded path-corrector proof passed independent reconstruction. The
  actual ancient U_alpha remains continuous. Separate bounded classical
  W_j carry the finite-cutoff construction, pointwise Pucci row selection,
  exit/range estimates and Hessian cutoff. The original U_alpha alone
  supplies the sharp classifier. SCF/KTC, TRC, GVR and GCV have likewise
  been repaired to use actual semimartingale identities and the stated
  enriched class. The unsupported classical-U premise is not retained.
- **TRC/GVR/GCV:** Tagged raw-curvature selection from the original MRP
  martingale gives E(K+K^2+TV(S)+TV(S)^2)<=C alpha, allowing a continuous
  field martingale part. The global receiver value is over existing full
  actual laws. The stronger global value is over enriched laws which
  explicitly carry and pay the original field's martingale/BV source.
  Every bounded-payoff near-minimizer has sharp stopping deficits, jump
  energy, maximal tag proximity and original-field spatial readability.
  Bounded stopped finite-annulus likelihoods preserve this enriched cost.
- **FPS, a new finite-family theorem:** For ANY FIXED finite family of
  compact smooth tagged scalar-forward tests, there are actual enriched
  laws with EXACT zero residual for every test and cost C_family alpha.
  On the independent probe quotient, scalar kinetic occupation gives a
  uniformly positive Gram matrix. Fixed small scalar row perturbations
  have residual vertices surrounding a fixed ball. Large fixed-annulus
  changes from the TRC baseline approximate these target laws uniformly
  in alpha; stopped likelihoods retain that ball and bounded density.
  Finite initial mixing gives exact zero. The finite-family dual maximum
  therefore lies in a ball independent of alpha. Source babe5ce19 and
  independent audit 8046848c retain all initial-law qualifications.
  The constants can grow exponentially in a power of probe complexity
  and the inverse Gram radius. No countable scalar-forward law follows.
- **UMR/EIC/SKI:** Gaussian Sobolev compactness, closed-form resolvent
  convergence and stationary path tightness provide a Borel Markov Stein
  realization for EVERY bounded even Gaussian tilt, not only almost
  every parameter of one selected mixture. Endpoint L2/entropy contraction
  and exact original-future Doob projections hold. Spectral minmax gives
  an actual Hilbert-Schmidt transition kernel and finite integrated
  endpoint mutual information, bounded by d pi^2/(6c) in the stated
  du/u integral. All such information statements keep incoming history.
- **EWB/DBP:** Nonnormalized endpoint-weighted bridge flux has exact
  variance and entropy energies. Its rate uses the BASE channel before
  endpoint acceptance. Common-q truncation retains endpoint tilts and
  exact spatial labels; independent birth/probe flags provide positive
  transverse sources, required moments, and exact predictable Palm
  mass and first-velocity-current identities without a fresh-birth term.
- **DLG/ICE:** Direct logarithmic collision estimates pay the negative
  logarithm without a lower ratio bound. At fixed velocity width and
  then zero base smoothing, a singular base forces h P_h^log,* to
  diverge. An upper bound C/h on P_h^log,* is still sufficient and
  unproved. The actual centered increment current obeys
  integral |K|^2/n <=C q u min(1,q u leverage)[H+N]. This replaces the
  crude inverse-age cap by relative entropy and pays all fractions of
  each bridge. Its physical-lag sum still has the critical 1/lag scale.
  Removing future observation variance has POSITIVE Fisher sign.
- **DTE:** Actual terminal Doob bridge currents telescope through the
  whole chronology, including infinitely many bridges. Extra information
  revelations consume nonnegative entropy and create no hidden state
  drift on the clock range. For DBP's flag-only old terminal weight,
  the old bridge drift and its mixture posterior term vanish exactly.
  The recent relative additional drift costs O(1+log(1/h)) globally.
  Independent bridge and root audits agree. Its intermediate populations
  are terminal conditional expectations, not physical discounted cohorts.
- **TSC:** The ordinary physical two-time family splits as
  e^{-(t-s)/h}n_h(s) plus a dominated future-birth remainder. The
  remainder's terminal-strip L2 martingale bracket is O(epsilon^2/h^2).
  The diagonal cross current is exactly (S_tr-S_in)/h. The terminal
  derivative supplies S_in/h-n_h/h, restoring the receiving source.
  The whole denominator has the corresponding exact source conversion.
  Both incoming and receiving positive physical source logarithms are
  paid. Independent audit b7526b46 found no gap in this fixed-smoothing
  diagonal scope. It does not pay the spatial trace or complete current.

### New active probes and exact remaining obligations

Root's FEB lemma (`root_future_birth_entropy_bracket.md`, source
5f4c97e7bbf27c9abf7e7344d290810df59e35ac) passed independent audit
29a6f1bc095dafee8cb0f4f99e0d8efafa8b0257 in its stated scope.
For a nonnegative bounded R=M-D ending at zero, with continuous increasing
D and cap K, its full jump/continuous entropy bracket has expectation
at most m[1+log(K/m)]<=K. Actual endpoint-posterior bridge energy is paid
by that jump Bregman bracket. The ordinary future-birth remainder thus
costs O(epsilon/h) on a terminal strip, and its strip average costs C/h.
The full-future-clock remainder has a different random cap. A concrete
repair is being tested: condition only on the disjoint non-A clock,
retain finite A events as physical jumps, and pay their exact weighted
jump terms. No such transfer is assumed in FEB.

The varying-terminal-weight ICE repair WIC is newly written. It pays
the within-history endpoint-weight mean shift by the Doob entropy
increase and EIC contraction, retaining ICE's between-history leverage
term. Independent review is pending. The universal common-label class
and exact finite-family/nonlinear approximation obstruction are also
being written and checked; their source scopes govern.

The variational route now needs a countable passage with controlled cost
or density, or ONE finite dynamic test family which contradicts the common
baseline label without an uncontrolled matching-law approximation. Fixed
family laws are boundedly equivalent to one baseline limit, but the
constants vary with the family. That property is not weakly closed.

The clock route still needs the full signed physical logarithmic current
bound, retaining the incoming-history posterior, anti-heat Fisher
expenditure and actual terminal spatial entropy edge. The temperature
calculation TEE shows that a large artificial covariance alone cannot
absorb this edge: even a Gaussian test has coefficient theta/(theta-a)>1.
None of the auxiliary estimates is a target solution.

CURRENT_NEXT_ACTION: finish the varying-Doob-weight ICE reconstruction and
the reduced-clock FEB transfer, with all finite A jumps retained. In
parallel, test whether a uniform common-label class gives a legitimate
finite-family separator beyond FPS. Preserve the exact original target
and the fixed 22:32:40 UTC deadline.

## Seventh publication receipt — 2026-10-30 21:15:50 UTC

Verified upstream main: `b4ee57e89d03b8385ec2c477a8141b3fe2867f71`.
Complete tree: `d81e1f3b8dec22c35436ba532201c9f627e8a551`.
All 182 frozen snapshot files and all 3450 complete-tree entries were
checked; 47 task-owned blobs changed and 3244 unrelated non-tree entries
were preserved. Expected-head non-force update succeeded. Elapsed wall
time 6:43:10; research continues to the unchanged deadline. This receipt
and subsequent findings enter the next publication.

## Eighth mathematical milestone — active at 2026-10-30 22:11:46 UTC

The fixed 22:32:40 UTC deadline is unchanged. The target remains
UNRESOLVED. This is an active persistence milestone, not the end of
execution. All paths below are in research/2026-10-30-second-window/.

### Actual clock route: a signed strip bound and a matching physical gate

- NAC conditions only on the non-A clock, so the finite A compensator
  remains unchanged. The future-birth remainder has deterministic cap
  K=a_max(1-exp(-epsilon/h)). FEB pays its entropy bracket by K.
  Independently audited FPB pays its power bracket by (p-1)K^p and
  its actual mixed endpoint-posterior power energy by C K^p.
- WIC is independently checked with the extra half terminal-Doob
  current retained. BCI subtracts observed base information fiberwise.
  CBT corrects the endpoint accounting: the age cap already bounds
  FULL canonical phase entropy by N log(M/(hN)); subtracting base
  entropy is optional and creates its own exact physical current.
  NAC's upper A-production estimate never paid the opposite sign.
- RAC changes to ONE fixed rational observation in CURRENT velocity.
  Its bounded velocity log score survives every future Gaussian
  convolution. This pays BOTH signs of full A entropy production by
  C_R[epsilon+1-exp(-epsilon/h)], including the actual accepted birth.
  The same score gives |div_v Q_f|<=C q L_R f, removing the Gaussian
  incoming-history leverage loss for this observation. All non-A
  bridge entropy variation is absolutely summable with averaged bound
  C_R[epsilon+sqrt(epsilon K)]. The exact rational transport current
  is retained; its Cauchy potential is not the same density as p_R.
  RAC's core signed-strip proof has an independent audit.
- RDG supplies the matching physical rational-current gate. In its
  preferred extended version the non-A clock remains a visible static
  label. Physical weights are unchanged at non-A jumps, whose exact
  entropy changes cost C_R q N; their averaged total is finite.
  A/source/death terms stay physical, source domination holds on the
  labeled space, and the original averaged escape pays the positive
  source logarithm. Convexity gives D_ext>=D_unconditional, so the
  singular-source scenario forces h P_ext(h,*) to diverge. Thus a
  C_R/h upper bound for this SAME labeled physical current suffices.
  The nonlinear current of a clock mixture is NEVER identified with
  the average current. Root has reconstructed RDG; independent audit
  is pending at this milestone.
- PWH pays terminal-weight conversion for relative powers uniformly
  in spatial observation width: error O((t-s)h^(-p)). Integrating the
  physical endpoint difference telescopes but leaves the NONNEGATIVE
  future-Gram Gaussian heat-observation loss divided by strip width.
  This exact auxiliary decomposition has an independent audit.

The clock bottleneck has consequently narrowed. For RAC's modified
observation, the finite A sign, incoming-history leverage, future
Doob energy, and clock-mixture mismatch are paid or avoided with the
same label. The missing estimate is RAC25's uniform finite-strip to
physical-diagonal comparison (or an absorbing signed rectangle).
Fixed-width weak diagonal convergence and an entropy cap do NOT pay
the ordered zero-spatial-observation trace.

### Variational route: uniform local stability, with exact limitations

- ULC constructs ONE classifier before selecting laws and retains it
  for the union of every fixed finite sharp-cost class. Its smooth
  approximants are uniform within a fixed class, not a growing one.
- BSP gives uniformly bounded scalar backward potentials and square
  jump energy for bounded smooth sources. An explicit oscillatory
  example has a nonvanishing absolute small-mark tail despite
  vanishing square energy. Scalar Gram coercivity can also vanish.
- FME constructs actual all-mark finite-energy changes with uniform
  two-sided likelihood moments, weak-limit equivalence, scalar-target
  uniqueness by inverse tilting, and uniform approximation of the
  variation's OWN annular tail. Its general baseline response has
  an extra law-response covariance.
- SMS uses the stronger ACTUAL TRC signed-source inequality to retain
  O(alpha) curvature/source budgets directly under small full-mark
  changes, uniformly over bounded-source complexity. The critical
  exhausted-margin endpoint retains source/receiver control only.
  This is a special direct new-law estimate, not an invalid general
  likelihood transfer.
- SMH locates the affine guaranteed margin
  (lambda-theta Lambda)/4. At theta=lambda/Lambda it reaches the
  original ellipticity interval; beyond that threshold the drift
  sign cannot be guaranteed. Composed equivalent changes telescope
  their cumulative source debit. A uniform sign-preserving class has
  a fixed compact smooth separating probe, so reoptimization inside
  that class cannot supply all scalar identities.
- ENS quantifies a single bounded smooth separator for each fixed
  entropy budget. If a_j is its baseline mismatch and scalar overlap
  is kappa, approximate scalarization requires entropy at least
  ((kappa-epsilon)/L)log(L/a_j)-log 2 and likelihood barrier at least
  (kappa-epsilon)/a_j. A transport-invariant compact phase cutoff
  repairs its use of FPS; the repaired theorem is independently
  checked. These are density/entropy bounds, not a false lower bound
  on the actual enriched GCV cost.
- ABV constructs the actual bounded Doob adjoint of a payoff without
  a martingale representation theorem. Its even jump projection gives
  a nonnegative genuine local response, absorbing the formal
  law-response covariance. For ENS's label probes its innovation
  energy tends to zero while the scalar residual stays separated
  from zero. General GCV minimizers need not have SMS's signed margin,
  and their transformed source-cost derivative cannot be omitted.

FPS remains a theorem for every FIXED finite test family at
family-dependent cost. No growing-family scalar closure or target
counterexample has been obtained. Count-model and frozen-prior
diagnostics retain their explicitly non-kinetic/non-evolving scopes.

CURRENT_NEXT_ACTION: derive a spatially uniform signed terminal
rectangle for RAC/RDG on the SAME labeled actual law, paying or
absorbing the future Gaussian observation loss identified by PWH.
The alternative is a broader sign-changing-source scalar-coercivity
argument with one fixed readable cost class. Do not restart expired
windows, differentiate the continuous ancient profile as if classical,
or infer a complete result from these auxiliary lemmas.

## Eighth publication receipt — 2026-10-30 22:12:47 UTC

Verified upstream main: `a1994e584d914cab44398a8e363c35d75416fedd`.
Complete tree: `9ef374c68cb432da97e97ca9e2a162c73b096eb1`.
All 213 frozen snapshot files and 3481 complete-tree entries
were checked; 38 task-owned blobs changed and
3244 unrelated non-tree entries were preserved.
The exact target block was unchanged. Expected-head non-force update
succeeded. Research continues to the fixed 22:32:40 UTC deadline.

## Final mathematical state — prepared at 2026-10-30 22:28:37 UTC

This section supersedes the active mathematical next steps in earlier
milestones. The exact target remains UNRESOLVED. There is no complete
unrestricted proof and no counterexample satisfying the fixed structural
hypotheses. The fixed window has not been reset. Final timing is recorded
in the execution-boundary block below when the clock reaches the deadline.

### The preferred actual-law gate is now exact

RAC, `clock_rational_observation_signed_strip.md`, final source
`af0e63b144fd3dbab6fdbc0ac947523c93015d51`, proves an actual signed
strip bound using a FIXED rational observation in CURRENT velocity.
Its bounded log score pays both signs of the finite A term and removes
the incoming-history leverage loss. The strongest summed non-A bridge
variation bound is C_R[epsilon+K sqrt(epsilon)],
K=a_max(1-exp(-epsilon/h)). FPB at p=2 makes the additional future
current divided by strip width O(sqrt(epsilon)/h), vanishing at fixed
h uniformly in base blur. This improves the earlier valid logarithmic
energy bound without changing a terminal entropy coefficient.

RDG, `clock_rational_discounted_log_gate.md`, final source
`6fefb9c7a7ffa56877e9e6583cae62a15ab2f27f`, is now independently
audited, including its extended-space physical gate. Keep the complete
non-A clock as a visible static label throughout. Physical old/recent
weights are unchanged at each non-A jump, whose exact observed entropy
change is bounded by C_R q N. Its total expected variation is finite.
The actual A source/death equation and the source's base carrier are
retained. The source domination and averaged escape give the ordered
gate D_ext(h,0)<=h P_ext(h,*)+o(1), while convexity and the unconditioned
singular-source argument give D_ext(h,0)->infinity. Thus
h P_ext(h,*)->infinity. A C_R/h signed upper bound for the SAME labeled
physical current would close this route. Nonlinear clock-mixture
currents are never identified.

ZTD, `clock_zero_temperature_diagonal_balance.md`, final source
`394bc06400f4281238080fa26705c73e44069b5f`, calculates the tempting
zero-temperature shortcut completely. With no future Gaussian noise,
the observation stays fixed and no Gaussian heat loss occurs. However
the terminal derivative contributes -p H_p/h; after converting the
endpoint and canceling the exact incoming/receiving source pairs, the
attempted upper current estimate contains +p H_p/h. Multiplication by
h/p returns coefficient ONE on the discounted entropy. The logarithmic
and general convex-perspective identities have the same structure.
The quadratic FPB trace refinement justifies the extra-current passage;
it does not turn that coefficient into a strict contraction.

PWH's terminal-weight conversion is independently checked and remains
useful: its error is O((t-s)h^(-p)) uniformly in base blur. At positive
future temperature the extra actual Gaussian observation loss has the
expensive positive sign. At zero temperature ZTD exposes the critical
discounted coefficient instead. Neither setting closes the target.

### The missing lower-activity input has an actual diagnostic

FAD, `clock_finite_activity_contraction_diagnostic.md`, final source
`fd2db7c3d348d532e9f8024ff275f9184d8312c1`, uses a Gaussian
compound-Poisson kinetic process from (X,V)=(0,0). It has positive
old/source mass on E={x=0}, but exactly zero recent spacetime occupation
of E. On x in [h,4h], recent mass is bounded below while old mass is
O(h log(T/h)); relative entropy is at least
c log(1/[h(1+log(T/h))])-C.

More strongly, at EVERY fixed h the source logarithm tends to minus
infinity as spatial blur vanishes. Capped entropies and two-sided
rational collision/source bounds keep every other exact physical
balance term bounded, so the physical current tends to plus infinity.
The fixed-terminal strip remains uniformly bounded. Thus RAC25 itself
fails in this finite-activity class, despite all the listed
upper-activity/score/finite-channel estimates. The example FAILS the
target's stable small-jump LOWER bound and is not a target refutation.
Its final strengthened scope has an independent audit.

### Variational state and final admissibility repair

The previously audited ULC/FPS/SMS/SMH/ENS/BSP/FME results remain.
One classifier works across all fixed finite sharp-cost classes, each
fixed finite scalar-probe family can be solved at family-dependent
cost, and small signed-margin perturbations retain uniform sharp cost.
No countable scalar closure follows.

Corrected ABV, `geometry_actual_bounded_adjoint_and_value_gap.md`,
final source `b352fa5b08e717b922fbfe46e956b9b40ce78150`, is now
independently audited. Its actual bounded Doob jump adjoint does not
require a martingale representation theorem. A full two-sided row
variation at a fixed-box minimizer requires a proved INTERIOR margin.
At row endpoints the admissible direction is an explicit inward
one-sided projection; its response is the projected nonnegative energy,
which may vanish. Enlarging the row interval after selecting a
minimizer is not an admissibility or optimality argument.

For label probes the actual innovation variance is at most L a_j,
where a_j->0. The exact response bound
|Gamma_j/2+E[B_j H_j]|<=sqrt(L a_j Gamma_j/l) shows that the
law-response covariance can cancel the nominal scalar Gram. The
transformed source-cost derivative at a general GCV minimizer remains
unpaid. Restricting to one uniform sign-preserving class instead
triggers SMH's fixed compact separating probe.

### Exact remaining obligations and next action

Primary: on the SAME labeled actual law, prove a strict signed
contraction using an essential small-mark LOWER ellipticity gain,
or prove RAC25's spatially uniform finite-strip-to-diagonal comparison
strong enough for RDG's C_R/h physical-current bound. At power level
a sufficient strict improvement has the form
(h/p) P_R,p <= kappa H_p+C with kappa<1, with the matching actual
sources, endpoint terms and limit order retained. ZTD proves that
mere terminal differentiation yields kappa=1. FAD demonstrates why
the newly paid upper-activity estimates alone cannot improve it.

Alternative: construct scalar coercivity for growing probe families
while keeping one fixed readable cost class, with a genuinely paid
sign-changing actual source. Any dynamic-value route must prove
measurable continuation/pasting, account for accumulated K and TV(S)
and their square-cost cross terms, and control the normalized value
or cost gradient. A bounded adjoint of the payoff alone is insufficient.

Read `research/2026-10-30-second-window/root_final_continuation_obligations.md`
first, then RDG6, RAC3--6, ZTD, and the precise audits in SOURCE_INDEX.
For the alternative route read ULC, FPS, SMS, SMH, ENS and corrected ABV.

The ancient sharp profile remains only continuous; its actual
martingale can have a continuous part and its limiting source can
have a singular continuous component. The earlier repaired PCR/TRC
interfaces remain mandatory. The exact launch target is unchanged.

## Actual execution boundary — 2026-10-30 22:32:44 UTC

WINDOW_STATUS: CLOSED. The fixed authorized deadline was
2026-10-30 22:32:40 UTC, starting from the observed 14:32:40 UTC.
The first final boundary observation is 2026-10-30 22:32:44 UTC; measured elapsed
wall time is 28804 seconds (8:00:04).
BOUNDARY_REASON: the newly authorized eight-hour research window
reached its fixed deadline. No complete target solution was obtained.
No further mathematical investigation is continuing after this boundary;
only final file preservation and verified upstream publication follow.
This is not an access block, a permission request, or a claim of
background continuation.

All final proof/audit versions and the exact next obligations are saved
in research/2026-10-30-second-window/. The exact authoritative target
is unchanged. README.md is the concise overview; SOURCE_INDEX.md and
manifest.json record the final source versions.

The most recent already verified upstream milestone before this final
snapshot is a1994e584d914cab44398a8e363c35d75416fedd on main. The final
snapshot includes this boundary record and is published immediately
afterward by an expected-head non-force update; its verified commit
and completion clock are reported in the final session response.
No unrelated remote entries are authorized to change.
