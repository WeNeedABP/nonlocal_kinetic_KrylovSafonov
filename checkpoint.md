# Research checkpoint — 3 November 2026 evening continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; NEW authorized eight-hour window ACTIVE.

## Execution and repository

OBSERVED_START_UTC: 2026-11-03 18:33:10 UTC.
FIXED_DEADLINE_UTC: 2026-11-04 02:33:10 UTC.
PROJECT_WINDOW_BUDGET: 8 hours including orientation. The explicit new-window budget governs over the launch's legacy four-hour wording. Preserve this new deadline across resumptions. Zurich: 3 November 19:33:10–4 November 03:33:10 CET. Active computation duration is not separately measured.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; starting head b09fc4bba03e55b593d9a2cdaaa3de73d434980b. Remote main is the publication target; GIT_SYNC: COMMIT_AND_PUSH. No pre-existing local checkout or unrelated workspace changes were present. Local selective materialization: /workspace/scratch/ea1aa38c2515/nonlocal_kinetic_KrylovSafonov. It is NOT a complete Git checkout. GitHub connector access works; preserve all unmaterialized blobs with a complete base tree and a non-force expected-head ref update. Initial recursive tree: 4848 entries, not truncated. No AGENTS.md or OVERVIEW.md occurs; README.md is the established overview.

PROCEDURE: mathematical_research_goal.md read completely. Prior checkpoint and README retained verbatim in research/2026-11-03-evening/initial_checkpoint.md and initial_README.md. The retained state below belongs to the previous completed window until explicitly updated. SUMMARY.md retains its historical index. No earlier proof is removed.

## Exact authoritative target

Source: launch_message.txt at main 6e3e7c5e021a93a2baaf7405b1abcfa1e67b5325. The following block is retained verbatim.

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

Prove the displayed Euclidean interior Holder estimate for every fixed d,s,lambda,Lambda and every admissible measurable increment-even stable-comparable row and bounded classical solution. A refutation needs a fixed tuple for which every alpha in (0,1) and finite C fails. Increment evenness is NOT source-receiver symmetry. No continuity, factorization, density, weight, contrast restriction, moment or whole-graph premise may be added. Auxiliary conclusions retain all extra premises. Actual laws, common physical time, original profile traces, source POSTvalues, true exit faces, cutoff order and structural uniformity are critical interfaces.

## Current evening-window progress — third milestone

The exact target remains UNRESOLVED. The fixed window remains ACTIVE through 2026-11-04 02:33:10 UTC. As this milestone is prepared, remote main is 75872893fee52770a9d3d0a17382bde307dc269e; the new notes below are pending publication. Exact source bytes and independent review receipts are recorded in the current SOURCE_INDEX. The following supersedes stale next-action statements in the retained earlier milestone sections.

OSP proves an explicit spatial Holder exponent for one-sided parabolic jump equations with arbitrary Borel rows in [lambda,Lambda] and a common decreasing weak-scaling base of orders 0<a0<=a1<1. A source-dependent reset coupling coalesces at rate c lambda N(delta); its remaining positive power cost is O(beta Lambda), yielding beta>=c lambda/Lambda. Every process is a finite-rate cutoff chain, all residual marginals are checked in one filtration, true ambient exits and time buffers are paid, and epsilon->0 precedes the gap limit. TSB extends the same proof to a common merely measurable physical-time base, with uniform weak scaling and tail normalization. Counterexample-agent independent reconstructions found no gap in both.

TRH applies OSP at actual zero-velocity sources to arbitrary time-dependent kinetic-radial profiles, including the complete bounded true exterior. The exact scalar jump pushforward has weak orders sigma/(2(1+sigma)) and sigma/2. MRH averages opposite actual spatial sources to cancel arbitrary center speeds, and handles a merely Borel moving radial scale through TSB without differentiating that scale. Essential source inequalities are transferred only after truncating the true tail, so no unasserted far-exterior continuity is used. Root independently reconstructed both applications. Same-time Holder bounds are uniform in the motions; a full spacetime estimate requires the explicitly retained fixed common phase patch and uses the actual STF2 characteristic bridge.

QSH extends the receiving coalescence to the positive orthant for arbitrary coupled profiles f(t,x,v)=G(t,x+v squared coordinatewise). Its exact pushforward density is (sum z_i)^(-(d+sigma)/2) product z_i^(-1/2), with order sigma/2. A common reset cube pays the full multidimensional displacement. RCE applies this theorem to arbitrary coupled coordinate-energy profiles in moving centers and rotating orthogonal frames. The average over 2^d ACTUAL spatial sign sources kills both the translation term and the skew rotation term. No bound on center/angular speed or temporal regularity of the velocity frame enters. Positive-coordinate starts followed by continuity pay all coordinate faces. QSH and RCE have separate written reconstructions. The resulting proper-class exponent has order lambda/Lambda; for the fixed radial class this matches the order of FPL's high-contrast exponent restriction. None removes the exact profile identity required by its application.

