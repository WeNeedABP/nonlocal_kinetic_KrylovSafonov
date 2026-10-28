# Results and status of the conversation manuscripts

Date of repository integration: 28 October 2026.

**The exact unrestricted all-order problem remains unresolved.** The manuscripts below preserve the proofs, extensions, counterexamples to proposed shortcuts, and scoped reviews developed in this conversation. A result called “proved” here means proved in its stated manuscript under its displayed hypotheses and checked in the recorded internal reviews; it does not mean external peer review or formal verification.

The exact target is still [launch_message.txt](../../launch_message.txt). The live project overview and research obligations are [README.md](../../README.md) and [checkpoint.md](../../checkpoint.md). Those files also contain work completed in the repository after the source snapshots used by the earlier manuscripts. The reconciliation section below is therefore essential when reading their historical frontier paragraphs.

## 1. Reading map and preserved source snapshots

| Manuscript | Length | Main purpose | Current interpretation |
|---|---:|---|---|
| [Near-local kinetic regularity](./manuscripts/near_local_kinetic_regularity.pdf) · [TeX](./manuscripts/near_local_kinetic_regularity.tex) | 24 pages | A self-contained exposition of the exact near-local proof chain, including the local occupation and tube inputs | The exact-target theorem for every fixed ellipticity pair and all orders sufficiently close to one remains valid in its stated scope. |
| [Beyond near-local kinetic regularity](./manuscripts/beyond_near_local_kinetic_regularity.pdf) · [TeX](./manuscripts/beyond_near_local_kinetic_regularity.tex) | 34 pages | Broader near-local measure classes, nonlinear and lower-order extensions, quantitative normalization, hybrid diffusion, frozen spectral perturbations, higher kinetic regularity, and exact limitations | These are separate extension theorems with their own hypotheses. The old missing-approximation discussion must be read with the subsequent TVA result below. |
| [A nonperturbative route to all fractional orders](./manuscripts/nonperturbative_all_order_kinetic_regularity.pdf) · [TeX](./manuscripts/nonperturbative_all_order_kinetic_regularity.tex) | 18 pages | All-order regularity with finitely many arbitrary radial coefficient fields; exact equivalence between the full target and constants uniform in their number | The finite-complexity theorem is proved. Uniformity in the number of fields is not proved. The scalar and angular starting cases already existed in the repository. |
| [Nonperturbative kinetic regularity with infinitely many radial fields](./manuscripts/infinite_radial_fields_kinetic_regularity.pdf) · [TeX](./manuscripts/infinite_radial_fields_kinetic_regularity.tex) | 13 pages | Replace a finite count of fields by one shared Hilbert coefficient budget, with moving sparse full-amplitude examples | A genuine proper-subclass result, permitting infinite dimension. Its direction-indexed formulation should be distinguished from the related single-label Hilbert theorem subsequently added to the repository. |
| [A compactness route to all-order kinetic regularity](./manuscripts/all_order_kinetic_compactness.pdf) · [TeX](./manuscripts/all_order_kinetic_compactness.tex) | 34 pages | Exact spatial segregation, actual stopped laws, logarithmic/Dini information, full jump energy, original-jump renewals, and a nonkinetic martingale obstruction | The latest synthesis in this conversation. The common spatial occupation or transport-renormalization step remains unproved. |

The first three manuscripts pin repository sources to `6612122f04d0fb6c9613e2093ce3c4e904ce10ac`. The infinite-radial manuscript uses that snapshot plus the explicitly cited terminal-concentration source at `433ec0b23e0a38760bbd57f5706912891cf84a43`. The latest compactness manuscript uses later explicitly pinned sources, including `055480d0f65a62d408e1dc4648bffb9277e7092a`. Integration was reconciled against repository head `8a13ae54de19358f105aa1e4070f6c9af8f3ab6e`.

The manuscript files are retained as dated source-snapshot documents. Their proofs and provenance are preserved; a historical statement that a particular intermediate interface was then unavailable is not a declaration that it remains unavailable at the integration head.

## 2. The exact near-local theorem and its expanded proof

