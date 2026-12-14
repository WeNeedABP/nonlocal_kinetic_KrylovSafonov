from pathlib import Path
import json, hashlib, subprocess
R=Path(__file__).resolve().parents[3]
W=R/'research/2026-11-24-two-slot-reserve'
BASE='283c0619b5784d87797c70af86496948dce2b792'
def sha(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def write(p,s): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(s)
inv=json.loads((R/'.research-base-tree.json').read_text())
by={e['path']:e for e in inv['tree'] if e['type']=='blob'}
nav=['README.md','SUMMARY.md','checkpoint.md','docs/research/CURRENT_STATE.md','docs/research/OPEN_PROBLEMS.md','docs/research/APPROACHES.md','tools/repository_layout.py']
archives=[]
for p in nav:
    src=R/p; dst=R/'docs/research/archive/2026-11-24-before-reserve'/p
    if not dst.exists():
        b=src.read_bytes(); assert sha(b)==by[p]['sha'],(p,sha(b),by[p]['sha'])
        dst.parent.mkdir(parents=True,exist_ok=True); dst.write_bytes(b)
    assert sha(dst.read_bytes())==by[p]['sha']
    e=by[p]
    archives.append(dict(original_path=p,preserved_path=dst.relative_to(R).as_posix(),source_commit=BASE,
      git_blob_sha=e['sha'],mode=e['mode'],object_type=e['type'],size_bytes=e['size'],
      reason='Exact preceding published version before the 24 November window'))
write(W/'provenance/preservation.json',json.dumps(dict(schema_version=1,repository='lukasniebel/nonlocal_kinetic_KrylovSafonov',date='2026-11-24',archives=archives),indent=2)+'\n')
layout=R/'tools/repository_layout.py'; text=layout.read_text()
needle='    Path("research/2026-11-23-selected-repair/provenance/preservation.json"),\n'
line='    Path("research/2026-11-24-two-slot-reserve/provenance/preservation.json"),\n'
if line not in text: assert needle in text; write(layout,text.replace(needle,needle+line))
state="""# Research frontier — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** New fixed window: 24 November 16:03:01 UTC
through 25 November 02:03:01 UTC. Latest saved base: 283c0619, on the
23 November selected-repair branch. The exact target is unchanged.

## Supported results

FIR38 proves a finite-shift incoming response square after a declared native
energy allocation, retaining the true receivers and signed rough-row covariance.
SVH38 gives the exact local Hessian as full conditional-score variance plus a
response-weighted conditional-mean Fisher term. Both have scoped independent
written reviews finding no gap.

SGP38 is a checked static obstruction to the old broad two-slot reserve,
even with two large cohorts, small gray mass and a positive gap. It does not
construct an original native history or a PDE counterexample.

GEL38 supplies a regularized gray coordinate on the original native history.
It completes a square partition, pays energy and material by
O(k log(1/epsilon)/H), and pays the additional fine endpoint by
O(k/H+k epsilon). Its scoped review found no gap. The new selector retains
the original two source constraints and is a new law.

## Current bottleneck

An exact square partition does not yet prove a complete enhanced reserve.
The active countertest uses near-parallel feature vectors at two sources:
(delta,sqrt(1-delta^2)) and (0,1), with rare mass 1/k.
The small component has Fisher of order delta^2/p; the complement may have
only O(delta^2+k delta^4) complete current. Exact proof and audit are underway.

A potentially closable revised estimate would allow a native-gray correction
p^(sigma/2) k^(sigma-1) kappa^sigma G. Under the proposed observer this
has clock k^(sigma/2-1)G/(T-t), whose known native budget would vanish
after integration. This is a scaling opportunity, NOT a proved current bound.

Keep the same actual history, original material/source terms, receiving tails,
and one covariance copy. Static obstructions do not automatically apply to
native histories. No original-target regularity sector is enlarged.

Exact new versions: [source index](../../research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).
Original target: [TARGET.md](TARGET.md).
Inherited frontier: [23 November integration](integration-2026-11-23/RESEARCH_FRONTIER.md).
All preceding navigation is byte-exact in
[the pre-run archive](archive/2026-11-24-before-reserve/).
"""
write(R/'docs/research/CURRENT_STATE.md',state)
write(R/'docs/research/OPEN_PROBLEMS.md',"""# Open obligations — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** Deadline: 25 November 02:03:01 UTC.

1. Finish and audit the near-parallel exact-partition obstruction with every
   true receiver and stable tail, separating static and native scopes.
2. Prove or sharply delimit a revised complete current estimate with a
   genuinely payable amplitude-dependent gray correction.
3. Retain original source feasibility, the full material current, all native
   energy coefficients and one literal covariance copy. A transported-row
   proof still owes its raw shadow price; a direct complete-current proof
   can bypass that transfer.
4. If a complete current criterion is established, assemble and audit its
   full implication for the original exact target before claiming resolution.

[Current source index](../../research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).
[Full prior obligations](archive/2026-11-24-before-reserve/docs/research/OPEN_PROBLEMS.md).
""")
write(R/'docs/research/APPROACHES.md',"""# Active approach and excluded shortcuts — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.**

The saved QSE/QSL quadratic-envelope route is retained. FIR38 extracts an
actual finite-shift receiving resource. SVH38 identifies the exact local
conditional-score obstruction. SGP38 excludes the old general-static
two-slot estimate even with small gray mass.

GEL38 fills gray with a regularized coordinate and pays its actual energy,
material current and endpoints. It uses a new objective/law with the same
original source constraints. A local Hessian upgrade is insufficient;
the full finite-shift comparison is the remaining analytic question.

The new near-parallel rare-feature test challenges a universal square-
partition estimate. The proposed revised gray correction is only a
parameter-compatible scale, not a proved inequality.
Do not infer Fisher control from unweighted mass or bounded material price.

[Current source index](../../research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).
[Exact previous approaches](archive/2026-11-24-before-reserve/docs/research/APPROACHES.md).
""")
write(R/'README.md',"""# Nonlocal kinetic Krylov–Safonov research

**OPEN_TARGET; ACTIVE_RESEARCH — 24 November 2026.**
The problem asks for a uniform positive Euclidean interior Hölder estimate
for bounded classical solutions with arbitrary measurable, increment-even,
stable-comparable kernels. The complete authoritative statement is
[TARGET.md](docs/research/TARGET.md), from [launch_message.txt](launch_message.txt);
its exact marked text remains in [checkpoint.md](checkpoint.md).

The new window is **24 November 16:03:01 UTC to 25 November 02:03:01 UTC**.
Task branch: research/2026-11-24-two-slot-reserve, from saved head 283c0619.

## Research map

- [Current frontier](docs/research/CURRENT_STATE.md), [open obligations](docs/research/OPEN_PROBLEMS.md),
  and [approaches](docs/research/APPROACHES.md).
- [Current exact proof/audit index](research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).
- [Saved investigation](research/2026-11-23-selected-repair/SOURCE_INDEX.md)
  and [summary index](SUMMARY.md).

## Strongest supported state

The inherited exact-target results cover small stable order, orders
sufficiently near two, small contrast and recorded structured classes,
with their original restrictions. The unrestricted target remains open.

This window proves a finite-shift receiving-square bound (FIR38), an exact
local Fisher decomposition (SVH38), and a paid entropy construction filling
the gray feature (GEL38). Their scoped written audits found no gap.
SGP38 excludes the old broad static two-slot reserve even with vanishing
gray mass and a positive gap. It is not a native-history counterexample.

## Bottleneck and next action

The required estimate concerns the complete finite-shift current on one
actual native law. A near-parallel rare-feature family is now testing
whether exact square partition suffices. A revised amplitude-dependent
gray correction has compatible parameter arithmetic, but its current
inequality remains unproved.

Historical proofs and every previous navigation version are preserved.
No new regularity sector or complete resolution is claimed.
""")
cp=(W/'checkpoint.md').read_text()
cp=cp.replace('Task branch intended: research/2026-11-24-two-slot-reserve; not yet published.',
'Task branch: research/2026-11-24-two-slot-reserve; created at the base.\nThe first task-owned research milestone is being prepared.')
insert="""## New results and current direction

FIR38 and SVH38 have independent-author reviews finding no gap in their
auxiliary scope. SGP38 is a checked static obstruction to the old broad
two-slot reserve, even under small gray mass and a positive gap. It does
not construct a native history or refute the original PDE target.
GEL38 pays a regularized gray feature by entropy and supplies a new
three-feature actual-law/source/endpoint interface.

The current executable test is a near-parallel exact-partition family,
with rare mass 1/k and features (delta,sqrt(1-delta^2)) versus (0,1).
The small component has Fisher delta^2/p, while the complement appears
to have complete current only delta^2+k delta^4. Exact notes and
numerical diagnostics are being reviewed.

The next potential repair is a current bound with gray correction
p^(sigma/2) k^(sigma-1) kappa^sigma G. It would have a payable native
clock k^(sigma/2-1)G/(T-t), but no such bound is established.
Current exact source/review index:
research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md.

The exact sparse API checkout retains all 11,914 base-file identities.
Downloaded historical blobs are hash checked; omitted blobs are intentional.
No completed original-target parameter sector is enlarged.

"""
if '## New results and current direction' not in cp:
    cp=cp.replace('## Complete authoritative target — verbatim\n',insert+'## Complete authoritative target — verbatim\n')
write(W/'checkpoint.md',cp); write(R/'checkpoint.md',cp)
write(W/'README.md',"""# Finite shifts, gray completion and source response

New fixed window: 2026-11-24 16:03:01 UTC to 2026-11-25 02:03:01 UTC.
Recovered base: 283c0619b5784d87797c70af86496948dce2b792.
Unrestricted target: OPEN.

Read [checkpoint.md](checkpoint.md) for the exact target and next action,
and [SOURCE_INDEX.md](SOURCE_INDEX.md) for exact proof/audit versions.
Earlier dated windows remain frozen.
""")
entries=[]
for p in sorted(W.rglob('*.md')):
    if p.name=='SOURCE_INDEX.md': continue
    b=p.read_bytes(); title=next((l.lstrip('# ') for l in b.decode().splitlines() if l.startswith('# ')),p.name)
    entries.append(f"FILE: {p.relative_to(R).as_posix()}\nSOURCE_HASH: {sha(b)}\nSUMMARY: {title}.\nDEPENDENCIES_AND_OPEN_OBLIGATIONS: Exact scope, law identity and version-specific audit govern; unrestricted target OPEN.\n")
index="# Exact source and review index — 24 November 2026\n\n**OPEN_TARGET; ACTIVE_RESEARCH.** Deadline 2026-11-25 02:03:01 UTC.\n\n"+"\n".join(entries)
write(W/'SOURCE_INDEX.md',index)
oldsum=(R/'docs/research/archive/2026-11-24-before-reserve/SUMMARY.md').read_text()
header="""# Research summary — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** Fixed new window:
2026-11-24 16:03:01 UTC to 2026-11-25 02:03:01 UTC.
Read [README](README.md), [checkpoint](checkpoint.md) and
[current exact source index](research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).
FIR38/SVH38 provide exact auxiliary current identities; SGP38 is a static
obstruction, and GEL38 supplies paid gray completion. The full target is OPEN.
The near-parallel exact-partition test and a possible payable gray correction
are current work. Historical ACTIVE text below is not a renewed window.

## Current new research files

"""
write(R/'SUMMARY.md',header+"\n".join(entries)+"\n---\n\n## Exact prior summary body\n\n"+oldsum)
for p in nav: subprocess.run(['git','update-index','--no-skip-worktree',p],cwd=R,check=True)
leaves=[{k:e[k] for k in ('path','mode','type','sha','size') if k in e} for e in inv['tree'] if e['type']!='tree']
write(W/'provenance/base_inventory.json',json.dumps(dict(sha=inv['sha'],source_commit=BASE,truncated=False,tree=leaves),separators=(',',':'))+'\n')
print(json.dumps({'archived_versions':len(archives),'base_leaves':len(leaves),'indexed_research_markdown':len(entries)},indent=2))
