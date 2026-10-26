# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED. No complete full-target proof or admissible counterexample exists.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote main at 56df448010cced60419cdc561d4c9db223b499b5; GIT_SYNC COMMIT_AND_PUSH. Selected snapshot at /workspace/scratch/b4f8616e44ce/nonlocal_kinetic_KrylovSafonov, not a complete local git checkout. Preserve all unmaterialized files through base-tree commits and expected-head non-force updates. No pre-existing user work found. README.md is the established overview; SUMMARY.md is the source index.

## EXACT_TARGET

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

Authoritative source: launch_message.txt. The marked target is retained verbatim, including the original encoded space notation.

## CONTRACT

Establish a uniform Euclidean interior Holder estimate for every stated kernel and bounded classical solution, or refute it at one fixed (d,s,lambda,Lambda) for every positive exponent and every finite uniform constant. Increment evenness is not pair symmetry. Exterior velocity data are bounded on the entire strip. No radial regularity, small contrast, phase, coercivity, weight, or packing assumption may be added. Existing PDE interfaces use local C1(t,x)/C2(v) classical tests with compact-continuous derivatives, essential norms, and bounded measurable exterior data; broader conditional-PV interpretations are not silently covered.

## EXECUTION

NEW authorized 8-hour window: observed start2026-10-26T09:22:30Z; FIXED DEADLINE2026-10-26T17:22:30Z. Europe/Zurich10:22:30–18:22:30 on26October2026. Explicit8h budget supersedes stale four-hour template wording. Includes orientation; do not renew on resumption. AUTO execution is ACTIVE. Active-compute duration is not separately measured. Current record: execution_window_20261026_8h.md. Earlier windows and their recovery limitations remain historical in execution_window_20261025_4h_c.md and window_closeout_recovery_20261025c.md.

## STRONGEST_ESTABLISHED_BASELINE

Proper-subclass target-shaped results remain in small_contrast_holder.md, angular_holder.md, spatially_homogeneous_holder.md, affine_phase_holder_all_dimensions.md, finite_hyperplane_phase_holder.md, and affine_phase_packed_switching.md. Later quadratic_form_holder_criterion_20261025c.md, one_sided_defect_holder_20261025c.md, dynamic_dual_reference_holder_20261025c.md, transport_regular_weight_holder_20261025c.md, and finite_variation_weight_holder_20261025c.md retain additional explicit premises. None covers the unrestricted target. Read exact statements and surviving reviews before reuse.

Full-class auxiliary phase/spread/current results and subcritical kinetic Green bounds remain indexed in SUMMARY.md. Critical entropies retain an unproved signed physical transport estimate. conditional_holder_bridge.md closes the target only given projected occupation control. Large-q focus concentration and stationary singular velocity/phase examples do not refute small-exponent occupation or Holder.

SRE (single_reset_entropy_transfer_20261025c.md, frozen f2782d2082174433c74d4e4fdb1929b94e0d34d4) pays logarithmic reset entropy, actual near-extremal gaps and actual solution energy; it matches physical clock and receiving U at two nearby positions. BCE extends to sequential resets. The prior full SRE review text was not recovered; surviving review attestations and fragments are explicitly distinguished in the recovery register. RTB is only the conditional spatial-translation-to-TV convolution lemma.

## NEW_RESULTS_THIS_WINDOW

1. crossing_geometry_20261026.md (CG1–7), frozen2e834bee3e38b349695704c1b90e74898248dcb0: fixed-age scalar crossing with three preliminary resets, all original noise retained, either initial relative sign, actual domain stops and cutoff exclusions. A pathwise monotone crossing event gives c_success>0 directly; no second moment of strip occupation is required. Entropy and common-U energy vanish at l=(log1/delta)^(-a),0<a<1. Separate audit crossing_geometry_audit_20261026.md found NO_GAP_FOUND in this d=1 actual-law scope. The target still needs SAME-record spatial comparison and PDE/oscillation interfaces.

2. reset_translation_20261026.md (RXT1–3): actual constant stable noise shows literal ungated thin-strip records can carry fixed mass on spatial scale l immediately after equal-position starts. Hence their unrestricted uniform x-translation premise is false. This does not construct opposite near-extremal solution records. A positive-age gate removes that example; x-independent future kernels propagate a common-center modulus by TV contraction. Arbitrary x-dependence breaks that equivariance. Author-checked; separate review ongoing.

3. receiving_energy_transfer_diagnostic_20261026.md (RET): source Gamma small does not control full receiving Gamma, even for constant kernels and smooth snapshots. The sharp positive cutoff estimate is integral H Gamma_K^{>=epsilon}f <= C epsilon^(-sigma) Gamma_Kf(v). It preserves the actual time-position law when integrated. A signed receiving-generator obstruction with scalar oscillatory coefficients is also recorded. Snapshot only; no admissible kinetic counterexample. Author and parent worker checks; no full-target audit.

4. clock_variance_20261026.md (GRC): explicit extension to growing reset counts; dyadic count O(log1/l) and ratios polynomial in1/l cost O(log²1/l) entropy and O(log³1/l/log1/delta) energy. At l=(log1/delta)^(-a),a<1, final O(1/l) common-U sampling is still paid. Geometry is separately required. Author checked; review pending.

5. independent_route_20261026.md: new actual focus construction from a fresh smooth receiving velocity at a fixed spatial point. For sigma<1, bounded small total original jump variation does not yield uniform terminal spatial UI/translation regularity; a fixed positive sublaw still concentrates on vanishing-volume sets. It does not refute common two-start overlap or the target. Author checked; review pending.

## ACTIVE_ROUTES_AND_NEXT_ACTION

PRIMARY: complete and audit all-dimensional successive steering with O(log1/l) reset stages, then seek positive overlap of the SAME gated joint-clock common-U record laws. The old ungated all-start translation premise is too strong by RXT2. The source-specific near-extremal record comparison remains unproved. An upper bound tending to zero for integral[f(S,X1,U)-f(S,X0,U)] on those records, or a common submeasure of fixed positive mass, would suffice with their near-extremal labels; arbitrary terminal translation regularity is not established.

ALTERNATIVE: source-specific COR2 physical-clock variance, retaining ordered receiving velocities and actual signed currents. Phase-only UI/BV and the clock tensor upper pressure budget are insufficient. RET identifies why averaging receiving energy or its generator without further PDE input cannot close this step.

A separate worker is testing whether uniform velocity-fiber flatness implies full-dimensional compactness, extending the d=1 CR estimate. Obtaining flatness from the target is still missing regardless of that auxiliary result.

## PARKED_APPROACHES

Do not restart unchanged: full joint forward UI, generic terminal spatial UI, unsigned radial-label absorption, pure phase-area moments implying UI, bare nonlinear MHP monotonicity, instantaneous quadratic entropy closure paid only by global concentration, arbitrary large-population critical occupation, mass-only positive envelopes in d>=2, free-flight replacement of actual residual noise, label-dependent coarse-cone routing, or conditional-clock removal without proof. The newly refuted ungated record premise and small-total-variation terminal repair are method obstructions, not target counterexamples.

## ARTIFACTS_AND_WORKERS

Research workers are active on the named routes; the parent alone maintains this checkpoint/README/SUMMARY and repository synchronization. Supporting source files are preserved, and relevant old source blobs are fetched at the fixed initial commit. Current milestone commit/push status is recorded in execution_window_20261026_8h.md; do not infer a successful push from this local checkpoint. No final boundary has yet occurred.
