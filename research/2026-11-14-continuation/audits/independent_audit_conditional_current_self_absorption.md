# Independent audit of conditional current self-absorption

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS within the exact conditional and single-edge scopes.**

Audited source: `../notes/conditional_current_self_absorption_and_exact_edge_weight_obstruction.md`,
SCA version 1, exact blob
`4b2bd7a739d5266cace86b618351d5712d3a4a48`.

For the same conservative symmetric output channel, moving its
action between likelihoods and the Brier envelope gives C_phys=-P
with both incoming and outgoing terms retained. The source correctly
requires this matching to be independently verified for any different
physical or grounded channel.

Substituting E<=P+B+C_0R and P=-C_phys into the first inequality
of SCA2 gives (1+A)C_phys on the left. Subtracting (1+A)B then
leaves exactly one negative B on the right. This proves SCA3 for
every finite A>=0; no unmentioned small-contrast requirement is
needed. The score premise, available negative forms, and true
amplitude derivative remain hypotheses, rather than conclusions
of this algebra.

The edge calibration has
p_0=1+epsilon, p_1=1+delta+epsilon and
Delta u=-epsilon delta/(p_0p_1). Direct substitution gives

    H_e~-2(Lambda-lambda)epsilon^2 delta^2,
    D_e~2lambda epsilon^2 delta^2,
    E_e~(lambda/2)epsilon^2 delta^2.

Thus its stated ratio tends to 2(Lambda-lambda)/lambda, and the
displayed fixed-coefficient absorption fails precisely in the
strict parameter range stated. The rare colored likelihood has
zero Hellinger increment on this edge, so its zero score contribution
is exact. The true scalar theta contraction still holds at each
endpoint and does not contradict the calculation.

The two endpoint masses can be realized by evaluations of a common
positive even kernel with a midpoint rare source and an off-center
majority source, then positive prior-mass scaling. This realizes
the claimed edge geometry only. The source explicitly refrains from
calling it a complete stable-current or native counterexample.

No correction is required. Channel, ground, posterior, mark, and
amplitude-endpoint matching remain necessary before applying the
conditional positive absorption theorem to IRA or RKR.