LOG gives geometric coupling of layer overshoots for arbitrary nonhomogeneous one-sided logarithmic kernels, uniform in finite cutoffs. ROD derives center oscillation decay for arbitrary stationary radial shapes; RLH supplies an author-complete local logarithmic refinement. Scope checking found that inherited PSH already implies stationary radial Holder regularity by an exact one-active-position trace. Thus LOG/ROD/RLH are new explicit mechanisms, not expanded stationary regularity scope. RLH's full local refinement has not received a separate independent audit at this milestone.

EMR sharpens HIE using the convex entropy (r+delta)log(1+r/delta)-r and an exact finite-intensity quadratic inequality. A moving mark cutoff rho h^((2-alpha)/(2sigma)) pays the WHOLE horizon without a color stop or terminal buffer. For sigma<1, choosing rho=(alpha^3 log(e/alpha))^(1/(4-sigma)) gives error C alpha^[2(1-sigma)/(4-sigma)] log(e/alpha)^[(2-sigma)/(4-sigma)] around one explicit original-law signed coarse response of u-c. Root and communication independently checked the argument. The paired residual is not bounded and must still pay the positive additive overlap.

ERC uses the same entropy-weighted coarse estimate and a fine-mark energy estimate to pay E integral |Delta c Delta u| k nu at rate C(alpha log(e/alpha))^((2-sigma)/4), for EVERY sigma in (0,2). The test u may be any additive continuation of a bounded structural kinetic-alpha terminal function. The product formula consequently replaces the original label in the coefficient defect by the clipped original color at vanishing cost. It does not pay the remaining color-weighted defect. Communication independently reconstructed ERC and EMR.

EBC combines the actual weighted-population risk bound, a telescoping copy-heat band, and within-color covariance retention on the SAME population. CPT back-smooths that exact posterior: its original weighted absolute error is precisely 2R, and its global terminal alpha modulus is structural when alpha log(1/ell) is bounded. The conservative conversion retains the true death probability. A deterministic buffered terminal time then gives a spatial-only additive reference test. The projected shear process has an exact even stable row but still reads hidden full phase/history; no common projected Markov equation follows. EBC and CPT have independent audits.

CEP gives the exact regularized cross-entropy identity for (c,u), retaining the nonnegative PRE-color u-Bregman receiving heat. ERC pays the mixed jump remainder, and delta=sqrt(kappa_alpha) gives a vanishing all-order error. The surviving entropy-weighted signed coefficient correlation must pay the positive initial additive overlap AND the heat. PLT strengthens CPT's terminal calibration using actual Bayes/Jensen: integral CE(I,F(X)) dmu <=2R log(eM/R). True dead paths cost p_d log(e/delta), not p_d/delta. Root independently reconstructed both notes, including the simultaneous deterministic-time mass/risk selection and the fixed-stop/diagonal order. These improve the exact reduction but give no upper bound on the surviving correlation.

BMK's complete bounded-jump Gaussian-observed occupation proof was independently reconstructed and audited, but source recovery confirms BMK1--4 already equal inherited CGL/EGR, including their general moment-only version. Its spatial-marginal interpolation is a small companion. This provenance correction is explicit in source and audit. The known DCG obstruction remains: the changed-law fidelity constant divided by log(1/physical blur) is not paid merely by taking alpha smaller. A fresh trace exploiting continuous stable lower ellipticity and the full common-profile geometry remains a concrete open step.

## Previous evening-window progress — second milestone

The exact target remains UNRESOLVED. This window remains ACTIVE through the fixed deadline 2026-11-04 02:33:10 UTC. The first milestone is pushed as a6aadbaf7a1d906dc37ec947117529f0f482a424; the second is pushed as 75872893fee52770a9d3d0a17382bde307dc269e, verified at 2026-11-03 19:54:43 UTC. Exact versions and independent receipts are in the current SOURCE_INDEX. The publication receipt and later active work are pending the next milestone.

FPL supersedes HCP's quantitative contrast rate. One fixed smooth logarithmic shape with full-width positive/negative plateaus yields complete classical families with data bounded uniformly in p and r, coefficient ratio Lambda/lambda>=1+C/p, and failure of every alpha>p/(1+sigma). An exact spatial scaling X=lambda x retains arbitrary lower coefficient. A single finite annulus corrects the full residual at each source, with finite total rate for each fixed r. Its same-shape necessary contrast is asymptotic to c/p. Communication's independent audit found no gap. This proves only an upper restriction of order lambda/Lambda on a possible target exponent.

UPD and CED broaden the obstruction to proposed counterexamples: for any globally [-1,1] logarithmic shape attaining opposite full extrema at radii within a fixed ratio, lambda c<=C Lambda p+C(H/A)r^(sigma-p). No periodicity or derivative bound is required; CED also removes UPD's lower period bound. The two actual v=0 sources have a common receiving-phase interval whose complementary losses sum to two. Independent counterexample-agent audits found no gap. LSB separately gives an exponential necessary contrast for long one-sign log blocks, hence for stretching a fixed periodic shape. Root independently audited its full tail, source and fixed-L/r scope. A general radial renewal estimate is active work, not yet established.

