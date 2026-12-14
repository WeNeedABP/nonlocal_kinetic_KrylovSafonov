"""One-time first-milestone navigation update; not a mathematical computation.

Run only while preparing this exact milestone. Later checkpoints supersede
its prose. The complete authoritative marked target is copied byte-for-byte.
"""
from pathlib import Path
import hashlib
import json
import sys

R = Path(__file__).resolve().parents[3]
W = R / 'research/2026-11-24-two-slot-reserve'

def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)

def sha(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()

overview = '''# Nonlocal kinetic Krylov–Safonov research

**OPEN_TARGET; ACTIVE_RESEARCH — 24 November 2026.**
The target is a uniform positive Euclidean interior Hölder estimate for
bounded classical solutions with arbitrary measurable, increment-even,
stable-comparable kernels. Its complete authoritative statement is
[TARGET.md](docs/research/TARGET.md), from [launch_message.txt](launch_message.txt).
The exact marked text remains in [checkpoint.md](checkpoint.md).

Fixed new window: **24 November 16:03:01 UTC to 25 November 02:03:01 UTC**.
Task branch: `research/2026-11-24-two-slot-reserve`, from saved head `283c0619`.

## Research map

- [Current frontier](docs/research/CURRENT_STATE.md), [open obligations](docs/research/OPEN_PROBLEMS.md)
  and [approaches](docs/research/APPROACHES.md).
- [Current proofs and version-specific audits](research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).
- [Previous investigation](research/2026-11-23-selected-repair/SOURCE_INDEX.md)
  and [complete summary index](SUMMARY.md).

## Strongest supported state

The inherited target theorems cover small stable order, orders sufficiently
near two, small contrast and specified structured classes, with their
original restrictions. No target parameter range has been enlarged here.

New checked auxiliary results give an exact finite-shift receiving square
(FIR38), a conditional-score Hessian decomposition (SVH38), and a paid
regularized gray completion (GEL38). NPS38 now excludes the broad
equal-power static reserve even for exact square partition, small native
gray mass, two large cohorts and a positive gap. It is not a native-history
or classical-PDE counterexample.

MSB38 and MGC38 pay the added gray covariance copy at power `pk`, while
the original colors retain power `p`. Their independent written reviews
found no gap in those scopes. FMF38 explains the disappearance of the old
gray Fisher obstruction for fixed separated finite sources. The remaining
mixed original-color current is unproved; MPP38 narrows the possible
parameter range, and MQC38 identifies a real complementary receiving
credit in the exact two-source family.

## Bottleneck and next action

Prove or disprove the remaining mixed-power current inequality, retaining
rough-row covariance, the unspent receiving terms and the original source
constraints on one actual native history. A weighted-carrier formulation
is also being examined; its carrier cross term must be paid explicitly.
Static parameter compatibility is not a current estimate or a target proof.

Historical research and all preceding navigation versions are preserved.
'''
write(R/'README.md', overview)

state = '''# Research frontier — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** Fixed deadline: 25 November 02:03:01 UTC.
Base head: `283c0619b5784d87797c70af86496948dce2b792`.
The authoritative target and all inherited theorem restrictions are unchanged.

## Checked positive results

FIR38 retains a finite-shift incoming response square after a declared
native-energy allocation. SVH38 identifies the exact local Hessian as
conditional-score variance plus a response-weighted mean score. GEL38
pays a regularized gray feature's native energy, material term and endpoint
error, keeping the original two source constraints on a new actual law.
SFR38 exactly eliminates a square-partitioned receiver and retains its
radial cost. Their scoped version-specific reviews found no gap.

MSB38 sharpens the inherited reverse-Holder reserve by using the mass/log
Gaussian moment bound for the weighted BASE posterior. MGC38 assigns
power p to original colors and power eta=pk to gray, with the same Moreau
penalty k and common Gaussian observer. A declared constant gray relaxed
floor pays the ENTIRE gray covariance copy once. It leaves gray receiving
Bregman and quadratic squares unspent, as well as the signed remainder
of the rough-row relaxed current. Both proofs have independent reviews.

With k=p^(-a), H=p^(-b), 0<a<1/2 and a<b<1-beta+a beta,
beta=sigma/2, the proved gray-copy error is O(pk^2 log^2(1/p)),
while energy/material/endpoints have vanishing k/H logarithmic costs.
These are conditional accounting results; no remaining current premise
has been proved. FMF38 gives an independent finite-mixture bound showing
fixed separated pk-gray sources have exponentially small Fisher in k.

## Checked method obstructions and parameter warning

SGP38 excludes the old broad static two-slot reserve with small gray mass.
NPC38 and FAP38 give the complete positive-complement estimate and a
fixed-angle Gaussian obstruction. NPS38 version 2 assembles the full
stable obstruction for every sigma in (0,2), including positive gray
regularization, exact square partition, two large native cohorts and a
positive original-color gap. Its original gray mass is delta^2/k after
the correct native/gray relabeling. The former favorable gray-defect
scaling was too small for this equal-power configuration and is withdrawn.

MPP38 tests the DIFFERENT mixed-power remainder after the gray floor has
been allocated. An original low-height bad block excludes a Cp-only
static original-Fisher reserve in part of the parameter range. To avoid
that specific family, take b>=1-beta+a(2beta-1), still below the QPW upper
endpoint 1-beta+a beta. This is not sufficient for a theorem. MQC38
proves a genuine complementary credit of order k delta^4 in that family.

All counterexamples are static finite-prior examples. Original temporal
birth/source constraints and fixed native geometric stage order remain
unrealized. No classical PDE counterexample or new Hölder sector is claimed.

## Exact remaining work

Prove the remaining mixed physical current against original-color Fisher,
including the signed rough-row covariance and genuine receiving tails.
One possible defect scale is p^beta k^(2beta-1) kappa^sigma G, which has
a payable k^(beta-1)G/(T-t) clock. This is ONLY a heuristic for the remaining
original-color current after gray copy has been separately paid; it is
false as a blanket replacement for the equal-power total-Fisher estimate.

The weighted-carrier alternative has an exact insertion influence and
nonnegative material multiplier after baseline subtraction. Its receiving
weighted current introduces an unpaid carrier cross. The carrier is not
a substitute physical law. The original actual-law/limiting/endpoint
interfaces must be checked for either route before a full assembly.

[Exact source and audit index](../../research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).
[Target](TARGET.md). [Prior frontier](integration-2026-11-23/RESEARCH_FRONTIER.md).
[Exact preceding navigation](archive/2026-11-24-before-reserve/).
'''
write(R/'docs/research/CURRENT_STATE.md', state)
write(R/'docs/research/OPEN_PROBLEMS.md', '''# Open obligations — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** Fixed deadline: 25 November 02:03:01 UTC.

1. Prove or refute the remaining mixed-power physical current against only
   ORIGINAL-color Fisher after the declared gray floor has paid gray copy.
   Keep all unspent receiving credits, signed rough-row covariance and tails.
2. Test the proposed native-gray defect scale on general priors and all
   source/receiver amplitude configurations, beyond the two-source model.
   MPP38 rules out part of the Cp-only parameter range; avoiding it is not a proof.
3. In the weighted-carrier alternative, pay its exact carrier cross and check
   source feasibility, endpoint comparisons and physical-law identity.
4. Any surviving criterion must be assembled on the actual native history,
   with genuine stage order, exits, entropy costs and exactly one copy term.
   A full candidate then needs a target-level audit of every quantifier.

[Current index](../../research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).
[Full preceding obligations](archive/2026-11-24-before-reserve/docs/research/OPEN_PROBLEMS.md).
''')
write(R/'docs/research/APPROACHES.md', '''# Approaches and excluded shortcuts — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.**

Retain the saved QSE/QSL variational framework. FIR38 and SVH38 give exact
finite-shift and local response identities, but no uniform pk local metric.
The broad equal-power static reserve is now excluded by NPS38 even after
gray completion and positive regularization. Its native/gray relabeling
invalidates the earlier favorable total-Fisher gray correction.

The active mixed-power repair gives gray exponent pk and original colors
exponent p. MSB38/MGC38 pay the gray copy from a declared constant floor;
the remaining original-color current is open. FMF38 calibrates the changed
gray Fisher, MPP38 constrains static parameter choices, and MQC38 identifies
a true complementary receiving credit in a finite model. No general
estimate follows from these model calculations.

A second active formulation weights the carrier by v0^2+v1^2 and uses
one-hot tags. Its material sign improves after subtracting carrier mass,
but its receiving-weight/source-weight cross must be estimated on the
original physical law. This is not an authorization to replace that law.

Do not drop rough-row covariance, allocate one copy twice, infer Fisher
from mass alone, replace true far receivers, or turn a static obstruction
into a classical PDE refutation. All inherited failed routes remain
documented in [the previous approaches](archive/2026-11-24-before-reserve/docs/research/APPROACHES.md).
''')

old = (R/'checkpoint.md').read_text()
exact = old[old.index('## Complete authoritative target — verbatim'):]
checkpoint = '''# Research checkpoint — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** Authorized new ten-hour window.

## Fixed execution window and repository

Observed start: 2026-11-24 16:03:01 UTC (17:03:01 Europe/Zurich).
Fixed deadline: 2026-11-25 02:03:01 UTC (03:03:01 Europe/Zurich).
PROJECT_WINDOW_BUDGET=10 hours controls over the four-hour template text.
Keep this deadline fixed across resumptions. Context compaction is not a boundary.
Repository: lukasniebel/nonlocal_kinetic_KrylovSafonov.
Saved source branch: research/2026-11-23-selected-repair.
Immutable base: 283c0619b5784d87797c70af86496948dce2b792.
Base tree: 9b0e5ea0406963abd868560a4610f5846e4e3f40.
Task branch: research/2026-11-24-two-slot-reserve, created at the base.
First research milestone is being checked for non-force publication.
Direct clone has no credentials; the GitHub connector supplies exact reads/writes.
The sparse API checkout preserves all 11,914 base file identities and
hash-checks materialized historical blobs. Missing historical blobs are
intentional, not deleted. No pre-existing local changes were present.
Local root: /workspace/scratch/1506fb0c9d15/nonlocal_kinetic_KrylovSafonov.
Ordinary task-owned commits/pushes are authorized. No merge or force update.

## Target identity and strongest established target results

Authoritative launch_message.txt blob: 524f80602f92cc3a7529e4dff5a6d3a849de0c50.
Readable docs/research/TARGET.md blob: 7cec0ec9965a2ec783f4c80b2af915ee29632f24.
The COMPLETE exact marked statement is retained below.
Proof must establish a positive Euclidean exponent for every admissible
kernel/solution at each fixed (d,s,lambda,Lambda). Refutation must defeat
every positive exponent at one fixed tuple. Increment evenness is not
source-receiver symmetry; actual classical solutions and full tails remain.

The inherited small-order, near-local, small-contrast and structured
results retain their original hypotheses. No target range is enlarged.

## New mathematical state

FIR38, SVH38, GEL38 and SFR38 provide checked exact response, entropy and
receiver identities. SGP38/NPC38/FAP38/NPS38 now exclude broad equal-power
static current estimates. NPS38 includes exact square partition, positive
gray regularization, small ORIGINAL gray mass, two native cohorts and a
positive original gap. Its original gray mass is delta^2/k after relabeling.
The earlier favorable TOTAL-Fisher gray correction is withdrawn.

MSB38 and MGC38 are independently reviewed auxiliary results: use power p
for original colors and eta=pk for gray. A declared constant gray relaxed
floor pays gray copy exactly once. All gray receiving Bregman/square terms
remain available, while the remaining rough-row relaxed term is signed.
The gray error is O(pk^2 log^2(1/p)) for k=p^(-a), 0<a<1/2; native
material/energy/endpoints vanish when H=p^(-b), a<b<1-beta+a beta.
The remaining mixed ORIGINAL-color current has not been established.

FMF38, independently reviewed, bounds Fisher for finite Gaussian mixtures
and makes pk-gray Fisher exponentially small in k for fixed separated
sources. It is not uniform under arbitrary atomic approximation.
MPP38 supplies a further static original-color obstruction in part of the
parameter region; avoiding it requires b>=1-beta+a(2beta-1) in that family.
MQC38 supplies a real complementary k delta^4 receiving credit there.
Neither calibrating fact proves a general current inequality.

The candidate correction p^beta k^(2beta-1) kappa^sigma G has a payable
k^(beta-1)G/(T-t) clock ONLY as a proposed remaining-original-color bound
after gray copy is paid; it is unproved. A weighted-carrier one-hot Moreau
alternative has favorable material sign but an unpaid carrier cross.

All static counterexamples leave the original native temporal history,
source birth and geometric stage order unrealized. They do not refute
the original Hölder target. Written NO_GAP_FOUND reviews are scoped
reconstructions, not formal verification or complete target audits.

## Next executable research actions

1. Derive a general finite-shift mixed-current bound using the unspent
   complementary receiving square; test all amplitude/gray configurations.
2. Audit the parameter obstruction and the exact complementary credit.
3. Derive and test the weighted-carrier cross estimate with the physical
   law and true source constraints retained.
4. Assemble a surviving estimate on one actual history before claiming
   any new target theorem. Preserve exact sources and scoped audits.

Root owns navigation, preservation and publication. Three collaborators
work on finite-shift reserve, current transfer and adversarial examples.
Current source index: research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md.
Previous source index: research/2026-11-23-selected-repair/SOURCE_INDEX.md.

'''+exact
write(R/'checkpoint.md', checkpoint)
write(W/'checkpoint.md', checkpoint)
write(W/'README.md', '''# Finite-shift reserves and the mixed-power repair

This is the new authorized 24 November 2026 continuation from `283c0619`.
The fixed deadline is 25 November 02:03:01 UTC. The target remains OPEN.

Read the root [overview](../../README.md), [checkpoint](checkpoint.md) and
[exact source index](SOURCE_INDEX.md). Notes contain proofs and static
method obstructions; audits record their exact reviewed blobs. Code/data
contain reproducible diagnostics, which are not proof certificates.

Equal-power square completion is obstructed even with small original gray
mass. The active mixed-power objective pays the added gray copy at power pk,
leaving an unproved original-color current estimate. A weighted-carrier
alternative exposes an explicit unpaid carrier cross. No new target
regularity range or PDE counterexample is claimed.

The two navigation-preparation scripts are one-time milestone records;
do not rerun them after a later checkpoint supersedes their prose.
''')

entries=[]
for p in sorted(W.rglob('*.md')):
    if p.name=='SOURCE_INDEX.md' or 'versions' in p.parts:
        continue
    text=p.read_text()
    title=next((x.lstrip('# ').strip() for x in text.splitlines() if x.startswith('#')),p.stem)
    entries.append(f'FILE: {p.relative_to(R).as_posix()}\nSOURCE_HASH: {sha(p.read_bytes())}\nSUMMARY: {title}.\nDEPENDENCIES_AND_OPEN_OBLIGATIONS: Exact source hypotheses and version-specific audits govern; static examples do not realize native histories; unrestricted target OPEN.\n')
index='# Exact source and review index — 24 November 2026\n\n**OPEN_TARGET; ACTIVE_RESEARCH.** Fixed deadline: 25 November 02:03:01 UTC.\n\n'+'\n'.join(entries)
write(W/'SOURCE_INDEX.md',index)
old_summary=(R/'docs/research/archive/2026-11-24-before-reserve/SUMMARY.md').read_text()
for old_path in ['README.md','checkpoint.md','docs/research/APPROACHES.md',
                 'docs/research/CURRENT_STATE.md','docs/research/OPEN_PROBLEMS.md']:
    old_summary=old_summary.replace('FILE: '+old_path+'\n',
        'FILE: docs/research/archive/2026-11-24-before-reserve/'+old_path+'\n')
write(R/'SUMMARY.md', '''# Research summary — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** Fixed window: 24 November 16:03:01 UTC
to 25 November 02:03:01 UTC. Read [README](README.md),
[checkpoint](checkpoint.md) and the [current index](research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).

The broad equal-power static reserve is now obstructed even after native
gray completion. MSB38/MGC38 pay gray copy with a different power, leaving
the mixed original-color current open. FMF38, MPP38 and MQC38 calibrate
that remaining question without proving the target. Historical ACTIVE
text below records earlier windows and does not authorize new work.

## Current new research files

'''+ '\n'.join(entries)+'\n## Preceding summary with superseded navigation entries redirected to exact archives\n\n'+old_summary)

exclude=R/'.git/info/exclude'
ex=exclude.read_text()
for line in ['.verification-sources/', '.research-candidate-tree.json', '.publication-payload.json', '**/__pycache__/']:
    if line not in ex.splitlines(): ex+=line+'\n'
exclude.write_text(ex)
print(json.dumps({'indexed_markdown_files':len(entries),'exact_target_retained':True}))
