# Independent audit: the version-3 complete-pool majorant search

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Verdict: **CHECKED / NO GAP FOUND in the stated floating search scope.**

## Exact version and inherited scope

The audited implementation is
`../code/piecewise_c1_full_band_inverse_search_v3.py`, git blob
`91df87bbf73a1d7d6498266ce1aa0e52d8ee8a45`.
I read its complete diff against v2, reopened the unchanged algebra,
signed norm oracle, and export interfaces, and independently exercised
the new majorant on random coefficients and a complete test pool.
The v1 algebra audit is `1c5687a0eba4bc0ccbbc59bde129d8f8114e096f`;
the v2 norm-pool audit is `7fb2289213401139c875a522c0e501ef1a637d9b`.

This remains a floating, finitely sampled search. Neither complete pool
evaluation nor line search certifies the source supremum between pool
points. The separate exact full-source certificate remains necessary.
The finite mark-library scope is unchanged.

## Full-pool support and descent

At each pool point let B(c) be the linear centered transport defect and
P_b(c) the linear full Cauchy band increment. For the old coefficient
vector c0, the support

    ell_0(c)=sum_b sign(P_b(c0)) P_b(c)

satisfies ell_0(c)<=A_B(c)=sum_b |P_b(c)| and equality at c=c0,
including zero-band values. The code's `majorant_pair` computes
B(c0), A_B(c0), B(c1), and ell_0(c1) on EVERY point of the prescribed
fine pool. Its output-symbol signs, physical transport, and full band
normalization agree with the previously checked evaluator.

For c_theta=(1-theta)c0+theta c1, the evaluated bound is exactly

    max_pool [|B(c_theta)|-d ell_0(c_theta)]_+.

It majorizes the actual finite-pool residual, and equals that residual
at theta=0. The norm oracle returns SIGNED grid evaluations, with both
signs explicitly present; it does not return their absolute values.
Consequently interpolating its two arrays is the exact complete-pool
norm evaluation at c_theta. Taking the maximum and dividing by the
Fejer factor is therefore legitimate and introduces no stale norm.

The line search accepts only a dyadic theta whose sum of the complete
norm and complete source majorant improves the prior actual pool cost
by the specified tolerance. Theta=0 remains available. The actual
residual is then recomputed on the whole pool, with a numerical
nonincrease assertion. Thus a proposal cannot improve only the active
LP sample while silently worsening the recorded full-pool objective.
The initial warm profile is included as the first best candidate, and
the target functional is normalized once before optimization.

## Constraint bookkeeping and exact export

Source cuts are selected from the proposal's complete-pool MAJORANT,
not only from its smaller actual residual; they are retained even when
the step is rejected. Norm cuts likewise use the complete proposal norm
pool. Both sets are inserted before the progress checkpoint is saved.
Resume compatibility checks preserve their index geometry; an old cut
is merely a chosen valid point of the same pool. The next LP may change
the support signs, as is appropriate for a new majorization step.

The final profile is the best complete-pool candidate seen, while the
saved active cut sets can contain later cuts. This is harmless: those
indices remain valid constraints for any later restart. Shared nodal
values/slopes and exact rational cubic export are unchanged from v1.
The reported stationarity condition is a floating pool diagnostic,
not a continuum optimality theorem.

## Independent reproduction

`../results/alternate_piecewise_v3_majorant_audit.json` records seed
20261115, 507 points including all time knots, and six segment parameters.
The original-support equality error was zero; the maximum numerical
majorant violation was 1.71e-13, signed norm-linearity error 1.78e-14,
and cost-majorant comparison error 1.14e-13. These are floating algebra
checks, not substitutes for the inequality proof above.

No source or implementation correction was requested.