MPC closes the rapid late-scale-collapse loophole for one fixed nonzero smooth compact packet shape with arbitrary C1 amplitude, scale and centers. A finite evaluation matrix recovers translation/dilation parameters; the equation controls scale speed and the true phase maximum loses amplitude. Together they yield a positive power a(t)<=C(M+H)r(t)^beta after positive elapsed time and a full Euclidean beta/(1+sigma) estimate. Root independently reconstructed the proof. Constants depend on the fixed shape; no arbitrary-shape theorem follows.

PSC proves the actual continuous sharp terminal readout is admissible in original-law Dynkin, pays the plateau generator by full-tail receiving energy, and retains the true POSTexit face. Its SIGNED terminal tail costs C delta^(alpha/sigma), so fixed-error age range has J=O(1/alpha), not an extra logarithm. Root and communication independently audited it. HIE then uses the stronger EXACT MRP input: nonnegative clipped wrong-color C has mean m=O(alpha) and continuous BV source variation S=O(alpha). At the genuine stop C>=epsilon, Huber's convex potential gives internal receiving energy <=2epsilon m+4epsilon S; the true jump-exit receiving value has budget <=m+S. Thus the coarse original-color response is <=C rho^(-sigma/2)sqrt(J epsilon(m+S))+C(m+S). This supersedes reading the generic sqrt(J alpha) estimate as an unavoidable obstruction.

For 0<sigma<1, HIE chooses epsilon=rho=alpha^[2/(3-sigma)], paying the original coarse response, fine additive-test response and genuine exits at the common rate alpha^[(1-sigma)/(3-sigma)], plus an arbitrarily small fixed signed terminal tail. The only remaining term is HIE11, the coarse original-law receiving response of the additive continuation minus the original clipped color. Communication independently checked the complete MRP input, source, overshoot and cutoff argument. This is a reduction, not a bound for that residual. For sigma>=1 the simultaneous cutoff inequalities are incompatible; the Huber coarse improvement at a fixed mark factor still holds.

FVA/VCS provide another exact conditional gate. Visible-only row corrections preserve flattened responses and have a finite discrepancy rate paid by their OWN energy. If the explicit one-sided visible-capacity inequality holds, the new law makes the wrong-color profile a supermartingale; a concave potential then pays energy and direct common-Poisson coupling gives additive-reference communication. The capacity/debt premise is not automatic. OID at sigma<1 keeps positive optimized new-law drift debt order one despite small original color/source/bracket, for every deterministic common additive reference; this auxiliary construction lacks the linked sharp-alpha and opposite-anchor premises. Defect independently audited VCS and OID.

PEV proves that the missing normalization is substantive. For an invariant Markov semigroup with bounded time score, the relative entropy of a positive terminal field bounds the full logarithmic derivative square function. Stable torus kernels satisfy that score premise, checked in the primary Bonforte--Sire--Vazquez source. With the sharp spatial alpha modulus and positive Haar mass O(alpha), absolute heat work is O(sqrt(alpha)log(e/alpha)), including rare height-one terminal peaks. Root independently reconstructed the entropy proof and freshly checked the primary kernel statement. This rules out a repaired AWO calibration in its uniform-phase setting; actual-law fidelity has not been transferred to that invariant mean.

The completed finite-chain separation series at contrast16/sigma1/horizon1 gives optimized TV 0.758376210, 0.610690111, 0.486428287, 0.383069868 at initial separations 0.5,0.25,0.125,0.0625 on 64x65. At separation0.0625, position refinement to128x65 gives0.420371248. Exact discrete dual/bracket errors remain below2e-15. These local searches do not approach the small-error sharp regime, and discretization remains material. No continuum rate or upper extremal bound is inferred. All outputs and code are saved; no numerical job is active.

CURRENT NEXT ACTION: use the full normalized same-profile data to bound HIE11's signed coarse continuation contrast, or establish VCS's capacity/own-law debt without replacing the actual occupation. The radial one-sided log-jump renewal calculation is a parallel proper-class investigation. A complete unrestricted proof or fixed-tuple counterexample is still absent.

## Previous evening-window progress — first audited milestone

The exact unrestricted target is still UNRESOLVED. All new exact sources and review versions are indexed in research/2026-11-03-evening/SOURCE_INDEX.md. The following statements supplement, rather than replace, the inherited proofs below.

