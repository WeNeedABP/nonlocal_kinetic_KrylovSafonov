#!/usr/bin/env python3
"""Resume only missing predetermined cases; retain every failure honestly."""
from __future__ import annotations
import argparse
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import fourier_stationary_flux_entropy_lp as core

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--case-limit", type=float, default=600.0)
    args = parser.parse_args()
    source = Path(args.input)
    out = Path(args.output)
    record = json.loads(source.read_text())
    original_args = record["args"].copy()
    with np.load(source.with_suffix(".npz")) as z:
        arrays = {key: z[key].copy() for key in z.files}
    source_hash = hashlib.sha256(Path(core.__file__).read_bytes()).hexdigest()
    if source_hash != record["source_sha256"]:
        raise RuntimeError("Original numerical source changed")
    planned = [(n, sigma, contrast)
               for sigma in map(float, original_args["sigmas"].split(","))
               for contrast in map(float, original_args["contrasts"].split(","))
               for n in map(int, original_args["sizes"].split(","))]
    done = {(c["N"], c["sigma"], c["contrast"]) for c in record["cases"]}
    missing = [c for c in planned if c not in done]
    record["resumption"] = {
        "reason": "Original process handle became unavailable before an exit report; no exit reason inferred.",
        "original_partial_file": str(source),
        "original_partial_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "original_completed_cases": len(done),
        "original_last_recorded_elapsed_seconds": record.get("elapsed_seconds"),
        "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "system_utc_started": datetime.now(timezone.utc).isoformat(),
        "case_limit_seconds": args.case_limit,
        "missing_preplanned_cases": missing,
        "attempts": [],
        "status": "running",
    }
    resume = record["resumption"]
    start = time.monotonic()
    def save():
        resume["elapsed_seconds"] = time.monotonic() - start
        out.write_text(json.dumps(record, indent=2) + "\n")
        np.savez_compressed(out.with_suffix(".npz"), **arrays)
    save()
    original_solve = core.FluxModel.solve
    for n, sigma, contrast in missing:
        key = f"n{n}_s{sigma:g}_k{contrast:g}"
        attempt = {"N": n, "sigma": sigma, "contrast": contrast,
                   "status": "running", "successful_lp_solves": 0,
                   "max_partial_feasible_entropy": None}
        resume["attempts"].append(attempt)
        case_start = time.monotonic()
        def monitored_solve(model, reward, time_limit):
            remaining = args.case_limit - (time.monotonic() - case_start)
            if remaining <= 0:
                raise RuntimeError("Explicit resumption case time budget exhausted")
            result, elapsed = original_solve(model, reward, min(time_limit, remaining))
            attempt["successful_lp_solves"] += 1
            e = core.entropy(result.x[:n])
            if (attempt["max_partial_feasible_entropy"] is None
                    or e > attempt["max_partial_feasible_entropy"]):
                attempt["max_partial_feasible_entropy"] = e
                attempt["partial_best_certificate"] = model.certificate(result.x)
                arrays[key + "_partial_best_flux"] = result.x.copy()
            if attempt["successful_lp_solves"] == 1:
                attempt["partial_point_lp_mass"] = float(result.x[0])
                attempt["partial_point_certificate"] = model.certificate(result.x)
                arrays[key + "_partial_point_flux"] = result.x.copy()
            attempt["elapsed_seconds"] = time.monotonic() - case_start
            save()
            print(json.dumps({"case": [n, sigma, contrast],
                              "successful_lp_solves": attempt["successful_lp_solves"],
                              "case_elapsed_seconds": attempt["elapsed_seconds"]}),
                  flush=True)
            return result, elapsed
        core.FluxModel.solve = monitored_solve
        try:
            summary, point, best, weights = core.run_case(
                n, sigma, contrast, original_args["steps"], original_args["restarts"],
                original_args["seed"] + n + int(100 * sigma + contrast),
                original_args["time_limit"])
            record["cases"].append(summary)
            arrays[key + "_point_flux"] = point
            arrays[key + "_best_flux"] = best
            arrays[key + "_weights"] = weights
            attempt["status"] = "completed"
            print(json.dumps({"completed": [n, sigma, contrast],
                              "best_entropy": summary["best_feasible_entropy"]}), flush=True)
        except Exception as exc:
            attempt["status"] = "failed_or_budget_limited"
            attempt["error"] = repr(exc)
            print(json.dumps({"unfinished": [n, sigma, contrast],
                              "error": repr(exc)}), flush=True)
        finally:
            core.FluxModel.solve = original_solve
            attempt["elapsed_seconds"] = time.monotonic() - case_start
            save()
    resume["status"] = "finished_all_missing_attempts"
    resume["completed_case_count"] = len(record["cases"])
    resume["planned_case_count"] = len(planned)
    resume["system_utc_finished"] = datetime.now(timezone.utc).isoformat()
    save()
    print("SAVED " + str(out), flush=True)

if __name__ == "__main__":
    main()
