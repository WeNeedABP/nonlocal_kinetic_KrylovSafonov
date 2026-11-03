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

## Current mathematical state — fourth new-window milestone (active)

The unrestricted exact target remains UNRESOLVED. No complete proof or admissible target counterexample is claimed. The strongest inherited proper classes are now explicitly restored to README.md: near-local for every fixed contrast; all-order small contrast; all-order small measurable perturbations of an arbitrary deterministic time-dependent additive row; stationary one-active-position; XIH and ASC with their original coefficient restrictions. CRB recovered the complete small-contrast/reference proofs and audits; they are inherited, not new theorems of this window.

### New checked current and source interfaces

1. CST's actual seeded LINEAR age/current transfer is sharpened by STT, root_sharp_source_tail_current_transfer_criterion.md. For a genuine EVEN finite source Gamma dominated by the stable upper row, at each FIXED positive-copy EWR rectangle,
   
       r Gamma{|W|>r}->0
   
   is sufficient for W_age->lambda_B W, uniformly over the actual original rows. It is weaker than a finite first moment. In scalar dimension an actual additive full-stable law, also realizable from fixed smooth compact initial phase density, proves necessity for this universal transfer statement:
   
       c lambda_B A_eta/eta <=lambda_B W-W_age<=C lambda_B A_eta/eta,
       A_eta=E min(eta^2 S^2 |W|^2,1), S unit exponential.
   
   The relative L-infinity times L1 refitting estimate pays the remainder even for irregular tails and sigma<=1/2. Every time/copy face remains. Independent audit 66488afbc8ae99c5b030b97a0093564c10e70390 found no gap. The fixed-copy constants do not establish a favorable absolute sign.

2. SFE identifies the first signed defect for a genuine Student-tail source of order gamma with max(1,sigma)<gamma<min(2,1+sigma): eta^(1-gamma)(lambda_B W-W_age) tends to a nonnegative fractional-information integral, with an explicit copy-floor remainder. HSA extends the calculation to sigma<=gamma<min(2,1+sigma). Genuine Cauchy sources give a finite negative age-current anomaly for sigma<=1; gamma=sigma<1 gives divergence when the debit is positive. Both are actual-law calibrations, not target counterexamples. Separate communication audits and root's current-interface audit are saved.

3. WRC proves eta-uniform age-weighted TIME payments for the velocity bad flag and saturated uniform-ball receiver cap, using a DISJOINT residual receiver. Its exact original POST trace still costs

       2lambda_B E|Y_T|+2eta^(-1)E[N_B(T)|Y_T|].

   The inverse-age term is sharp for the stated actual marked-clock algebra, even with a one-event receiving cap. The diagnostic uses a history martingale, not a deterministic classical U. A genuinely profile-sensitive improvement remains open. Its direct classifier gate conflicts with CST's displayed small-age/copy diagonal; this is a limitation of that argument, not an impossibility theorem for all interfaces.

### New checked whole-graph work ledger

PCW and IRL concern the exact scalar bounded-jump FPE/FAT WHOLE-graph law in its OWN completed chart. They do not assert a graph for an arbitrary target law. At fixed h the time-AC source work is absolutely continuous with respect to the active time current. The only physical-time-singular source is a nonpositive reverse-entropy debit. Restoring the raw logarithmic weight and using APT/FTC gives h-scaled positive inactive work tending to zero for every nonnegative compact entropy vanishing at the cemeteries.

IRL identifies the entire inactive work as -L_reverse+P, with h|P|->0. High-side entropy tests have an exact nonpositive pair sign. The separately limiting L_reverse and P require the saved common-extension/cancellation convention when restricted by a normal subcurrent fraction; only total work is intrinsic. Their coupling has not been compared to the scalar RBE remainder with unit leading coefficient.

For LINEAR age the singular reverse debit is absent, so h-scaled TOTAL inactive work tends to zero. MBC's downward births are fully uncancelled in this population's own chart. OMB proves integrated physical time/position/threshold variation O(1) for linear-age positive normal cohorts of mass O(1/h), and O(log(1/h)) for the nonlinear population. It pays genuine distant exits using physical separation. A Borel graph can still change sides at vanishing physical displacement.

