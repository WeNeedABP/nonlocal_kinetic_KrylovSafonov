# Independent check of the actual weighted rectangle current interface

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.

```
CANDIDATE_VERSION:
  notes/challenge_clock_current_rectangle_interface.md
  Git blob 9b0383eb7ebebf064a42feae7f62a58098ceab62
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-agent complete-source reading and explicit reconstruction.
  The auditor authored the invoked CST34 estimate, so this is independent
  of the application/diagnostic author, not a second independent proof
  of CST34 itself (that proof has its own separate audit).
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked CR1--11, exact rectangle weights, actual/heat covariance factor,
  native conditional-budget algebra, and bounded Brownian-height example.
  No claim of a strict communication estimate or original target proof.
VERDICT:
  NO_GAP_FOUND in the stated interface and diagnostic scope.
ISSUES:
  None found. The source hypotheses for CR6 and the conditional coarse
  certificate remain explicit prerequisites, not conclusions of CST34.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  Keeping sqrt(psi) in BOTH source current and test, then bare-clock Palm;
  distinguishing original once-paid birth from posterior-tested birth.
```

The actual Gaussian covariance is 2b times the bracket in CR2; CST34's
b is an actual-covariance amplitude, so b_CST=2b is correct. Apply C27
on the longer available clock horizon to j'=sqrt(psi)j and
T'=sqrt(psi)T. The source energy becomes E_i^psi exactly. Its deterministic
envelope is sqrt(psi(t)) on epsilon<r<R. Thus the complementary norm is

    [integral_0^T psi(t)dt]^(1/2)
            integral_epsilon^R r^(-1/2)dr
      =sqrt[(1-exp(-gamma T))/gamma]
                   2(sqrt(R)-sqrt(epsilon)).

This proves CR3, including its finite epsilon->0 limit. The two-colour
Cauchy step proves CR4. No future-dependent posterior is factored into
an independently averaged source budget.

The KW identity gives exactly the C23 source coefficient
2 Lambda_* p/(p+1). The additional initial-germ, orthogonal and revelation
curvature only increases the birth; it is not silently made a current.
For CR6, weighted Ito yields

    B^psi<=psi(T)m(T)-m(0)+(gamma+c0)integral psi m.

Use m(0)>=1-delta_birth, m<=1+delta_sep and
psi(T)+gamma integral psi=1. The mass-one terms cancel, leaving exactly
the CR6 right side. Hence gamma=1/(4R) gives the displayed R times the
square root of the actual original-capacity bound. The comparison of
certificate powers in CR7 is correct and is explicitly not a lower
bound on the true current or a native counterexample.

For the Brownian diagnostic, conditional expectation of sin W_1 is
exp[-(1-s)/2]sin W_s. The predictable KW derivative is therefore
epsilon_0 exp[-(1-s)/2]cos W_s. Colour 0 stays in a fixed compact
height interval; its weighted current energy and convex birth both
have positive constants times epsilon_0^2 independent of L. Colour 1
has the opposite derivative but height comparable to L, so its birth
is O(epsilon_0^2 L^(-p-2)).

The same unweighted observation carrier for both colours gives
a1/a0 comparable to L^(-p) pointwise. Since
`partial_0 Phi_k=(Phi_k/a0)^(k+1)`, T0 is
O(L^(-p(k+1))) while T1<=1. Integrating over a fixed lag length H
proves CR11. Thus unweighted energy cannot be bounded by posterior-
tested source under just those actual one-mark/common-carrier premises.
The example does not claim the missing native own-birth/sharp conditions.

The final warning is mathematically necessary: the local matched
matrix/current/source inequality already pays the current more sharply.
Adding CR7 as a new adverse debit would spend away that gain. CST34's
signed-current regularity remains available for a genuinely new transfer
or coefficient-score comparison; the application does not supply one.
