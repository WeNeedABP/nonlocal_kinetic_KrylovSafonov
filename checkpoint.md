# Research checkpoint — 3 November 2026 new window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Execution and repository

OBSERVED_START_UTC: 2026-11-03 07:40:46 UTC.
FIXED_DEADLINE_UTC: 2026-11-03 15:40:46 UTC.
PROJECT_WINDOW_BUDGET: 8 hours including orientation. The explicit new-window budget governs over the launch's legacy four-hour wording. Preserve this new deadline across resumptions. Zurich: 3 November 08:40:46–16:40:46 CET. Active computation duration is not separately measured.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; starting head 6e3e7c5e021a93a2baaf7405b1abcfa1e67b5325. Remote main is the publication target; GIT_SYNC: COMMIT_AND_PUSH. No pre-existing local checkout or unrelated workspace changes were present. Local selective materialization: /workspace/scratch/748fb7318738/nonlocal_kinetic_KrylovSafonov. It is NOT a complete Git checkout. GitHub connector access works; preserve all unmaterialized blobs with a complete base tree and a non-force expected-head ref update. Initial recursive tree: 4550 entries, not truncated. No AGENTS.md or OVERVIEW.md occurs; README.md is the established overview.

PROCEDURE: mathematical_research_goal.md read completely. Prior checkpoint and README retained verbatim in research/2026-11-03-window/initial_checkpoint.md and initial_README.md. SUMMARY.md retains its historical index. No earlier proof is removed.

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

## Current mathematical state — third new-window milestone (active)

The unrestricted exact target remains UNRESOLVED. No complete proof or admissible target counterexample is claimed. The inherited near-local theorem, stationary one-active-position theorem and earlier proper classes retain their exact original hypotheses. README.md is the concise current overview; SOURCE_INDEX.md links frozen proofs and review receipts.

### Checked positive interfaces

1. PAP/FCW (milestone one): on the SAME actual scalar positive-age GSL law, full-tail pressure is O(h^gamma), gamma=beta sigma/(beta+sigma)>0. Whole original-profile work in its actual chart is at most C_K h^gamma+C Delta^kappa/h+C Delta+C/K, kappa=sigma/(2+3sigma). Genuine source/death/smooth-cutoff faces remain. These are short-slab estimates, not a macroscopic signed gain.
2. CGL/EGR (milestone two): actual adapted normalized even bounded-jump laws admit a structural Gaussian-observed time-occupation Lp estimate for copy horizons h>=C epsilon^2, with arbitrary initial probability. The exact even fourth-order remainder is paid in the same lower-face power integral.
3. NIB/HGT (milestone two): near-identity original-source conditioning and rare-gap hybrid populations have controlled TRUE source variation and transfer common numerators, maps, full currents and boundaries to an original-P chart through a joint completion. No sign is created by transfer.
4. ACE/ACS (new): source cohorts and original comparison futures share their actual PREhistory, cancelling incoming velocity exactly. Student/Gaussian coarse spatial relative entropy is paid; the extension uses the EXACT EWR stable marginal and retains immutable initial tags jointly. Pure-jump/no continuous martingale is explicit. The fine observation limit at each fixed age remains unpaid.
5. CST (new): for the seeded LINEAR source age eta, an EVEN genuine source gives observed JOINT variation O(eta^2/ell^2+eta^(1+sigma)/ell^sigma). Its exact affine spatial reaction and posterior mismatch transfer the original EWR signed current, with ALL four faces, at cost

       C lambda_0 [b2 eta tau0^(-1-2/sigma)+eta^sigma tau0^(-sigma)].

   Choose eta=tau0^M, M>1+2/sigma. Weighted full-tail local flux is justified at each fixed eta before comparison. Root and communication independently reconstructed the proof. This transfers a possibly nonzero current; it does not identify it with the nonlinear psi-age population or prove a favorable sign.
6. LAF (new): the true original martingale Y=M-I obeys age-uniform time fidelity

       E integral T_eta |Y|^2 <=lambda_0 min(eta,T)Delta+E[N_T |Y_T|^2].

   Genuine stopping-time conditioning gives the terminal count correlation exactly. Bounded terminal error or a paid fourth moment gives an explicit O(Delta log(e/Delta)) bound with its displayed tail dependence. These premises must be checked in the intended sharp family. The unnormalized weighted jump energy STILL has eta^(-1) E[N_T |Y_T|^2]. Forcing and true stopped overshoots remain explicit.
7. RLF/BRC/LBF/FAN (new): true source PRE/POST profile fidelity, receiving-log weight moments in their stated model, a separate fixed broad channel through the hybrid, and entire retained original futures are paid. FAN constructs an actual normal velocity-segment family in every dimension; its singular intermediate receiver is handled by bounded oscillation and POST square fidelity. Complete endpoints are retained. These are explicit vertical objects, not parallel horizontal subcurrents or spatial anchors.
8. SAC/LCG (new): the signed age commutator vanishes against fixed physical C1 tests after h normalization, even after its logarithmic weight is restored. Exact layer-cake algebra identifies the DIFFERENT RBE multiplier partial_x log(1+a)/rho and the critical 1<<z<<1/h levels. It remains an unbounded, unpaid test. All actual source/reverse faces remain.

### Checked obstructions and diagnostics

