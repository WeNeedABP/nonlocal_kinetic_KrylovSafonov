# Nonlocal kinetic Krylov–Safonov research

**Goal:** prove or refute uniform interior Hölder continuity for the kinetic Kolmogorov equation with arbitrary measurable, increment-even, stable-comparable diffusion in nondivergence form.

**Current mathematical status: UNRESOLVED.** The repository records restricted results, reviewed auxiliary arguments, conditional reductions, and obstructions to particular methods. It contains no complete proof of the unrestricted target and no fixed-parameter classical counterexample defeating every positive exponent.

**Research recovered through `b84ef4c` on 6 November 2026.** Seven original commits from `research/2026-11-05-native-overlap` are incorporated alongside the organized main tree. They add **97 research files** and a **24-file historical catalog**. The known tip is a mid-window milestone: further commits may have existed. [Recovery scope and exact commit list](docs/research/recovery-2026-11-06/README.md).

## Start here

| Question | Read |
|---|---|
| What is the exact problem, including its quantifiers? | [Target and scope](docs/research/TARGET.md), with the verbatim [original statement](launch_message.txt) |
| Where should a research AI resume? | [SUMMARY.md](SUMMARY.md) → [checkpoint.md](checkpoint.md) → [current state](docs/research/CURRENT_STATE.md) |
| What has been established, under which assumptions? | [Results by scope](docs/research/RESULTS.md) and [exact source/audit records](docs/research/claims.json) |
| What approaches were tried, and why did they stop? | [Approach ledger](docs/research/APPROACHES.md) |
| What exact steps remain? | [Open obligations and acceptance criteria](docs/research/OPEN_PROBLEMS.md) |
| Where is a proof, audit, experiment, or old checkpoint? | [Recovery catalog](docs/research/catalog-2026-11-06-recovered/README.md) and [chronological map](docs/research/TIMELINE.md) |
| Which deleted-branch commits were recovered? | [Recovery report](docs/research/recovery-2026-11-06/README.md), [commit metadata](docs/research/recovery-2026-11-06/commits.json), and [exact changed-file manifest](docs/research/recovery-2026-11-06/files.jsonl) |
| How should new work be recorded? | [AI instructions](AGENTS.md), [organization and maintenance](docs/research/ORGANIZATION.md), [research procedure](mathematical_research_goal.md) |
| What was preserved, and what gaps remain? | [Provenance](docs/research/PROVENANCE.md) and [recovery boundaries](docs/research/recovery-2026-11-06/README.md#recovery-boundary) |

## Active continuation — 8 November 2026

The fixed eight-hour window runs from **2026-11-08 22:06:28 UTC to 2026-11-09 06:06:28 UTC**. [Current overview](research/2026-11-08-endpoint-communication/README.md), [50 exact source/review records](research/2026-11-08-endpoint-communication/SOURCE_INDEX.md), [checkpoint](checkpoint.md), [publication receipts](research/2026-11-08-endpoint-communication/publication_receipts.md). The first three milestones through `b75bed2` are published; further preparation is recorded separately.

**The unrestricted target remains open.** CAP constructs actual source-cohort populations with a positive ordinary floor, finite source clock and a paid comparison of complete signed spatial currents. SSR realizes the finite segment tensor as true marked original jump receivers; SLC pays its positive logarithmic source cost; DRS pays all deterministic dyadic population changes by a summable series. RIC/LCV isolate the remaining signed copied coefficient covariance after the raw common-field terms are paid. GSB supplies a revealed-bin birth-current bound with its label cost retained, but positive-age propagation is still missing.

CCA gives original-source annular budgets on one common actual core law. SGC closes overlap for rows `k(t,x-(t+c)v,w)` uniformly in the real covariance origin, using the inherited NDF/LTF theorem. This remains an additional coefficient class. JSC and LSR exclude, respectively, a generic coefficient-potential telescope and automatic persistence of birth scores. SCC/TAS still exclude absolute fan-curvature payment while PSC/SAO show actual overlap for that same calibration. All historical scopes and the exact target are preserved.

## Latest recovered frontier

The inherited FLR/LPB/CFE/FCE route still requires **source-controlled overlap of genuine finite-height contact projections**. The recovered work advances the concrete interfaces:

- **Scalar outward fan (SOF):** the actual ordered scalar family has a common positive-probability range event. Absolute continuity of its limiting endpoint map, or a replacement criterion giving both target coverage and null-image control, remains open.
- **Native common-profile ledger (NUP/NTR/NEL):** positive height, curvature, center, color and flight costs have a simultaneous exponential bound. That bound does not supply the missing endpoint regularity, event probability, or an unweighted switch count.
- **Actual-law source cohorts:** QOC has age-uniform own-phase fidelity, while its spatial decoder transfer retains an inverse-age cost and is available at fixed positive age. QBT separately bounds ballistic observables with unresolved source/noise costs. Communication between the same actual cohorts remains unpaid; the short-age QPS/QPE comparison cannot be combined with fixed-age fidelity without a compatible ledger.
- **Signed Gibbs geometry (GCF/GLC):** the complete drift and signed height-level contribution must remain in the balance.

Read [CURRENT_STATE.md](docs/research/CURRENT_STATE.md) for source/audit links and [OPEN_PROBLEMS.md](docs/research/OPEN_PROBLEMS.md) for acceptance criteria. The 48 recovered notes have 43 preserved audit files; these are scoped written reviews, not formal verification or a proof of the whole target.

## Repository layout

| Location | Contents |
|---|---|
| Root entry files | This guide, AI instructions, current summary/checkpoint, the exact launch statement, and the research procedure. |
| [Recovered native-overlap window](research/2026-11-05-native-overlap/README.md) | All 97 original files, including 48 notes, 43 audits, exact target and historical window navigation. Its original active-window wording is frozen evidence. |
| [Research](research/README.md) | All dated research windows and the legacy notes/checkpoints/session records. |
| [Experiments](experiments/README.md) | Existing numerical code, inputs, outputs, figures, solver artifacts, archive parts and recovery records. |
| [Research map](docs/research/README.md) | Maintained target, current state, results, approaches, open obligations and chronology. |
| [Physical migration](docs/research/migration-2026-11-05/README.md) | Frozen original-to-preserved map for all 5,267 pre-cleanup files. |
| [Recovery provenance](docs/research/recovery-2026-11-06/README.md) | Commit graph, recovered delta, exact prior navigation versions and complete preservation checks. |

Folder names express provenance and artifact function. They do not certify a proof or decide an attempt's validity.

## Find and verify existing work

From a normal checkout, with Python 3.10 or later:

~~~bash
python tools/research_index.py search "source cohort" --catalog docs/research/catalog-2026-11-06-recovered
python tools/research_index.py search "fan" --catalog docs/research/catalog-2026-11-06-recovered --collection 2026-11-05-native-overlap
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-06-recovered
python tools/research_index.py verify
python tools/repository_layout.py verify
python tools/verify_recovery.py
python tools/repository_layout.py locate small_contrast_holder.md
~~~

The new catalog inventories the integrated recovery payload. The older [5,229-source catalog](docs/research/catalog/README.md) and [milestone-two catalog](docs/research/catalog-2026-11-05-milestone2/README.md) remain frozen historical snapshots. The tool's default catalog remains the original preservation baseline; select the new catalog explicitly for the recovered frontier. Matching hashes establish version agreement, not mathematical truth.

## Preservation

All **5,300 files from organized main** and all **5,388 files at the recovered tip** have exact preserved versions in the combined tree. The recovered research and its historical catalog retain their original paths and blobs. The five branch navigation originals and every edited main navigation/tool file are separately archived; their [version map](docs/research/recovery-2026-11-06/preservation.json) supplements the frozen physical migration.

Historical links keep their original context. Maintained navigation uses the organized locations; `repository_layout.py locate` resolves historical paths, and its original-layout export recreates the pre-cleanup layout as ordinary copies. No original commit is rewritten.

The numerical archive still has its documented pre-existing gap: **143 of 167 parts** are present. The recovery preserves those parts and the [original status record](research/legacy-root/session-records/numeric_archive_upload_status_20261027a.md). It does not regenerate experiments or reconstruct missing uploads.
