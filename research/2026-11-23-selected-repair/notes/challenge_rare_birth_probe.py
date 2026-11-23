"""Finite-state, fixed-observer diagnostic; NOT a kinetic/native counterexample.

The script uses only the Python standard library.  It evaluates the exact
six-state formulas developed in challenge_rare_birth_dynamic_obstruction.md.
The rare block is a two-site/two-colour discrete JZF calibration.  Two pure
anchor states feed it during [0,t_birth], then the birth edges are absent.
All displayed derivatives include the original material derivative and the
literal fixed gray baseline.  Numeric output is evidence, not a proof.
"""

from __future__ import annotations

import json
import math
from pathlib import Path


PAR = {
    "a": 0.25,
    "b": 3.0,
    "original_scale": 1.0,
    "target_contrast": 0.1,
    "observer_contrast": 0.75,
    "B": 1.0,
    "curvature_reserve": 0.1,
    "source_slack": 1e-8,
    "t_birth": 0.02,
    "t_root": 0.03,
    "t_terminal": 0.04,
    "t_buffer_end": 0.05,
    "birth_scale": 1.0,
}


def posterior_fields(delta, pi, par=PAR):
    """Conditional rare block has mass one, split symmetrically by colour."""
    ell = math.exp(-par["B"])
    rho = par["observer_contrast"]
    kp, km = (1 + rho) / 2, (1 - rho) / 2
    gp, gm = math.exp(-delta[0]), math.exp(-delta[1])
    # a_0 at output + and -, with a_1 given by output reversal.
    ap = 0.5 * (pi * kp * gp + (1 - pi) * km * gm
                + ell * ((1 - pi) * kp + pi * km))
    am = 0.5 * (pi * km * gp + (1 - pi) * kp * gm
                + ell * ((1 - pi) * km + pi * kp))
    theta = 0.5 * math.log(am / ap)
    pp = kp * math.exp(theta) + km * math.exp(-theta)
    pm = km * math.exp(theta) + kp * math.exp(-theta)
    return (pp, pm), theta


def root_heights(R, pi, par=PAR):
    ell = math.exp(-par["B"])
    se = math.sqrt(ell)
    delta = [0.0, 0.0]
    for iteration in range(200):
        phi, _ = posterior_fields(delta, pi, par)
        updated = []
        for j in (0, 1):
            # Solve C_i(delta)=0 via t=1-exp(-delta/2), avoiding R cancellation.
            c0 = phi[j] + ell * phi[1 - j] - 2 * se
            aa = phi[j] + R - se
            t = c0 / (aa + math.sqrt(aa * aa - (phi[j] + R) * c0))
            updated.append(-2 * math.log1p(-t))
        if max(abs(updated[j] - delta[j]) for j in (0, 1)) <= (
                2e-15 * max(updated)):
            return updated, iteration + 1
        delta = updated
    raise RuntimeError("Root fixed point did not converge")


def alpha_birth(t, L, par=PAR):
    if t == 0:
        return 1.0
    rate = par["birth_scale"] / L
    kq = par["a"] + par["b"]
    numerator = math.exp(-rate * t) * (-math.expm1(-(kq - rate) * t))
    denominator = (kq - rate) * (-math.expm1(-rate * t)) / rate
    return numerator / denominator


def configuration(R, par=PAR):
    L = math.log(R)
    H = R * L
    eta = par["target_contrast"]
    piT = (1 + eta) / 2
    lam = par["original_scale"]
    kplus = lam * (1 - eta) / (1 + eta)
    kminus = lam * (1 + eta) / (1 - eta)
    ksum = kplus + kminus
    deltaT, iterations = root_heights(R, piT, par)
    diffT = deltaT[1] - deltaT[0]
    mean = (kminus * deltaT[0] + kplus * deltaT[1]) / ksum
    pistar = par["b"] / (par["a"] + par["b"])
    attenuation = (alpha_birth(par["t_birth"], L, par)
                   * math.exp(-(par["a"] + par["b"])
                              * (par["t_root"] - par["t_birth"])))
    injection = pistar + (piT - pistar) / attenuation
    if not 0 < injection < 1:
        raise RuntimeError("Injection probabilities are not positive")
    return dict(R=R, L=L, H=H, beta=par["B"] / H, piT=piT,
                kplus=kplus, kminus=kminus, ksum=ksum,
                deltaT=deltaT, diffT=diffT, mean=mean,
                pistar=pistar, injection=injection, iterations=iterations)