HCP gives actual stationary smooth classical solutions, complete exterior profiles, Borel increment-even [lambda,Lambda] rows and uniformly bounded actual forcing. For each fixed small p>0 and Lambda>=C(d,sigma)(1+lambda)p^(-(sigma+3)/2), their Euclidean alpha seminorm diverges for every alpha>p/(1+sigma). True receiving annuli make BOTH complete curvature signs at least c p^((sigma+3)/2)rho^(p-sigma), allowing exact convex interpolation of the Pucci rows to match transport. The root independent audit found no gap. Contrast is fixed within each family but grows as p tends to zero; this does NOT defeat every positive exponent for one fixed tuple. A sharper contrast analysis is active and is not yet incorporated as an audited conclusion.

FSO proves that the tested positive-core kinetic-radius slow-envelope profiles cannot have uniformly bounded normalized forcing at fixed contrast. MPL extends the center argument to moving peaks, yielding an exact damping/lifetime inequality. SMD handles a genuinely transport-active single sheared cosine with arbitrary measurable row: peak phases pay stable damping, quarter phases force the shear relation, and a last-entry argument yields m(t)<=C H kappa^(-sigma/(1+sigma))+M exp(-c kappa^sigma t^(1+sigma)). These proper-class results are separately audited; none controls arbitrary superpositions or the unrestricted target.

MAD gives the exact signed generator-defect mark/age decomposition. The additive receiver is (h w,w), not the original fixed-position velocity increment. Curvature bounds sum in relative mark scale but leave a logarithmic age count. The coarse original-profile term is paid by the original jump bracket; the fine continuation difference is not. Classical common-state duality expresses the same signed defect as a reference-law integral of (L_k-L_a)U, while the original-law identity permits full predictable-history rows. Genuine source, stop and POSTexit faces remain explicit.

PCR constructs one causal deterministic common additive reference, by compact time-grid controls and a stable weak limit, using the sign of the paired averaged original curvature A. Its signed residual B-aA is at most (Lambda-lambda)min(P,N), the smaller Jordan mass. The construction and bound have an independent audit. AWO and BCMO show why absoluteizing this residual is insufficient: there are small-amplitude classical additive profiles whose original bracket tends to zero while absolute defect work or optimized paired Jordan mass stays positive. All genuine signed payoff defects in these calibrations cancel exactly. They do not meet normalized opposite-anchor hypotheses, so those hypotheses remain available for a sharper signed proof.

PFRR proves an exact finite-response reduction for every supplied classical profile: after one structural enlargement [lambda-epsilon,Lambda+epsilon], a jointly measurable row can be made exactly additive below a positive source-dependent cutoff while preserving Lf, L(f squared), jump energy, f and h pointwise. The output is Borel for Borel input; no stronger measurability is asserted. Thus the all-tuples target is equivalent to this pointwise finite-cutoff subclass, with the structural interval change retained. PFO constructs a smooth profile for which such cutoffs collapse and prescribed-reference path action is infinite with positive probability, even though each source action is finite. An explicit stopped realization is provided in the stated midpoint example [1,3] to [1/2,7/2]. The lower bounds apply to any distinct prescribed constants; an optimally chosen different reference is not excluded. Root and separate-agent reviews retain this distinction.

The new two-anchor finite-chain PCR diagnostic at contrast16, sigma1, horizon1 and separation0.25 gives optimized terminal total variation 0.593881222 (32x33) and 0.610690111 (64x65). Exact dual and bracket identities agree to below 7e-16, retaining artificial upwind spatial-jump energy and the Euler correction. These are finite periodic local searches; the error/bracket are not close to zero, and no continuum or fixed-contrast conclusion follows. Code, full outputs and a scope note are saved. No numerical job is currently active.

CURRENT MATHEMATICAL ACTION: use smooth plateau clipping of the nearly binary original profile to preserve normalized opposite-anchor geometry, pay its direct generator by original bracket before a true plateau exit, and isolate the signed error between the additive continuation and the clipped original. Do not identify these two functions. In parallel audit and sharpen HCP's necessary contrast cost; a fixed-contrast disproof still needs a different mechanism if that cost cannot be removed. The inherited positive copy-heat obstruction remains unchanged.

## Inherited mathematical state — prior window, subject to source inspection

The exact unrestricted target remains UNRESOLVED. No complete proof or admissible target counterexample is claimed. README.md remains the concise overview; SUMMARY.md preserves all earlier summaries. Complete exact statements and independent audits are indexed in research/2026-11-03-window/SOURCE_INDEX.md. Earlier conclusions remain supported by their original files.

### Sharp reference-class theorems and the sharp leading modulus

RHT, root_reference_class_holder_synthesis.md, is the consolidated theorem interface. Under one deterministic additive reference, bounded quadratic discrepancy b<=B gives the maximal endpoint alpha*=sigma/(1+sigma), sigma=2s, with C[(1+B)M+H]. LKB proves that uniform ALL-start linear reference-Kato control is equivalent to b<=B almost everywhere, with the SAME B; a power greater than one forces b=0. The inherited local C1(t,x), C2(v) stopped-test convention is retained, with no classical derivative norm in the estimates.

