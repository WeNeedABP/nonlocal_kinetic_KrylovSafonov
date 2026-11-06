"""Finite-grid diagnostic for projected kinetic occupation.

This is a killed, small-jump-truncated Markov chain, not a continuum
certificate. Velocity jumps occur before an exact lattice transport shear.
At each grid state the controller chooses one common rate for +/- each
increment bin, within the prescribed scalar ellipticity interval.

The outer iteration alternates an exact finite-chain Bellman maximization
for a fixed projected reward set with the best fixed-volume reward set for
the resulting forward law. It is monotone coordinate ascent, not a global
optimization over reward sets. The saved JSON has all parameters, diagnostic
errors, and the final reward intervals, sufficient to reproduce each run.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np


@dataclass
class Config:
    sigma: float = 1.0
    lower: float = 0.25
    upper: float = 2.0
    dv: float = 0.25
    vmax: float = 3.0
    horizon: float = 1.0
    tmin: float = 0.25
    reward_xmax: float = 2.0
    reward_volume: float = 0.05
    iterations: int = 12
    initial_mode: str = "baseline"
    seed: int = 2731
    cfl: float = 0.95
    small_jumps: str = "omit"


class Chain:
    def __init__(self, cfg: Config):
        self.cfg = cfg
        self.jmax = round(cfg.vmax / cfg.dv)
        if abs(self.jmax * cfg.dv - cfg.vmax) > 1e-12:
            raise ValueError("vmax must be a positive integer multiple of dv")
        self.vel_index = np.arange(-self.jmax, self.jmax + 1)
        self.vel = cfg.dv * self.vel_index
        self.nv = len(self.vel)
        self.nm = 2 * self.jmax
        m = np.arange(1, self.nm + 1, dtype=float)
        self.rates = cfg.dv ** (-cfg.sigma) / cfg.sigma * (
            (m - 0.5) ** (-cfg.sigma) - (m + 0.5) ** (-cfg.sigma)
        )
        self.tail_rate = ((self.nm + 0.5) * cfg.dv) ** (-cfg.sigma) / cfg.sigma
        self.total_one_side = (cfg.dv / 2) ** (-cfg.sigma) / cfg.sigma
        self.small_jump_rate = 0.0
        if cfg.small_jumps == "second_moment":
            self.small_jump_rate = (
                (cfg.dv / 2) ** (2 - cfg.sigma)
                / ((2 - cfg.sigma) * cfg.dv ** 2)
            )
            self.rates[0] += self.small_jump_rate
            self.total_one_side += self.small_jump_rate
        elif cfg.small_jumps != "omit":
            raise ValueError(cfg.small_jumps)
        self.nt = math.ceil(2 * cfg.upper * self.total_one_side * cfg.horizon / cfg.cfl)
        self.dt = cfg.horizon / self.nt
        self.dx = cfg.dv * self.dt
        self.xmax_index = self.jmax * self.nt + 1
        self.x = self.dx * np.arange(-self.xmax_index, self.xmax_index + 1)
        self.nx = len(self.x)
        self.times = self.dt * np.arange(self.nt)
        self.shape = (self.nx, self.nv)
        self.eligible = (
            (self.times[:, None] >= cfg.tmin)
            & (np.abs(self.x)[None, :] <= cfg.reward_xmax)
        )
        self.cells = max(1, round(cfg.reward_volume / (self.dt * self.dx)))
        self.cells = min(self.cells, int(np.count_nonzero(self.eligible)))
        self.initial = np.zeros(self.shape)
        left = np.maximum(self.vel - cfg.dv / 2, -1.0)
        right = np.minimum(self.vel + cfg.dv / 2, 1.0)
        weights = np.maximum(0.0, right - left)
        weights /= weights.sum()
        self.initial[self.xmax_index] = weights

    def transport_pullback(self, values: np.ndarray) -> np.ndarray:
        out = np.zeros_like(values)
        for k, shift in enumerate(self.vel_index):
            if shift > 0:
                out[:-shift, k] = values[shift:, k]
            elif shift < 0:
                out[-shift:, k] = values[:shift, k]
            else:
                out[:, k] = values[:, k]
        return out

    def transport_pushforward(self, masses: np.ndarray) -> np.ndarray:
        out = np.zeros_like(masses)
        for k, shift in enumerate(self.vel_index):
            if shift > 0:
                out[shift:, k] = masses[:-shift, k]
            elif shift < 0:
                out[:shift, k] = masses[-shift:, k]
            else:
                out[:, k] = masses[:, k]
        return out

    def difference(self, values: np.ndarray, m: int) -> np.ndarray:
        out = -2.0 * values
        if m < self.nv:
            out[:, :-m] += values[:, m:]
            out[:, m:] += values[:, :-m]
        return out

    def backward(self, reward: np.ndarray):
        packed_size = (self.nx * self.nv + 7) // 8
        policy = np.zeros((self.nt, self.nm, packed_size), dtype=np.uint8)
        value = np.zeros(self.shape)
        minimum = 0.0
        for n in range(self.nt - 1, -1, -1):
            shear = self.transport_pullback(value)
            current = shear * (1.0 - 2.0 * self.dt * self.cfg.lower * self.tail_rate)
            for mi, rate in enumerate(self.rates):
                delta = self.difference(shear, mi + 1)
                high = delta > 0
                policy[n, mi] = np.packbits(high.ravel())
                k = np.where(high, self.cfg.upper, self.cfg.lower)
                current += self.dt * rate * k * delta
            current += self.dt * reward[n, :, None]
            minimum = min(minimum, float(current.min()))
            value = current
        return policy, float(np.sum(self.initial * value)), minimum

    def forward(self, policy: np.ndarray | None = None, constant: float | None = None):
        mu = self.initial.copy()
        projected = np.zeros((self.nt, self.nx))
        survival = []
        minimum = 0.0
        maximum_mass_gain = 0.0
        for n in range(self.nt):
            projected[n] = mu.sum(axis=1)
            old_mass = float(mu.sum())
            survival.append(old_mass)
            tail_k = self.cfg.lower if constant is None else constant
            collision = mu * (1.0 - 2.0 * self.dt * tail_k * self.tail_rate)
            for mi, rate in enumerate(self.rates):
                m = mi + 1
                if policy is None:
                    k = constant
                else:
                    high = np.unpackbits(policy[n, mi], count=self.nx * self.nv).reshape(self.shape)
                    k = np.where(high, self.cfg.upper, self.cfg.lower)
                amount = self.dt * rate * k * mu
                collision -= 2.0 * amount
                if m < self.nv:
                    collision[:, m:] += amount[:, :-m]
                    collision[:, :-m] += amount[:, m:]
            minimum = min(minimum, float(collision.min()))
            mu = self.transport_pushforward(collision)
            maximum_mass_gain = max(maximum_mass_gain, float(mu.sum()) - old_mass)
        return projected, {
            "final_survival": float(mu.sum()),
            "minimum_state_mass": minimum,
            "maximum_mass_gain": maximum_mass_gain,
            "integrated_survival": float(self.dt * sum(survival)),
        }

    def best_reward(self, projected: np.ndarray) -> np.ndarray:
        flat_allowed = np.flatnonzero(self.eligible.ravel())
        scores = projected.ravel()[flat_allowed]
        selected = np.argpartition(scores, -self.cells)[-self.cells:]
        mask = np.zeros(projected.size, dtype=bool)
        mask[flat_allowed[selected]] = True
        return mask.reshape(projected.shape)

    def objective(self, projected: np.ndarray, reward: np.ndarray) -> float:
        return float(self.dt * projected[reward].sum())

    def initial_reward(self, baseline: np.ndarray) -> np.ndarray:
        if self.cfg.initial_mode == "baseline":
            return self.best_reward(baseline)
        rng = np.random.default_rng(self.cfg.seed)
        if self.cfg.initial_mode == "random":
            return self.best_reward(rng.random(baseline.shape))
        t = self.times[:, None]
        x = self.x[None, :]
        if self.cfg.initial_mode == "focus":
            score = -((x / 0.3) ** 2 + ((t - 0.75) / 0.1) ** 2)
        elif self.cfg.initial_mode == "lines":
            slopes = np.linspace(-1.0, 1.0, 17)
            foci = rng.uniform(0.3, 0.9, len(slopes))
            intercepts = rng.uniform(-0.1, 0.1, len(slopes))
            distance = np.full(baseline.shape, np.inf)
            for v, tau, offset in zip(slopes, foci, intercepts):
                distance = np.minimum(distance, np.abs(x - offset - (t - tau) * v))
            score = -distance
        else:
            raise ValueError(self.cfg.initial_mode)
        return self.best_reward(score)

    def mask_intervals(self, mask: np.ndarray):
        rows = []
        for n in range(self.nt):
            padded = np.r_[False, mask[n], False].astype(int)
            changes = np.flatnonzero(np.diff(padded))
            rows.append([[int(a), int(b)] for a, b in changes.reshape(-1, 2)])
        return rows


def run(cfg: Config, output: Path):
    started = time.monotonic()
    chain = Chain(cfg)
    lower_projection, lower_stats = chain.forward(constant=cfg.lower)
    upper_projection, upper_stats = chain.forward(constant=cfg.upper)
    reward = chain.initial_reward(lower_projection)
    history = []
    final_projection = lower_projection
    final_stats = lower_stats
    for iteration in range(cfg.iterations):
        policy, backward_value, minimum_value = chain.backward(reward)
        projection, stats = chain.forward(policy=policy)
        del policy
        old_value = chain.objective(projection, reward)
        next_reward = chain.best_reward(projection)
        best_value = chain.objective(projection, next_reward)
        entry = {
            "iteration": iteration,
            "bellman_value": backward_value,
            "forward_value": old_value,
            "forward_backward_error": abs(backward_value - old_value),
            "optimized_set_value": best_value,
            "changed_reward_cells": int(np.count_nonzero(next_reward != reward)),
            "minimum_bellman_value": minimum_value,
            **stats,
        }
        history.append(entry)
        print(json.dumps(entry), flush=True)
        final_projection, final_stats = projection, stats
        if np.array_equal(next_reward, reward):
            break
        reward = next_reward
    # Evaluate the final saved reward with its own optimal policy, so the
    # recorded lower bound is not from the previous coordinate-ascent half-step.
    policy, final_backward, minimum_value = chain.backward(reward)
    final_projection, final_stats = chain.forward(policy=policy)
    del policy
    final_value = chain.objective(final_projection, reward)
    concentration_curve = []
    flat_scores = np.sort(final_projection[chain.eligible])[::-1]
    cumulative = chain.dt * np.cumsum(flat_scores)
    for volume in [0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5]:
        count = min(len(flat_scores), max(1, round(volume / (chain.dt * chain.dx))))
        concentration_curve.append({
            "volume": count * chain.dt * chain.dx,
            "occupation": float(cumulative[count - 1]),
        })
    result = {
        "scope": "Floating-point finite-chain coordinate-ascent diagnostic; no continuum or global-set certificate.",
        "config": asdict(cfg),
        "grid": {
            "nt": chain.nt, "nx": chain.nx, "nv": chain.nv,
            "dt": chain.dt, "dx": chain.dx,
            "small_jump_cutoff": cfg.dv / 2,
            "small_jump_nearest_neighbor_rate": chain.small_jump_rate,
            "actual_reward_volume": chain.cells * chain.dt * chain.dx,
            "max_total_jump_probability": 2 * chain.dt * cfg.upper * chain.total_one_side,
            "policy_bytes": chain.nt * chain.nm * ((chain.nx * chain.nv + 7) // 8),
        },
        "baseline_lower_best_set": chain.objective(lower_projection, chain.best_reward(lower_projection)),
        "baseline_upper_best_set": chain.objective(upper_projection, chain.best_reward(upper_projection)),
        "baseline_lower_stats": lower_stats,
        "baseline_upper_stats": upper_stats,
        "history": history,
        "final_value": final_value,
        "final_forward_backward_error": abs(final_value - final_backward),
        "final_stats": final_stats,
        "final_policy_concentration_curve": concentration_curve,
        "reward_index_intervals_by_time": chain.mask_intervals(reward),
        "elapsed_seconds": time.monotonic() - started,
    }
    output.write_text(json.dumps(result, indent=2) + "\n")
    # Small numerical arrays retain the actual projected distribution for
    # inspection; the policy is deterministically reconstructed from the mask.
    np.savez_compressed(output.with_suffix(".npz"), reward=reward,
                        projected=final_projection, times=chain.times,
                        x=chain.x, lower_projected=lower_projection)
    print(json.dumps({"output": str(output), "final_value": final_value,
                      "elapsed_seconds": result["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for name in ["sigma", "lower", "upper", "dv", "vmax", "horizon", "tmin",
                 "reward_xmax", "reward_volume", "cfl"]:
        parser.add_argument("--" + name.replace("_", "-"), type=float,
                            default=getattr(Config(), name))
    parser.add_argument("--iterations", type=int, default=Config.iterations)
    parser.add_argument("--initial-mode", choices=["baseline", "random", "focus", "lines"],
                        default="baseline")
    parser.add_argument("--seed", type=int, default=Config.seed)
    parser.add_argument("--small-jumps", choices=["omit", "second_moment"], default="omit")
    parser.add_argument("--output", type=Path, required=True)
    args = vars(parser.parse_args())
    output = args.pop("output")
    run(Config(**args), output)
