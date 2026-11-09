"""Exact four-state test of future residual-history risk chronology.

All arithmetic is rational. This is a finite Markov-channel diagnostic,
not a discretization or counterexample to the target PDE.
"""

from fractions import Fraction as F
from pathlib import Path
import json

N = 4
noise = [F(9, 20), F(1, 20), F(9, 20), F(1, 20)]
mu = [[F(7, 20), F(0), F(0), F(3, 20)],
      [F(0), F(7, 20), F(3, 20), F(0)]]
odd_rate = [F(1, 5), F(1, 5), F(4, 5), F(4, 5)]
row = [[F(0), p / 2, 1 - p, p / 2] for p in odd_rate]

def risk(two_masses):
    return sum(a * b / (a + b) if a + b else F(0)
               for a, b in zip(*two_masses))

# Original observed two-color masses, and masses weighted by each true mark.
observed = [[sum(mu[i][z] * noise[(o-z) % N] for z in range(N))
             for o in range(N)] for i in range(2)]
marked = [[[sum(mu[i][z] * row[z][e] * noise[(o-z) % N]
                for z in range(N)) for o in range(N)]
           for e in range(1, N)] for i in range(2)]
assert all(sum(row[z]) == 1 for z in range(N))
assert all(row[z][1] == row[z][3] for z in range(N))
assert all(sum(marked[i][e][o] for e in range(N-1)) == observed[i][o]
           for i in range(2) for o in range(N))

posterior = [observed[1][o] / (observed[0][o] + observed[1][o])
             for o in range(N)]
derivative = [[sum(marked[i][e-1][(o-e) % N] for e in range(1, N))
               - observed[i][o] for o in range(N)] for i in range(2)]
R = risk(observed)
T = -sum(posterior[o]**2 * derivative[0][o]
         + (1-posterior[o])**2 * derivative[1][o] for o in range(N))
G = R - sum(risk([marked[0][e], marked[1][e]]) for e in range(N-1))
H = G - T

assert R == F(561, 2500)
assert T == F(16, 625)
assert G == F(15876, 368125)
assert H == F(6452, 368125)
assert T-H == F(2972, 368125) > 0

# Split a fixed positive additive floor and reveal only the residual marks.
# A matched independent copy cancels the floor's physical current locally.
A = F(1, 20)
residual_marked = [[[sum(mu[i][z] * (row[z][e]-A) * noise[(o-z) % N]
                         for z in range(N)) for o in range(N)]
                    for e in range(1, N)] for i in range(2)]
G_res = (1-3*A) * R - sum(risk([residual_marked[0][e], residual_marked[1][e]])
                              for e in range(N-1))
T_floor = -A * sum((observed[0][o]+observed[1][o])
                   * sum((posterior[(o+e) % N]-posterior[o])**2
                         for e in range(1, N)) for o in range(N))
T_res = T - T_floor
H_res = G_res - T_res
assert T_floor == -F(32, 3125)
assert T_res == F(112, 3125)
assert G_res == F(3213, 59375)
assert H_res == F(217, 11875)
assert T_res-H_res == F(1043, 59375) > 0

result = {
    "scope": "Exact finite Markov-channel calculation; not a PDE counterexample",
    "states": N,
    "noise": [str(x) for x in noise],
    "initial_colored_masses": [[str(x) for x in a] for a in mu],
    "row_by_source": [[str(x) for x in a] for a in row],
    "posterior": [str(x) for x in posterior],
    "risk_R": str(R),
    "incoming_revelation_G": str(G),
    "backward_physical_current_T": str(T),
    "receiving_hiding_H": str(H),
    "derivative_of_history_risk_Q": str(-H),
    "derivative_of_R_plus_Q": str(T-H),
    "T_over_G": str(T/G),
    "hidden_additive_floor": str(A),
    "floor_physical_current": str(T_floor),
    "residual_current_with_matched_copy": str(T_res),
    "residual_incoming_revelation": str(G_res),
    "residual_receiving_hiding": str(H_res),
    "residual_R_plus_Q_current_with_matched_copy": str(T_res-H_res),
    "assertions": "passed"
}
out = Path(__file__).resolve().parents[1] / "outputs/future_history_one_step_exact.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