For an extra power-Kato budget B h^theta, 0<theta<1, KIB/SBC prove every alpha<alpha*, with C[(1+B^[alpha(1+sigma)/(sigma theta)])M+H]. QKM/SLM now keep the EXACT iteration q_next=(1-theta)q and summable polynomial buffers. At unit budget their uniform modulus is rho^alpha* exp(c_theta T_rho^2+C T_rho log(e+T_rho)), T_rho=loglog(e^e/rho), c_theta=1/(2|log(1-theta)|). Thus every larger leading coefficient works. MBS scales the prefactor to C[(1+B^(1/theta))M+H], with the SAME leading coefficient.

The complete KRL kinetic-radius family removes the earlier radial dimension restriction. Its smooth rho_r=(|x|^2+(|v|^2+r^2)^(1+sigma))^(1/[2(1+sigma)]) controls transport and the full even annular response. The exact additive JOINT phase-density bound pays b<=C rho_0^(-(1-theta)sigma) in every d and sigma, giving ONE FIXED power-Kato budget. Its endpoint quotient grows as exp(c[loglog(e/r)]^2) for every c<c_theta at every fixed strict contrast. Hence EVERY smaller leading modulus coefficient fails in every dimension. CKL also gives an explicit critical-leading lower factor exp(c_theta T^2-beta T log T-C_beta T) for every beta>1/|log(1-theta)|. BCL attains the constructive lower boundary beta=1/|log(1-theta)| with a finite negative linear remainder, using uniform envelope constants and a fixed contrast adjustment. The exact critical lower-order upper correction remains open. All receiving, departure, forcing and exterior terms are written and independently audited. SKE and earlier RKE/PKE remain preserved as useful simpler constructions.

ASX excludes alpha>alpha* already for a fixed additive row with uniformly bounded forcing. None of these families refutes the unrestricted target, which only asks for some positive structural exponent. None of the successful reference premises is inferred from the original kernel bounds. FINAL QUANTIFIER CHECK: a theta-down-to-zero diagonal is not a target counterexample without new uniform estimates. For the envelope A(L)=exp(c(log L)^2), the required A'/A<=sigma/2 already forces L/log L>=4c/sigma. When c is a fixed fraction of c_theta and theta tends to zero, the onset core necessarily changes. The construction's fixed-core and data-normalization constants are not claimed uniform in theta. Divergence of c_theta alone does not supply one fixed structural family failing every positive exponent.

### Latest original-law information and population estimates

HMI proves a half-copy conditional-variance gradient bound involving the actual spatial information decrement and positive copy heat. Its numerical corollaries REQUIRE the bounded-copy-weight companion. NPA pays absolute physical work above z=1/A by C_R[(log A)^(-1/4)+alpha^(1/4)] for genuine bounded-velocity alive laws; BCM adds sqrt(eta). WNA extends this to the original full tail under w=(1+|v|^2)^(-1), with rates (log A)^(-1/8)+alpha^(1/8)+eta^(1/4), retaining the exact SPATIAL weight source. UAW gives an UNWEIGHTED full-tail estimate when sigma>1 by the actual first-moment tail. All retain their own true posterior. The common source-atom companion requires the actual perspective segment along grouped birth/death jumps; a single frozen coefficient is not valid at an atom.

BAT's bounded-alive and GWT's globally weighted source clocks give risk F(S)=log(e+S)/[S loglog(e^e+S)] through S<=c/alpha and its explicit saturated continuation. GWT uses the true state-dependent incoming source rate, w_(m,R)<=C R^sigma a_R, and no incoming velocity cutoff. Its original spatial source has variation O(R^(-sigma)); bounded initial velocity gives the same deletion scale and a uniform-lower-copy signed four-face transfer. The WPD dynamic weighted covariance proof applies to this same fixed positive weight. These estimates have no hidden new weighted physical row.

LCB now supplies a GENUINE spatial half-copy decrement and critical 1/h physical-work band for independent spatial copies of WIDTH h. Its microscopic tail is C log S/(sqrt(S) loglog S), with the stated finite alpha-dependent lower floor and BCM error eta sqrt(S_alpha). Converting it to the original kinetic-copy parameter adds h^(-1/(1+sigma)); that exponential logarithmic-band weight remains unpaid. In either parameter the nonnegative copy heat survives. WHS now proves directly that GWT's near-identity weighting changes integrated positive copy heat by only O(R^(-sigma)), uniformly in the copy floor; its genuine spatial source has the same small order. Thus neither that source nor small physical work can erase the known positive heat limit. Absolute physical-work control is not a complete EWR upper bound.

FVP proves the original-history posterior forcing floor under actual nonnegative pathwise finite-variation birth/death weights. DCP incorporates exact exponential cohort decay and improves the age dependence: conservative BCM dispersion is uniform in eta as copy shrinks at every stable order. Genuine PRE-weight/POST-phase deaths and their recent contributions are retained. These are positive-copy estimates, not zero-copy regularity.

