"""Exact rational sign/normalization checks for GPA; not a proof substitute."""

from fractions import Fraction as F
import json


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def add(*matrices):
    return [[sum(m[i][j] for m in matrices) for j in range(2)] for i in range(2)]


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def inv(m):
    q = det(m)
    return [[m[1][1] / q, -m[0][1] / q], [-m[1][0] / q, m[0][0] / q]]


def trace(m):
    return m[0][0] + m[1][1]


J = [[F(0), F(1)], [F(0), F(0)]]
JT = [[F(0), F(0)], [F(1), F(0)]]
S = [[F(7), F(-2)], [F(-2), F(5)]]
records = []
for a0 in [F(5, 4), F(3, 2), F(2), F(3), F(4), F(17, 3)]:
    c = F(2) / (a0 * (a0 + 1) * (a0 + 2))
    e = -F(1) / (a0 * (a0 + 1))
    d = F(1) / a0
    C = [[c, e], [e, d]]
    Cp = [[(a0 + 2) * c, (a0 + 1) * e], [(a0 + 1) * e, a0 * d]]
    assert add(Cp, mm(J, C), mm(C, JT)) == [[0, 0], [0, 1]]
    expected_det = F(1) / (a0 * (a0 + 1) ** 2 * (a0 + 2))
    assert det(C) == expected_det
    assert inv(C)[1][1] == 2 * (a0 + 1)
    M = add(S, C)
    evolution = add(mm(J, S), mm(S, JT), [[-x for x in row] for row in Cp])
    assert trace(mm(inv(M), evolution)) == -inv(M)[1][1]
    records.append({"a0": str(a0), "sigma": str(2 / a0), "det_C_at_h1": str(det(C)), "vertical_inverse": str(inv(C)[1][1]), "lyapunov_and_backward_sign": "PASS"})

raw_x = [[F(1), F(-2)], [F(3), F(1)], [F(-2), F(4)], [F(5), F(0)], [F(-1), F(3)]]
raw_v = [[F(2), F(3)], [F(-4), F(2)], [F(0), F(-1)], [F(1), F(5)], [F(3), F(-2)]]
N = len(raw_x)
X = [[row[j] - sum(r[j] for r in raw_x) / N for j in range(2)] for row in raw_x]
V = [[row[j] - sum(r[j] for r in raw_v) / N for j in range(2)] for row in raw_v]
dot = lambda x, y: sum(a * b for row_x, row_y in zip(x, y) for a, b in zip(row_x, row_y))
A, B, cross = dot(X, X), dot(V, V), dot(X, V)
c, e, d = F(2), F(-1), F(3)
Mx = A + c
Z = Mx * (B + d) - (cross + e) ** 2
W = [[v - e * x / c for x, v in zip(row_x, row_v)] for row_x, row_v in zip(X, V)]
WQW = dot(W, W) - dot(X, W) ** 2 / Mx
assert Z == Mx * WQW + Mx * (d - e * e / c)
theta = [F(3, 5), F(4, 5)]
coeff = [F(i + 1) for i in range(N)]
trace_QD = sum(coeff[i] ** 2 * (F(N - 1, N) - sum(X[i][j] * theta[j] for j in range(2)) ** 2 / Mx) for i in range(N))
assert trace_QD >= N - 2
records.append({"centered_configuration": "d=2,N=5", "completed_square_Z": str(Z), "trace_QD": str(trace_QD), "lower_trace_bound": N - 2, "completion_and_directional_trace": "PASS"})

print(json.dumps({"scope": "Exact rational algebra checks; proof remains in GPA1-GPA3", "all_checks": "PASS", "records": records}, indent=2))
