"""Actual-prior relaxed-current diagnostics; floating point, not a proof.

Imports only GaussianRule/crossings from the unchanged root module.
All source weights and posterior means are from the SAME finite Gaussian
prior. Receiving effective heights are independently relaxed as in GBF.
Mixture crossing layers are explicit, including proposal-mixture layers.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.special import logsumexp

ROOT_MODULE = Path(__file__).with_name("root_unweighted_gaussian_current_probe.py")
spec = importlib.util.spec_from_file_location("root_gaussian_helpers", ROOT_MODULE)
helpers = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helpers)


def layers(centers, logweights):
    centers = np.asarray(centers)
    logweights = np.asarray(logweights)
    keep = np.isfinite(logweights)
    centers, logweights = centers[keep], logweights[keep]
    out = []
    a = logweights - centers * centers / 2
    for j in range(len(centers)):
        for k in range(j):
            slope = centers[j] - centers[k]
            if slope:
                cross = (a[k] - a[j]) / slope
                out.extend(cross + np.array([-12., -4., -1., 0., 1., 4., 12.]) / abs(slope))
    return np.unique(out)


class Relaxed:
    def __init__(self, p, positions, base_cost, feature_cost, order=32, floor_cost=None):
        self.p = p
        self.m = 2 / p
        self.q = self.m / (self.m - 1)
        self.x = np.asarray(positions) / np.sqrt(p)
        self.logmu = -np.asarray(base_cost) / p
        self.logmu -= logsumexp(self.logmu)
        lf = -np.asarray(feature_cost) / p
        if floor_cost is not None:
            lf = np.logaddexp(lf, -floor_cost / p)
        self.lognu = self.logmu + lf
        self.active = np.flatnonzero(np.isfinite(self.lognu))
        self.rule = helpers.GaussianRule(order, radius=12.)
        self.breaks = np.unique(np.r_[layers(self.x, self.logmu), layers(self.x, self.lognu)])
        self.slopes = np.unique(((1-p) * (self.x[:, None] - self.x[self.active][None, :])).ravel())
        self.proposal_breaks = layers(self.slopes, np.zeros(len(self.slopes)))
        self.I, self.V, self.logB = self.entropy_and_old_backprojection()

    def arrays(self, y):
        exponent = y[..., None] * self.x - self.x ** 2 / 2
        lb = exponent + self.logmu
        la = exponent + self.lognu
        lp, ln = logsumexp(lb, axis=-1), logsumexp(la, axis=-1)
        pb, pa = np.exp(lb-lp[..., None]), np.exp(la-ln[..., None])
        score = (pa-pb) @ self.x
        return ln-lp, score, la-ln[..., None]

    def entropy_and_old_backprojection(self):
        slot_logs = [[] for _ in self.x]
        fisher = 0.
        for j, center in enumerate(self.x):
            y, weights = self.rule.at(center, self.breaks)
            ell, score, logposterior = self.arrays(y)
            lw = self.logmu[j] + np.log(weights) + self.p * ell
            for k in self.active:
                slot_logs[k].append(lw + logposterior[:, k])
            fisher += np.sum(np.exp(lw) * score * score)
        logI_source = np.full(len(self.x), -np.inf)
        for k in self.active:
            logI_source[k] = logsumexp(np.concatenate(slot_logs[k]))
        logI = logsumexp(logI_source)
        logB = np.full(len(self.x), np.nan)
        logB[self.active] = logI_source[self.active] - self.lognu[self.active]
        return float(np.exp(logI)), float(self.p*(1-self.p)*fisher), logB

    def backprojection(self, mean):
        logs = []
        for slope in self.slopes:
            points = np.r_[self.breaks, mean + self.proposal_breaks]
            y, weights = self.rule.at(mean+slope, points)
            ell, _, _ = self.arrays(y)
            z = y - mean
            logproposal = logsumexp(-(z[:, None]-self.slopes)**2/2, axis=-1)
            logproposal -= np.log(len(self.slopes))
            logs.append(-(1-self.p)*ell-z*z/2-logproposal
                        +np.log(weights)-np.log(len(self.slopes)))
        return float(logsumexp(np.concatenate(logs)))

    def shifted_entropy(self, shift):
        logs = []
        for j, center in enumerate(self.x):
            y, weights = self.rule.at(center+shift, self.breaks)
            ell, _, _ = self.arrays(y)
            logs.append(self.logmu[j]+np.log(weights)+self.p*ell)
        return float(np.exp(logsumexp(np.concatenate(logs))))

    def mark(self, shift):
        logC = np.array([self.backprojection(self.x[j]+shift) for j in self.active])
        logcross = (self.lognu[self.active] + self.q*self.logB[self.active]
                    +(1-self.q)*logC)
        cross = float(np.exp(logsumexp(logcross)))
        shifted = self.shifted_entropy(shift)
        return self.I+(1-self.p)*shifted-(2-self.p)*cross

    def run(self, variance_scale=1., outer_order=16):
        # eta=sqrt(p)*W has variance variance_scale. Include limiting geometry
        # and narrow crossing layers in this separate Gaussian quadrature.
        scale = np.sqrt(variance_scale)
        points = []
        for j in self.active:
            points.extend(np.sqrt(self.p)*(self.breaks-self.x[j])/scale)
        outer = helpers.GaussianRule(outer_order, radius=10.)
        normal, weights = outer.at(0., points)
        marks = np.array([self.mark(scale*z/np.sqrt(self.p)) for z in normal])
        value = float(np.dot(weights, marks))
        check = max(abs(self.backprojection(self.x[j])-self.logB[j]) for j in self.active)
        return dict(p=self.p, I=self.I, V=self.V, gaussian_current=value,
                    current_over_fisher=value/max(self.V, 1e-300),
                    variance_scale=variance_scale, order=len(self.rule.nodes),
                    outer_order=outer_order, max_old_logB_discrepancy=float(check),
                    min_sampled_oriented_current=float(np.min(marks)),
                    sampled_mark_count=len(normal))


def cases():
    # Gaussian noise variance is one; positions below are rescaled by 1/sqrt(p).
    return [
        ("rare_pair", [-1., 0., 1.], [1., 0., 1.], [0., np.inf, 0.]),
        ("fixed_pair", [-1., 0., 1.], [0., 0., 0.], [0., np.inf, 0.]),
        ("small_fixed_pair", [-.25, 0., .25], [0., 0., 0.], [0., np.inf, 0.]),
        ("asymmetric_three", [-1.4, 0., .8], [.7, 0., .2], [.1, 1.2, 0.]),
        ("four_levels", [-1.8, -.5, .4, 1.5], [.2, 0., .15, .6], [0., 1.1, .4, .05]),
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--order", type=int, default=24)
    parser.add_argument("--outer-order", type=int, default=10)
    parser.add_argument("--p", type=float, nargs="+", default=[.1, .02])
    parser.add_argument("--case", nargs="*", default=[])
    args = parser.parse_args()
    rows = []
    for name, pos, base, feature in cases():
        if args.case and name not in args.case:
            continue
        for p in args.p:
            model = Relaxed(p, pos, base, feature, order=args.order)
            result = model.run(outer_order=args.outer_order)
            result.update(name=name, scaled_positions=pos, base_cost=base,
                          feature_cost=[None if not np.isfinite(x) else x for x in feature])
            rows.append(result)
            print(json.dumps(result), flush=True)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(dict(scope=__doc__, rows=rows), indent=2)+"\n")


if __name__ == "__main__":
    main()
