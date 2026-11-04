# Audit: soft velocity minima retain a spatial expansion debit

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Source: `core_soft_minimum_transport_jacobian.md` (SSI), frozen
`29b5127ee3b9df25b56830d5b89b03ddf6d14a24`.
Verdict: **NO_GAP_FOUND in the smooth identities and their stated scope.**

The compact velocity support and smooth local hypotheses justify each
differentiation. Differentiating the normalized Gibbs expectation gives
`D_x beta=-Cov(v,D_x h)/epsilon`; differentiating its quadratic center
term gives `D_c beta=(2B/epsilon)Cov(v)`. The trace of the first identity
has the sign

    E[v.grad_x h]-E[v].E[grad_x h]=-epsilon div_x beta.

Consequently `T_beta H=E[T_v h]+epsilon div_x beta`, exactly as stated.
The original collision rows depend on the sampled source velocity and
must remain inside the expectation. SSI4 correctly retains them rather
than silently commuting the operator with the soft minimum.

The spatial flow Jacobian is positive while the smooth flow exists and
satisfies `d(log J)/dt=div beta`. Integrating the preceding exact
identity therefore gives SSI5 with the adverse EXPANSION sign. The
positive part of `epsilon log J` cannot be removed by replacing hard
winner selection with a smooth mean.

In one dimension the parameter derivative solves the displayed
inhomogeneous scalar variational equation. Its integrating factor is
`J^(-1)`, so the formula `S=J integral J^(-1)(2B/epsilon)Var` is correct.
The nonnegative covariance yields scalar monotonicity, and nonzero
variance yields strict positivity for positive time. This does not
bound J without control of the integrated variance factor. In higher
dimensions the corresponding matrix products do not preserve the
scalar order argument; SSI correctly makes no such claim.

The diagnostic leaves two separate debts: the sampled original-row
collision term and the spatial expansion cost along the parameter
selected to hit a target. CFE supplies initial values on a common
actual fiber but does not bound either later quantity. No native
coverage, height bound at every preimage, or impossibility theorem
is inferred in this receipt.
