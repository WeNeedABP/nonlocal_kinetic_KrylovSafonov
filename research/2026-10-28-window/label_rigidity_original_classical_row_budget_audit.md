# Independent audit: original-classical realization with row budgets

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Result: **NO_GAP_FOUND** in the stated fixed-alpha realization theorem.

Frozen source: `original_classical_row_budget_martingale_realization.md`,
blob `068d2fd8522ac6671baa878b2fabea2983697aa6` (OCM).
This audit independently reconstructs the proof after it was frozen.
The auditor did not supply the construction. Root's paired-control idea
was communicated before the audit; that provenance is not a blinded test.

The following inherited inputs were reread in full where used: STF
`13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`, STE
`a1de247bcedcfc1a67087f94cacc7252ab3a76b2`, MRP
`24bf43568433987c8b6f000bae1ca60d227d8b25`, and NLB
`2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879`.
Only the direct original classical equations, STF compactness/tails, STE
range estimate, and MRP's explicitly reconstructed compact-control passage
are used. No validity of unrestricted TVA/Bellman realization is imported.

## OCA1. Exact scope and preservation under blowup

The theorem assumes an inner sequence at one FIXED alpha for which BOTH
the weighted same-time seminorm and the permitted logarithmic window
length L_j diverge. It does not derive that simultaneous sequence from
failure for one fixed finite-window class. The source states this
quantifier explicitly in OCM10.

Galilean transformation changes the base but not increment parity.
The velocity dilation w to r_j w leaves |w|^(-d)dw invariant and translates
the logarithmic radial window without changing its length. Amplitude
normalization does not change k or its scalar reference. Thus the given
row constraints survive the original classical blowup exactly.

STF3 supplies polynomial receiving growth inside the expanding region;
STF4 bounds its central time level on every fixed time strip. The remote
whole-velocity value bound is separately paid by M_j H_j^(-sigma)->0.
These are enough to choose R_j slowly, with R_j/H_j->0 and compact
uniform error <=1/j, and to form the globally bounded compact-phase test
g_j. At live bases, changed receivers are at distance at least R_j.
Integrating their alpha growth gives C R_j^(alpha-sigma); the genuinely
remote original values cost the separate vanishing tail. No uniform
derivative bound or target regularity result is used.

## OCA2. Actual cutoff laws and exceptional bases

For each single smooth g_j, replacing k_j by fixed lambda only below
delta_j changes its operator by at most
C ||D_v^2 g_j||_infinity delta_j^(2-sigma). Choosing delta_j after g_j
makes this error vanish, even if the individual Hessians diverge.

The resulting law is explicit: an additive truncated stable process plus
a finite Poisson proposal process outside delta_j, with Borel acceptance
probability k_j/Lambda. Symmetry cancels the finite compensated drift
from marks between delta_j and one. This gives the actual coefficient,
zero symmetric-truncation drift, no Brownian covariance, and the original
initial tag. The scalar reference a_j(z) is NOT used as a state-dependent
baseline process; no existence theorem for such a baseline is needed.

For fixed delta and h>0 the additive kinetic characteristic exponent
dominates c_h(|xi|^2+|eta|^2)^(sigma/2)-C_h delta^(-sigma).
The lower bound follows from the positive minimum of
int_0^h |eta+s xi|^sigma ds on the unit sphere. All polynomial multiples
of the characteristic function are integrable, giving a smooth phase
density. Conditioning on proposal clocks, marks, uniforms, and the state
at the last proposal leaves the subsequent additive noise independent.
The final interval is strictly positive almost surely at each fixed
positive time. Its density therefore makes every fixed-j phase law
absolutely continuous, for each initial tag as well.

Fubini then pays every joint null set in time and phase, including those
introduced by essential exterior clipping or base representative repair.
Stopped occupation is dominated by conservative occupation. This
argument supplies exactly the needed null-set interface without assuming
any density bound uniform in delta or j.

The proposed Borel repair is valid. Moving finite log-window integrals
are continuous in their starting logarithmic radius for bounded row
integrands, so rational windows detect every constraint. Scalar quadratic
sublevel sets are measurable closed intervals; their countable nonempty
intersection admits the stated measurable midpoint. At bad bases setting
both k and a to lambda preserves all constraints.