def fields_at(t, cfg, par=PAR):
    diff = cfg["diffT"] * math.exp(cfg["ksum"] * (t - par["t_root"]))
    delta = [cfg["mean"] - cfg["kplus"] * diff / cfg["ksum"],
             cfg["mean"] + cfg["kminus"] * diff / cfg["ksum"]]
    ddelta = [-cfg["kplus"] * diff, cfg["kminus"] * diff]
    return delta, ddelta


def population_at(t, cfg, par=PAR):
    tb = min(t, par["t_birth"])
    p = -math.expm1(-par["birth_scale"] * tb / cfg["L"])
    pi = cfg["pistar"] + (cfg["injection"] - cfg["pistar"]) * (
        alpha_birth(tb, cfg["L"], par)
        * math.exp(-(par["a"] + par["b"]) * max(0, t - tb)))
    return p, pi


def source_allowance(t, cfg, par=PAR):
    if t >= par["t_birth"]:
        return 0.0
    delta, _ = fields_at(t, cfg, par)
    w = cfg["injection"]
    return ((par["b"] + par["curvature_reserve"])
            * par["birth_scale"] * cfg["R"] / par["B"]
            * (w * delta[0] / par["b"] + (1 - w) * delta[1] / par["a"]))


def integrate_source(start, cfg, par=PAR):
    tb = par["t_birth"]
    if start >= tb:
        return 0.0
    kk = cfg["ksum"]
    i_diff = cfg["diffT"] * (
        math.exp(kk * (tb - par["t_root"]))
        - math.exp(kk * (start - par["t_root"]))) / kk
    i_delta = [cfg["mean"] * (tb - start) - cfg["kplus"] * i_diff / kk,
               cfg["mean"] * (tb - start) + cfg["kminus"] * i_diff / kk]
    w = cfg["injection"]
    return ((par["b"] + par["curvature_reserve"])
            * par["birth_scale"] * cfg["R"] / par["B"]
            * (w * i_delta[0] / par["b"] + (1 - w) * i_delta[1] / par["a"]))


def evaluate(t, cfg, par=PAR):
    R, L, H, beta = cfg["R"], cfg["L"], cfg["H"], cfg["beta"]
    ell, se = math.exp(-par["B"]), math.exp(-par["B"] / 2)
    delta, ddelta = fields_at(t, cfg, par)
    p, pi = population_at(t, cfg, par)
    phi, theta = posterior_fields(delta, pi, par)
    g = [math.exp(-x) for x in delta]
    psi = [g[j] * phi[j] + ell * phi[1-j]
           - 2 * se * math.exp(-delta[j] / 2)
           + R * math.expm1(-delta[j]) for j in (0, 1)]
    F_block = pi * psi[0] + (1 - pi) * psi[1]
    F = p * F_block
    material = [-g[j] * (phi[j] + R - se * math.exp(delta[j] / 2))
                * ddelta[j] for j in (0, 1)]
    physical = [material[0] + par["a"] * (psi[1] - psi[0]),
                material[1] + par["b"] * (psi[0] - psi[1])]
    Fdot = p * (pi * physical[0] + (1 - pi) * physical[1])
    w = cfg["injection"]
    if t < par["t_birth"]:
        Fdot += ((1 - p) * par["birth_scale"] / L
                 * (w * psi[0] + (1 - w) * psi[1]))
    buf = (integrate_source(t, cfg, par)
           + 2 * par["source_slack"] * (par["t_buffer_end"] - t))
    shift = math.exp(-beta * buf)
    Fhat = shift * F + R * (1 + ell) * math.expm1(-beta * buf)
    Fhatdot = shift * Fdot + beta * (source_allowance(t, cfg, par)
                       + 2 * par["source_slack"]) * shift * (F + R * (1 + ell))
    mean_D = p * (pi * delta[0] + (1 - pi) * delta[1]) / beta
    gray = p * (pi * (-math.expm1(-delta[0]))
                + (1 - pi) * (-math.expm1(-delta[1])))
    deltaf = (delta[1] - delta[0]) / beta
    expected_J = p * deltaf
    expected_material_action = p * deltaf * (
        pi * cfg["kplus"] + (1 - pi) * cfg["kminus"])
    if t < par["t_birth"]:
        expected_J += ((1 - p) * par["birth_scale"] / (L * beta)
                       * (w * delta[0] / par["b"]
                          + (1 - w) * delta[1] / par["a"]))
    return dict(t=t, p=p, pi=pi, delta=delta, theta=theta, psi=psi,
                F_block=F_block, F=F, Fdot=Fdot, Fhat=Fhat,
                Fhatdot=Fhatdot, mean_D=mean_D, gray=gray,
                expected_J=expected_J,
                expected_material_action=expected_material_action,
                buffer=buf)


