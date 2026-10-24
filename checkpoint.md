# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Resumed active research, target v1, UNRESOLVED; previous three-hour window completed. Several proper-subclass theorems are independently checked. No full-target candidate exists.

REPOSITORY: /workspace/scratch/b282e7b5b8aa; GitHub lukasniebel/nonlocal_kinetic_KrylovSafonov, branch main. GIT_SYNC COMMIT_AND_PUSH. The local .git is a read-only placeholder, so authorized commits and pushes use the GitHub tree/commit/ref API with an expected-head lease, preserving untouched files.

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

## CONTRACT

Establish the displayed Euclidean interior Holder estimate for every stated kernel and bounded classical solution, with constants only d,s,lambda,Lambda, or refute it at one fixed parameter tuple for every positive exponent. Increment-evenness is not pair symmetry. Exterior velocity data are bounded on the entire strip; the equation is local in x and base velocity. No radial regularity or small oscillation is permitted in the full target. Partial theorems below explicitly use the local C1(t,x)/C2(v) classical domain with compact-continuous derivatives; no extension to merely conditionally convergent PV is claimed.

## EXECUTION

Genuine interactive execution with tools and separate workers. Observed start 2026-10-23T12:11:42Z; original authorized three-hour deadline 2026-10-23T15:11:42Z. Recovery did not renew this budget. Actual closing checkpoint clock: 2026-10-23T15:12:02Z. The original deadline has passed; mathematical research is stopped and only final persistence/verification remains. No background continuation is running or scheduled.

## CHECKED_RESULTS

**Actual partial Holder theorems.** AH1–AH7 in angular_holder.md prove the exact target-shaped estimate when K=a(t,x,v,w/|w|)|w|^(-d-2s), with arbitrary measurable even angular/base coefficient in [lambda,Lambda]. All d>=1, including d=2,3, are included; constants are only d,s,lambda,Lambda. angular_holder_audit.md independently found NO_GAP_FOUND at frozen proof 54209e05906e058ee9f1bef5db5f7d3e871734cf; current file adds a status ledger only. The proof constructs actual smooth approximating processes and removes coefficient errors using uniform entropy, without asserting existence of a rough limiting evolution.

FP1–FP4 in finite_partition_holder.md give the estimate for N fixed arbitrary symmetric measurable increment regions, with arbitrary measurable scalar base coefficient on each region. Constants may additionally depend on N but not region geometry, frequency, or separation. finite_partition_audit.md found NO_GAP_FOUND at proof c1f131132eb2b8abd9dac27175ff265e7dca5034. FP2 constructs actual smooth-base stable-like processes by exact radial-tail transport. Both partial theorems retain essential source/solution norms and bounded measurable exterior velocity data.

**Completed conditional full-class route.** CB1–CB7 in conditional_holder_bridge.md, with conditional_bridge_audit.md and support_audit.md, prove PO -> OS -> the target within the stated classical domain. PO is a structural modulus for stopped occupation of arbitrary sets B in (t,x), uniform over normalized boxes, starts and every cutoff delta>0 for explicitly constructed kernels equal to lambda below delta and arbitrary admissible above delta. CB7 removes a separate rough-process existence premise. NB2's tail-safe oscillation iteration and Euclidean conversion were checked in partial_audit.md. PO itself is unproved.

**Supporting estimates and genuine obstructions.** ER1–ER3 give exact extremal realization/scaling and failure of transpose cancellation; CP1 forces alpha<=2s/(1+2s). VS1–VS5 give full-class velocity-slab occupation and oscillatory-source decay; AP1 gives fixed moving-projection control. Their independent scoped audits are indexed in SUMMARY.md. These do not control arbitrary spacetime sets.

AE1/AE5 give finite-partition/angular forward entropy and are independently checked. In contrast IM1–IM3, N8 and FT1–FT2 give actual fixed-ellipticity full joint forward concentration from common initial laws; N10 gives terminal spatial concentration. Neither is a backward Holder counterexample. SF1–SF4 and MF2–MF3 give audited restricted-family spacetime nonconcentration.