For each fixed `d, lambda, Lambda`, some `s_bar<1` and a positive exponent give the exact requested Euclidean interior Hölder estimate for every `s>s_bar`, with no small ellipticity contrast or coefficient regularity assumption. The exponent can be fixed throughout a sufficiently small near-local band. The threshold is existential. The original unnormalized equation does not have a uniform Euclidean constant as `s` tends to one.

The exposition preserves the full chain:

1. Uniform occupation for progressively measurable local kinetic diffusions.
2. Controlled-path tubes, hitting of nearly full sets, and passage to continuous viscosity supersolutions.
3. The complete level-set recurrence and one-sided ancient Liouville argument, anchored at the earliest time.
4. Weighted Hölder selection that supplies compactness without assuming a structural derivative bound.
5. Separate intermediate and amplified exterior tail estimates.
6. Passage from angular second differences to local matrix Pucci inequalities.
7. Exact return to the original unnormalized variables and the requested Euclidean norm, including essential-bound representatives.

The appendix reconstructs the drift-free occupation estimate

$$

\mathbb E\int_0^H |F(t,X_t,V_t)|\,dt
\le C H^{1-(2d+1)/p}\|F\|_{L^p},\qquad p>2d+1,

$$

for `dV=sqrt(2A_t)dW`, `dX=Vdt`, and progressively measurable `ell I<=A_t<=L I`. It starts from a measure-valued forward equation and uses Gaussian regularization and absorption; it does not assume that an adapted stochastic integral is conditionally Gaussian. A separate elementary stopped Itô argument gives an explicit uniform tube probability. These expanded derivations are useful content beyond a list of dependencies.

The original supporting notes remain [the exact-target corollary](../../near_local_exact_target_corollary_20261026b.md), [weighted blowup](../../near_local_weighted_holder_blowup_20261026b.md), and [local viscosity bridge](../../local_kinetic_viscosity_pucci_bridge_20261026b.md). The [fresh chain audit](../../near_local_chain_fresh_audit_20261027a.md) is additional later repository evidence.

## 3. Extensions developed in the companion manuscript

These results are not reproduced by the latest compactness manuscript and should remain directly accessible.

### 3.1 Near-local measure and nonlinear classes

The near-local argument extends to positive Lévy measures that obey an annular mass upper bound and a uniformly positive normalized quadratic covariance at **every sufficiently small scale**. The measures may be singular or non-even. Full gradient compensation makes the non-even generator meaningful and scale-consistent above order one. A bounded velocity drift, two-sided Bellman/Isaacs extremal inequalities, and positive lower-order jump terms are allowed in the stated regimes.

For singular receiving measures, the function and source bounds in these extensions are pointwise bounds on prescribed representatives. A Lebesgue essential norm alone does not control values on an atom or a singular receiving set. The original density-kernel theorem retains the essential-norm formulation.

A smooth bi-Lipschitz velocity change treats transport of the form `partial_t+b(v).grad_x`, under the stated derivative, inverse, and transport-size bounds. A bound on the amplitude of an added spatial drift alone does not preserve the coupling.

### 3.2 Sharp normalization and hybrid diffusion

Writing `sigma=2s` and `delta=2-sigma`, the original near-local equation has a uniform estimate in its fast-diffusion intrinsic metric. For every admissible fixed Euclidean exponent `beta`, it gives

$$

\|f\|_{C^\beta(Q_{\rm int})}
\le C\delta^{-\beta}
\bigl(\|f\|_\infty+\delta\|h\|_\infty\bigr).

$$

A smooth constant-kernel example with temporal oscillation on scale `delta` proves that the power `delta^{-beta}` cannot be uniformly improved under the original exterior-data hypotheses. In contrast, the corresponding velocity Hölder estimate has no `delta` loss.

Adding a uniformly positive local velocity diffusion gives an estimate at every nonlocal order on intervals bounded away from zero, even with only an upper jump bound. The proof uses local parabolic scaling and includes non-even cutoff-compensated jumps. Its local ellipticity is an extra hypothesis, and its constants are not uniform when that ellipticity vanishes.