GSF proves the Gaussian occupation floor is sharp in ORDER: for every proposed h(epsilon)=o(epsilon^2), there are admissible normalized bounded-jump laws from the SAME smooth initial density with unbounded observed Lp occupation for every p>1. The scalar construction retains fixed strict contrast. CSI independently strengthens inherited IM concentration to a common smooth initial law for full-row phase occupation. Both leave spatial-only density and backward regularity open.

AEO is an ACTUAL source-age countertest, independently audited: fixed smooth initial f0, fixed broad source, fixed full-row bounds, and a positive time buffer. Compatible periods make the genuine source POST velocity uniform on a circle, while actual reset mixing concentrates ordinary velocity on a Haar-small set. A sufficiently small genuine lag keeps the recent cohort outside that set. Binary data processing gives fine PHASE age entropy at least lambda_B(1-o(1))log N-C. There is no whole graph; this does not refute the conditional RBE graph gate or the target. No quantitative log(1/h) sharpness is claimed.

HCE computes the hybrid's complete copy-entropy balance; an actual additive calibration permits either current sign depending on copy amplitude. FRT proves that shrinking tiny conditioning channels cannot supply a fixed-width receiver. FIS gives exact full-row information/density-power jumps and spatial jump cancellation, but natural scale splitting leaves a nonsummable risk integral and a changing-covariance debt. FBC compares buffered bounded-speed forecasts to actual crossings with true preceding history tags; death/extra-event errors have no inverse-h after time averaging, but grazing, signed score and later dh/h remain unpaid.

LCG's smooth BASE-only calibration satisfies the exact linear age equations, ordinary moment scales and excellent coarse Gaussian entropy while its fine current grows like log(1/h). Its fixed-two-stream companion shows why that artificial phase representation exceeds the FPE source budget. This is not an actual-law counterexample; AEO is the separate actual-law phase result.

The numerical same-field control probe has a saved script, seven JSON outputs and report. Finite-gradient/adjoint/mass checks passed; optimized discretized controls increase TV relative to the additive baseline. The search is local and the changing grids also change cutoff, numerical diffusion and control space. No continuum estimate, fitted Holder exponent or target counterexample follows.

Earlier PCT/SCP, SRS/DFC/STS, TJM/CHT, CEF and STC corrections remain in the previous milestone summaries and their supporting files. None has been silently promoted to a larger scope.

## Exact remaining obligations

1. Favorably bound EWR's ORIGINAL-P covariance/refitting current. CST/NIB/HGT transfer complete currents, while HCE shows that transfer alone gives no favorable sign. FCW is a short-slab same-law work bound.
2. Alternatively prove structural overlap of the actual same-field original time-position laws, preserving the original future and true source/exit faces. A positive velocity fan above a segregated base is insufficient; CEF's additive entrance is extra.
3. For the conditional whole-graph route, pay the additive-constant receiving-log inequality using the actual phase/source/transport chronology. SAC's weak physical test, ACE's coarse endpoint and LCG's level decomposition do not pay its nonlinear posterior-gradient test. AEO excludes replacing this with an unrestricted phase age-entropy bound.
4. LAF's time-fidelity improvement does not remove its weighted-energy factor 1/eta or PAP's macroscopic pressure normalization. Pay those actual terms before choosing an arbitrarily small source age in a profile-work argument. Genuine T_POST-weighted deaths require their own estimate.
5. A complete argument must cover every fixed dimension, order and contrast, the target's bounded classical solution/source convention, structural constants and Euclidean norm. No extra graph, density, moment, factorization or positive-subcurrent hypothesis may be inserted.

NEXT_ACTION: Use CST's explicit original-law linear-age interface and LAF's exact fidelity/energy ledger to test a genuinely signed, source-sensitive current gain. In parallel isolate the singular versus absolutely continuous source-clock terms on the whole-graph critical set, and the true source-to-horizontal trace for the fixed broad channel. Keep the nonlinear coarea multiplier and all actual boundary terms explicit. Do not repeat an absolute short-slab sum.

## Sources, audits and publication

All current-window work is in research/2026-11-03-window/. SOURCE_INDEX.md records exact blob versions, model scope and independent audits. Important new root audits are root_audit_centered_age_fan_and_forecasts.md and root_audit_linear_age_fidelity_and_stable_entropy.md. ACE, AEO, GSF, CST, FAN, SAC, LCG, HCE, FRT, RLF and BRC have the separate receipts listed there. CHECKED records mathematical review, not formal verification.

PUBLICATION_STATE: first milestone pushed as 044732169070516b405a30c63df3125ca116ee0f, verified 08:30:10 UTC; second milestone pushed as 28f3938ed1bb0e9b2a5a9c0f4a980e0a58538e98, verified 09:20:34 UTC. The current remote main was re-read at 10:25:25 UTC and still equals that second commit; its complete base tree is 8a6f885f9a4e111dff1750ade47f70f805d53ada. Third-milestone research and these summary updates are LOCAL and awaiting the next expected-head non-force publication. The prior two publication receipts retain exact preservation checks. This is an ACTIVE checkpoint, not an end-of-window report. The fixed deadline remains 15:40:46 UTC; elapsed at the last publication preparation clock was 2h44m39s. Active computation duration is not separately measured.
