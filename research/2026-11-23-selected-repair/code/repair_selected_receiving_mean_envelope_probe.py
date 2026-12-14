"""Common-dual worst-receiver diagnostic for RME37, not a native proof.

The old Gaussian prior and Euler coefficients use the root's resolved
reader module unchanged. Only the finite annulus is controlled. The
small core keeps the sending feature, while the exterior tail has zero
colored features. Its exact curvature contributes to c0, source J, and
the background; it receives NO excess-row gain. Gaussian quadrature and
the core/tail asymptotics are floating point, not certified bounds.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize_scalar
from scipy.special import gammaln

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


mod = module("resolved_mean_envelope", "root_unweighted_gaussian_current_resolved.py")
knap = module("knapsack_mean_envelope", "root_unweighted_actual_knapsack_probe.py")


class SourceEnvelope:
    """Normalized receiving features s=u_receiver/u_sender, cap=1/u."""

    def __init__(self, model, source, marks=240, a=1., delta=.1,
                 kappa=.025, reference=3., extra=0., tail_factor=3e3):
        self.model = model
        self.source = source
        self.a, self.delta, self.kappa = a, delta, kappa
        self.reference = reference
        self.upper = reference + 2*kappa + extra
        self.k = model.k
        self.cap = 1/model.u[source]
        self.logcap = np.log(self.cap)
        nodes, weights = leggauss(marks)
        spread = max(1., np.ptp(model.x))
        self.w0 = 2e-4/spread
        self.w1 = tail_factor*max(1., self.k/spread)
        low, high = np.log(self.w0), np.log(self.w1)
        self.lw = (low+high)/2+(high-low)*nodes/2
        self.weights = (high-low)*weights/2
        w = np.exp(self.lw)
        own = model.base_one(model.x[source], source)
        col = model.colored_one(model.x[source], source)
        self.old_base = float(own[0])
        self.C = float(np.exp(col[0]))
        self.price = self.k*self.C
        means = model.x[source]+np.array([1., -1.])[:, None]*model.rho*w
        ar, br = model.test_many(means, source)
        self.B = np.sum(ar[..., 0], axis=0)-2*self.old_base
        logs = br[..., 0]
        self.loglo = np.min(logs, axis=0)
        self.loghi = np.max(logs, axis=0)
        diff = (self.loghi-self.loglo)/(self.k-1)
        self.ratio = np.exp(-diff)
        self.mstar = self.cap*(1+self.ratio)
        self.zstar = self.k*np.log(self.mstar/2)
        # M(2) for the unconstrained harmonic allocation, avoiding a k log2
        # cancellation when the two Gaussian coefficients almost agree.
        self.logeff = (self.loglo+np.log(2.)
                       -(self.k-1)*np.log1p(.5*np.expm1(-diff)))
        self.log_cap_cost = self.loglo+self.k*self.logcap
        # Fixed core: both actual receiving features equal their sending u.
        self.core_coefficient = model.rho**2*(own[2]+self.C*col[2])
        # Fixed exterior: both colored features are zero, so d=2 exactly.
        # The displayed raw tail is its true limiting base coefficient.
        jlo, jhi = np.argmin(model.x), np.argmax(model.x)
        base_limit = (model.mu[source]/model.uc*(1-model.p)
                      *(model.u[jlo]**model.c+model.u[jhi]**model.c))
        self.tail_raw = float(base_limit-2*self.old_base-2*self.C)
        self.tail_curvature = 2.

    def mean_cost(self, z):
        """z=k log(m/2); use expm1 for exact tiny central curvature."""
        z = np.asarray(z)
        zz = z/self.k
        em = np.expm1(zz)
        mean = 2*(1+em)
        d = -2*em
        uncapped = z <= self.zstar
        logM = self.logeff+z
        logprime = np.log(self.k)+logM-(np.log(2.)+zz)
        if np.any(~uncapped):
            # In the capped branch m-cap is positive. The central expansion
            # retains tiny changes even if floating-point m rounds to two.
            if self.cap < 2:
                base = 2-self.cap
                ratio = 2*em/base
                with np.errstate(divide="ignore", invalid="ignore"):
                    ld = np.log(base)+np.log1p(ratio)
            else:
                with np.errstate(divide="ignore", invalid="ignore"):
                    ld = np.log(mean-self.cap)
            capped_log = np.logaddexp(self.log_cap_cost, self.loghi+self.k*ld)
            capped_prime = np.log(self.k)+self.loghi+(self.k-1)*ld
            logM = np.where(uncapped, logM, capped_log)
            logprime = np.where(uncapped, logprime, capped_prime)
        M = np.exp(np.minimum(logM, 460.))
        A = self.B+M-2*self.C
        return A, d, logprime

    def value(self, z, lam):
        A, d, lp = self.mean_cost(z)
        g = A-lam*d
        value = (self.a*A+self.a*self.price*d
                 +self.delta*self.price*np.abs(d)
                 +(self.price+lam)*(-self.reference*np.maximum(-d, 0.)
                                   +2*self.kappa*np.abs(d))
                 +self.upper*np.maximum(g, 0.))
        return value, A, d, g, lp

    def minimized(self, lam, iterations=116):
        """Convex bisection separately on both curvature-sign halves."""
        count = len(self.B)
        iterations = max(iterations, int(np.ceil(np.log2(1+abs(lam))))+60)
        candidates = []
        # At lambda as large as 1e24*price, the artificial m~0 error is tiny.
        zlow = -np.maximum(self.k*(90.+np.log1p(abs(lam))),
                           np.maximum(self.logeff, 0.)+100.)
        for sign, left, right in [(1., zlow, 0.), (-1., 0., self.k*self.logcap)]:
            lo, hi = np.broadcast_to(left, (count,)).copy(), np.broadcast_to(right, (count,)).copy()
            gamma = 2*self.kappa if sign > 0 else self.reference-2*self.kappa
            for _ in range(iterations):
                zz = (lo+hi)/2
                _, _, _, g, lp = self.value(zz, lam)
                q = np.where(g > 0, self.upper, 0.)
                target = (self.a*self.price+sign*self.delta*self.price
                          +(self.price+lam)*gamma-q*lam)
                with np.errstate(divide="ignore", invalid="ignore"):
                    decreasing = ((target > 0)
                                  & (lp < np.log(np.maximum(target, 1e-300))
                                     -np.log(self.a+q)))
                lo = np.where(decreasing, zz, lo)
                hi = np.where(decreasing, hi, zz)
            candidates.extend([(lo+hi)/2, np.broadcast_to(left, (count,)).copy(),
                               np.broadcast_to(right, (count,)).copy()])
        vals = [self.value(z, lam) for z in candidates]
        # Include the literal zero-receiver endpoint, without a logarithmic
        # approximation even when the old colored tail is astronomic.
        A0 = self.B-2*self.C
        d0 = np.full(count, 2.)
        g0 = A0-2*lam
        v0 = (self.a*A0+2*self.a*self.price+2*self.delta*self.price
              +4*self.kappa*(self.price+lam)+self.upper*np.maximum(g0, 0.))
        candidates.append(np.full(count, -np.inf))
        vals.append((v0, A0, d0, g0, np.full(count, -np.inf)))
        which = np.argmin(np.array([v[0] for v in vals]), axis=0)
        indices = np.arange(count)
        picked = [np.array([v[j] for v in vals])[which, indices] for j in range(5)]
        z = np.array(candidates)[which, indices]
        return (*picked, z)

    def stable_weights(self, sigma):
        constant = np.exp(gammaln(1+sigma))*np.sin(np.pi*sigma/2)/np.pi
        weights = constant*self.weights*np.exp(-sigma*self.lw)
        tail = constant*self.w1**(-sigma)/sigma
        core = (constant*self.a*self.core_coefficient
                *self.w0**(2-sigma)/(2-sigma))
        jout = self.tail_curvature*tail
        c0 = 2*self.kappa*jout
        exterior = (core+tail*(self.a*(self.tail_raw+self.price*self.tail_curvature)
                              +self.delta*self.price*self.tail_curvature))
        return weights, tail, core, jout, c0, exterior

    def run(self, sigmas, lambda_grid=81):
        scale = max(self.price, 1e-280)
        at_zero = self.minimized(0.)
        ceilings = {}
        gamma_down = self.reference-2*self.kappa
        lower_debit = ((self.a+gamma_down)*np.maximum(2*self.C-self.B, 0.)
                       +2*self.price*max(self.a-self.delta+gamma_down, 0.)*(self.cap-1))
        for sigma in sigmas:
            weights, _, _, _, c0, exterior = self.stable_weights(sigma)
            zero_value = exterior+self.price*c0+np.dot(weights, at_zero[0])
            ceilings[sigma] = max(0., (zero_value-exterior-self.price*c0
                                      +np.dot(weights, lower_debit))/c0)
        upper_ratio = max(1., max(ceilings.values())/scale)
        logs = np.linspace(-8., np.log10(upper_ratio)+.05, lambda_grid)
        ratios = np.r_[0., 10.**logs]
        data = [at_zero]+[self.minimized(scale*r) for r in ratios[1:]]
        out = []
        for sigma in sigmas:
            weights, tail, core, jout, c0, exterior = self.stable_weights(sigma)

            def total(lam, detail=None):
                chosen = self.minimized(lam) if detail is None else detail
                return float(exterior+(self.price+lam)*c0+np.dot(weights, chosen[0]))

            samples = np.array([total(scale*r, dat) for r, dat in zip(ratios, data)])
            choices = [(float(samples[0]), 0., data[0], "zero")]
            # Refine every detected local minimum in log(lambda/price).
            for j in range(1, len(samples)-1):
                if samples[j] <= samples[j-1] and samples[j] <= samples[j+1]:
                    lo = logs[max(0, j-2)]
                    hi = logs[min(len(logs)-1, j)]
                    fit = minimize_scalar(lambda x: total(scale*10.**x),
                                          bounds=(lo, hi), method="bounded",
                                          options={"xatol": 2e-8, "maxiter": 80})
                    lam = scale*10.**float(fit.x)
                    detail = self.minimized(lam)
                    choices.append((total(lam, detail), lam, detail, "refined"))
            best_index = int(np.argmin(samples))
            choices.append((float(samples[best_index]), scale*ratios[best_index],
                            data[best_index], "grid"))
            best, lam, detail, method = min(choices, key=lambda x: x[0])
            _, A, d, g, _, z = detail
            J = float(np.dot(weights, np.abs(d))+jout)
            nminus = float(np.dot(weights, np.maximum(-d, 0.)))
            capacity = c0-self.reference*nminus+2*self.kappa*(J-jout)
            opt, row = knap.knapsack(A, d, weights, self.upper, capacity)
            background = (core+float(np.dot(weights, self.a*(A+self.price*d)))
                          +tail*self.a*(self.tail_raw+self.price*self.tail_curvature))
            source = self.delta*self.price*J
            actual = float(background+source+self.price*capacity+opt["value"])
            selected_up = float(np.dot(weights, np.where(d >= 0, row*(A+self.price*d), 0.)))
            selected_down = float(np.dot(weights, np.where(d < 0, row*(A+self.price*d), 0.)))
            alternate = background+source+selected_up+selected_down+self.price*opt["slack"]
            # The tested lambda is a dual upper bound for this recovered field.
            recovered_dual = (background+source+(self.price+lam)*capacity
                              +self.upper*np.dot(weights, np.maximum(A-lam*d, 0.)))
            out.append(dict(sigma=sigma, source=self.source,
                complete_relaxed_envelope_sample=float(best),
                complete_recovered_actual_knapsack=actual,
                tested_lambda=float(lam), tested_lambda_over_price=float(lam/scale),
                selected_optimizer=opt, lambda_search_method=method,
                selected_up_excess=selected_up, selected_down_excess=selected_down,
                background_completed=float(background), source_reserve=float(source),
                source_capacity=float(capacity), full_J=float(J), negative_capacity=nminus,
                c0_exterior_J=float(c0), tail_J=float(jout), tail_weight=float(tail),
                core_background=float(core), source_price=float(self.price),
                current_identity_error=float(abs(actual-alternate)),
                envelope_identity_error=float(abs(best-recovered_dual)),
                tested_dual_gap=float(best-actual),
                outer_grid_min_index=best_index, outer_grid_size=len(samples),
                outer_grid_last=float(samples[-1]),
                outer_analytic_finite_grid_ceiling=float(ceilings[sigma]),
                outer_grid_upper_lambda=float(scale*ratios[-1]),
                core_and_tail="fixed_sending_core_zero_feature_tail_asymptotic_background_no_control",
                minimum_source_mean=float(np.min(2-d)), maximum_source_mean=float(np.max(2-d)),
                raw_negative_mark_fraction=float(np.mean(A < 0)),
                active_threshold_relative_residual=float(np.min(np.abs(g)/(1+np.abs(A)+np.abs(lam*d))))))
        return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--p", type=float, nargs="+", default=[.02, .0002])
    parser.add_argument("--sigma", type=float, nargs="+", default=[.6, 1., 1.4, 1.8])
    parser.add_argument("--critical", action="store_true")
    parser.add_argument("--rare", action="store_true")
    parser.add_argument("--order", type=int, default=24)
    parser.add_argument("--marks", type=int, default=180)
    parser.add_argument("--lambda-grid", type=int, default=57)
    parser.add_argument("--extra", type=float, default=0.)
    args = parser.parse_args()
    allrows, checks = [], []
    for p in args.p:
        D = 1/np.sqrt(p) if args.critical else 1.
        masses = [.4995, .001, .4995] if args.rare else [.25, .5, .25]
        heights = [np.exp(-.001/4), np.exp(-1/4), np.exp(-.001/4)] if args.rare else [.999]*3
        model = mod.Model(p, [-D, 0., D], masses, heights, [0, 1, 0], order=args.order)
        N, fisher = model.entropy()
        colored = sum(np.exp(model.colored_one(model.x[j], j)[0]) for j in range(3))
        checks.append(dict(p=p, N=N, colored_sum=float(colored),
                           colored_identity_relative_error=float(abs(colored-p*N)/(p*N))))
        per_source = []
        for j in range(3):
            env = SourceEnvelope(model, j, marks=args.marks, extra=args.extra)
            rr = env.run(args.sigma, lambda_grid=args.lambda_grid)
            per_source.extend(rr)
            print(json.dumps(dict(p=p, source=j, completed=True,
                selected={r["sigma"]:r["complete_recovered_actual_knapsack"] for r in rr},
                max_dual_gap=max(r["tested_dual_gap"] for r in rr))), flush=True)
        for sigma in args.sigma:
            rows = [r for r in per_source if r["sigma"] == sigma]
            total = sum(r["complete_recovered_actual_knapsack"] for r in rows)
            allrows.append(dict(p=p, sigma=sigma, c=model.c, k=model.k,
                centers=list(model.x), heights=list(model.u), masses=list(model.mu),
                N_over_Uc=N, fisher_over_Uc_kappa_squared=fisher,
                complete_selected_current=total,
                selected_negative_over_pN=max(0., -total)/(p*N),
                selected_over_power_fisher=total/max(p**(sigma/2)*fisher, 1e-300),
                sources=rows))
        print(json.dumps(dict(p=p, critical=args.critical,
            negative_over_pN={r["sigma"]:r["selected_negative_over_pN"]
                             for r in allrows if r["p"] == p})), flush=True)
    sha = {}
    for filename in [Path(__file__).name, "root_unweighted_gaussian_current_resolved.py",
                     "root_unweighted_gaussian_current_probe.py",
                     "root_unweighted_actual_knapsack_probe.py"]:
        data = (HERE/filename).read_bytes()
        sha[filename] = hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    payload = dict(status="floating_point_static_common_dual_receiving_relaxation_not_native_history_or_proof",
        parameters=vars(args) | {"output": str(args.output)}, source_git_blobs=sha,
        receiving_scope="finite_annulus_relaxed_both_mean_signs_true_caps; fixed_exterior_J_retained",
        identities=checks, rows=allrows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2)+"\n")


if __name__ == "__main__":
    main()
