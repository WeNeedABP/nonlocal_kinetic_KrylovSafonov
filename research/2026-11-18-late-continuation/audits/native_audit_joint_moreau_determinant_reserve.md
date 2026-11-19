# Independent audit of SMR31: the retained determinant reserve

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/communication_joint_moreau_determinant_reserve.md`,
SMR31 version 1, exact blob
`dae18061c0421ad82c55004e81a6dd930de52f1e`.

Verdict: **NO_GAP_FOUND at the exact smooth-ledger and Hessian-algebra scope.**

The semiconcavity matrix is positive semidefinite, so
`R_det=(1-delta U_xx)(2b-U_cc)-delta U_xc^2>=0`.
Substituting its definition into the exact SMF33 diffusion term gives
SMR2 with a negative `a^2 W R_det` on the right. Moving that term
to the left while retaining the original negative receiving source
gives the simultaneous budget SMR3. The other terms are the same
paid terms of SMF31; no second expenditure of the diffusion estimate
is made.

The actual map derivatives give determinant
`[(1-delta U_xx)(2b-U_cc)-delta U_xc^2]/(2b)`.
At fixed Brownian bridge, the first map from `(z,c)` to `(X_T,c)`
has triangular Jacobian W, even though X_T also depends on c. Its
composition therefore has exactly the phase determinant in SMR5.
The estimate is an upper mass budget, not a common phase-density
lower bound.

For the two-branch regularization, direct differentiation of
`(U_a+U_b-sqrt((U_a-U_b)^2+epsilon^2))/2` gives the stated positive
rho and the negative rank-one Hessian term. Writing
`A=A_0+delta rho(Delta q)^2`,
`2b-U_cc=C_0+rho(Delta p)^2`, and
`U_xc=B_xc-rho Delta q Delta p`
shows the rho squared terms cancel. The remaining coefficient is
exactly SMR7, including the positive cross term
`2delta B_xc Delta q Delta p`.

The displayed positive semidefinite background matrix evaluated on
`(Delta p,-sqrt(delta)Delta q)` gives that coefficient. Its sign is
nonnegative, but it may vanish on a nonzero separation vector if the
background has a null direction. Thus the note correctly declines
the background-free coercive bound. For B=0 the stated simpler
coefficient is exact, and with B_cc=B_xc=0 the pure spatial term is
indeed `2bdelta rho(Delta q)^2`.

Finally no original PDE or true-minimizer source is assigned to the
regularized branch mixture. The CML example illustrates precisely
why a finite completed-interface mass does not bound the original
field height in its noncontact gap. The remaining rough/native
receiving passage is explicitly retained.