For full stable tails normalized by `2-sigma`, uniformity as `sigma` tends to zero fails because the far-jump rate is of size `1/sigma`. The companion proves this with another smooth temporal-oscillation example. It also proves two precise repairs: an additional jump prefactor bounded by `min(1,sigma)`, or a uniformly bounded rate for jumps larger than one. With either repair, the hybrid estimate is uniform throughout `(0,2)`.

### 3.3 Frozen spectral and higher-order perturbative results

The companion proves the ancient Liouville theorem for a frozen nondegenerate stable spectral measure, allowing angular atoms. Small relative variation about this frozen measure yields structural Hölder bounds on every compact positive-order interval up to order two. The base dependence and radial dependence may be merely measurable, while the relative deviation is sufficiently small.

A bounded-Lipschitz angular version allows small rotations of atomic frames, which relative measure domination would exclude. Closeness is required uniformly at every base and every radius. Above order one, fully compensated skew measures and bounded velocity drifts are included in a separate corollary.

For the **even** perturbative class with `sigma>=sigma_*>1`, velocity-affine Campanato approximation gives every kinetic exponent `1<gamma<sigma_*`, a Hölder velocity gradient, and a kinetic first-order Taylor estimate. Evenness cancels the subtracted affine velocity function in the exterior tail. This is not a Schauder assertion for unrestricted merely measurable coefficients.

The isotropic small-contrast all-order regime already existed in [small_contrast_holder.md](../../small_contrast_holder.md); the companion's additional scope is the singular/anisotropic frozen reference, weak angular perturbation, and the stated higher kinetic regularity.

### 3.4 Exact boundaries and diagnostic counterexamples

| Diagnostic | Valid conclusion | Conclusion it does not establish |
|---|---|---|
| Finite dyadic lattice with a smallest jump length | Convergence of operators on fixed smooth tests does not control solution oscillations below that length. Every-scale covariance is needed for this compactness theorem. | A counterexample to the original stable lower bound, which the lattice lacks. |
| A tuned skew kernel, even only below a nonstructural cutoff | Deleting increment evenness from an **uncompensated** PV equation can create uncontrolled drift and destroy every structural positive Hölder estimate at a fixed order at least one. | Failure of the explicitly compensated non-even theorem. |
| A bounded, even arbitrarily small, added spatial drift | Its amplitude alone cannot preserve the kinetic bracket; smooth high-frequency spatial solutions with bounded sources give an exact obstruction. | Failure for the original transport `v.grad_x`, or for the controlled bi-Lipschitz transport change. |
| Smooth kinetic source bumps | With `Q_sigma=sigma+(sigma+2)d`, a positive regularity theorem using only an `L^p` source needs `p>Q_sigma/sigma`; a kinetic exponent cannot exceed `sigma-Q_sigma/p`. | Sufficiency above that threshold. Source stability at viscosity contacts remains an extra theorem. |
| Fast temporal waves near order two | The Euclidean cost `delta^{-beta}` is sharp for the unnormalized equation. | Failure of a fixed-order estimate or of the uniform normalized intrinsic estimate. |
| Fast temporal waves near order zero in a hybrid equation | The full unnormalized far-tail rate prevents uniformity down to zero without a tail repair. | Failure at any fixed positive order. |

The companion also replaces the global velocity bound, in a density-kernel near-local theorem, by a local amplitude and a uniformly integrable exterior weighted tail. For singular measures the tail must instead be evaluated against the actual receiving measures.

## 4. The finite-radial-field all-order theorem

Let `I_1,...,I_N` be any measurable partition of positive radii and suppose

$$

k(z,r\theta)=a_j(z,\theta)\quad(r\in I_j),
\qquad \lambda\le a_j\le\Lambda,
\qquad a_j(z,\theta)=a_j(z,-\theta).

$$

The exact classical interior estimate holds at every fixed `s in (0,1)`, with constants depending on `d,s,lambda,Lambda,N`. The partition need not consist of intervals, and its geometry and scale locations do not enter the constants. The proof pays one bounded posterior variance for each radial coefficient field and converts actual forward entropy to projected occupation, then to the classical growth/covering/tail iteration.

