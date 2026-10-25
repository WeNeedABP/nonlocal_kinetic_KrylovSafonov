"""Focused shrinking-ball refinement for feedback_renewal_probe.py."""
import argparse
import json
from pathlib import Path

from feedback_renewal_probe import simulate

parser = argparse.ArgumentParser()
parser.add_argument("--sigma", type=float, required=True)
parser.add_argument("--n", type=int, default=50000)
parser.add_argument("--out", required=True)
args = parser.parse_args()
results = []
for i, threshold in enumerate([0.1, 0.05, 0.025, 0.0125]):
    delta = threshold / 16
    result = simulate(args.n, args.sigma, delta, delta, 4,
                      2 * 5 ** (-args.sigma) / 4, threshold, 4, 1, 2,
                      7612310 + i, True)
    results.append(result)
    Path(args.out).write_text(json.dumps({"scope": __doc__, "results": results}, indent=2) + "\n")
    print(json.dumps({"sigma": args.sigma, "threshold": threshold,
                      "delta": delta, "capture": result["capture_before_exit"],
                      "actual_terminal_cost_005": result["costs"]["0.05"]["terminal_radius_power"],
                      "elapsed_seconds": result["elapsed_seconds"]}), flush=True)
