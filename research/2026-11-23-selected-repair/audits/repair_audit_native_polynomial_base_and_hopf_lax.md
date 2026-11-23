# Audit ANP37: native polynomial base and fixed-stage Laplace rates

Date: 2026-11-23. Auditor: `/root/established_results`.
Verdict: **NO_GAP_FOUND in the stated positive-elapsed-time compact
estimates, fixed-stage rates, and precise two-atom entrance order**.
The missing complete-current/contact transfer remains explicit.

Audited source: NPR37,
`notes/potential_native_polynomial_base_and_hopf_lax_rates.md`,
Git blob `f4f9911ab892b00430116eb2e4d469c0ef4f462a`.

Read the complete source and independently fetched/read the complete
inherited PBO proof `5df855a7c457bcaa7dc56f69e56139f3951b4044`
and its matching final-source audit
`2f89684ef0f60cac547691faa456b064bbc3ffe0`.
Re-read the complete DGI37 source
`332f359e6954bc7e5f8a635f168da36dcbecfbbf` and the relevant exact
DCC/NCF construction and order clauses, whose full sources had been
read earlier. The IPC/IPS/UPF coarse/fine interfaces were also checked.

## 1. Polynomial support applies to the actual selected rows

PBO is a statement about an already constructed conservative kinetic
law with predictable increment-even row in a fixed bounded positive
box, zero symmetric-truncation drift, and no continuous velocity
martingale. It does not require a coefficient modulus, a density, or
a uniform finite annular jump rate. The DCC/VSL actual stable laws
have precisely that structure once their own row boxes are fixed.

The bounded target/initial phase extension in NPR does not alter the
probabilistic proof. Reconstructing N2 gives successive postjump
velocities

    4(Y-x_0)/h-v_0,
    4(x_*-Y)/h-v_*,
    v_*.

The positions at h/2 and 3h/4 are exactly Y and
`x_*-h v_*/4`, and the terminal position is x_*. A waypoint of
fixed sufficiently large norm makes every impulse comparable to 1/h
uniformly on the displayed compacts. The original PBO time windows
of width h*r, mark balls of radius r, and h=eta*r^sigma therefore
have the same polynomial likelihood exponent.

PBO's small-jump maximal bound retains the even compensation and
all large overshoots. The deterministic auxiliary compensator only
specifies the tilted large-jump marginal; independence from the small
martingale is not used. Its original-law likelihood cost is uniform
over all the actual predictable rows in the fixed box. A closed
elapsed-time band bounded away from zero makes the kinetic
normalization constants uniform. This proves the scope of N1--N3.

## 2. The Gaussian lower base estimate is exact at the claimed scale

For Gamma=p Sigma with fixed positive lower/upper matrix bounds,
the Gaussian is at least `c p^(-n/2)` on a radius-sqrt(p) ball
centered at y. PBO assigns that ball at least `c p^(Q/2)` actual
mass. This proves N5, including its uniformity when the selected law
varies with p. The Gaussian upper bound supplies the opposite side.
Taking logarithms proves N6. There is no hidden density assumption
or arbitrary-measurable-set minorization.

## 3. The quantitative Laplace rate uses a fixed classical modulus

The source does not infer O(p log p) from continuity alone. It first
fixes a classical field stage with bounded first PHASE derivatives.
On a fixed output compact, a uniformly positive feature maximum gives
a uniform finite upper bound for the infimum I. Every minimizing
feature value is consequently bounded below by a positive number.
The first-derivative bound makes `b=-c log u` uniformly Lipschitz in
a fixed neighborhood of those minimizers. A radius-p ball changes
the action by O_stage(p) and carries PBO mass at least c p^Q.
This gives N9 with its displayed stage-dependent p log p rate.

The minimizer exists by compact support and lower semicontinuity of
the extended action. The Gaussian upper bound N8 is immediate from
the definition of the infimum. Since `A_p/P_p<=1`, both exponents
used to derive N10 are nonpositive, so the exponential comparison
has Lipschitz constant one. The local infimum I is Lipschitz on
output compacts because its possible minimizers remain in a fixed
compact. Gaussian averaging then gives the SAFE sqrt(p) rate in
N11, without asserting differentiability of I at a corner.

A merely continuous field would instead require its explicit
modulus in the lower-ball argument. NPR states that qualification.
No uniform derivative bound across the native classical stages is
claimed.

## 4. The revised field-stage order is valid for its exact coarse face

For the stated two-atom entrance, the factorization

    N_p=sum_i t_i^c int P^(1-p)(w_i K_i)^p

is exact for every p, because `k p=c`. Subtracting the actual
baseline leaves `Z_p=sum_i t_i^c G_i(p)` with each G_i>=0.
Therefore its lower bound depends on t_i^c, not on t_i^k or on
`k f_i/H`. The Bernoulli bound N14 preserves a positive entrance
gap after a fixed sufficiently accurate stage is chosen before p.

DCC's native capped source bound and NCF's corrected receiving
geometry are independent of p and k; the latter cancels its literal
classical approximation errors before the power is introduced.
UPF's fine endpoint is uniform in the later p under its stated
`p log H<=1` condition. The later actual-law annuli, lag,
regularization, and optimization tolerances may still depend on p;
NPR does not freeze those prematurely.

This check is confined to the explicit two-atom coarse interface.
It does not replace an evolved cohort by an atom or supply a coarse
comparison for a different entrance scheme. NPR says this explicitly.

## 5. Material limitations remain

The positive elapsed-time assumption excludes the entrance itself.
No initial calendar boundary layer may be discarded using N1.
The compact function-value estimates do not control a singular
stable generator, amplified negative-power backprojections, or a
signed off-compact current. Those are precisely the three gaps
listed in NPR's final section. No full nonlinear current theorem
or common spatial submeasure follows from the audited note.

Conclusion: the actual-law polynomial base and fixed-stage compact
Laplace rates are sound auxiliary inputs in their declared scope.
The unrestricted target remains open.