The final manuscript uses restricted extremal selection and an explicit small-jump cutoff to handle the original classical function, source essential norms, and receiving values. Earlier working notes describing alternative smooth-coefficient approximation routes are superseded by this final closure and should not be treated as separate outstanding premises.

There is also an exact reduction:

> At fixed `d,s,lambda,Lambda`, one exponent and constant uniform in `N` for these finite-radial classes are equivalent to the unrestricted classical target.

The nontrivial direction approximates the unrestricted extremals uniformly on **one fixed classical test function**, splits off small and large increments, and realizes a finite-partition kernel by measurable interpolation of the two restricted extremal selectors. Individual derivatives determine only the required partition fineness. They do not enter the hypothetical structural estimate.

Uniformity in `N` has not been obtained. The theorem is a nonperturbative proper-subclass result, not an all-kernel conclusion. Its `N=1` scalar/angular inputs already appear in [scalar_entropy.md](../../scalar_entropy.md), [angular_entropy.md](../../angular_entropy.md), and [angular_holder.md](../../angular_holder.md).

## 5. Infinitely many radial fields under one Hilbert budget

The next manuscript proves the all-order classical estimate when

$$

k(z,r\theta)=\kappa(t,r,\theta)
 +\langle A(z,\theta),B(t,r,\theta)\rangle_H,
\qquad \|A\|_H\le M,\quad\|B\|_H\le1,

$$

with a separable real Hilbert space, strongly measurable factors, `lambda<=kappa,k<=Lambda`, and increment evenness of the resulting kernel. The baseline and radial vectors may vary arbitrarily with physical time. The constants depend on the additional budget `M`, independently of Hilbert dimension and oscillation scales.

The posterior variance calculation is dimension independent and controls all radii through one label budget for each direction. The closure uses the original represented coefficient, not a new unrestricted Pucci selector that could destroy the factorization.

Useful consequences include:

- Arbitrary radial mixtures of finitely many rough fields, not just indicators of a partition.
- Countably many radial bands with a pointwise square-summable deviation from a time-dependent baseline.
- At most `m` active full-amplitude deviations at each base and direction, with active indices varying measurably and with infinitely many bands active somewhere globally. The budget is at most `sqrt(m)(Lambda-lambda)`.
- General Hilbert mixtures and finite Bellman/Isaacs families sharing the same baseline and radial vectors, with constants independent of the number of controls.

The budget cannot be bounded using only ellipticity. If `N` radial pieces realize every independent sign pattern `c+delta epsilon_j`, every such normalized Hilbert representation requires `M>=delta sqrt(N)`. This is a limitation of the method, not a counterexample to Hölder regularity.

The later repository [Hilbert-factor Hölder theorem](../../hilbert_factorization_holder_corollary_20261027a.md) and [time-dependent factor entropy theorem](../../time_dependent_hilbert_factor_entropy_20261027a.md) provide closely related independently organized results with representation `k(z,w)=<b(z),c(t,w)>`. Preserve both formulations. The direction-indexed label `A(z,theta)` in this manuscript is not automatically one bounded global label `b(z)` with bounded point-evaluation increment vectors. Conversely, its nonnegative baseline convention is part of its displayed hypotheses. No undocumented identification of the two classes is needed for either proof.

## 6. Reconciliation with subsequent repository progress

### The two-sided approximation interface is now supplied for the original density class

The companion's old frontier section and the finite-radial manuscript correctly explain why separate inf- and sup-convolutions alone do not supply one two-sided classical approximation. That warning remains mathematically valid. The associated missing interface is subsequently addressed by [two_sided_classical_viscosity_approximation_20261027a.md](../../two_sided_classical_viscosity_approximation_20261027a.md), with [receiving-compact control](../../two_sided_approximation_receiving_compacts_20261027a.md).

