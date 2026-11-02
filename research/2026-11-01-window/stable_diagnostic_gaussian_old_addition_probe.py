"""Numerical check of GOA1; the proof is in the companion Markdown file."""
import json
import math
from pathlib import Path

from scipy.integrate import quad
from scipy.special import expit, logsumexp


def observed_fisher_density(u, a, delta):
    logs = [-2*a*a-a*u, -2*a*a+2*a*u+math.log1p(delta), -10*a*a]
    total = logsumexp(logs)
    weights = [math.exp(value-total) for value in logs]
    score = a*(-weights[0]+2*weights[1])
    gaussian = math.exp(-u*u/2)/math.sqrt(2*math.pi)
    return gaussian*expit(-total)*score*score


def main():
    delta = 0.25
    rows = []
    for a in [4, 8, 16, 32, 64]:
        difference, error = quad(
            lambda u: observed_fisher_density(u, a, delta)
            - observed_fisher_density(u, a, 0),
            -12, 12, points=[0], epsabs=1e-9, limit=500,
        )
        rows.append({"a": a, "difference": difference,
                     "difference_over_a": difference/a,
                     "quadrature_error": error})
    result = {"delta": delta,
              "proved_limit": math.log1p(delta)/math.sqrt(2*math.pi),
              "rows": rows}
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
