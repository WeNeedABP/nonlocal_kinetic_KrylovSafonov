"""Build a complete candidate inventory by overlaying only task-owned paths.

The checkout is intentionally sparse; absent historical files are never
interpreted as deletions. This verifies preservation, not mathematics.
"""
from pathlib import Path
import hashlib
import json
import sys

R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'tools'))
import repository_layout as layout
W=R/'research/2026-11-24-two-slot-reserve'
base=layout.read_tree(tree_json=str(R/'.research-base-tree.json'))
candidate={p:dict(e) for p,e in base.items()}
nav=['README.md','SUMMARY.md','checkpoint.md','docs/research/CURRENT_STATE.md',
     'docs/research/OPEN_PROBLEMS.md','docs/research/APPROACHES.md','tools/repository_layout.py']
paths=[R/p for p in nav]
paths += [p for root in [W,R/'docs/research/archive/2026-11-24-before-reserve']
          for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts
          and p.name != 'base_inventory.json.gz']
changes=[]
for f in sorted(set(paths)):
    data=f.read_bytes()
    path=f.relative_to(R).as_posix()
    digest=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    mode=base.get(path,{}).get('mode','100644')
    entry=dict(path=path,sha=digest,mode=mode,type='blob',size=len(data))
    if candidate.get(path)!=entry: changes.append(entry)
    candidate[path]=entry

archives=json.loads((W/'provenance/preservation.json').read_text())['archives']
by_original={a['original_path']:a for a in archives}
failures=[]
for path,e in base.items():
    actual=candidate.get(path)
    if layout.identity(actual)==layout.identity(e) and actual.get('size')==e.get('size'):
        continue
    row=by_original.get(path)
    archived=candidate.get(row['preserved_path']) if row else None
    if (not row or row['git_blob_sha']!=e['sha'] or
        layout.identity(archived)!=layout.identity(e) or archived.get('size')!=e.get('size')):
        failures.append(path)
assert not failures, failures
tree_sha=layout.tree_hash(candidate)
inventory=dict(sha=tree_sha,truncated=False,tree=[candidate[p] for p in sorted(candidate)])
(R/'.research-candidate-tree.json').write_text(json.dumps(inventory,separators=(',',':'))+'\n')
(R/'.publication-payload.json').write_text(json.dumps(dict(base_tree='9b0e5ea0406963abd868560a4610f5846e4e3f40',
    expected_tree=tree_sha,changes=changes),indent=2)+'\n')
print(json.dumps(dict(base_files=len(base),candidate_files=len(candidate),
    task_changed_or_added=len(changes),base_preserved=len(base),candidate_tree=tree_sha,failures=failures)))
