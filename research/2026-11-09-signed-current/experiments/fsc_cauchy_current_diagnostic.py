"""Numerical diagnostic for FSC15; the proof remains analytic in the note."""
import json
import math
from pathlib import Path

from scipy.integrate import quad

lam, Lam, copy_A = 1.0, 2.0, 0.25
b = copy_A * math.pi / 2
q0 = (Lam + lam) / 2 - Lam / math.sqrt(5)
q1 = (Lam + lam) / 2 + Lam / math.sqrt(5)


def density(x):
    return b / (math.pi * (b * b + x * x))


def reference_generator_density(x):
    # L_nu s_b = pi * partial_b s_b, nu(dw)=|w|^-2 dw.
    return (x * x - b * b) / (b * b + x * x) ** 2


predicted = (q1 - q0) * math.pi / (32 * b**3)
rows = []
for separation in [0.08, 0.04, 0.02, 0.01, 0.005, 0.0025]:

    def current_integrand(x):
        p0 = density(x) / 2
        p1 = (density(x - separation) + density(x + separation)) / 4
        u = p1 / (p0 + p1)
        l0 = reference_generator_density(x) / 2
        l1 = (
            reference_generator_density(x - separation)
            + reference_generator_density(x + separation)
        ) / 4
        return (
            (q1 - copy_A) * (2 * u - u * u) * l1
            - (q0 - copy_A) * u * u * l0
        )

    value, error = quad(
        current_integrand,
        -math.inf,
        math.inf,
        epsabs=1e-12,
        epsrel=1e-11,
        limit=500,
    )
    rows.append(
        dict(
            a=separation,
            current=value,
            quadrature_error=error,
            current_over_a2=value / separation**2,
            leading_ratio=value / (predicted * separation**2),
        )
    )

result = dict(
    status="numerical diagnostic, not proof",
    lambda_=lam,
    Lambda=Lam,
    copy_A=copy_A,
    cauchy_b=b,
    q0=q0,
    q1=q1,
    predicted_leading_coefficient=predicted,
    rows=rows,
)
destination = Path(__file__).parent / "outputs" / "fsc_cauchy_current_diagnostic.json"
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))

