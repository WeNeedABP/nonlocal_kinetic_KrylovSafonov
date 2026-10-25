"""Finite-grid diagnostic for projected occupation, not a PDE certificate.

The Markov chain uses periodic x, killed velocity, symmetric velocity jumps,
and positive interpolation for exact free transport.  A fixed nearest-neighbor
channel represents unresolved small jumps.  Radial channel rates are chosen
in [lower, upper] by finite-horizon dynamic programming.  Alternating the
receiving set with the induced density is a local optimization, not exhaustive.
"""
from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path

import numpy as np


class Chain:
    def __init__(self, nx: int, nv: int, sigma: float, lower: float, upper: float):
        self.nx, self.nv = nx, nv
        self.sigma, self.lower, self.upper = sigma, lower, upper
        self.x = np.arange(nx) * 2 / nx - 1
        self.v = np.linspace(-2, 2, nv)
        self.dx, self.dv = 2 / nx, 4 / (nv - 1)
        self.nj = nv - 1
        self.rates = self.dv ** (-sigma) * np.arange(1, self.nj + 1) ** (-1 - sigma)
        self.small = lower * self.dv ** (-sigma) / (2 - sigma)
        # Include the stable tail beyond the last retained grid jump as killing.
        self.tail = 2 * lower / sigma * (self.nj * self.dv) ** (-sigma)
        self.max_rate = 2 * (upper * self.rates.sum() + self.small) + self.tail
        self.nt = max(32, math.ceil(self.max_rate / 0.65))
        self.dt = 1 / self.nt
        self.shift = self.v * self.dt / self.dx
        self.ishift = np.floor(self.shift).astype(int)
        self.frac = self.shift - self.ishift
        self.columns = np.arange(nx)[None, :]
        self.rows = np.arange(nv)[:, None]
        self.plus = (self.columns + self.ishift[:, None]) % nx
        self.plus1 = (self.plus + 1) % nx

    def backward_transport(self, u):
        return ((1 - self.frac[:, None]) * u[self.rows, self.plus]
                + self.frac[:, None] * u[self.rows, self.plus1])

    def forward_transport(self, p):
        out = np.zeros_like(p)
        np.add.at(out, (self.rows, self.plus), p * (1 - self.frac[:, None]))
        np.add.at(out, (self.rows, self.plus1), p * self.frac[:, None])
        return out

    @staticmethod
    def second_difference(u, j):
        out = -2 * u
        out = out.copy()
        out[j:] += u[:-j]
        out[:-j] += u[j:]
        return out

    def backward(self, receiving):
        u = np.zeros((self.nv, self.nx))
        hist = np.zeros((self.nt, self.nv, self.nx))
        for i in range(self.nt - 1, -1, -1):
            transported = self.backward_transport(u)
            hist[i] = transported
            out = transported * (1 - self.dt * self.tail)
            out += self.dt * self.small * self.second_difference(transported, 1)
            for j, rate in enumerate(self.rates, 1):
                diff = self.second_difference(transported, j)
                coefficient = np.where(diff > 0, self.upper, self.lower)
                out += self.dt * rate * coefficient * diff
            u = out + self.dt * receiving[i][None, :]
        return u, hist

    def forward(self, hist):
        p = np.zeros((self.nv, self.nx))
        p[self.nv // 2, self.nx // 2] = 1
        density = np.zeros((self.nt, self.nx))
        min_mass, max_mass, min_value = 1.0, 1.0, 0.0
        for i in range(self.nt):
            density[i] = p.sum(axis=0) / self.dx
            out = p * (1 - self.dt * self.tail)
            for j in range(1, self.nj + 1):
                diff = self.second_difference(hist[i], j)
                coefficient = np.where(diff > 0, self.upper, self.lower)
                amount = self.dt * self.rates[j - 1] * coefficient * p
                if j == 1:
                    amount += self.dt * self.small * p
                out -= 2 * amount
                out[j:] += amount[:-j]
                out[:-j] += amount[j:]
            p = self.forward_transport(out)
            mass = float(p.sum())
            min_mass, max_mass = min(min_mass, mass), max(max_mass, mass)
            min_value = min(min_value, float(p.min()))
        return density, {"min_mass": min_mass, "max_mass": max_mass,
                         "minimum_probability": min_value}

    def run(self, fraction: float, iterations: int, seed: int, mode: str):
        rng = np.random.default_rng(seed)
        k = max(1, round(self.nx * fraction))
        active = np.arange(self.nt) * self.dt >= 0.25
        receiving = np.zeros((self.nt, self.nx), dtype=bool)
        if mode == "central":
            inds = np.argsort(abs(self.x))[:k]
            receiving[np.ix_(active, inds)] = True
        elif mode == "random":
            for i in np.flatnonzero(active):
                receiving[i, rng.choice(self.nx, k, replace=False)] = True
        elif mode == "stripes":
            inds = np.floor(np.arange(k) * self.nx / k).astype(int)
            receiving[np.ix_(active, inds)] = True
        else:
            raise ValueError(mode)
        values = []
        start = time.monotonic()
        checks = None
        for _ in range(iterations):
            u, hist = self.backward(receiving)
            density, checks = self.forward(hist)
            value = float(u[self.nv // 2, self.nx // 2])
            integral = float((density * receiving).sum() * self.dx * self.dt)
            if abs(value - integral) > 1e-10:
                raise AssertionError((value, integral))
            if checks["minimum_probability"] < -1e-13 or checks["max_mass"] > 1 + 1e-12:
                raise AssertionError(checks)
            values.append(value)
            new = np.zeros_like(receiving)
            for i in np.flatnonzero(active):
                # Stable tie handling makes runs reproducible.
                inds = np.argsort(-density[i], kind="stable")[:k]
                new[i, inds] = True
            if np.array_equal(new, receiving):
                break
            receiving = new
        return {"nx": self.nx, "nv": self.nv, "nt": self.nt,
                "sigma": self.sigma, "lower": self.lower, "upper": self.upper,
                "receiving_columns": k, "fraction": k / self.nx,
                "receiving_measure": float(active.sum() * self.dt * k * self.dx),
                "active_duration": float(active.sum() * self.dt),
                "initial_mode": mode, "seed": seed, "values": values,
                "last_value": values[-1], "checks": checks,
                "elapsed_seconds": time.monotonic() - start}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nx", type=int, default=64)
    parser.add_argument("--nv", type=int, default=33)
    parser.add_argument("--sigma", type=float, default=1.0)
    parser.add_argument("--lower", type=float, default=0.2)
    parser.add_argument("--upper", type=float, default=1.0)
    parser.add_argument("--iterations", type=int, default=8)
    parser.add_argument("--fractions", type=float, nargs="+", default=[0.25, 0.125, 0.0625, 0.03125])
    parser.add_argument("--modes", nargs="+", default=["central", "stripes", "random"])
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    chain = Chain(args.nx, args.nv, args.sigma, args.lower, args.upper)
    results = []
    for fraction in args.fractions:
        for mode in args.modes:
            result = chain.run(fraction, args.iterations, 20261025, mode)
            results.append(result)
            Path(args.out).write_text(json.dumps({"scope": __doc__, "results": results}, indent=2) + "\n")
            print(json.dumps({k: result[k] for k in ("nx", "nv", "fraction", "initial_mode", "last_value", "elapsed_seconds")}), flush=True)


if __name__ == "__main__":
    main()
