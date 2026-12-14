"""Refresh exact current-window Markdown citations; preserve the old summary.

This does not modify mathematical notes, audit conclusions or checkpoint
prose. It is safe to rerun before a milestone whose navigation is ready.
"""
from pathlib import Path
import hashlib

R=Path(__file__).resolve().parents[3]
W=R/'research/2026-11-24-two-slot-reserve'
def sha(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
entries=[]
for p in sorted(W.rglob('*.md')):
    if p.name=='SOURCE_INDEX.md' or 'versions' in p.parts:
        continue
    b=p.read_bytes()
    title=next((l.lstrip('# ').strip() for l in b.decode().splitlines() if l.startswith('#')),p.stem)
    entries.append(f'FILE: {p.relative_to(R).as_posix()}\nSOURCE_HASH: {sha(b)}\nSUMMARY: {title}.\nDEPENDENCIES_AND_OPEN_OBLIGATIONS: Exact hypotheses and version-specific audits govern; static examples do not realize native histories; unrestricted target OPEN.\n')
body='\n'.join(entries)
(W/'SOURCE_INDEX.md').write_text('# Exact source and review index — 24 November 2026\n\n**OPEN_TARGET; ACTIVE_RESEARCH.** Fixed deadline: 25 November 02:03:01 UTC.\n\n'+body)
old=(R/'docs/research/archive/2026-11-24-before-reserve/SUMMARY.md').read_text()
for p in ['README.md','checkpoint.md','docs/research/APPROACHES.md','docs/research/CURRENT_STATE.md','docs/research/OPEN_PROBLEMS.md']:
    old=old.replace('FILE: '+p+'\n','FILE: docs/research/archive/2026-11-24-before-reserve/'+p+'\n')
(R/'SUMMARY.md').write_text('''# Research summary — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** Fixed window: 24 November 16:03:01 UTC
to 25 November 02:03:01 UTC. Read [README](README.md),
[checkpoint](checkpoint.md) and [current exact index](research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md).

Screened finite priors now obstruct broad enhanced static reserves,
including the proposed gray correction. WCM/WCF give a checked weighted
carrier interface and exact cross-term payment. The natural-power
constrained source comparison and genuine temporal-history bridge remain
open. No new target theorem or classical PDE counterexample is claimed.

## Current new research files

'''+body+'\n## Preceding summary with superseded navigation entries redirected to exact archives\n\n'+old)
print(f'Indexed {len(entries)} exact current Markdown versions.')