LCF proves the actual linear-age entropy CDF limit, with original source POSTmeasure and a uniform physical Holder modulus. BVC strengthens this to the bounded-BV velocity test ball when the source density is bounded. It reduces the SIGNED cumulative entropy-source clock and proves that h times entire-arc potential oscillation tends to zero uniformly even for h-dependent steep smooth steps of bounded height and total variation. Such step steepening therefore cannot provide a fixed activation displacement. Growing-variation or derivative/source traces remain unpaid. PCW, IRL, OMB, LCF and BVC have separate independent audits; root also reconstructed the relevant proofs and conventions.

### New actual graph-tube theorem

BGS, pairing_burgers_straightening_graph_tubes.md (a935b84da29d86a1e3d7c55344cef92f1fe33aad), proves in every dimension and every order that the ACTUAL predictable even full-stable law satisfies

    P(|V_T-g(X_T)|<=r) <= min{1,C(r delta^(-1/sigma))^beta},
    delta=min{T,[4(1+Lip(g))]^(-1)}.

A backward Burgers graph straightening and the correctly ordered matrix ODE A'=A Db turn V-b(t,X) into an even stable-comparable martingale transform; the exact conditional velocity PTC theorem then applies. No initial density, moment, deterministic state field or Markov premise is added. Independent communication and root audits reconstruct the proof.

Holder graphs of exponent 1/(1+sigma)<gamma<=1 have the positive tube exponent beta[gamma(1+sigma)-1]/(gamma sigma). Critical little-Holder graphs have zero exact graph mass. Corrected HPG (873354fc47879f636f852ff04d460d1189db5bbb) proves the same zero-mass conclusion for positive-mass restricted pieces, with explicit metric and concave-modulus extensions; gamma>1 is handled through bounded Lipschitz pieces. The prior HPG hash 850d6ca442a1beecdee25f1f1557db906d6a45ea omitted the upper metric range and is superseded. Independent HPG audit cd7f693a8b56d250436f9271bcca28c1f3ec0edc checks the corrected version.

SBG extends the graph argument to a lower stable floor only on small jumps, by adding an independent finite tail AFTER the exact graph straightening. Its Holder exponent range is corrected by communication_small_floor_graph_holder_scope.md. This preserves the original law on the no-added-tail event and does not replace the original kinetic future. Independent combined audit24ac6ea0a75ae8f2fcb5659db9c0fe6f941baaf3 found no gap with the required scope correction. Arbitrary Borel graph time occupation remains unproved. A natural-scale integrated posterior-risk consequence of BGS is actively being derived and is not yet a checked theorem in this checkpoint.

### Other verified interfaces and retained obstructions

CRB proves a small-power, all-fixed-contrast block contraction for TWO DIFFERENT deterministic additive reference rows, using a common compact density minorant and noncoadapted endpoint coupling. Its maximal-thinning comparison needs an explicit expected integrated discrepancy between the ACTUAL original row and a block-start-selected deterministic profile. No arbitrary measurable row is shown to satisfy that extra premise; a state-dependent reference evaluated on another history introduces a different, unpaid term. RRO and the root audit construct an actual rapidly oscillating velocity-dependent full row for which every block-start-selected additive reference retains a fixed discrepancy. Even adaptive sparse refreshes obey the paid bound c Delta_a(T-h)-(Lambda-lambda)h E[number of refreshes], h=N^(-sigma). The construction is covered by inherited XIH and is not a Holder counterexample.

The endpoint-tangency diagnostic independently reconstructs inherited OWC and explicitly credits it. TFC shows that even repeated diffuse even source births, wholegraph/Frostman geometry, and actual dominated two-cone descendants do not suffice without the kinetic characteristics: its routing corrections are predictable and nonmartingale. MRT makes those routing corrections martingale increments, and MFR adds uniform Frostman concentration of every normalized phase projection. Separate audits verify their stated construction; their predictable atomic corrections still violate the actual stable characteristics. Actual post-history projection concentration excludes their ultra-thin velocity tubes. Do not promote them to admissible full-row examples.

Earlier milestones remain supported by their exact notes and previous summary prefixes: PAP/FCW short-slab pressure/work; CGL/EGR and its sharp-order GSF obstruction; genuine source PREhistory entropy ACE/ACS; CST and LAF; RLF/BRC/LBF/FAN; NIB/HGT; SAC/LCG; FIS/FBC; actual fixed-initial phase concentration CSI/AEO. In particular AEO refutes unrestricted bounded fine PHASE age entropy, not the conditional whole-graph gate or Holder target. No supporting argument was deleted.

