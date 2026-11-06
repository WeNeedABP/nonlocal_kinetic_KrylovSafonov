# Independent audit of the all-mark Poisson birth budget

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.
Frozen source: `all_mark_poisson_birth_color_budget_20261026b.md`, blob
`38a35ca10bfb3119edeacaa32f37ef83885c79f5`.
Outcome: NO_GAP_FOUND in PMB1--4 as stated.

The reviewer proposed virtual interior launches and initially obtained
only a square-root first-color bound from quadratic energy. The sharper
Poisson-count proof was suggested by `/root` and written by
`/root/assignment_coupling`; the reviewer did not develop its calculation.
This review independently reconstructs that distinct count argument and
its pure-cutoff and finite-generation interfaces.

At a genuine original tag, the two product terms F_- DeltaN and
DeltaF DeltaN combine to F_post. All other jumps belong to N_- dF.
Therefore the exact stopped identity is

    E sum_tag F_post=E[F_tau N_tau]-E int N_- b dr.

A tag which triggers the stop is correctly included. First localizing
at the nth tag makes the stochastic integral legitimate; after this,
terminal products, tag sums and source terms are dominated by the
integrable candidate Poisson count. No second moment of N times an
unbounded Gamma variable is required. The source term bound
e int_0^T qr dr=e qT^2/2 is correct and uses no independence of F and N.

For 0<=G<=1 with E G<=delta, the pointwise inequality
NG<=nG+(N-n)_+ yields the integer-threshold envelope. The exact Poisson
tail expression follows from E[P 1_(P>=n+1)]=mu P(P>=n). Filling the
largest count levels first, with one fractional threshold level, proves
that this envelope is optimal among count-only bounds. The stated
Chernoff choice gives the delta log(1/delta)/log log(1/delta) order.

The entropy alternative is also valid for E G<delta: its explicit
padding G' has mean exactly delta and G'/delta is a probability density
with relative entropy at most log(1/delta). The exponential moment bound
then gives the displayed variational expression without any conditional
independence assumption. The chosen theta gives numerator 2log(1/delta).
The min with mu handles the large-deficit endpoint. Applying the same
bound to the threshold optimizers justifies its assertion for Omega
itself, rather than only for a particular G. The abstract sharpness
example is correctly distinguished from an actual kinetic PDE example.

For a pure original cutoff, the reserved real channel is
qH(u)1_(|u-v|>epsilon), not full qH. It is thinned from the same
constant-rate candidate process, so the identical count argument
applies. The missing full-H birth mass is at most
qTm||H||infinity |B1|epsilon^d because the color is bounded by one.
This error is separate from the individual PDE consistency drift.
Both are retained; no full lower-bound premise is incorrectly imposed
on the deleted cutoff.

A finite expected injection population is a finite measure of path
laws, of total mass m<=1. Padding by an absent dummy path gives the
probability-space argument exactly. Fresh candidate clocks can be
sampled after each predictable birth, so the conditional candidate
count remains bounded by a rate-q count over duration T. Integrating
over births gives the stated m factor in the source and omitted-hole
errors. This does not condition on future source geometry or survival.

Virtual births do not alter parent paths. Their first-color cost is
therefore at most gamma/q times the full original channel integral,
plus the stated pure-cutoff hole. When gamma T<=1, each generation's
mass is at most one, and its own source budget is bounded by
gamma T delta_j. The stopped first/square identities then apply to the
fresh original children exactly as in the previously audited SRE.

For the explicit iteration, delta R(delta) is increasing on 0<delta<=1
while R(delta) is decreasing. If A=max(C_*,1)R(delta_0), induction with
the upper argument A^j delta_0 gives delta_j<=A^j delta_0 as long as
that argument stays in the small-deficit interval. This condition is
automatic for each fixed finite generation count and sufficiently small
delta_0. It does not assert an uncontrolled infinite-generation limit.

The remaining mathematical obligation is unchanged: paid births and
energy do not themselves give a positive common projected space-time
occupation. The file makes that limitation explicit.
