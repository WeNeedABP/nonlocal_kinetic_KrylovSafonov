"""Finite arithmetic sanity checks for LMS26; not a proof or certificate."""
import json
import math
from pathlib import Path
import random


def main():
    rng = random.Random(20261116)
    minimum = float("inf")
    for _ in range(20000):
        n = rng.randint(2, 8)
        weights = [rng.random() for _ in range(n)]
        total = sum(weights)
        weights = [w / total for w in weights]
        j = [10 ** rng.uniform(-3, 3) for _ in range(n)]
        jp = [10 ** rng.uniform(-3, 3) for _ in range(n)]
        lower = 10 ** rng.uniform(-1, 1)
        upper = lower * 10 ** rng.uniform(0, 2)
        q = [rng.uniform(lower, upper) for _ in range(n)]
        rho = sum(w * a for w, a in zip(weights, j))
        rhop = sum(w * a for w, a in zip(weights, jp))
        log_ratio = math.log(rhop / rho)
        output = (rhop - rho) * log_ratio
        joint = sum(w * (b - a) * math.log(b / a)
                    for w, a, b in zip(weights, j, jp))
        current = sum(w * a * (v - u)
                      for w, a, u, v in zip(weights, q, j, jp)) * log_ratio
        sector = ((lower + upper) / 2 * output
                  - (upper - lower) / 2 * math.sqrt(max(0, output * joint)))
        margin = (current - sector) / (1 + abs(current) + abs(sector))
        minimum = min(minimum, margin)

    sharpness = []
    for contrast in (1.1, 2, 4, 10, 100):
        lower, upper = 1.0, contrast
        total, width = lower + upper, upper - lower
        theta = (width / total) ** 2
        epsilon = min(1e-5, width / (100 * total))
        weights = [upper / total, lower / total]
        ratios = [1 + epsilon * total / width, 1 - epsilon * total / width]
        output = epsilon * math.log1p(epsilon)
        joint = sum(w * (r - 1) * math.log(r) for w, r in zip(weights, ratios))
        current = sum(w * a * (r - 1)
                      for w, a, r in zip(weights, (lower, upper), ratios))
        sharpness.append({
            "contrast": contrast,
            "theta": theta,
            "joint_to_output": joint / output,
            "predicted_limit": 1 / theta,
            "physical_current": current * math.log1p(epsilon),
        })

    result = {
        "purpose": "Finite floating-point sanity check only; exact proof is LMS26.",
        "cases": 20000,
        "seed": 20261116,
        "minimum_normalized_sector_margin": minimum,
        "sharpness_examples": sharpness,
    }
    destination = Path(__file__).resolve().parents[1] / "outputs" / "logarithmic_mean_sector_sanity.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
