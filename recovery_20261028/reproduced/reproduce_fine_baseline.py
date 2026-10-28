from pathlib import Path
import sys, json, time
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent/'source'))
from shared_kernel_overlap_probe_20261027a import PairChain, PairConfig
started=time.monotonic()
config=json.loads(Path(sys.argv[1]).read_text())
pair=PairChain(PairConfig(**config))
policy=pair.initial_policy()
projection,cemetery,_,_,checks=pair.forward(policy,store_signed=False)
np.savez_compressed(Path(sys.argv[2]),times=pair.base.times,positions=pair.base.x,velocities=pair.base.vel,initial_velocity_weights=pair.velocity_weights,initial_projected=projection,initial_cemetery=cemetery)
print(json.dumps({'scope':'Fine-run baseline forward sweep only; no optimization and no reading of original NPZ data','checks':checks,'wall_seconds':time.monotonic()-started,'output':sys.argv[2]}),flush=True)
