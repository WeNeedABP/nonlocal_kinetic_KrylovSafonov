# Independent audit of the test-weighted selector criterion

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in the optimizer and conditional residual
criterion. The missing PDE estimate is not supplied by this audit.
Frozen source: `reset_trace_weighted_selector_budget_bridge.md`,
`f03f7b1e1fa7f4f51ff9a5cc0ae5673f5dd2db76`.

## 1. Exact fixed-budget row optimization

For a smooth compactly supported nonnegative receiving test, the positive
second difference times |w|^(-sigma) is in L1 and L2 of logarithmic
measure: near zero it is bounded by C|w|^(2-sigma), and beyond the
receiver support the second difference is nonpositive. The same positive
bound is sufficient at a semiconcave point with the stated integrability.

On negative centered differences, raising k to Lambda both improves
the minimization and frees budget. On the positive set, writing
d=Lambda-k gives exactly the bounded L2 maximization in WSB1.3. The
clipped multiplier d_B=min(Delta,tau h) maximizes the pointwise
Lagrangian d h-d^2/(2tau). Integrating its optimality inequality and
using the active norm constraint proves the global optimizer, with
no omitted sign or half-centered factor.

The budget function is continuous on finite tau intervals by the L2
dominator, increases from zero to Delta^2 mu{h>0}, and hence reaches
every strictly smaller positive budget. The limiting/nonbinding and
zero-budget cases are separately stated. Testing it at rational tau
gives a measurable inverse threshold, so the selector is jointly Borel
and even. No abstract optimizer selection is being assumed.

## 2. Debit, slack and concentration

Subtracting the full Pucci minimum gives exactly

    E_B=(1/2) int h(Delta-d_B)dmu.

Thus the residual for the selected row is (E_B-S)^+, with
S=TG+H-M^-G. The formula is an identity, and for a genuine supersolution
S is nonnegative. It is not legitimate to replace this residual by an
unpaid assertion that the minimizing full-class coefficient already
satisfies the budget. Conversely E_B alone can overstate the actual
one-sided source debit because the PDE slack may pay it.

The stated concentration certificate is valid by using d=Delta 1_A:
its norm constraint is exactly Delta^2 mu(A)<=B, and its error is
Delta/2 times the positive collision mass outside A. No regularity
of a sign pattern implies this certificate automatically.

## 3. Same-law entropy and exponential duality

Replacing the optimized coefficient below r by Lambda reduces its
square deviation from Lambda. Its literal additive/finite-proposal
law therefore has EAD entropy with a constant depending on the SAME
fixed B, independent of test and cutoff. The operator error on each
fixed smooth test tends to zero as r^(2-sigma), so this limit can be
taken after the other approximation parameters without changing the
entropy constant.

The entropy function Phi(s)=s log s-s+1 has exact convex conjugate
Phi*(y)=exp(y)-1. Applying Young with y=aR gives WSB3.1. Stopped
occupation is dominated by conservative occupation; although Phi
itself is not monotone below one, EAD's monotone positive-entropy
bound plus the finite volume of K controls its integral, as the source
states. No monotonicity mistake is used in the stopped entropy payment.

For each fixed a, the asserted exponential residual convergence makes
the second term tend to zero, uniformly over the corresponding actual
selected laws. The limsup is at most C_E(B)/a; only then send a to
infinity. This proves the conditional expected-residual conclusion.
The cutoff debit is paid separately at each n with the same uniform
entropy constant. All integrations are against the selected actual
law, not against a reference process.

## 4. Exact scope of the proposed next estimate

A common bound on R_n and L1 convergence imply the exponential condition
because exp(aR_n)-1<=a exp(aC)R_n. Without that bound ordinary L1
convergence is insufficient, so the stronger condition is substantive.
The source also explicitly assumes the high-set and late-value
approximations needed by the inherited finite comparison chains.

No estimate proving this residual condition for an unrestricted sharp
failure family is established. The fixed budget B must be structural
throughout; allowing it to grow with the approximation would change
the entropy and growth constants and would lose the claimed transfer.
Within those precise hypotheses the optimizer and paid consequence
are correct, and WSB2.2 is a concrete remaining PDE quantity to control.