The earlier same-field TV computation is a finite periodic cutoff local search. A distinct completed numerical probe optimizes spatial decoding of CURRENT bounded circular velocity features over a positive time interval, subtracting unconditional velocity bias. Six saved runs cover sigma=0.5,1,1.5, two grids, terminal versus time-average objectives, and longer optimization. The finite adjoint central differences agree within 1.22e-13, mass errors are at most 2.23e-16, and the independent model audit found no implementation gap. At sigma=1 the 64x65 time-average objective rises from 0.3152 after 30 iterations to 0.4103 after 100: these are visibly unconverged local searches, not continuum or global-optimization certificates.

## Exact remaining obligations

1. Favorably bound EWR's ORIGINAL-P covariance/refitting current. Transfer, a signed relative defect, and small inactive work do not by themselves provide this sign.
2. Alternatively prove structural overlap of the actual same-field original time-position laws, retaining original futures and true source/exit faces.
3. In the conditional whole-graph route, pay the actual receiving-log/reverse-clock inequality with its leading coefficient, or an actual derivative/source trace preventing rapid birth activation. BVC rules out extracting the desired fixed displacement from bounded-BV compact potentials alone.
4. WRC and LAF keep different TIME and POST payments. Remove or bypass the actual inverse-age POST term through original classical-profile structure before claiming the fine-copy/current diagonal closes.
5. A time-averaged exclusion of arbitrary Borel velocity graphs is still open. JFG already refutes a fixed-terminal graph exclusion, and its own TGE continuation has absolutely continuous spacetime occupation. CRR's dual-density rank renormalization and QHI's Hilbert normal-force closure retain their additional unpaid premises.
6. The final argument must cover every fixed dimension, order and contrast and the target's classical/source/domain conventions. No density, graph, reference, moment or conditioning premise may be inserted.

NEXT_ACTION: Finish and independently audit BGS's natural-scale integrated posterior covariance consequence, and the genuine constant-rate reset-source current calculation. Test a concrete original-profile or source-sensitive estimate of WRC's remaining POST term and EWR's signed current. In parallel pursue a true derivative/source or mass-coordinate estimate for the whole-graph activation gate, checking the actual diffuse time-AC stable characteristics rather than geometric fertility alone. Use the time-averaged decoding probe only to guide the investigation. Continue through the fixed deadline unless the complete candidate is audited earlier or a real execution boundary intervenes.

## Sources, audits and publication

All current-window work is in research/2026-11-03-window/. Its SOURCE_INDEX.md records exact blob versions, model scope and independent audits. Important new root audits are root_audit_centered_age_fan_and_forecasts.md and root_audit_linear_age_fidelity_and_stable_entropy.md. ACE, AEO, GSF, CST, FAN, SAC, LCG, HCE, FRT, RLF and BRC have the separate receipts listed there. CHECKED records mathematical review, not formal verification.

PUBLICATION_STATE: first milestone pushed as 044732169070516b405a30c63df3125ca116ee0f, verified 08:30:10 UTC; second milestone pushed as 28f3938ed1bb0e9b2a5a9c0f4a980e0a58538e98, verified 09:20:34 UTC. The current remote main was re-read at 10:25:25 UTC and still equals that second commit; its complete base tree is 8a6f885f9a4e111dff1750ade47f70f805d53ada. The third milestone is COMMITTED AND PUSHED as 78ee9cec93161f6aec4a33a12a42bb0f5d43ef2c, verified 10:31:50 UTC (elapsed 2h51m04s). Parent 28f3938ed1bb0e9b2a5a9c0f4a980e0a58538e98; complete tree f569edb5072e8c57fbda74686fde00f7df78d794. All 45 changed blobs matched their frozen local hashes, and 4554 unrelated previous non-tree entries were preserved exactly. The recursive tree has 4631 entries and is not truncated. Ref update used the exact expected parent with force=false and was separately re-read. This publication receipt/checkpoint update and subsequent research are pending milestone four, now being prepared. The prior two publication receipts retain exact preservation checks. This is an ACTIVE checkpoint, not an end-of-window report. The fixed deadline remains 15:40:46 UTC; the current preparation clock is 11:52:27 UTC, elapsed 4h11m41s. Active computation duration is not separately measured.