### Unrestricted-row positive-observation, stopping and chart results

MSD/PSD/HBC give the previously recorded robust posterior floor at scale Psi_sigma(ell): ell for sigma<1, ell log(1/ell) at sigma=1, and ell^(2/(1+sigma)) for sigma>1. WPD now proves the weighted covariance floor in EVERY dimension with w(v)=(1+|v|^2)^(-1), without initial moments. Its actual far-arrival redistribution and ratio barrier retain the full row at every mark. The positive moment tensor has trace equal to the ordinary observed density and finite absolute divergence, including both true time faces; Serre gives integral rho_w,ell^(1+1/d)<=C/Psi_sigma(ell). This still loses a copy-scale power and is not a zero-copy density theorem.

RDP preserves the weighted posterior floor after ANY genuine stop on most weighted spacetime outputs. Restart at t-h(r) from the actually alive history, continue the ORIGINAL future, and delete only deaths in that window. Their integrated mass is at most h(r)Pdeath. Layer cake gives selected loss >=c Psi*alive mass-C ell Pdeath; the covariance-bad weighted output mass is at most C(ell/Psi)Pdeath. SMP extends this to the SAME genuinely stopped BCM mixture by positive decomposition, with exceptional mass C[(ell/Psi)Pdeath+eta T], separately for either immutable color. It does not apply WPD directly to a future age selection. Both results have independent audits.

RFC randomizes the fidelity threshold independently at the initial history. The true positive-time death measure is atomless, so one common finite continuous clock works for the ordinary and all stopped BCM laws, at each FIXED original profile. At a source-caused death the newborn cancels: the negative face uses W_eta(tau-) at the TRUE POSTphase. These death measures converge in total variation, and surviving age-death converges weakly to surviving POSTarrival. Original monotone/opposite-color clocks and actual Poisson-count moments pay both colored normal currents. The actual own-chart limit is canonical. Original-U work transfer remains distributional, without an automatic total-variation bound.

RVC adds independently randomized genuine velocity stops. Fixed-gap bounded-velocity algebra makes both colored CDF potentials Lipschitz in the SAME uncolored chart and transfers the WHOLE mixed work div(c_i T_j)-c_i div T_j, with its actual cumulative color-source term. KCT separately transfers the FULL copied-information current to the original current, uniformly in every positive lower copy face, with error O(Pdeath)+o_eta at fixed profile/stop. Its spatial source includes the missing birth C_kill and the PREweighted true POSTdeath; the time-integrated post-death age ledger removes the inverse-age loss. All four physical/copy faces remain.

CIG WITH its REQUIRED CIS companion identifies exactly why these transfers do not close the theorem: physical information work pairs the source-corrected CDF determinant with 2b_y/p, and EWR adds the nonnegative stable copy heat. An ACTUAL bounded-alive-velocity short-duration example has whole CDF work variation tending to zero while physical information work stays positive. CIS uses only conservative ENDPOINT ENERGY, then the bounded alive law, and retains a fixed output cutoff face; no infinite conservative velocity moment is assumed. PIG separately shows that even at FIXED positive age, excellent weighted covariance and fixed clearance leave the inverse-density multiplier: local corrected work is order ell squared and its information pairing order ell. Both vanish, so this does not exclude a sharper scale-integrated estimate.

DMP gives a concrete CONDITIONAL payment: on a compact, absolute physical information work is at most C ell^(-1) times the square root of the actual source-corrected work variation. Bounded latent positions pay the far-output score tail. A scale bound Delta_ell<=epsilon squared ell^(2q), q>1/(1+sigma), would pay the fine-copy integral. The required copy-range companion retains ell(H0)<=1 or a correspondingly larger output cutoff. Existing normality and covariance bounds do not supply that quantitative rate, and the positive copy heat remains separate.

MCT/MCP, BDC and MSC retain their earlier exact scopes and source cancellations. Both broad-arrival and recent-age death have the SAME limiting source face. Ordinary pressure and the signed original generator defect remain. No favorable source sign is obtained by deleting one of them.

### Actual-law concentration and quadratic-action comparison

BGS/corrected HPG exclude spatial Holder velocity-graph pieces above 1/(1+sigma), and critical little-Holder pieces. HPT extends this to scalar velocity hyperplanes in every dimension, with variable normal/offset on the stated regular pieces. Its quantitative bound pays transverse velocity errors through the predictable straightening matrix. It does not regularize arbitrary Borel conditional hyperplanes.

DOC gives arbitrary-Borel noisy-decoder concentration without velocity moments. NPE/WPC give selected inverse covariance, density-weighted pointwise floors and bounded terminal-weight extensions. PWC's compensated-integrability consequence loses a negative power of observation scale. These positive-noise statements do not exclude exact-position Borel graph time occupation. Inherited JFG permits an actual terminal graph, and its particular shrinking-stage construction has absolutely continuous occupation; it is not a general occupation counterexample.

