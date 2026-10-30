import sys,json,hashlib,re
from pathlib import Path
cfg=json.loads(sys.argv[1]);root=Path('/workspace/scratch/39c800e87b22/nonlocal_kinetic_KrylovSafonov');w=root/'research/2026-10-29-window'
def sha(p):
 b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()
cp=(root/'checkpoint.md').read_text();target=re.search(r'<TARGET_PROBLEM_BEGIN>[\s\S]*?<TARGET_PROBLEM_END>',cp).group();assert target in (root/'launch_message.txt').read_text()
oldsum=(root/'SUMMARY.md').read_text();suffix=oldsum[oldsum.index('---\n\n# Research source index'):]
(root/'README.md').write_text(cfg['overview'])
for label,line in zip(['Root','binary_current','receiver_trace','coupling'],cfg['workers']):cp=re.sub(r'^'+label+r':.*$',line,cp,flags=re.M)
cp=re.sub(r'^NEXT_ACTION:.*$',cfg['next_action'],cp,flags=re.M)
remote=json.loads(Path(cfg['remote_file']).read_text())
persistence="LAST_VERIFIED_UPSTREAM_BEFORE_THIS_SNAPSHOT: main commit "+cfg['base_head']+", tree "+cfg['base_tree']+", verified "+cfg['base_verified']+". "+cfg['ordinal'].capitalize()+" milestone prepared on that complete "+str(remote['complete_count'])+"-entry tree. Snapshot observed clock "+cfg['clock']+". Execution continues; this is not an end boundary."
cp=re.sub(r'^LAST_VERIFIED_UPSTREAM_BEFORE_THIS_SNAPSHOT:.*$',persistence,cp,flags=re.M)
assert cfg['checkpoint_new'].split(':',1)[0]+':' not in cp
cp=cp.replace('New artifacts go under research/2026-10-29-window/.',cfg['checkpoint_new']+'New artifacts go under research/2026-10-29-window/.')
assert re.search(r'<TARGET_PROBLEM_BEGIN>[\s\S]*?<TARGET_PROBLEM_END>',cp).group()==target
(root/'checkpoint.md').write_text(cp)
wr=(w/'README.md').read_text();newhead='## '+cfg['ordinal'].capitalize()+' milestone:';assert newhead not in wr
wr=wr.replace('## '+cfg['previousOrdinal']+' milestone:',cfg['map']+'## '+cfg['previousOrdinal']+' milestone:',1)
i=wr.index('## Next exact obligation');wr=wr[:i]+'## Next exact obligation\n\n'+cfg['next_map']+'\n\nThe fixed window remains active. [Exact source/hash index](SOURCE_INDEX.md); [initial checkpoint](initial_checkpoint.md).\n'
(w/'README.md').write_text(wr)
m=json.loads((w/'manifest.json').read_text());es={x['path']:x for x in m['files']}
for name,status,desc in cfg['defs']:
 p='research/2026-10-29-window/'+name;es[p]={'path':p,'status':status,'summary':status+'. '+desc}
for p,e in es.items():
 local=root/p
 if local.exists():e['sha']=sha(local)
 else:assert e.get('sha'),p
m['files']=[es[p] for p in sorted(es)]
m.update(last_verified_head_before_snapshot=cfg['base_head'],last_observed_utc=cfg['clock'],snapshot_clock_utc=cfg['clock'],milestone=cfg['milestone'],status='active',mathematical_target='unresolved')
(w/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
idx='# Current-window source index\n\nFixed window: 2026-10-29T16:16:04Z to 2026-10-30T00:16:04Z. Exact target unresolved. '+cfg['ordinal'].capitalize()+' milestone. Hashes identify Git blobs, not proof certificates.\n\n'
for e in m['files']:
 idx+=f"FILE: {e['path']}\nSOURCE_HASH: {e['sha']}\nSUMMARY: {e['summary']}\nDEPENDENCIES_AND_OPEN_OBLIGATIONS: Exact hypotheses and scopes in source and cited audit; unrestricted target unresolved.\nREAD_NEXT: Full source statement, proof and its precisely scoped audit.\n\n"
(w/'SOURCE_INDEX.md').write_text(idx)
s='# Current continuation index\n\n## 29 October 2026 active window — '+cfg['ordinal']+' milestone\n\nFixed eight-hour window: 2026-10-29T16:16:04Z to 2026-10-30T00:16:04Z. Exact unrestricted target unresolved. Use the [current result map](research/2026-10-29-window/README.md) and [source/hash index](research/2026-10-29-window/SOURCE_INDEX.md). '+cfg['summary']+' Earlier indexes below are preserved.\n\n'
for p in ['README.md','checkpoint.md','execution_window_20261029_8h.md','mathematical_research_goal.md']:
 s+=f"FILE: {p}\nSOURCE_HASH: {sha(root/p)}\nSUMMARY: Current overview, exact target/window/checkpoint, or governing procedure; exact source governs.\nDEPENDENCIES_AND_OPEN_OBLIGATIONS: See current-window source index; no unrestricted target closure.\nREAD_NEXT: research/2026-10-29-window/README.md and SOURCE_INDEX.md.\n\n"
(root/'SUMMARY.md').write_text(s+suffix)
assert (root/'SUMMARY.md').read_text().split('---\n\n# Research source index',1)[1]==suffix.split('---\n\n# Research source index',1)[1]
rs={x['path']:x['sha'] for x in remote['tree']}
paths=sorted(set(es)|{'README.md','checkpoint.md','SUMMARY.md','execution_window_20261029_8h.md','research/2026-10-29-window/SOURCE_INDEX.md','research/2026-10-29-window/manifest.json'})
changed=[{'path':p,'sha':sha(root/p),'size':(root/p).stat().st_size} for p in paths if (root/p).exists() and rs.get(p)!=sha(root/p)]
Path('/workspace/scratch/39c800e87b22/'+cfg['ordinal']+'_changed.json').write_text(json.dumps(changed))
print(json.dumps({'files':len(es),'changed':len(changed),'bytes':sum(x['size'] for x in changed),'clock':cfg['clock'],'overview_words':len(cfg['overview'].split()),'exact_target':True,'old_summary_suffix_exact':True}))
