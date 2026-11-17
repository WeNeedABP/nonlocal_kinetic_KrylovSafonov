"""Check the exact BCC scalar square; no target theorem is inferred."""
import json
from pathlib import Path
import sympy as sp

A, b, theta, x, y, z = sp.symbols("A b theta x y z", real=True)
a = A - b
D = A * (2 * b - A)
Q = 2 * (x + 2 * a * z) ** 2 / D + 2 * (z - y) ** 2 - 2 * y ** 2
lhs = b * Q + 2 * x * y + 2 * (A - theta) * y ** 2
rhs = (
    2 * b / D * (x + 2 * a * z + D * y / (2 * b)) ** 2
    + 2 * b * (z - A * y / b) ** 2
    + (A - 3 * A ** 2 / (2 * b) - 2 * theta) * y ** 2
)
residual = sp.factor(lhs - rhs)
assert residual == 0
stationary_x = sp.solve(sp.diff(lhs, x), x)[0]
after_x = sp.factor(lhs.subs(x, stationary_x))
stationary_z = sp.solve(sp.diff(after_x, z), z)[0]
minimum = sp.factor(after_x.subs(z, stationary_z))
assert sp.factor(minimum - (A - 3 * A ** 2 / (2 * b) - 2 * theta) * y ** 2) == 0

out = {
    "status": "EXACT_SYMBOLIC_IDENTITIES_VERIFIED",
    "square_residual": str(residual),
    "minimizer_z": str(stationary_z),
    "minimum": str(minimum),
    "scope": "One physical direction, partial binary current with density score retained separately.",
    "target_status": "UNRESOLVED",
}
target = Path(__file__).resolve().parents[1] / "results" / "root_binary_centering_symbolic_check.json"
target.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