MI1–MI2 force any singular projected component to be conditionally monokinetic. The low-variance component remains uncontrolled. RV6 reduces mixing to actual spatial-law overlap; RV7–RV8 isolate the unresolved spatial smoothing defect. CO1–CO2 refute an instantaneous covariance/dissipation closure. LI1–LI2's actual-path insertion and L2 weight now have an independent check in label_insertion_audit.md, but insertion alone supplies no future spatial spreading.

LB2–LB4 in local_nonlocal_barrier.md are independently checked: bounded local dual solutions can have unbounded velocity Hessians and fail the stable supersolution test. PC1–PC4 in positive_collision_probe.md have an independent check in positive_collision_audit.md: for d=1 and 1<2s<2 the full adjoint collision is a positive second-derivative potential, but its Riesz transformation introduces a kinetically principal-order transport commutator.

## CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS

The unrestricted target remains unresolved in every dimension considered, including d=2 and d=3. A sufficient remaining task is uniform PO for the explicit cutoff processes, with a modulus independent of cutoff and radial complexity. Alternative sufficient tasks are actual two-law spatial overlap together with RV6's full-rate identity and local-exit interfaces, or direct uniform oscillation reduction OS. Failure of PO alone would not refute the target. A valid disproof still needs a bounded classical family defeating every positive Holder exponent at one fixed tuple.

RF1–RF5 in radial_factorization.md give a further independently checked partial theorem: a summable expansion k(z,r theta)=sum b_j(r,theta)a_j(z,theta) gives entropy and Holder with constants additionally depending on L=sum ||b_j||_infinity ||a_j||_infinity. radial_factorization_audit.md found NO_GAP_FOUND at frozen proof 12f24ca31b5dd78906847859929439b9b3039508. The Hadamard-block calculation in factorization_norm_probe.md, independently checked in factorization_norm_audit.md, shows that even the minimum possible L is unbounded at fixed strict ellipticity contrast. Re-representing arbitrary kernels therefore cannot remove this extra parameter.

## ACTIVE_ROUTES

USER_STEERING: “Recover and continue. If it needs kakeya then we can also just prove d=2,3 first”. The full target is retained; these dimensions are authorized intermediate cases. Spatial dimension d corresponds to spacetime dimension d+1.

KI1–KI6 in kakeya_occupation_interface.md, with kakeya_source_interfaces.md and kakeya_interface_audit.md, give an audited quantitative weighted-tube interface and exact low-dimensional source checks. The sufficient tube-volume domination and directional budget for actual occupation are unproved. Path proximity and full-dimensional Kakeya conclusions alone do not imply the required modulus.

CF1–CF2 in curved_fan_probe.md, independently checked in curved_fan_audit.md, show that common-origin curves, full initial velocity density, small curvature and slab control may still have singular spacetime occupation, while an explicitly independent random reset regularizes that toy. CF3 is a separately root-checked symmetric one-jump martingale variant with atomic time compensator; it still violates stable ellipticity. The precise full-class obligation is quantitative spreading after a fresh elliptic jump while retaining arbitrary measurable future dynamics.

## REJECTED_OR_PARKED_ROUTES

Do not restart naive divergence-form cancellation, joint forward entropy, fixed-terminal spatial UI, slab-only averaging, direct local-barrier transfer, finite moment-only closure, or broad coupling numerical sweeps without a new mechanism. Each has a written obstruction or precise earlier failure in SUMMARY.md. The coupling audits certify scoped algebra and necessary tail conditions, not a full-contrast cost. No listed toy geometric law is an admissible target counterexample.

## ARTIFACTS_AND_ACTUAL_WORKER_STATE

The exact target was saved first in checkpoint.md, and the filled launch in launch_message.txt. The procedure mathematical_research_goal.md was read completely and remains blob 64805277286a091ae28f0cbea6b485e5fb8ce8d3. SUMMARY.md indexes every research Markdown with final-source hashes; consult it first on recovery.

