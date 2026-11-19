"""Finite-grid diagnostic of a static reserve/gain/endpoint inequality.

This is NOT a native kinetic history or a continuum counterexample.
It tests the endogenous two-feature algebra with a positive periodic
observation kernel. All physical moves are vertical; the two births
have different positions. Output decisions are the real Brier optimum.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq

NX, NV = 8, 16
SIGMA = 1.4
xs, vs = np.meshgrid(np.arange(NX), np.arange(NV), indexing="ij")
coords = np.stack([xs.ravel(), vs.ravel()], axis=1)
sources = [(2, 8), (6, 8)]
source_ids = [x * NV + v for x, v in sources]
moves = np.arange(1, NV // 2)
rates = moves.astype(float) ** (-1.0 - SIGMA)
endpoint_rates = 0.49 * rates * (moves <= 2)

def wrapped(a, n):
    return (a + n / 2) % n - n / 2

def kernel(width, shape):
    dx = wrapped(coords[:, None, 0] - coords[None, :, 0], NX)
    dv = wrapped(coords[:, None, 1] - coords[None, :, 1], NV)
    metric = (dx + 0.35 * dv) ** 2 / width ** 2 + dv ** 2 / 3.0 ** 2
    logk = -(1.0 + metric) ** (shape / 2)
    result = np.exp(logk)
    result /= result.sum(axis=0, keepdims=True)
    return result

free = [(i, v) for i in range(2) for v in range(NV) if v != 8]

def values(u):
    w = np.empty((2, NV))
    w[0, 8], w[1, 8] = 0.0, 1.0
    for val, (i, v) in zip(u, free):
        w[i, v] = val
    return w

def ledger(u, exponent, K):
    W = values(u)
    logg = np.stack([-exponent * W, -exponent * (1.0 - W)], axis=0)
    g = np.exp(logg)
    source_g = g[:, :, 8]
    P = np.einsum("ij,yj->iy", source_g * 0.5, K[:, source_ids])
    posterior = P[1] / P.sum(axis=0)
    beta = np.stack([posterior ** 2, (1.0 - posterior) ** 2])
    back = beta @ K
    risk = float(np.sum(P[0] * P[1] / P.sum(axis=0)))
    reserve = gain = endpoint = 0.0
    for row, (x, v0) in enumerate(sources):
        sid = x * NV + v0
        Kj = K[:, sid]
        A0 = float(np.dot(source_g[:, row], back[:, sid]))
        for move, rate, birth in zip(moves, rates, endpoint_rates):
            pair_cost = -2.0 * A0
            pair_endpoint = 0.0
            for sign in [-1, 1]:
                v = int((v0 + sign * move) % NV)
                rid = x * NV + v
                pair_cost += float(np.dot(g[:, row, v], back[:, rid]))
                pair_endpoint += float(np.dot(source_g[:, row], back[:, rid] - back[:, sid]))
                logratio = np.log(K[:, rid] / Kj)
                for label in [0, 1]:
                    a = logratio + logg[label, row, v] - logg[label, row, v0]
                    phi = np.expm1(a) - a
                    reserve += 0.5 * rate * float(np.sum(beta[label] * Kj * source_g[label, row] * phi))
            gain += 0.5 * 0.5 * rate * abs(pair_cost)
            endpoint += 0.5 * birth * pair_endpoint
    return dict(risk=risk, reserve=reserve, gain=gain, endpoint=endpoint,
                gate=reserve + gain - endpoint,
                gate_over_risk=(reserve + gain - endpoint) / max(risk, 1e-300))

def optimal_receivers(exponent, K):
    """Solve each independent two-receiver convex problem by its scalar dual.

    For q in [1/2,3/2], minimize q*(A_plus+A_minus-2*A_sender)
    + exponent*D*(W_plus+W_minus-2*W_sender).  Each receiver has
    A(W)=a0*exp(-kW)+a1*exp(-k(1-W)).  Its stationary equation is
    a quadratic in exp(-kW).  The dual derivative is the paired
    curvature, so at most one scalar root is needed.
    """
    tiny = np.exp(-exponent)
    source_g = np.array([[1.0, tiny], [tiny, 1.0]])
    P = np.einsum("ij,yj->iy", source_g * 0.5, K[:, source_ids])
    posterior = P[1] / P.sum(axis=0)
    beta = np.stack([posterior ** 2, (1.0 - posterior) ** 2])
    back = beta @ K
    W = np.empty((2, NV))
    W[0, :], W[1, :] = 0.0, 1.0
    duals = []
    for row, (x, v0) in enumerate(sources):
        sid = x * NV + v0
        A_sender = float(np.dot(source_g[:, row], back[:, sid]))
        D = float(source_g[0, row] * back[0, sid] - source_g[1, row] * back[1, sid])
        for move in moves:
            receivers = [int((v0 - move) % NV), int((v0 + move) % NV)]
            def solve(q):
                ws, aa = [], []
                for v in receivers:
                    a0, a1 = back[:, x * NV + v]
                    root = np.sqrt(D * D + 4 * q * q * a0 * a1 * tiny)
                    value = ((D + root) / (2 * q * a0) if D >= 0
                             else 2 * q * a1 * tiny / (root - D))
                    value = np.clip(value, tiny, 1.0)
                    w = -np.log(value) / exponent
                    ws.append(w)
                    aa.append(a0 * value + a1 * tiny / value)
                return np.array(ws), float(sum(aa) - 2 * A_sender)
            c_low, c_high = solve(0.5)[1], solve(1.5)[1]
            if c_low <= 0:
                q = 0.5
            elif c_high >= 0:
                q = 1.5
            else:
                q = brentq(lambda a: solve(a)[1], 0.5, 1.5, xtol=2e-14)
            ws, curvature = solve(q)
            W[row, receivers] = ws
            duals.append(dict(row=row, move=int(move), q=q, curvature=curvature))
    return W, duals

def verify_generator_identity(W, exponent, K, result):
    """Compare the positive-remainder ledger with a separate generator sum."""
    g = np.stack([np.exp(-exponent * W), np.exp(-exponent * (1-W))])
    source_g = g[:, :, 8]
    P = np.einsum("ij,yj->iy", source_g * 0.5, K[:, source_ids])
    u = P[1] / P.sum(axis=0)
    beta = np.stack([u*u, (1-u)*(1-u)])
    back = beta @ K
    material = physical = logarithm = 0.0
    for row, (x, v0) in enumerate(sources):
        sid = x*NV+v0
        lw = 0.0
        for move, rate in zip(moves, rates):
            plus, minus = int((v0+move)%NV), int((v0-move)%NV)
            ids = [x*NV+plus, x*NV+minus]
            lw += rate*(W[row,plus]+W[row,minus]-2*W[row,v0])
            physical += 0.5*rate*(
                np.dot(g[:,row,plus],back[:,ids[0]])
                +np.dot(g[:,row,minus],back[:,ids[1]])
                -2*np.dot(source_g[:,row],back[:,sid]))
            dl = np.log(K[:,ids[0]])+np.log(K[:,ids[1]])-2*np.log(K[:,sid])
            logarithm += 0.5*rate*sum(source_g[i,row]*np.sum(beta[i]*K[:,sid]*dl) for i in [0,1])
        material += 0.5*exponent*lw*(source_g[0,row]*back[0,sid]-source_g[1,row]*back[1,sid])
    output_generator = np.zeros_like(P)
    for move, rate in zip(moves,endpoint_rates):
        for i in [0,1]:
            grid=P[i].reshape(NX,NV)
            output_generator[i] += rate*(np.roll(grid,int(move),axis=1)+np.roll(grid,-int(move),axis=1)-2*grid).ravel()
    endpoint_direct=float(np.sum(beta*output_generator))
    errors=dict(reserve_identity=abs(material+physical-logarithm-result['reserve']),
                endpoint_identity=abs(endpoint_direct-result['endpoint']))
    assert max(errors.values())<2e-11,errors
    return errors

def main():
    records = []
    for exponent in [8.0, 20.0, 48.0, 100.0, 200.0]:
        for width in [0.45, 0.8, 1.2]:
            for shape in [0.65, 2.0]:
                K = kernel(width, shape)
                W, duals = optimal_receivers(exponent, K)
                u = np.array([W[i, v] for i, v in free])
                result = ledger(u, exponent, K)
                checks = verify_generator_identity(W, exponent, K, result)
                record = dict(exponent=exponent, width=width, shape=shape,
                              W=W.tolist(), duals=duals, verification=checks, **result)
                records.append(record)
                print(json.dumps({k: v for k, v in record.items() if k not in ["W", "duals"]}), flush=True)
    out = Path(__file__).parents[1] / "outputs" / "endogenous_two_feature_static_current.json"
    out.write_text(json.dumps(dict(scope=__doc__, NX=NX, NV=NV, sigma=SIGMA,
                                  records=records), indent=2) + "\n")

if __name__ == "__main__":
    main()