## OCA3. Tightness, overshoots, and the exact profile

The stopped g_j test has drift uniformly tending to zero on the entire
live comparison cylinder. Its ACTUAL exit value is retained. Before exit,
local uniform approximation bounds the test by polynomial growth in the
path supremum. At exit its global bound C(1+R_j)^alpha is bounded by the
same expression in the exited phase radius, even for a large velocity
overshoot or an initial exit.

The uniform stable upper bound gives maximal beta moments by the
small-jump L2 martingale estimate and the large-jump beta-power estimate.
As 4alpha<beta, fourth moments of the stopped tests are uniformly bounded;
their squares are uniformly integrable. Exit probabilities vanish.
The stopping-time increment estimate gives Aldous tightness and excludes
fixed deterministic velocity jumps in the limiting law.

Consequently the limiting stopped-test value at each fixed time is
u(-t,Z_t). Joint convergence with bounded past tests, including the tag
and past controls, plus uniform integrability and vanishing drift gives
the exact u martingale. This step does not need derivative convergence,
an approximate sharp modulus, or an independent PDE identification for
a weak limit of state coefficients.

## OCA4. The paired row constraint survives

On each fixed annulus A_R, m and |w|^(-d)dw are finite mutually absolutely
continuous measures with bounded density ratios. Weak-star convergence
in L_infinity(m) therefore implies weak L2 convergence on A_R, also when
the scalar coordinate converges. The squared residual functional is
lower semicontinuous and its sublevel set is closed.

For large enough j, delta_j<1/R and L_j>=2 log R. Thus the ACTUAL cutoff
control agrees with the original row on A_R, which is contained in one
admissible original window. Every paired control then belongs to that
closed sublevel set. Weak convergence of random relaxed measures retains
each such constraint; their countable intersection retains every A_R.
Annulus exhaustion gives the global residual budget for almost every
limiting paired control. Joint convexity in (a,k), followed by Jensen,
preserves the SAME bound B under predictable barycentering.

It is essential, and correctly stated, that the prelimit cutoff law may
have an infinite global residual budget relative to a_j. Only eventual
agreement on each fixed annulus is used. The predictable limiting scalar
A_t may depend on history, and need not be a state function.

For compact smooth phase tests the controlled generator is bounded and
jointly continuous in phase and weak-star control. Normalized second
differences converge in L1(m), which proves this directly. Under the
Skorokhod representation, the phase-path error vanishes at almost every
time; weak control integration then passes because its time marginal is
Lebesgue and the remaining time discontinuities occur only at path jumps.
Left time averaging supplies a predictable disintegration. The actual
martingale problem follows with the tag retained. The small-jump second
moment bound C epsilon^(2-sigma)->0 rules out a hidden Brownian part.

## OCA5. Small-alpha conclusions and limitations

STE bounds the distance of u to [0,1] by an alpha factor times logarithmic
polynomial growth. The spare beta moment pays this uniformly over the
allowed alpha range. The elementary r^2-r estimate and the martingale
mean identity yield energy <=C alpha. Literal jumps of the continuous
field u are its receiving velocity increments, so compensation bounds
their squared integral by the full martingale energy; no pure-jump claim
about u itself is needed.

Tanaka applied to the two convex truncations yields a continuous
predictable finite-variation source: jump corrections have dt
compensators, and the continuous local-time terms are continuous.
Their expected total mass is at most the terminal distance to [0,1].
The resulting martingale is L2 because the continuous derivative is
bounded and the jump corrections are bounded by a constant times the
original jump magnitude. Exact initial-tag retention then gives the
uniform color deficit. All these constants are independent of the
proposal rates and of the inner cutoff choices.

Only AFTER this construction at each fixed alpha can the outer
alpha->0 LSP argument start from actual laws with one global row budget.
The deterministic even increment-reference variant passes by the same
joint weak-L2 lower semicontinuity, its reference coordinate remaining
deterministic. The fixed finite-window variant retains just those window
constraints, not the global conclusion.

This is a valid preservation and realization interface. It does not
itself prove communication for the global-budget law, a Holder theorem
for a finite-window class, or the repository's unrestricted target.