def trap(values, step):
    return step * (0.5 * (values[0] + values[-1]) + sum(values[1:-1]))


def probe(R, par=PAR):
    cfg = configuration(R, par)
    root = evaluate(par["t_root"], cfg, par)
    midpoint = evaluate((par["t_birth"] + par["t_root"]) / 2, cfg, par)
    n = 1200
    ts = [par["t_root"] * j / n for j in range(n + 1)]
    vals = [evaluate(t, cfg, par) for t in ts]
    # Strict raw-optimizer signs at all sampled positive times before root.
    interior = vals[1:-1]
    raw_sign_violation = max(max(-v["psi"][0], v["psi"][1],
                                 v["psi"][1] - v["psi"][0], 0.0)
                             for v in interior)
    # Locate the shifted positive-to-negative crossing after the midpoint.
    lo, hi = midpoint["t"], par["t_root"]
    if not (midpoint["Fhat"] > 0 and root["Fhat"] < 0):
        raise RuntimeError("No shifted crossing in the certified probe interval")
    for _ in range(70):
        md = (lo + hi) / 2
        if evaluate(md, cfg, par)["Fhat"] > 0:
            lo = md
        else:
            hi = md
    crossing = evaluate((lo + hi) / 2, cfg, par)
    action_J = trap([v["expected_J"] for v in vals], ts[1])
    action_Y = trap([v["expected_material_action"] for v in vals], ts[1])
    source_budget = integrate_source(0, cfg, par)
    z = par["observer_contrast"] * par["target_contrast"] * (
        1 - math.exp(-par["B"])) / (1 + math.exp(-par["B"]))
    J0 = (-2 * par["original_scale"] * par["observer_contrast"]**2
          * par["target_contrast"]**2 * (1 - math.exp(-par["B"]))**2
          / ((1 + math.exp(-par["B"])) * math.sqrt(1 - z*z)))
    return {
        "R": R, "L": cfg["L"], "H": cfg["H"],
        "root_iterations": cfg["iterations"],
        "injection_probability_more": cfg["injection"],
        "k_original": [cfg["kplus"], cfg["kminus"]],
        "root_dimensionless_heights_times_R": [R*x for x in cfg["deltaT"]],
        "rare_mass": root["p"],
        "rare_mass_times_L": root["p"] * cfg["L"],
        "root_abs_psi_max": max(abs(x) for x in root["psi"]),
        "root_complete_current_per_rare_mass": root["Fdot"] / root["p"],
        "limiting_J0": J0,
        "unscaled_source_budget": source_budget,
        "unscaled_curvature_action_trapezoid": action_J,
        "unscaled_material_action_trapezoid": action_Y,
        "mean_D_at_root": root["mean_D"],
        "PGC_ledger_lhs_trapezoid": root["mean_D"] + par["curvature_reserve"] * action_J,
        "H_times_gray_at_root": cfg["H"] * root["gray"],
        "L_times_shifted_F_at_midpoint": cfg["L"] * midpoint["Fhat"],
        "L_times_shifted_derivative_at_crossing": cfg["L"] * crossing["Fhatdot"],
        "shifted_crossing_time": crossing["t"],
        "terminal_age_at_crossing": par["t_terminal"] - crossing["t"],
        "sampled_raw_optimizer_sign_violation": raw_sign_violation,
        "note": "Finite-state fixed-observer diagnostic only; no kinetic/RTO transfer.",
    }


def main():
    output = {"parameters": PAR,
              "scope": "Exploratory exact-formula evaluation; no rigorous interval certification.",
              "results": [probe(float(10**k)) for k in range(2, 8)]}
    destination = Path(__file__).with_name("challenge_rare_birth_probe_output.json")
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