QAC proves that the finite quadratic-action component of an actual predictable even full-row law is absolutely continuous, after physical pushforward, with respect to an additive reference path law. Expected action bounds path relative entropy and gives a logarithmic phase/occupation uniform-integrability modulus. Deterministic stopped action yields all fixed-order likelihood moments. If the action uses extra history, its finite-action event is first retained on that augmented space. No Markov uniqueness is assumed.

QGS/QAR prove full-phase overlap at one COMMON physical terminal time under a deterministic pathwise quadratic discrepancy budget B. References may depend arbitrarily on time and marks and on the incoming history, but their entire future profile must already be known at that history. The bound is at least one half the squared common additive-component mass times exp(-B/lambda). A finite Gaussian-mark component supplies a uniform additive compact minorant. Expected action alone is not substituted for this deterministic budget; the target supplies neither automatically.

### Full current transfer and the surviving heat

STT/NST/DNT retain the necessary-and-sufficient weak first-tail criterion for universal fixed-copy source-age transfer, including noneven source marks while the unchanged full physical row remains even. Both posterior refits and all four faces are paid.

ACT proves full linear-age current transfer for fixed broad sources by an integrated copy-horizon estimate and a sharp-family lower-face risk bound, in its stated order of limits. HRA gives uniform transfer when the genuine source rate grows sufficiently rapidly: nu eta cubed tends to infinity. Its tiny-mark realization is lawful but no longer a broad birth connector. OAL proves componentwise relative observed-age density estimates for compact periodic observations at all orders and for a real scalar heavy observation when sigma>1; both refits become original-risk-weighted errors. Its changed observation family cannot inherit EWR derivatives without checking them.

BCM uses the SAME original law with weight W_mix=1-eta+eta Z_eta, where Z_eta is normalized genuine broad-source age. It dominates (1-eta) times the ordinary population, differs in joint phase/color/history variation by at most 2eta, and has an exactly finite phase source A-D_eta. A is the true POSTarrival measure of mass T; D_eta=dt q_eta is the true age-death measure of the same mass. Weighted local flux and actual original-profile source fidelity are uniform in eta. At fixed copy amplitude, its complete own-current differs from the original current by O(eta^(sigma/(1+sigma))) uniformly over every positive lower-copy cutoff. For each fixed original law, D_eta converges weakly to A by POST right continuity. They need not approach in total variation. Neither source sign is disposable.

LCA computes the full large-amplitude limit of EWR's exact stable copy. Its signed physical-time part is O(A^(-1/(1+sigma))), uniformly in the lower-copy cutoff. In the fine-copy-then-large-amplitude limit, the remaining positive heat is the physical-time integral of Var(E[I|X_t]). For an exactly spatially readable label this is m(1-m)(1-exp(-aT))/a. A normalized sharp family has the same positive limit in the stated sharp-first order. BHR extends this to every finite continuous convex binary entropy that is C2 near m: the limiting quantity is its endpoint-chord gap. A fixed entropy combination or fixed boundary-vanishing weight cancels the heat only by cancelling the same lower quantity. This is an explicit obstruction to treating relative current transfer as a vanishing absolute upper bound.

### What the original profile can and cannot control

PIR/PFR construct actual additive and finite-annular Borel state-feedback rows preserving a fixed nonconstant classical Fourier profile, its pointwise jump energy and first two actual martingale moments. The feedback calibration forces arbitrarily large expected action against every single initial additive forecast. It is one-color and is not a target counterexample.

PPL is a conditional invariance theorem for ANY SUPPLIED original continuous sharp profile and actual martingale realization. At each receiver a Borel three-shell nullspace annihilates the perturbation on U and U squared. A finite-annulus Girsanov change preserves the exact profile martingale, every initial label and the pointwise jump-energy integrand. Direct actual-law moments and the unchanged near-range bounds reprove O(alpha) fidelity and bracket uniformly in annulus cutoff. No large-likelihood transfer is used. Discrepancy from a PREASSIGNED reference can grow like 2^(N sigma). The ellipticity interval may be enlarged once; a sharp family is not asserted to exist, and a different reference chosen afterwards is not excluded.

PGC gives an exact signed generator-defect criterion against an additive backward continuation u of a common terminal payoff f. Original near-segregation forces

    m_ref <= E_0 f + E_1(1-f) + d_1(f)-d_0(f),
    d_i(f)=E_i integral (L_actual-L_reference)u.

Finite focal-mode cancellation makes the defect vanish even in PFR's high-action feedback examples. General control of this signed defect by the original profile bracket is UNPROVED. Its optional jump-only composition identity requires classical U; the explicit composition companion adds the continuous bracket for continuous MRP. The main signed Dynkin criterion is unaffected by that scope correction.

### True source traces and existing chart limitations

