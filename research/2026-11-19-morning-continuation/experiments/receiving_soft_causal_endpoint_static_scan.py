"""Finite periodic diagnostic using the STC characteristic exponent.

NOT a native history, continuum proof, or target counterexample. The
observer is a Fourier quadrature of the actual m=0 soft causal Levy
law, periodized in phase. The physical and endpoint currents use the
declared finite velocity-mark quadrature. Original receiving values
are one linked pair of endogenous exponential features of the same W.
The pair minimization is the exact scalar-dual routine of the root
finite-grid diagnostic; it is not a nonconvex numerical fit.
"""
from pathlib import Path
import importlib.util
import json
import argparse
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "base_diagnostic", HERE / "endogenous_two_feature_static_current.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


class PeriodicKernel:
    """Exact discrete convolution operations without a dense phase matrix."""
    __array_priority__ = 10000

    def __init__(self, p, symbol=None):
        self.p = p
        self.symbol = symbol
        self.nx, self.nv = p.shape
        self.fft = np.fft.fft2(p)

    def __getitem__(self, key):
        rows, cols = key
        if np.isscalar(cols):
            x, v = divmod(int(cols), self.nv)
            return np.roll(self.p, (x, v), axis=(0, 1)).ravel()[rows]
        return np.stack([self[:, col] for col in cols], axis=1)[rows]

    def __rmatmul__(self, values):
        values = np.asarray(values)
        one = values.ndim == 1
        values = values.reshape((-1, self.nx, self.nv))
        out = np.fft.ifft2(np.fft.fft2(values, axes=(-2, -1))
                           * self.fft.conj(), axes=(-2, -1)).real
        out = out.reshape((-1, self.nx * self.nv))
        return out[0] if one else out


