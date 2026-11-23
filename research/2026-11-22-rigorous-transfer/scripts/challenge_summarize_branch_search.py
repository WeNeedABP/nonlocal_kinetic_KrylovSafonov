#!/usr/bin/env python3
"""Summarize and hash the completed second-phase branch search, without reruns."""
from pathlib import Path
import datetime
import hashlib
import json
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
AREA = ROOT / 'research/2026-11-22-rigorous-transfer'
RESULTS = AREA / 'results'
BATCH = RESULTS / 'challenge_branch32_c10_b32_batch.json'
batch = json.loads(BATCH.read_text())
assert batch['final'] and len(batch['runs']) == 6
baseline = json.loads((RESULTS/'challenge_branch_front_baseline128.json').read_text())
base_value = baseline['history'][-1]['objective']
records = []
for run in batch['runs']:
    fixed = json.loads((ROOT/run['fixed_artifact']).read_text())
    release = json.loads((ROOT/run['released_artifact']).read_text())
    for source in (ROOT/run['fixed_artifact'], ROOT/run['released_artifact']):
        obj = json.loads(source.read_text())
        with np.load(source.with_suffix('.npz')) as data:
            assert hashlib.sha256(data['q'].tobytes()).hexdigest() == obj['control_sha256']
            assert hashlib.sha256(data['f0'].tobytes()).hexdigest() == obj['initial_field_sha256']
            assert data['q'].min() >= 1 and data['q'].max() <= 10
        assert obj['final']
        assert all(h['minimum_fT'] >= -1.e-12 and h['maximum_fT'] <= 1+1.e-12 for h in obj['history'])
        assert max(abs(h['initial_covector_mass']) for h in obj['history']) < 1.e-12
        assert max(h['dual_agreement_error'] for h in obj['history']) < 1.e-12
    tail = release['history'][-1]
    records.append(dict(pattern=run['pattern'], seed=run['seed'], fixed_objective=run['fixed_objective'],
        free_value_before_release=run['free_objective_before_release'], released_objective=run['released_objective'],
        improvement_over_same_scheme_warm_front=run['released_objective']-base_value,
        release_directional_gap=tail['frank_wolfe_gap'], release_iterations=tail['iteration'],
        release_stop_reason=tail['stop_reason'],
        relative_halfperiod_loss=release['geometry']['relative_loss_vertical_halfperiod'],
        velocity_dependence_fraction=release['geometry']['velocity_dependence_fraction'],
        fixed_seconds=fixed['elapsed_seconds'], released_seconds=release['elapsed_seconds']))
summary = dict(observed_summary_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    measured_batch_elapsed_seconds=batch['elapsed_seconds'], same_scheme_warm_front_value=base_value,
    warm_front_directional_gap=baseline['history'][-1]['frank_wolfe_gap'], runs=records,
    interpretation='Achieved finite-grid values only. No global, continuum, exponent, or classical counterexample certificate.')
summary_path = RESULTS/'challenge_branch_search_summary.json'
summary_path.write_text(json.dumps(summary,indent=2)+'\n')
paths = set(RESULTS.glob('challenge_branch*'))
paths.update(AREA/'scripts'/name for name in [
    'challenge_adversarial_branch_search.py', 'challenge_branch_compare_frozen_reference.py',
    'challenge_summarize_branch_search.py', 'challenge_adversarial_kinetic_oscillation.py',
    'challenge_paired_accel.py', 'challenge_paired_accel.cpp'])
paths.add(RESULTS/'challenge_adversarial_paired32_c10_b32.npz')
manifest_path = RESULTS/'challenge_branch_run_manifest.json'
paths.discard(manifest_path)
manifest = dict(snapshot_utc=summary['observed_summary_utc'],
    scope='Second-phase branch-search files plus exact imported and replayed phase-one dependencies; immutable snapshot.',
    files=[])
for path in sorted(paths):
    if not path.is_file():
        raise FileNotFoundError(path)
    raw=path.read_bytes()
    manifest['files'].append(dict(path=str(path.relative_to(ROOT)),bytes=len(raw),
        sha256=hashlib.sha256(raw).hexdigest(),
        git_blob_sha1=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()))
manifest_path.write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(summary,indent=2))
print('manifest_entries',len(manifest['files']))
