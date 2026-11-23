#!/usr/bin/env python3
"""Replay branch and frozen front controls with exactly matched splitting."""
from pathlib import Path
import hashlib
import json
import numpy as np
from challenge_adversarial_branch_search import BranchProbe, geometry, EXPECTED_BASE_SHA256

EXECUTED_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
folder=Path(__file__).resolve().parent.parent/"results"
inputs=("challenge_adversarial_paired32_c10_b32.npz",
        "challenge_branch32_c10_b32_checker_2x2_released.npz")
results=[]
for name in inputs:
    path=folder/name
    q=np.load(path)["q"]
    for steps in (64,128):
        model=BranchProbe(nx=32,nv=64,contrast=10.,steps=steps,blocks=32,
                          mark_mode="paired",paired_engine="native")
        value,grad,metrics,f0,fT,rho=model.value_gradient(q)
        direction=np.where(grad>0,model.contrast,1.)-q
        results.append(dict(input=name,input_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            metadata=model.metadata(),objective=value,metrics=metrics,
            frank_wolfe_gap=float((grad*direction).sum()),geometry=geometry(model,rho,f0)))
out=dict(code_sha256=EXECUTED_SHA256,base_code_sha256=EXPECTED_BASE_SHA256,
         scope="frozen coefficient replay; no coefficient reoptimization",results=results)
(folder/"challenge_branch_time_baseline_comparison.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out),flush=True)
