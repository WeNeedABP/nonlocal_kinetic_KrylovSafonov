from pathlib import Path
import subprocess,sys,concurrent.futures,json,datetime
ROOT=Path(__file__).resolve().parent
commands={k:[sys.executable,str(ROOT/'isolated_run.py'),k] for k in ['gamma32','plot_input','plot']}
(ROOT/'commands.json').write_text(json.dumps(commands,indent=2))
def run_case(k):
    with (ROOT/(k+'.log')).open('w') as f:
        p=subprocess.run(commands[k],cwd=ROOT,stdout=f,stderr=subprocess.STDOUT)
    return {'case':k,'returncode':p.returncode}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    results=list(pool.map(run_case,['gamma32','plot_input']))
(ROOT/'execution_results.json').write_text(json.dumps(results,indent=2))
if any(x['returncode']!=0 for x in results):
    print(json.dumps({'status':'simulation-failure','results':results}));sys.exit(1)
results.append(run_case('plot'))
(ROOT/'execution_results.json').write_text(json.dumps(results,indent=2))
print(json.dumps({'status':'complete' if results[-1]['returncode']==0 else 'plot-failure','results':results}))