For bounded continuous viscosity sandwiches in the original increment-even density class, TVA constructs a single classical realizing equation with exact ellipticity and exact source bound. Accordingly [good_parameter_openness_liouville_equivalence_20261027a.md](../../good_parameter_openness_liouville_equivalence_20261027a.md) supplies the classical-Hölder/positive-growth-viscosity-Liouville equivalence and joint openness. Do not list that original-class approximation step as still open.

TVA should not silently be extended to all singular receiving-measure classes in the companion, to merely Borel exterior data, or to a factorization class that its selectors need not preserve.

### Openness still does not give unrestricted continuation

[Quantitative continuation](../../quantitative_order_continuation_radius_20261027a.md) provides a structural neighboring-order radius, but the exponent can decrease and constants increase under iteration. Thus the earlier warning about a positive lower endpoint remains valid. It must now be stated after acknowledging that the original viscosity approximation interface is available.

### Stronger generic forward estimates must remain scoped

Full phase-space uniform integrability and fixed-terminal spatial nonconcentration have scoped obstructions in the repository. They do not refute time-position occupation, relative overlap, or classical Hölder regularity. A Cantor free-transport countermodel in the continuation audit shows why transport plus velocity slab bounds alone cannot replace the positive collision relation; it is not an admissible stable-elliptic counterexample.

The repository at the integration head also contains actual spatial-label reductions, finite Gaussian reset equivalence, observed reset overlap, and an open trace-resolution criterion. Those results are additional current progress. The earlier manuscripts do not supersede them, and their more limited discussion of the next step must not overwrite the live checkpoint.

## 7. Scoped review records worth preserving

The following review records have substantive reasoning beyond a verdict and are preserved in the annotated audit archive. Their original draft filenames are provenance references; the final manuscript controls where it incorporates a correction.

| Review record | Preserved scrutiny |
|---|---|
| [scope_audit_notes.md](audits/scope_audit_notes.md) | Exact near-local quantifiers, normalization, essential representatives, and source/blob provenance, including the updated weighted-blowup note. |
| [occupation_appendix_independent_audit.md](audits/occupation_appendix_independent_audit.md) | Full local occupation reconstruction, covariance normalization, measure-level smoothing, absorption/telescope, and the explicit stopped tube bound. |
| [ext_cross_audit_kernel.md](audits/ext_cross_audit_kernel.md) | Complementary checks of the measure, nonlinear, quantitative, frozen spectral, weak-angular, and higher Campanato results. |
| [quantitative_integration_audit.md](audits/quantitative_integration_audit.md) | Compensation at atomic radii, admissible parameter consistency, endpoint tails, solution conventions, and integration corrections. |
| [np_closure_scoped_review.md](audits/np_closure_scoped_review.md) | Finite-radial classical closure and uniform-`N` equivalence, including essential-source and same-function realization. |
| [continuation_radial_audit1.md](audits/continuation_radial_audit1.md) | First complete reconstruction of the direction-indexed Hilbert-label theorem, its dimension-free posterior budget, original-law closure, and examples. |
| [continuation_radial_audit2.md](audits/continuation_radial_audit2.md) | Separate complete reconstruction of the same Hilbert candidate, including the intrinsic sign-cube obstruction. |
| [continuation_audit.md](audits/continuation_audit.md) | Exact limits of projected-occupation shortcuts; a rigorous free-transport Cantor diagnostic; distinction between terminal concentration and time-integrated occupation. |

[extension_fixed_order_notes.md](notes/extension_fixed_order_notes.md) is also useful as a compact proof/provenance supplement: it explains why angular atoms do not break frozen smoothing and records moving-coordinate signs, time regularity without a missing moment, strict-barrier viscosity comparison, and the final closure of a formerly conditional draft section. Its conditional predecessor in `extension_kernel_notes.md` should not be archived without this supersession notice.

The full earlier derivation notes are largely reproduced and corrected in the final manuscripts. Build artifacts, short TeX assembly fragments, temporary compiler tests, tool/session metadata, and unchanged fetched copies of existing repository sources add no mathematical evidence and need not be imported.

No scoped review above certifies the unrestricted all-order theorem, weak-solution generality, a full rough martingale uniqueness theorem, or endpoint-uniform constants beyond the explicitly stated regimes.
