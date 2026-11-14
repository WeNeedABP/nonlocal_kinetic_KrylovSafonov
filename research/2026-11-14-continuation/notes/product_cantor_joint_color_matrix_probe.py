"""Finite deterministic diagnostic for one fixed joint (X,V) coefficient.

The underlying periodic observation uses the infinite symmetric Cantor laws;
the label is constant on finite spatial/velocity prefix rectangles.  Fourier
truncation and spatial/log-age quadrature are numerical, not certified.  This
is a frozen prior experiment, never an actual kinetic-law construction.
"""
import json
from pathlib import Path
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss


def cantor_characteristic(t, base):
    out = np.ones_like(t, dtype=float)
    cur = (base - 1) * np.asarray(t, dtype=float) / (2 * base)
    for _ in range(100):
        out *= np.cos(cur)
        cur /= base
        if np.max(np.abs(cur)) < 1e-10:
            break
    return out


def prefixes(depth, base):
    if depth == 0:
        return np.zeros(1)
    bits = 2 * ((np.arange(2**depth)[:, None] >> np.arange(depth)) & 1) - 1
    return bits @ ((base - 1) / (2 * base ** np.arange(1, depth + 1, dtype=float)))


def matrix_case(base, nx, nv, *, per_band=10, grid_safety=8, lower_extra=0.0):
    xp = 0.5 + 0.4 * prefixes(nx, base)
    vp = 0.4 * prefixes(nv, base)
    xx, vv = np.meshgrid(xp, vp, indexing="ij")
    x, v = xx.ravel(), vv.ravel()
    n = len(x)
    lo = -nx * np.log(base) - lower_extra
    hi = np.log(0.12)
    if lo >= hi:
        lo = hi - np.log(base)
    edges = np.linspace(lo, hi, max(1, int(np.ceil((hi-lo)/np.log(base)))) + 1)
    gn, gw = leggauss(per_band)
    matrix = np.zeros((n, n))
    minimum_kernel = 1.0
    normalization_error = 0.0
    max_grid = 0
    for left, right in zip(edges[:-1], edges[1:]):
        logs = left + (gn + 1) * (right - left) / 2
        weights = gw * (right - left) / 2
        for logh, weight in zip(logs, weights):
            h = float(np.exp(logh))
            grid = 2 ** int(np.ceil(np.log2(max(1024, grid_safety / h**2))))
            max_grid = max(max_grid, grid)
            freq = np.fft.rfftfreq(grid, d=1 / grid)
            angular = 2 * np.pi * freq
            residual = cantor_characteristic(0.4 * base**(-nx) * angular, base)
            residual *= cantor_characteristic(0.4 * h * base**(-nv) * angular, base)
            shift = x + h * v
            phase = np.exp(-1j * shift[:, None] * angular[None, :])
            for kappa, sign in [(1.0, 1.0), (2.0, -1.0)]:
                coeff = residual * np.exp(-kappa * h*h * angular)
                dens = np.fft.irfft(phase * coeff[None, :], n=grid, axis=1) * grid
                minimum_kernel = min(minimum_kernel, float(dens.min()))
                normalization_error = max(normalization_error,
                    float(np.max(np.abs(dens.mean(axis=1) - 1))))
                # Roundoff-only clipping is recorded by minimum_kernel.
                dens = np.maximum(dens, 0)
                total = dens.mean(axis=0)
                weighted = dens / np.sqrt(np.maximum(total, 1e-300))[None, :]
                matrix += sign * weight * (weighted @ weighted.T) / (grid * n*n)
    matrix = (matrix + matrix.T) / 2
    eigen, eigenvectors = np.linalg.eigh(matrix)
    rng = np.random.default_rng(20261114 + 100*base + 10*nx + nv)
    starts = [np.sign(eigenvectors[:, -j]) for j in range(1, min(8, n)+1)]
    starts += [rng.choice([-1., 1.], n) for _ in range(64)]
    best, best_c = -1., None
    for c in starts:
        c[c == 0] = 1
        for _ in range(4*n):
            gain = -4*c*(matrix @ c) + 4*np.diag(matrix)
            j = int(np.argmax(gain))
            if gain[j] < 1e-12:
                break
            c[j] *= -1
        value = float(c @ matrix @ c) / 4
        if value > best:
            best, best_c = value, ((c+1)/2).tolist()
    result = dict(base=base, spatial_prefix_depth=nx, velocity_prefix_depth=nv,
                  labels=n, log_age_interval=[float(lo), float(hi)],
                  per_log_band_nodes=per_band, grid_safety=grid_safety,
                  maximum_grid=max_grid, binary_gap=best,
                  l2_spectral_binary_upper=float(eigen[-1]*n/4),
                  minimum_eigenvalue=float(eigen[0]),
                  constant_vector_error=float(np.max(np.abs(matrix @ np.ones(n)))),
                  minimum_fft_kernel=minimum_kernel,
                  normalization_error=normalization_error,
                  fixed_joint_colors=best_c, x_prefix=x.tolist(), v_prefix=v.tolist(),
                  matrix=matrix.tolist())
    return result


def run():
    records = []
    # Within each base, every prefix dimension uses the SAME age interval.
    cases = [(3, 2, 2, 4), (3, 3, 2, 4), (3, 4, 2, 4),
             (3, 3, 3, 4), (4, 2, 2, 3), (4, 3, 2, 3)]
    for base, nx, nv, floor_depth in cases:
        row = matrix_case(base, nx, nv, per_band=20,
                         lower_extra=(floor_depth-nx)*np.log(base))
        records.append(row)
        print(json.dumps({k: row[k] for k in ["base", "spatial_prefix_depth",
            "velocity_prefix_depth", "labels", "binary_gap", "l2_spectral_binary_upper",
            "minimum_eigenvalue", "constant_vector_error", "maximum_grid"]}), flush=True)
        Path(__file__).with_name("product_cantor_joint_color_matrix_probe_results.json").write_text(
            json.dumps(dict(sigma=1, kappa=[1, 2], period=1,
                spatial_support=[0.3, 0.7], velocity_support=[-0.2, 0.2],
                seed_rule="20261114+100*base+10*nx+nv",
                warning="Numerical frozen-prior diagnostic, not a certified bound or native law.",
                results=records), indent=2)+"\n")


def refine():
    path = Path(__file__).with_name("product_cantor_joint_color_matrix_probe_results.json")
    original = json.loads(path.read_text())["results"]
    records = []
    for key in [(3, 4, 2), (4, 3, 2)]:
        old = next(row for row in original if
            (row["base"], row["spatial_prefix_depth"], row["velocity_prefix_depth"]) == key)
        base, nx, nv = key
        extra = -old["log_age_interval"][0] - nx*np.log(base)
        new = matrix_case(base, nx, nv, per_band=40, grid_safety=12,
                          lower_extra=extra)
        c = np.asarray(old["fixed_joint_colors"])
        fixed_value = float(c @ np.asarray(new["matrix"]) @ c)
        records.append(dict(case=list(key), original_fixed_color_gap=old["binary_gap"],
            refined_same_color_gap=fixed_value,
            absolute_same_color_change=abs(fixed_value-old["binary_gap"]),
            refined=new))
        print(json.dumps({k:v for k,v in records[-1].items() if k != "refined"}), flush=True)
    Path(__file__).with_name("product_cantor_joint_color_matrix_probe_refinement.json").write_text(
        json.dumps(dict(warning="Numerical refinement only; original colors retained for comparison.",
                        results=records), indent=2)+"\n")


if __name__ == "__main__":
    refine() if "--refine" in sys.argv[1:] else run()
