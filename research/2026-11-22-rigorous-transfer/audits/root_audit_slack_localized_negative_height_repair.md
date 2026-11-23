# Audit of slack-localized negative-height constraint repair

Date: 22 November 2026. Reviewer: /root.
Candidate: NLR35,
contact_slack_localized_negative_height_repair.md,
exact **b763218d048e08765da04b1814018b6a2f7c5642**.
Review mode: independent written reconstruction from the complete
frozen source, the complete NCA source and its exact d=0 correction,
and the complete SLO construction. This is not formal verification.

VERDICT: **NO_GAP_FOUND** in L1--L10 and their stated scope.

## Reconstructed fragile steps

The active source has height D>=0, and both receivers are nonnegative.
Thus negative paired curvature has magnitude at most 2D. The
minimal-height annular row inherits the reference's full eta slack.
Changing b to a only on negative-height, negative-objective marks
outside r_D increases the source by at most
Q D integral_(|w|>r_D) nu=eta. The unchanged inactive constraint is
automatic. This is one actual even feasible row and retains the
full constant stable background.

All positive excess objective terms can be discarded, leaving the
adverse inner conflict only. At D=0 that conflict is empty; no division
by D or fictitious limiting row is used.

The old JCL tests exp(plus/minus theta) are bounded. First and second
L1 Gaussian derivative bounds prove L5 for their literal
backprojections, uniformly in the prior. NCA's positive linear
height credit and nonnegative exponential remainder imply
A_-<=D_R- on the relevant negative-height marks. Integrating
min(1,kappa^2|w|^2) over a ball gives exactly the two branches in
L7; insertion of r_D gives L8 with exponent (2-sigma)/sigma.
The controlled annulus can only reduce this negative error.

For the terminal average the scalar positive-part multiplier is
fixed at the current prior and is nonnegative. Averaging NCA thus
bounds the negative part of the COMBINED raw objective by the
corresponding average of negative decision terms. Repair is performed
on that combined conflict set, so it remains ONE row rather than a
different row for each terminal time. On ages at least epsilon the
previous radial estimate applies; on smaller ages the bounded raw
test and finite m(E) give the explicit
epsilon^(1-gamma)/(1-gamma) remainder. Dropping the multiplier from
the adverse term only weakens the bound.

## Scope retained

The constants are independent of native derivatives and the prior
but depend on the fixed entropy parameters and structural tuple.
The finite-annular diagonal term is not uniform in annular
exhaustion. For the kinetic covariance, the loss can still be
critical in remaining time. Increasing eta changes the actual
height ledger; E[D/eta] need not vanish. No relative gap clock,
HAC history estimate, unrestricted Holder theorem or target
counterexample follows.

The audit source was preserved through GitHub during the execution
environment outage. No local save or unavailable computation is
asserted.
