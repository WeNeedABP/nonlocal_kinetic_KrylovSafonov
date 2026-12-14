"""Unweighted actual-Gaussian power-current/Fisher diagnostics, not proofs.

The source atoms lie on distinct spatial sheets, all at velocity zero.
Their colored cap features use the SAME unweighted prior P=K mu. Each
sheet's receiving feature is minimized over its true [0,1] cap, including
all paired-mean branches. This relaxation does not construct a native
history or the optimizing physical row. Source-independent q and the
worst source/mark-dependent q in [1,b] can both be tested.

Gaussian quadrature is split at all mixture crossings. Reciprocal
colored Euler tests use a Gaussian-mixture importance proposal covering
every asymptotic log-ratio slope. These are floating-point diagnostics;
core and far-tail asymptotics and Gaussian tail truncation are not
interval-certified error bounds.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gammaln, logsumexp


def crossings(centers, logweights):
    x = np.asarray(centers)
    a = np.asarray(logweights) - .5*x*x
    out = []
    for j in range(len(x)):
        for h in range(j):
            if x[j] != x[h]:
                out.append((a[h]-a[j])/(x[j]-x[h]))
    return np.unique(out)


class GaussianRule:
    def __init__(self, order=40, radius=12.):
        self.nodes, self.weights = leggauss(order)
        self.radius = radius

    def at(self, mean, breakpoints):
        cuts = np.asarray(breakpoints)-mean
        cuts = cuts[np.abs(cuts) < self.radius]
        # Fixed subdivisions ensure broad smooth regions are also resolved.
        cuts = np.unique(np.r_[-self.radius, cuts,
                                np.arange(-9., 10., 3.), self.radius])
        mid = (cuts[:-1]+cuts[1:])/2
        rad = np.diff(cuts)/2
        z = (mid[:, None]+rad[:, None]*self.nodes).ravel()
        w = (rad[:, None]*self.weights).ravel()
        w *= np.exp(-z*z/2)/np.sqrt(2*np.pi)
        return mean+z, w


class Model:
    def __init__(self, p, centers, masses, heights, colors,
                 c=4., order=40, rho=.8):
        self.p = float(p)
        self.c = float(c)
        self.k = self.c/self.p
        self.x = np.asarray(centers, dtype=float)
        self.mu = np.asarray(masses, dtype=float)
        self.u = np.asarray(heights, dtype=float)
        self.colors = np.asarray(colors, dtype=int)
        self.rho = float(rho)
        self.rule = GaussianRule(order)
        self.logbase = np.log(self.mu)
        self.logcolor = self.logbase+self.k*np.log(self.u)
        self.uc = float(np.dot(self.mu, self.u**self.c))
        self.breaks = self.breakpoints(self.x)

    def breakpoints(self, x):
        ans = [crossings(x, self.logbase)]
        for color in (0, 1):
            mask = self.colors == color
            ans.append(crossings(x[mask], self.logcolor[mask]))
        return np.unique(np.concatenate(ans))

    def arrays(self, y, centers=None):
        x = self.x if centers is None else np.asarray(centers)
        a = y[..., None]*x-.5*x*x
        lb = a+self.logbase
        lp = logsumexp(lb, axis=-1)
        wp = np.exp(lb-lp[..., None])
        mp = np.sum(wp*x, axis=-1)
        vp = np.sum(wp*(x-mp[..., None])**2, axis=-1)
        vals = []
        for color in (0, 1):
            mask = self.colors == color
            lc = a[..., mask]+self.logcolor[mask]
            la = logsumexp(lc, axis=-1)
            wa = np.exp(lc-la[..., None])
            ma = np.sum(wa*x[mask], axis=-1)
            va = np.sum(wa*(x[mask]-ma[..., None])**2, axis=-1)
            vals.append((la-lp, ma-mp, va-vp))
        return vals

    def base_one(self, mean, source):
        y, w = self.rule.at(mean, self.breaks)
        out = np.zeros(3)
        for ell, d, d2 in self.arrays(y):
            f = (1-self.p)*np.exp(self.p*ell)
            out += [np.dot(w, f), np.dot(w, f*self.p*d),
                    np.dot(w, f*(self.p*d2+self.p**2*d*d))]
        return self.mu[source]*out/self.uc

    def colored_one(self, mean, source):
        own = self.colors[source]
        slopes = np.unique(((1-self.p)*(self.x[:, None]
                               -self.x[self.colors == own][None, :])).ravel())
        # Uniform importance mixture in the standard-noise coordinate.
        proposal_cross = crossings(slopes, np.zeros(len(slopes)))
        all_logs = []
        all_der1 = []
        all_der2 = []
        for slope in slopes:
            points = np.r_[self.breaks, mean+proposal_cross]
            y, w = self.rule.at(mean+slope, points)
            ell, d, d2 = self.arrays(y)[own]
            z = y-mean
            logg = logsumexp(-.5*(z[:, None]-slopes)**2, axis=-1)
            logg -= np.log(len(slopes))
            logf = -(1-self.p)*ell-.5*z*z-logg
            lw = logf+np.log(w)-np.log(len(slopes))
            all_logs.append(lw)
            ld = -(1-self.p)*d
            all_der1.append(ld)
            all_der2.append(ld*ld-(1-self.p)*d2)
        ll = np.concatenate(all_logs)
        total = logsumexp(ll)
        logweight = (self.logcolor[source]+np.log(self.p)-np.log(self.uc))
        logb = logweight+total
        probabilities = np.exp(ll-total)
        # Log derivative ratios stay finite even at astronomic receivers.
        b1_over_b = np.dot(probabilities, np.concatenate(all_der1))
        b2_over_b = np.dot(probabilities, np.concatenate(all_der2))
        return np.array([logb, b1_over_b, b2_over_b])

    def test_many(self, means, source):
        shape = np.shape(means)
        flat = np.asarray(means).ravel()
        aa = np.array([self.base_one(m, source) for m in flat])
        bb = np.array([self.colored_one(m, source) for m in flat])
        return aa.reshape((*shape, 3)), bb.reshape((*shape, 3))

    def entropy(self, variance=0.):
        factor = 1-self.rho**2+self.rho**2/(1+variance)
        x = self.x*np.sqrt(factor)
        breaks = self.breakpoints(x)
        entropy = 0.
        fisher = 0.
        for j in range(len(x)):
            y, w = self.rule.at(x[j], breaks)
            for ell, d, _ in self.arrays(y, x):
                f = np.exp(self.p*ell)
                entropy += self.mu[j]*np.dot(w, f)/self.uc
                fisher += self.mu[j]*np.dot(w, f*d*d)/self.uc
        fisher *= self.rho**2*self.p*(1-self.p)
        return float(entropy), float(fisher)

    def paired(self, ar, logbr, a0, b0, cap, eta):
        """Exact r=0 capped paired dual, retaining its passive base."""
        price = self.k*b0
        if price == 0.:
            # Only floating-point underflow enters here. Its omitted absolute
            # colored mass is below the floating-point range; not a theorem.
            return np.sum(ar, axis=0)-2*a0, np.full(logbr.shape[1], -2.), np.zeros_like(logbr)
        lo = np.full(logbr.shape[1], (1-eta)*price)
        hi = np.full(logbr.shape[1], (1+eta)*price)
        for _ in range(48):
            ell = (lo+hi)/2
            ls = np.minimum(np.log(cap),
                    (np.log(ell)[None, :]-np.log(self.k)-logbr)/(self.k-1))
            s = np.exp(ls)
            smaller = np.sum(s, axis=0) < 2
            lo = np.where(smaller, ell, lo)
            hi = np.where(smaller, hi, ell)
        ell = (lo+hi)/2
        ls = np.minimum(np.log(cap),
                    (np.log(ell)[None, :]-np.log(self.k)-logbr)/(self.k-1))
        s = np.exp(ls)
        drift = np.sum(s, axis=0)-2
        # At an uncapped receiver the derivative equation gives B*s^k
        # exactly as ell*s/k. This avoids subtracting enormous logs at tails.
        capped = ls >= np.log(cap)
        colored = np.where(capped,
                    np.exp(np.minimum(700., logbr+self.k*ls)),
                    ell[None, :]*s/self.k)
        values = (np.sum(ar+colored, axis=0)-2*(a0+b0)
                  -price*drift+eta*price*np.abs(drift))
        return values, drift, s

    def run(self, row_upper, sigmas, delta=.1, mark_order=260):
        nodes, weights = leggauss(mark_order)
        spread = max(1., np.ptp(self.x))
        w0 = 2e-4/spread
        w1 = 3e3*max(1., self.k/spread)
        l0, l1 = np.log(w0), np.log(w1)
        lw = (l0+l1)/2+(l1-l0)*nodes/2
        w = np.exp(lw)
        physical_grid = np.zeros_like(w)
        core = 0.
        tail = 0.
        source_tests = []
        for j in range(len(self.x)):
            a = self.base_one(self.x[j], j)
            bb = self.colored_one(self.x[j], j)
            b0 = float(np.exp(bb[0]))
            # In a sufficiently small neighborhood the delta reserve fixes
            # the paired mean; the quadratic coefficient is exact there.
            cj = self.rho**2*(a[2]+b0*bb[2]
                      -self.k/(self.k-1)*b0*bb[1]**2)
            means = self.x[j]+np.array([1., -1.])[:, None]*self.rho*w
            ar, br = self.test_many(means, j)
            far = self.x[j]+np.array([1., -1.])[:, None]*self.rho*w1*1000
            at, bt = self.test_many(far, j)
            choices = []
            tails = []
            for q in sorted(set([1., row_upper])):
                val, drift, _ = self.paired(ar[..., 0], br[..., 0],
                                       a[0], b0, 1/self.u[j], delta/q)
                choices.append(q*val)
                tv = self.paired(at[..., 0], bt[..., 0], a[0], b0,
                                  1/self.u[j], delta/q)[0]
                tails.append(q*float(tv[0]))
            physical_grid += np.min(choices, axis=0)
            core += min(cj, row_upper*cj)
            tail += min(tails)
            source_tests.append(dict(base=float(a[0]), colored=b0,
                                     colored_logderivative=float(bb[1]),
                                     colored_second_ratio=float(bb[2]),
                                     core=float(cj)))
        nn, fisher = self.entropy()
        rows = []
        for sigma in sigmas:
            beta = sigma/2
            raw = (core*w0**(2-sigma)/(2-sigma)
                   +(l1-l0)/2*np.dot(weights, physical_grid*np.exp(-sigma*lw))
                   +tail*w1**(-sigma)/sigma)
            stable_constant = np.exp(gammaln(1+sigma))*np.sin(np.pi*sigma/2)/np.pi
            physical = float(stable_constant*raw)
            reserve = self.p**beta*fisher
            rows.append(dict(p=self.p, c=self.c, k=self.k,
                centers=list(self.x), masses=list(self.mu), heights=list(self.u),
                colors=list(map(int, self.colors)), rho=self.rho,
                sigma=sigma, row_upper=row_upper, delta=delta,
                N_over_Uc=nn, Z_over_Uc=nn-1,
                fisher_over_Uc_kappa_squared=fisher,
                physical_min_over_Uc_kappa_sigma=physical,
                physical_over_power_fisher=float(physical/max(reserve, 1e-300)),
                negative_physical_over_pN=max(0., -physical)/(self.p*nn),
                source_tests=source_tests, core=float(core), tail=float(tail),
                w_core=w0, w_tail=w1))
        return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--order', default=40, type=int)
    parser.add_argument('--marks', default=260, type=int)
    parser.add_argument('--checks', action='store_true')
    parser.add_argument('--quick', action='store_true')
    args = parser.parse_args()
    rows = []
    identities = []
    ps = [.02, .002] if args.quick else [.2, .02, .002]
    for p in ps:
        for separation in [1., 1/np.sqrt(p)]:
            for heights in [[.999, .999, .999], [.999, .4, .999], [.999, .999, .1]]:
                model = Model(p, [-separation, 0., separation], [.25, .5, .25],
                              heights, [0, 1, 0], order=args.order)
                nn, fisher = model.entropy()
                aa = 0.
                bb = 0.
                for j in range(3):
                    aa += model.base_one(model.x[j], j)[0]
                    bb += np.exp(model.colored_one(model.x[j], j)[0])
                step = 1e-5
                n1 = model.entropy(step)[0]
                n2 = model.entropy(2*step)[0]
                finite = (-3*nn+4*n1-n2)/(2*step)
                identities.append(dict(p=p, separation=separation, heights=heights,
                    N=nn, base_sum=float(aa), colored_sum=float(bb),
                    base_relative_error=float(abs(aa-(1-p)*nn)/((1-p)*nn)),
                    colored_relative_error=float(abs(bb-p*nn)/(p*nn)),
                    fisher=fisher, twice_covariance_derivative=float(2*finite),
                    fisher_relative_error=float(abs(fisher-2*finite)/max(fisher, 1e-12))))
                if not args.checks:
                    for row_upper in [1., 4.]:
                        rows += model.run(row_upper, [1., 1.8], mark_order=args.marks)
                        print(json.dumps(dict(rows=len(rows), p=p,
                                              separation=separation,
                                              heights=heights, row_upper=row_upper)), flush=True)
    result = dict(status='floating_point_diagnostic_not_proof',
        base='unweighted_P_equals_Kmu', quadrature=dict(split_gauss_legendre=args.order,
        gaussian_radius=12., logarithmic_mark_order=args.marks), identities=identities, rows=rows,
        max_euler_relative_error=max(max(r['base_relative_error'],r['colored_relative_error']) for r in identities),
        max_fisher_relative_error=max(r['fisher_relative_error'] for r in identities))
    if rows:
        result['minimum_physical_over_power_fisher'] = min(r['physical_over_power_fisher'] for r in rows)
        result['max_negative_physical_over_pN'] = max(r['negative_physical_over_pN'] for r in rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if not isinstance(v,(list,dict))}), flush=True)


if __name__ == '__main__':
    main()
