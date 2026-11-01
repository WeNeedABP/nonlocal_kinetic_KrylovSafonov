# Audit of the old terminal-flag heat perturbation

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_old_flag_heat_perturbation.md`.
Verdict: NO_GAP_FOUND under the stated common-observation and
future inverse-Gram hypotheses.

For the reference-only change the exact subtraction is
Delta=-int mf log(1+u)+int m_q f_q log(1+u_q).
Conditioning on the heat output gives OFH2, including the minus
conditional covariance. Concavity of log gives a nonnegative Jensen
gap at most Var(u)/2; its one-Lipschitz property bounds the variance
of log(1+u). Two Cauchy--Schwarz steps yield OFH3 with the correct
factor. The recent label can be shifted from f to f-1 before using
OFE, so its energy scale is C^2, not (1+C)^2. This verifies OFH1.

For changing both old and augmented measures, the FSH proof does
not need A to dominate the new reference. It needs B<=k times
the new reference and B<=k(A+B), plus bounded positive main ratios
so relative entropies are defined; these hold. The loose OFH4
constant dominates both that FSH contribution and OFH1.

The actual flag identity G_s^t-G_s=(1-gamma)W_s is nonnegative,
and W_s<=G_s supplies the raw domination with k<=lambda_A ell/2.
Combining C=1/h and E eta^alpha<=C/ell gives O(1/h) for h<=1.
The bound uses uniform conditional masses. The physical core
weights and current state depend on past history, hence are
independent of the exogenous future clock in the causal model.

The same cutoff caution as in the FSH audit applies: no uniform
negative Gram moment is available from a finite lower-q clock
alone. Neither OFH nor FSH identifies a q-dependent incoming
response with a common source addition, nor compares the remaining
current and tilted directional losses. These limitations are
correctly stated in the source.
