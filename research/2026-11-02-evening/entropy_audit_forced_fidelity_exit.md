# Audit of the actual full-row forced fidelity exit

Date: 2026-11-03. Auditor: `/root/entropy_gate`.
Reviewed source: `trace_full_row_forced_fidelity_exit.md`,
Git blob `982ef28e96d2decbb1bde639ccf0f25a133f5433`.
Result: **NO_GAP_FOUND** in HFE1--5 with the FSG original-profile
premises and genuine individual stops retained.

The receiving mark interval has length 2 eta and remains separated
from zero on the small position tube by FSG's pre-stop clearance.
Its marks have magnitude at most 2R+eta. Independent original paths
with absolutely continuous jump compensators have no simultaneous
velocity jumps, so the other profile value in the indicated jump
comparison is its genuine unchanged pre-jump value.

The post-jump kinetic distance is at most 2^(1/8)eta, hence below
exp(-8K). The exact sharp modulus and exp(-x)<=1-x/2 for x<=1 give
the displayed post-jump error at least 3Kalpha. This is a strict
crossing of the Kalpha fidelity threshold. Thus the first indicated
mark kills the pair, and the count with flag 1_(t<=kappa) is at most
one. The flag is the predictable before-stop convention and includes
an exit-causing jump. No future survival event is compensated.

Original compensation therefore gives HFE2. On the counted event,
the sum of the two true post-stop errors is at least 3Kalpha.
Product-filtration optional sampling bounds its expectation by
2C_T alpha. Dividing proves HFE3. The two receiving intervals each
contribute at least 2lambda eta(2R+eta)^(-1-sigma), so the coefficient
q_(K,R) and HFE4 are exact in the source's generator convention.

After a surviving meeting, before the next death, the relative speed
is at most 2R. The interval of length eta^k/(4R) consequently stays
inside half the spatial tube. At every surviving time its indicated
death hazard is at least q_(K,R). Predictable thinning, completed by
a rate-q clock after death, has deterministic conditional intensity;
equivalently the stopped survival process satisfies the usual
exponential hazard supermartingale inequality. Either argument gives
HFE5. Neither requires the original row to have independent increments.
Additional velocity or fidelity exits only decrease survival.

Finally qh is exactly

    lambda eta^(k+1)/[R(2R+eta)^(1+sigma)].

At fixed R its exponential decay in K cannot be compared favorably
to the available C_T/K deletion bound just by increasing K. The note
correctly retains that quantitative obstruction. It proves a positive
actual receiving hazard and its original-profile payment, without a
macroscopic sign theorem, a new admissible selected process, or an
unproved accumulation of crossing opportunities.