def configure(nx, nv, lx, lv, sigma, birth, soft, cap, aliases, age=1.0):
    base.NX, base.NV, base.SIGMA = nx, nv, sigma
    xx, vv = np.meshgrid(np.arange(nx), np.arange(nv), indexing="ij")
    base.coords = np.stack([xx.ravel(), vv.ravel()], axis=1)
    base.sources = [(nx // 4, nv // 2), (3 * nx // 4, nv // 2)]
    base.source_ids = [x * nv + v for x, v in base.sources]
    assert nx % 2 == nv % 2 == 1, "odd grids avoid Nyquist asymmetry"
    base.moves = np.arange(1, (nv + 1) // 2)
    dv = lv / nv
    marks = dv * base.moves
    lattice_marks = marks[:, None] + lv * np.arange(-aliases, aliases + 1)[None, :]
    absolute_marks = np.abs(lattice_marks)
    stable = dv * absolute_marks ** (-1.0 - sigma)
    base.rates = stable.sum(axis=1)
    base.endpoint_rates = (birth * np.exp(-(
        absolute_marks / (cap * age ** (1 / sigma))) ** soft)
                           * stable).sum(axis=1)
    base.free = [(i, v) for i in range(2) for v in range(nv) if v != nv // 2]
    # The imported routines intentionally use a source at velocity index 8.
    # A cyclic relabeling makes that fixed index exact at every grid size.
    base.sources = [(nx // 4, 8), (3 * nx // 4, 8)]
    base.source_ids = [x * nv + v for x, v in base.sources]
    base.free = [(i, v) for i in range(2) for v in range(nv) if v != 8]
    return marks


def observer(nx, nv, lx, lv, sigma, birth, soft, cap, ns, nw,
             power=0.0, age=1.0):
    kx = 2 * np.pi * np.fft.fftfreq(nx, d=lx / nx)
    kv = 2 * np.pi * np.fft.fftfreq(nv, d=lv / nv)
    xx, vv = np.meshgrid(kx, kv, indexing="ij")
    frequency_x, frequency_v = xx.ravel(), vv.ravel()
    nodes, weights = leggauss(ns)
    fractions, fraction_weights = (nodes + 1) / 2, weights / 2
    physical_cap = cap * age ** (1 / sigma)
    logs = np.linspace(np.log(1e-7), np.log(max(500.0, 80 * physical_cap)), nw)
    marks = np.exp(logs)
    dl = logs[1] - logs[0]
    trapezoid = np.ones(nw) * dl
    trapezoid[[0, -1]] *= 0.5
    levy_log_weight = trapezoid * marks ** (-sigma)
    exponent = np.zeros(nx * nv)
    for fraction, weight in zip(fractions, fraction_weights):
        s, ws = age * fraction, age * fraction ** power * weight
        freq = frequency_v + (s - age) * frequency_x
        radial = np.exp(-(marks / (cap * s ** (1 / sigma))) ** soft)
        for begin in range(0, len(freq), 128):
            phases = freq[begin:begin+128, None] * marks[None, :]
            exponent[begin:begin+128] += (
                4 * birth * ws * (np.sin(phases / 2) ** 2)
                @ (radial * levy_log_weight))
    # The exact leading omitted small-mark contribution. Its tempering
    # error is of higher order because soft/sigma<1; refinement checks
    # below retain the actual quadrature rather than asserting equality.
    exponent += birth * marks[0] ** (2-sigma) / (2-sigma) * age * (
        frequency_v**2 / (power+1)
        - 2*age*frequency_v*frequency_x / ((power+1)*(power+2))
        + 2*age**2*frequency_x**2 / ((power+1)*(power+2)*(power+3)))
    characteristic = np.exp(-exponent.reshape(nx, nv))
    raw = np.fft.ifft2(characteristic)
    imaginary_error = float(np.max(np.abs(raw.imag)))
    p = raw.real
    if p.min() <= 0:
        raise ValueError(f"nonpositive Fourier quadrature: min={p.min()}")
    p /= p.sum()
    K = PeriodicKernel(p, exponent.reshape(nx, nv))
    return K, dict(min_mass=float(p.min()), max_mass=float(p.max()),
                   imaginary_error=imaginary_error,
                   min_characteristic=float(characteristic.min()),
                   mass_error=float(abs(p.sum()-1)),
                   quadrature_ages=ns, quadrature_log_marks=nw,
                   max_observer_mark=float(marks[-1]),
                   min_observer_mark=float(marks[0]),
                   age=age, slope_power=power,
                   endpoint_physical_cap=physical_cap,
                   effective_age_mass=age/(power+1))


def own_amplitude_dissipation(exponent, K):
    """Concave Brier noise derivative, using the full Fourier symbol -F."""
    tiny = np.exp(-exponent)
    source_g = np.array([[1.0, tiny], [tiny, 1.0]])
    P = np.einsum("ij,yj->iy", source_g * 0.5, K[:, base.source_ids])
    u = P[1] / P.sum(axis=0)
    beta = np.stack([u*u, (1-u)*(1-u)])
    grid = P.reshape(2, K.nx, K.nv)
    generator = np.fft.ifft2(-K.symbol * np.fft.fft2(grid), axes=(-2,-1)).real
    value = float(np.sum(beta * generator.reshape(2,-1)))
    eps = 1e-4
    risks = []
    for factor in [1-eps, 1+eps]:
        p = np.fft.ifft2(np.exp(-factor*K.symbol)).real
        if np.min(p) <= 0:
            raise ValueError("amplitude verification has nonpositive kernel")
        kernel = PeriodicKernel(p/p.sum())
        pp = np.einsum("ij,yj->iy", source_g * 0.5,
                       kernel[:, base.source_ids])
        risks.append(float(np.sum(pp[0]*pp[1]/pp.sum(axis=0))))
    finite_difference = (risks[1]-risks[0])/(2*eps)
    return value, dict(finite_difference=finite_difference,
                       discrepancy=abs(value-finite_difference))


def original_field_diagnostics(W, exponent, nx, nv, lx, lv, sigma):
    """Finite sampled modulus and the omitted original PDE time tangent.

    alpha=1/exponent corresponds to theta=1. The kinetic rescaling
    makes the two spatial anchor positions distance one. This checks
    only the sampled fibers; it does not construct a smooth global
    extension or a native time history.
    """
    moves = base.moves
    v0 = 8
    lw = np.sum(base.rates * (
        W[:, (v0+moves) % nv] + W[:, (v0-moves) % nv]
        - 2 * W[:, v0, None]), axis=1)
    gap_x = (3 * nx // 4 - nx // 4) * lx / nx
    velocity_scale = gap_x ** (1 / (1 + sigma))
    indices = np.arange(nv)
    dvelocity = np.abs((indices[:, None] - indices[None, :]
                       + nv / 2) % nv - nv / 2) * lv / nv / velocity_scale
    alpha = 1 / exponent
    same_bound = dvelocity ** alpha
    cross_bound = (1 + dvelocity ** 8) ** (alpha / 8)
    same_excess = max(float(np.max(np.abs(w[:, None] - w[None, :])
                                  - same_bound)) for w in W)
    cross_excess = float(np.max(np.abs(W[1, :, None] - W[0, None, :])
                                - cross_bound))
    return dict(alpha=alpha, normalized_spatial_anchor_gap=1.0,
                unscaled_spatial_anchor_gap=gap_x,
                sampled_same_fiber_modulus_excess=same_excess,
                sampled_cross_fiber_modulus_excess=cross_excess,
                original_constant_row_LW=lw.tolist(),
                outgoing_anchor_gap_derivative=float(lw[0]-lw[1]),
                exponent_times_gap_derivative=float(exponent*(lw[0]-lw[1])),
                scope="sampled fibers only; no original PDE history or smooth extension")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nx", type=int, default=65)
    parser.add_argument("--nv", type=int, default=65)
    parser.add_argument("--ns", type=int, default=40)
    parser.add_argument("--nw", type=int, default=2048)
    parser.add_argument("--caps", type=float, nargs="+", default=[0.7, 1.4, 2.8])
    parser.add_argument("--exponents", type=float, nargs="+", default=[8, 20, 48, 100, 200])
    parser.add_argument("--output", default="receiving_soft_causal_endpoint_static_scan.json")
    parser.add_argument("--aliases", type=int, default=256)
    parser.add_argument("--power", type=float, default=0.0)
    parser.add_argument("--age", type=float, default=1.0)
    args = parser.parse_args()
    lx, lv, sigma, birth, soft = 8.0, 16.0, 1.4, 0.49, 0.65
    records = []
    for cap in args.caps:
        marks = configure(args.nx, args.nv, lx, lv, sigma, birth, soft, cap,
                          args.aliases, args.age)
        K, metadata = observer(args.nx, args.nv, lx, lv, sigma, birth,
                               soft, cap, args.ns, args.nw, args.power, args.age)
        print(json.dumps(dict(cap=cap, kernel=metadata)), flush=True)
        for exponent in args.exponents:
            W, duals = base.optimal_receivers(exponent, K)
            u = np.array([W[i, v] for i, v in base.free])
            result = base.ledger(u, exponent, K)
            check = base.verify_generator_identity(W, exponent, K, result)
            dm, dm_check = own_amplitude_dissipation(exponent, K)
            own_term = args.power / args.age * dm
            result.update(own_amplitude_dissipation=dm,
                          own_amplitude_check=dm_check,
                          own_amplitude_term=own_term,
                          complete_gate=result['gate']+own_term,
                          complete_gate_over_risk=(result['gate']+own_term)
                                                  /result['risk'])
            record = dict(cap=cap, exponent=exponent, kernel=metadata,
                          W=W.tolist(), duals=duals, verification=check,
                          original_field=original_field_diagnostics(
                              W, exponent, args.nx, args.nv, lx, lv, sigma),
                          **result)
            records.append(record)
            print(json.dumps({k: v for k, v in record.items()
                              if k not in ["W", "duals", "kernel"]}), flush=True)
    out = HERE.parent / "outputs" / args.output
    out.write_text(json.dumps(dict(scope=__doc__, nx=args.nx, nv=args.nv,
        lx=lx, lv=lv, sigma=sigma, birth=birth, soft_exponent=soft,
        physical_marks=marks.tolist(), physical_aliases=args.aliases,
        slope_power=args.power, age=args.age,
        physical_mark_scope="periodized lattice quadrature; the continuum small-mark core is not proved",
        records=records), indent=2)+"\n")


if __name__ == "__main__":
    main()
