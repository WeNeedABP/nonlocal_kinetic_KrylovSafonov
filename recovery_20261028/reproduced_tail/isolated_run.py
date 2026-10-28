from pathlib import Path
import sys,json,os,runpy,datetime,hashlib
ROOT=Path(__file__).resolve().parent
CASE=sys.argv[1]
opens=[]
def guard(event,args):
    if event!='open' or not args:return
    name=args[0]
    if not isinstance(name,(str,bytes,os.PathLike)):return
    name=os.fsdecode(name)
    if not name.endswith('.npz'):return
    mode=args[1] if len(args)>1 else None
    flags=args[2] if len(args)>2 else 0
    record={'path':str(Path(name).resolve()),'mode':str(mode),'flags':flags}
    opens.append(record)
    writing=bool(flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC)) or any(c in str(mode) for c in ['w','a','x'])
    if CASE!='plot' and not writing:
        raise RuntimeError('Simulation must not read any NPZ: '+name)
    if CASE=='plot' and not Path(name).resolve().is_relative_to(ROOT):
        raise RuntimeError('Plot must use only newly regenerated local NPZ: '+name)
sys.addaudithook(guard)
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
try:
    if CASE=='plot':
        runpy.run_path(str(ROOT/'shared_kernel_overlap_plot_20261027a.py'),run_name='__main__')
    else:
        from shared_kernel_overlap_probe_20261027a import PairConfig,run
        c=json.loads((ROOT/'cases.json').read_text())[CASE]
        run(PairConfig(**c['config']),ROOT/(c['stem']+'.json'))
finally:
    (ROOT/(CASE+'_npz_access_audit.json')).write_text(json.dumps({'started_utc':started,'ended_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'case':CASE,'npz_opens':opens},indent=2))