Successful main-branch API pushes: 1c127012e9d41ffb2caf4788d7b2730ae9a86d41; d7d24919732010c5fb8b16eff686b005b96795c2; 6fb6645eae450d999397546bf6ee25ffbf6a792e; 532e095df9a30fbd6af9360273c631e741e0de68; 993bb10a0306441d4dc84bbab5386294c80cc35b (observed 14:42:47Z); latest proof milestone 9f7c677179e30d006ae52dbe5964f0245c92bbc6 (observed 15:07:45Z), tree d10d8a503699a46ff7c667a8fdb1fec8a1008cd9. Remote main was independently verified at that commit. All new partial proofs and audits are pushed. Full-file tree verification identified five carriage-return characters in intended LaTeX backslash-rm escapes in moment_bridge.md and kakeya_occupation_interface.md. These were repaired after the mathematical window, without changing any claim, and their summary hashes were refreshed. The proof milestone and closing checkpoint commit 3d313673c42e191892a7bbaad10b4c40f0c27572 were both pushed; the final formatting correction is included in the last leased update; the final closing commit is identified in the handoff response. No whole-target audit_packet exists because no complete whole-target candidate exists.

All separate workers are completed; no research jobs remain active. Root completed the final scope, source-hash, exact-target and Euclidean-conversion checks. The exact marked target equals the launch text byte for byte. Every research Markdown is indexed with its current hash. No unattended continuation is scheduled. Resume with SUMMARY.md, then this exact target and next obligation; the expired window is not automatically renewed.

## NEXT_ACTION

Use LI1's actual inserted-jump law to prove a uniform quantitative residence/escape estimate near a measurable monokinetic projected component, retaining the true state-dependent continuation. Success must give a measurable-set occupation modulus or actual spatial overlap independent of the microscopic jump cutoff. CF1/CF3 prohibit substituting mere tangent or small-path-error control; CF2 identifies the exact independence that an actual-law replacement must justify.

## ALTERNATIVE_ACTION

Seek a direct kinetic extremal oscillation reduction without Lebesgue occupation control. For a disproof attempt, use ER1 to test nonseparable bounded classical profiles at shrinking scales, keeping one fixed ellipticity ratio and quantifying failure for every positive exponent.

## RESUMPTION_2026_10_24

User requested “Recover and continue”. Actual first resumed shell clock: 2026-10-24T14:05:55Z (16:05:55 Europe/Berlin). SUMMARY-first recovery and every indexed source hash verified; procedure unchanged. Remote main verified at 61e68fa47552c2a4d718dcf1c6eae035c1dcfb03. This is a new interactive execution block, not an automatic renewal of the expired three-hour window. Current tasks: quantitative label mixing under frequent finite-rate velocity refreshment; actual full-kernel counterexample probes; a near-local or small-contrast unrestricted-radial route. Root retains the full target and will save the actual boundary. No background continuation is assumed.

CURRENT_INTERMEDIATE_FILES (2026-10-24): refreshment_probe.md gives an author-checked finite-rate likelihood and quantitative transfer from modified-law overlap to original label loss; overlap remains open. temporal_profile_probe.md gives a confining barrier for bounded temporal focusing profiles; full maximum propagation is still being proved. near_local_potential.md gives a compact scalar-potential transformation with a small weighted commutator flux; entropy absorption remains open. These are intermediate results, not a full-target solution. User requested immediate repository persistence; README now links the research and these files are being pushed as a milestone before further work.

RESUMPTION_MILESTONE: README and first three new probes were pushed and remote main verified at 476c021bd71f04d2e086bb0bc341aeed4ad3b8c1. Subsequent independently checked results: TP1–TP4 temporal-profile rigidity; SP1 all-dimensional stationary homogeneous rigidity; LC1 small-corrector obstruction; FR1–FR6 refreshment comparison and confinement; RR1–RR3 actual/free-flight transport-distance bound; FA1–FA4 cutoff overlap reduction; NP1–NP6 potential identities; SC1–SC4 linear perturbation obstruction. These retain their exact restricted scopes and do not resolve the target. projected_potential_bridge.md is a self-checked positive reduction: entropy of a fixed velocity-smoothed killed law suffices for PO, with an explicit posterior flux remaining. Full proof audits are not claimed.
