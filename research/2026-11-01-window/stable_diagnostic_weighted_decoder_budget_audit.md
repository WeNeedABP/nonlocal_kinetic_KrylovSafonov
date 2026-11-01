# Independent audit of the weighted decoder budget

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Candidate: `stable_diagnostic_weighted_decoder_budget.md`, Git blob
`c713eb05a1ddca8ffb825774b0d4fdac3ebac40f`.
Verdict: **NO_GAP_FOUND** in WDE1--3 with the stated global uniform
integrability premise and the independently audited RTA estimate.

The smooth-test estimate follows directly by applying Cauchy--Schwarz
to the sequences alpha_j and k_j^(-delta). With square normalization
D_N, its decay is D_N^(-1/2), regardless of the sizes or phases of the
individual weights. Temporal factors and spatial directions may vary
because RTA is uniform in both.

Global L2 boundedness extends this convergence to every L2 test by
density of smooth compact tests. Convergence in probability on a
positive-measure subset plus the resulting L1 uniform integrability
gives L1 convergence there; bounded tests supported on that subset
identify any limit as zero. The weaker global uniform-integrability
version is also valid: bounded Lusin approximation with a uniformly
bounded smooth extension pays its exceptional set by uniform
integrability, then its uniform approximation error by the uniform
L1 norm. A bound restricted only to the decoder subset would not
justify that global approximation, and is correctly excluded.

For the dissociated joint Riesz model the stated first and pairwise
digit moments follow by selecting the unique cancelling Fourier terms.
The squared norm is exactly
`1/4+1/D_N-(sum epsilon_j^4)/(4D_N^2)`, and its squared error from
`exp(iv)/2` is the last two terms. Thus the uniform L2 bound and
nonzero probability limit hold even for digits epsilon_j decreasing
to zero with divergent square sum. Domination of the actual WRAPPED
joint laws by these models transfers both bounds after integrating
the (possibly integrable time-dependent) domination constant.
Periodic decoder expectations agree for wrapped and real laws, so
the application of RTA is legitimate. No such domination is asserted
for a general carrier.

This closes the specified uniformly integrable weighted-Riesz
workaround, while leaving nonintegrable decoder concentrations,
non-summable frequency budgets, and arbitrary Borel carriers open.
