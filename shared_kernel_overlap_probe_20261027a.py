"""Two-population projected-overlap diagnostic under ONE kinetic kernel.

This is a finite, killed, small-jump-truncated chain, not a continuum
certificate. Both populations use exactly the same state/time/increment
policy. Their initial positions differ and their velocity law is common.

For a fixed projected decoder, a backwards sweep optimizes one time slice
at a time using the OLD signed forward mass and the already updated future
value. Future policy changes do not change the mass reaching that slice,
so each update improves the same signed objective. Updating the decoder to
the sign of the projected mass difference then improves it again. This is
coordinate ascent, not a global optimum or a Bellman equation with a hidden
population label. A common cemetery state retains unit probability and
prevents loss of both populations from masquerading as separation.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np

from fibre_occupation_bellman_probe_20261027a import Chain, Config


@dataclass
class PairConfig:
    sigma: float = 1.0
    lower: float = 0.25
    upper: float = 2.0
    dv: float = 0.25
    vmax: float = 6.0
    horizon: float = 1.0
    tmin: float = 0.5
    separation: float = 0.5
    initial_inner: float = 1.0
    initial_outer: float = 2.0
    iterations: int = 15
    initial_policy: str = "lower"
    seed: int = 271027
    cfl: float = 0.95
    small_jumps: str = "omit"
    survival_bonus: float = 2.0
    save_policy: bool = True


class PairChain:
    def __init__(self, cfg: PairConfig):
        self.cfg = cfg
        self.base = Chain(Config(
            sigma=cfg.sigma, lower=cfg.lower, upper=cfg.upper, dv=cfg.dv,
            vmax=cfg.vmax, horizon=cfg.horizon, tmin=cfg.tmin,
            iterations=1, cfl=cfg.cfl, small_jumps=cfg.small_jumps,
        ))
        b = self.base
        self.offset = round(cfg.separation / (2 * b.dx))
        b.xmax_index += abs(self.offset) + 2
        b.x = b.dx * np.arange(-b.xmax_index, b.xmax_index + 1)
        b.nx = len(b.x)
        b.shape = (b.nx, b.nv)
        self.packed = (b.nx * b.nv + 7) // 8
        self.policy_shape = (b.nt, b.nm + 1, self.packed)
        self.initial = np.zeros((2, b.nx, b.nv))
        left, right = b.vel - cfg.dv / 2, b.vel + cfg.dv / 2
        weights = np.zeros(b.nv)
        for lo, hi in [(-cfg.initial_outer, -cfg.initial_inner),
                       (cfg.initial_inner, cfg.initial_outer)]:
            weights += np.maximum(0, np.minimum(right, hi) - np.maximum(left, lo))
        if weights.sum() <= 0:
            raise ValueError("Initial annulus has no grid mass")
        weights /= weights.sum()
        self.velocity_weights = weights
        self.initial[0, b.xmax_index - self.offset] = weights
        self.initial[1, b.xmax_index + self.offset] = weights
        self.initial_signed = self.initial[1] - self.initial[0]
        self.window = b.times >= cfg.tmin
        self.observed_time = b.dt * self.window.sum()

    def unpack(self, policy, n, mi):
        b = self.base
        return np.unpackbits(policy[n, mi], count=b.nx * b.nv).reshape(b.shape).astype(bool)

    def initial_policy(self):
        if self.cfg.initial_policy == "lower":
            return np.zeros(self.policy_shape, dtype=np.uint8)
        if self.cfg.initial_policy == "upper":
            return np.full(self.policy_shape, 255, dtype=np.uint8)
        if self.cfg.initial_policy == "random":
            return np.random.default_rng(self.cfg.seed).integers(
                0, 256, size=self.policy_shape, dtype=np.uint8)
        raise ValueError(self.cfg.initial_policy)

    def forward(self, policy, store_signed=True):
        b, cfg = self.base, self.cfg
        mu = self.initial.copy()
        projected = np.empty((2, b.nt, b.nx))
        cemetery = np.empty((2, b.nt))
        signed = np.empty((b.nt, b.nx, b.nv)) if store_signed else None
        total = np.empty((b.nt, b.nx, b.nv)) if store_signed else None
        minimum = 0.0
        maximum_mass_gain = 0.0
        for n in range(b.nt):
            projected[:, n] = mu.sum(axis=2)
            mass = mu.sum(axis=(1, 2))
            cemetery[:, n] = 1.0 - mass
            if store_signed:
                signed[n] = mu[1] - mu[0]
                total[n] = mu[1] + mu[0]
            tail_k = np.where(self.unpack(policy, n, b.nm), cfg.upper, cfg.lower)
            collision = mu * (1.0 - 2.0 * b.dt * b.tail_rate * tail_k)[None]
            for mi, rate in enumerate(b.rates):
                m = mi + 1
                k = np.where(self.unpack(policy, n, mi), cfg.upper, cfg.lower)
                amount = b.dt * rate * k[None] * mu
                collision -= 2.0 * amount
                if m < b.nv:
                    collision[:, :, m:] += amount[:, :, :-m]
                    collision[:, :, :-m] += amount[:, :, m:]
            minimum = min(minimum, float(collision.min()))
            mu = np.stack([b.transport_pushforward(collision[i]) for i in range(2)])
            maximum_mass_gain = max(
                maximum_mass_gain, float(np.max(mu.sum(axis=(1, 2)) - mass)))
        return projected, cemetery, signed, total, {
            "minimum_state_mass": minimum,
            "maximum_mass_gain": maximum_mass_gain,
            "final_survival": mu.sum(axis=(1, 2)).tolist(),
        }

    def decoder(self, projected, cemetery):
        r = np.sign(projected[1] - projected[0])
        dead = np.sign(cemetery[1] - cemetery[0])
        r[~self.window] = 0
        dead[~self.window] = 0
        return r, dead

    def backward_sweep(self, old_policy, old_signed, old_total, reward, dead_reward):
        b, cfg = self.base, self.cfg
        new_policy = np.empty_like(old_policy)
        # Value is centered at the cemetery value, so outside receivers are zero.
        value = np.zeros(b.shape)
        survival_value = np.zeros(b.shape)
        changed = 0
        for n in range(b.nt - 1, -1, -1):
            shear = b.transport_pullback(value)
            survival_shear = b.transport_pullback(survival_value)
            signed = old_signed[n]
            total = old_total[n]
            delta = -2.0 * shear
            survival_delta = -2.0 * survival_shear
            score = signed * delta + cfg.survival_bonus * total * survival_delta
            old_high = self.unpack(old_policy, n, b.nm)
            high = np.where(score == 0.0, old_high, score > 0.0)
            changed += int(np.count_nonzero(high != old_high))
            new_policy[n, b.nm] = np.packbits(high.ravel())
            tail_k = np.where(high, cfg.upper, cfg.lower)
            current = shear + b.dt * b.tail_rate * tail_k * delta
            survival_current = survival_shear + b.dt * b.tail_rate * tail_k * survival_delta
            for mi, rate in enumerate(b.rates):
                delta = b.difference(shear, mi + 1)
                survival_delta = b.difference(survival_shear, mi + 1)
                score = signed * delta + cfg.survival_bonus * total * survival_delta
                old_high = self.unpack(old_policy, n, mi)
                high = np.where(score == 0.0, old_high, score > 0.0)
                changed += int(np.count_nonzero(high != old_high))
                new_policy[n, mi] = np.packbits(high.ravel())
                k = np.where(high, cfg.upper, cfg.lower)
                current += b.dt * rate * k * delta
                survival_current += b.dt * rate * k * survival_delta
            current += b.dt * (reward[n, :, None] - dead_reward[n])
            survival_current += b.dt * float(self.window[n])
            value = current
            survival_value = survival_current
        objective = np.sum(self.initial_signed * value)
        objective += cfg.survival_bonus * np.sum(self.initial.sum(axis=0) * survival_value)
        return new_policy, float(objective), changed

    def signed_objective(self, projection, cemetery, reward, dead_reward):
        objective = self.base.dt * (
            np.sum((projection[1] - projection[0]) * reward)
            + np.sum((cemetery[1] - cemetery[0]) * dead_reward))
        objective += self.cfg.survival_bonus * self.base.dt * projection[:, self.window].sum()
        return float(objective)

    def statistics(self, projected, cemetery):
        b = self.base
        window = self.window
        masses = b.dt * projected[:, window].sum(axis=(1, 2))
        common = b.dt * np.minimum(projected[0, window], projected[1, window]).sum()
        dead_common = b.dt * np.minimum(cemetery[0, window], cemetery[1, window]).sum()
        l1 = b.dt * (
            np.abs(projected[1, window] - projected[0, window]).sum()
            + np.abs(cemetery[1, window] - cemetery[0, window]).sum())
        identity_error = abs(common + dead_common - (self.observed_time - l1 / 2))
        return {
            "physical_occupation_mass": masses.tolist(),
            "physical_common_mass": float(common),
            "physical_overlap_fraction": float(2 * common / masses.sum()),
            "cemetery_common_mass": float(dead_common),
            "total_common_mass": float(common + dead_common),
            "total_tv_fraction": float(l1 / (2 * self.observed_time)),
            "signed_l1_objective": float(l1),
            "full_objective": float(l1 + self.cfg.survival_bonus * masses.sum()),
            "common_mass_identity_error": float(identity_error),
        }


def run(cfg, output):
    started = time.monotonic()
    pair = PairChain(cfg)
    b = pair.base
    policy = pair.initial_policy()
    projection, cemetery, signed, total, checks = pair.forward(policy)
    initial_projection, initial_cemetery = projection.copy(), cemetery.copy()
    baseline = {**pair.statistics(projection, cemetery), **checks}
    history = []
    previous = baseline["full_objective"]
    for iteration in range(cfg.iterations):
        reward, dead_reward = pair.decoder(projection, cemetery)
        policy, backward, changed = pair.backward_sweep(policy, signed, total, reward, dead_reward)
        del signed, total
        projection, cemetery, signed, total, checks = pair.forward(policy)
        fixed_reward = pair.signed_objective(projection, cemetery, reward, dead_reward)
        stats = pair.statistics(projection, cemetery)
        entry = {
            "iteration": iteration,
            "backward_value": backward,
            "fixed_decoder_forward_value": fixed_reward,
            "forward_backward_error": abs(backward - fixed_reward),
            "policy_gain_with_fixed_decoder": fixed_reward - previous,
            "decoder_gain": stats["full_objective"] - fixed_reward,
            "changed_policy_bits": changed,
            **stats, **checks,
        }
        history.append(entry)
        print(json.dumps(entry), flush=True)
        if min(entry["policy_gain_with_fixed_decoder"], entry["decoder_gain"]) < -1e-9:
            raise RuntimeError("Coordinate-ascent monotonicity failed")
        gain = stats["full_objective"] - previous
        previous = stats["full_objective"]
        if gain <= 1e-10 or changed == 0:
            break
    del signed, total
    result = {
        "config": asdict(cfg),
        "grid": {"nt": b.nt, "nx": b.nx, "nv": b.nv, "nm": b.nm,
                 "dt": b.dt, "dx": b.dx,
                 "actual_initial_separation": 2 * pair.offset * b.dx,
                 "observed_time": pair.observed_time,
                 "max_cfl_loss": 2 * b.dt * cfg.upper * b.total_one_side},
        "baseline": baseline,
        "final": {**pair.statistics(projection, cemetery), **checks},
        "history": history,
        "wall_seconds": time.monotonic() - started,
        "scope": "Finite chain with atomic velocity states, exact lattice transport, "
                 "common state-dependent even controls, killed velocity and shared cemetery. "
                 "No continuum lower bound, counterexample, or global optimization certificate.",
    }
    output.write_text(json.dumps(result, indent=2) + "\n")
    saved = dict(times=b.times, positions=b.x, velocities=b.vel,
                 initial_velocity_weights=pair.velocity_weights,
                 projected=projection, cemetery=cemetery,
                 initial_projected=initial_projection, initial_cemetery=initial_cemetery)
    if cfg.save_policy:
        saved["common_policy_packed"] = policy
    np.savez_compressed(output.with_suffix(".npz"), **saved)
    print(json.dumps({"saved": str(output), "final": result["final"],
                      "wall_seconds": result["wall_seconds"]}), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True, type=Path)
    ap.add_argument("--sigma", type=float, default=1.0)
    ap.add_argument("--lower", type=float, default=0.25)
    ap.add_argument("--upper", type=float, default=2.0)
    ap.add_argument("--dv", type=float, default=0.25)
    ap.add_argument("--vmax", type=float, default=6.0)
    ap.add_argument("--horizon", type=float, default=1.0)
    ap.add_argument("--tmin", type=float, default=0.5)
    ap.add_argument("--separation", type=float, default=0.5)
    ap.add_argument("--initial-inner", type=float, default=1.0)
    ap.add_argument("--initial-outer", type=float, default=2.0)
    ap.add_argument("--iterations", type=int, default=15)
    ap.add_argument("--initial-policy", choices=["lower", "upper", "random"], default="lower")
    ap.add_argument("--seed", type=int, default=271027)
    ap.add_argument("--cfl", type=float, default=0.95)
    ap.add_argument("--small-jumps", choices=["omit", "second_moment"], default="omit")
    ap.add_argument("--survival-bonus", type=float, default=2.0)
    ap.add_argument("--no-save-policy", action="store_true")
    args = ap.parse_args()
    values = vars(args)
    output = values.pop("output")
    values["save_policy"] = not values.pop("no_save_policy")
    run(PairConfig(**values), output)


if __name__ == "__main__":
    main()
