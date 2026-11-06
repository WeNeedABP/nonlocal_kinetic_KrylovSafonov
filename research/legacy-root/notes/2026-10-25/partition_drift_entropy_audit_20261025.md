# Whole audit of the partition-averaged drift and strip budget

Reviewer: `/root/backward_coupling`, 2026-10-25.

Source: `partition_drift_entropy_20261025.md`, frozen Git blob
`2ab180186d1b53804343c2eb0c7378acbc024155`.

Verdict: **NO_GAP_FOUND for PDE1–PDE3**. PDE4's selection problem remains
unproved. The result concerns one fixed finite terminal partition; it is
not an arbitrary-set occupation or Holder estimate.

## Provenance and scope

I independently derived the aggregate Hellinger cancellation and the
clipped two-copy test shortly before the author sent this completed note.
The mechanisms therefore overlap with my own probe, and this is not a
blind review. I then read the full frozen candidate and reconstructed all
constants and integrability details. Its CFE entropy dependency was
separately whole-audited in `conditioned_focus_entropy_audit_20261025.md`.

## Mixture identities and dynamic entropy

For predictable observables, the density of `Qi` relative to `P` is
`h_i(t-)/p_i`. Multiplying by its compensator ratio gives the predictable
post-mark label probability. Summing these probabilities gives one at
each mark, so the first PDE1.1 identity is exact. The second is ordinary
mixture conditioning. With extra information at a mark, use the predictable
conditional ratio as in CFE; conditional expectation still preserves the
sum. On pre-states of zero label probability, the possible arbitrary ratio
has zero measure and creates no missing contribution.

The initial sigma-field need not be trivial. The convex-density entropy
identity subtracts the nonnegative initial relative entropy from the
terminal entropy `log(1/pi)`. Thus the dynamic Hellinger cost is still at
most `log(1/pi)`. This establishes precisely the upper bound used here.

Apply Cauchy--Schwarz on the disjoint union probability space with measure
`sum_i pi Qi`. The expectation of `a_i^Q+a` is at most `2a1` by PDE1.1,
while the pointwise drift bound has factor two. The resulting coefficient
is therefore `2 sqrt(a1)`. A second Cauchy--Schwarz inequality in time
and the sum of label entropies give PDE2.1. No individual inverse
likelihood estimate is used. The proof controls the first absolute drift
moment, and correctly makes no claim about its second moment.

## Two independent copies under each label

Their difference position is continuous and absolutely continuous with
derivative `A=V1-V2`. The clipped function is bounded by `epsilon` and
has derivative one on the open strip. The product rule for
`Theta_epsilon(D) A` has only the displayed transport term and the two
conditioned drifts: jumps in velocity enter linearly, while position has
no jumps or quadratic variation. Thus no centered-increment sign or
ellipticity of the conditioned law is assumed.

The conditional retained quadratic variation has finite expectation,
bounded for each label by conditional domination `1/pi` times its original
expectation. Hence the compensated velocity martingale is square
integrable after localization, and the bounded clipped integrand permits
expectation. This argument only requires the already established first
drift moment; it does not import the unavailable averaged drift energy.

At either endpoint,
`E_Qi tensor Qi |A|<=2 E_Qi |V|`. The two drift terms contribute at most
`2 epsilon E_Qi int |b_i|`. After summing label probabilities, the endpoint
terms are exactly bounded by
`2 epsilon(E_P|V0|+E_P|VT|)`, and PDE2.1 gives the additional
`4 epsilon sqrt(a1 T H(p))`. These are the constants in PDE3.1.

The clipping limit can be obtained by nonnegative smooth derivatives
supported in slightly smaller strips, followed by Fatou or dominated
convergence. On a level set `D=+epsilon` or `D=-epsilon`, the derivative
`D'=A` vanishes for a.e. time, so there is also no hidden boundary
contribution to the quadratic transport term. Enlarging epsilon gives
the stated closed-strip alternative.

## Remaining limitation

The equality `sum_i pi Qi=P` is used only for one-copy endpoint and drift
terms. The two-copy law remains `sum_i pi (Qi tensor Qi)`; it is not
silently replaced by `P tensor P`. Changing the partition with observation
time would change that law and its entropy budget. The note explicitly
retains the missing fixed-partition or controlled-tree selection needed to
connect this strip estimate to arbitrary receiving sets.
