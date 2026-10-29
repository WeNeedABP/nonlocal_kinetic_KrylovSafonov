# Independent audit of the positive quantile contact budget

Date: 2026-10-28. Auditor: /root/audit_new.
Verdict: **NO_GAP_FOUND** in the stated conditional theorem.

Audited source: `source_quantile_defect_contact_budget.md`, Git blob
`525170e4197cef48f2aa7ad67e98b76c0bb266c9`.
Dependency: the full PLD source at
`4117388d323db5f3274ecb4916f9ffb25daebeec`, independently audited in
`source_partial_legendre_pressure_defect_audit.md`.

1. The Neumann heat operator preserves monotonicity. Its derivative
   evolves by the positive Dirichlet heat semigroup; approximation of
   increasing L2 data and the fixed-time L2-to-C1 estimate justify the
   statement for each quantile. Thus B_epsilon is a positive measure.
   Quantile continuity in L2 makes the coefficient continuous in time
   and mass, so its value on the singular measure nu is unambiguous.

2. The boundary pairing is legitimate. First use the actual W1,2 mass
   traces of Q to integrate u=-Q_p against a C1 function on [0,1]. The
   resulting boundary term is time constant because E V_t is constant.
   Only after that integration by parts is Q_t=nu used. The latter
   passage requires cutoffs on f', not derivatives of those cutoffs.
   Uniform boundedness of Q and finite total nu mass on compact time
   strips pay the passage to both mass endpoints.

3. Since Z is H1 in time with values in L2, A_epsilon Z can be
   approximated by smooth time tests uniformly in C1, with derivatives
   converging in L2_t C1_p. This establishes the product identity

       (1/2 <Z,A_epsilon Z>)''
          = <u,A_epsilon u> dt + B_epsilon

   without assuming u_t is itself a Radon measure.

4. The original martingale identity for the second spatial moment is
   correct. For r<=s, E[V_r V_s]=E[V_r^2], and the initial cross term
   E[X_0 V_s] is constant. Expanding E(X_0+integral V)^2 therefore gives
   (E X_t^2/2)''=E V_t^2 with no stochastic-integral or spatial-tail
   subtraction. All products are integrable under the stated L2
   hypotheses. Under the WHOLE-graph premise this equals ||u||_2^2.

5. Strong heat convergence is uniform on the compact image of a compact
   time interval under Z; the u pairing converges in L1. Consequently
   the positive B_epsilon converge to zero locally as measures. Fatou
   with a compactly supported nonnegative time test proves the stated
   liminf conclusion along every fixed deterministic sequence.

6. For the bounded-jump stable application, nu=0 on a nonempty open
   time strip would make u independent of time there. The graph then
   makes E V_t^2 constant, contradicting the strictly positive original
   jump-square compensator. This conclusion uses the same original
   whole law and does not cut it at a future velocity event.

The theorem supplies a necessary concentration condition, not an
exclusion. Spatial occupation AC gives positive ordinary quantile
slopes at dt dp-typical points; it does not give a lower slope bound
at nu-typical points. That remaining trace issue is correctly retained
in QDC5. No immutable binary spatial tag or general kernel is resolved.