CPR replaces an earlier history-only diagnostic by a deterministic bounded classical stable backward profile. At a fresh physical horizon T=h its time fidelity is order h squared while a genuine capped receiving POST trace is order h, realizing the inverse-age loss. Its h-dependent derivatives, fresh point start and lack of normalized balanced two-anchor amplitude are retained; it does not refute a positive-age sharp-family interface.

RTC's actual reset position/POSTvelocity minorant erases time. RCT shows a same-row order-h versus order-h-squared overlap loss when restoring the clock. RAF proves conditional arrival-clock Frostman bounds using pathwise coarea and ORIGINAL-law prefix concentration; Frostman regularity gives neither a time density nor common clock mass.

PCW/IRL/BVC retain their actual owned-chart source/critical-clock statements. PAP/FCW pay full-tail pressure and original-profile work on short first-event-selected slabs, with no macroscopic summation or identification with the linear-age copied current. QTG separates classical-profile fidelity from the squared transport residual needed by a direct covariance-gradient argument. CSI/AEO obstruct unrestricted full-phase uniform integrability. Every auxiliary restriction remains visible.

### Computational evidence retained

The matched contrast16/64/256, 32x33, sigma1, 100-iteration time-average searches and their exact data/checks were published in milestone five. Their explained-variance objectives are 0.344763745178, 0.601454436074 and 0.784074881924; corresponding snapshot-average risks are 0.650642280466, 0.390738371084 and 0.202216194005. They remain finite periodic local optimizations with no continuum or fixed-contrast counterexample conclusion. No additional numerical run is active.

## Exact remaining obligations

1. Prove a favorable absolute bound for EWR's ORIGINAL-law current while retaining its now-explicit positive copy heat, or replace that reduction with a different paid signed term. Relative transfer alone cannot close it.
2. Alternatively bound PGC's signed defect for normalized sharp two-anchor data, with actual source POSTvalues, common physical time, original futures and all local exit faces. Original receiving energy is not the curvature of its additive backward test.
3. RFC/RVC/KCT pay genuine stopping and complete current transfers. NPA/WNA/UAW now pay absolute physical work on a specified natural-floor diagonal, and LCB pays it in a different copy parameter. The full EWR upper sign STILL requires positive copy heat and every source/four-face term. LCB's parameter-change weight is not controlled; GWT's same-population trace/covariance/source interface is a concrete next starting point.
4. In the whole-graph route, pay the exact derivative/source trace or receiving-log/reverse-clock inequality preventing immediate birth activation. Bounded potential displacement and weak birth/death cancellation are insufficient.
5. Exclude arbitrary Borel velocity graphs in TIME OCCUPATION, or provide the exact Bayes-posterior/current bridge. Positive-noise concentration and scale-dependent density bounds do not establish this.
6. Any final proof/refutation must satisfy every exact target quantifier and classical/domain/source convention. No action, graph, density, moment, reference or contrast premise may be inserted.

NEXT_ACTION: Bound the exact signed residual in EMR or entropy-weighted coefficient correlation in CEP/PLT using the full normalized original profile and its actual original-law receiving geometry. Alternatively derive a FRESH spatial receiving trace for the continuous truncated stable lower kernel at a copy scale compatible with inherited CGL/EGR; generic path suppression and the existing alpha-threshold trace leave the unpaid D_R/log(1/blur) factor. The moment-only Gaussian theorem is not new progress and does not by itself supply this trace. Continue solution-dependent contact/envelope tests only after paying both extremal sides and transport. Preserve common physical time, original futures, true POSTsource/exit values, positive receiving/copy heat, and every fixed-tuple quantifier.


## Active execution and publication

This new window is ACTIVE. Start 2026-11-03 18:33:10 UTC; fixed deadline 2026-11-04 02:33:10 UTC. Earlier-window timing in initial_checkpoint.md does not govern this authorization. The exact target above remains unchanged (target-block SHA256 6471c5b268738d6b7e19b5de5acaef919cb66a382863228ea0baac238ef8ce64).

Two milestones have been committed and pushed with complete-tree verification and non-force expected-head updates: a6aadbaf7a1d906dc37ec947117529f0f482a424 and 75872893fee52770a9d3d0a17382bde307dc269e. The latter was verified at 2026-11-03 19:54:43 UTC, 1 hour 21 minutes 33 seconds after the observed start. Its full base tree is 665a2e2bec392cda76f4f87d69be6e61bf9fe428. Third-milestone notes and overview/index changes are currently pending publication. Exact receipts are in research/2026-11-03-evening/publication_log.md.

The workspace is a selective materialization, not a full clone. All unmaterialized repository files are preserved through the complete base tree. No local pre-existing research files or unrelated changes were present. Root owns README, checkpoint, SUMMARY and publication. Three active subagents investigate the signed defect, fixed-parameter counterconstruction/proper classes, and actual-law communication; their prefixes are defect_, counter_, and comm_. No numerical job is currently active. This checkpoint is an in-window save, not an execution boundary.
