# Independent audit of the near-full finite-mark decision reserve

Date: 22 November 2026. Auditor: /root/original_communication.
Reviewed source: challenge_near_full_constant_floor_decision_reserve.md,
exact **458d6c63c06528355ea2416674d9b95c0b6781ea** (NFR35).
Status: **NO_GAP_FOUND in the stated constant-floor/completed-source scope.**

The complete predecessor b47287b8a76b44fc216668ebed34a9294e435cc6
was read. The current blob differs only by the explicit positive
kappa_R range at the start of sections 3--4; that exact insertion
was inspected. The full JCL35 and the same-prior Gaussian-copy
antecedents had been read during this investigation.

## 1. Scalar constants and finite-increment split

F5 is an exact split of the joint Bregman increment: the height
Bregman is evaluated at the receiving decision, while the difference
of the two sender height gradients supplies exactly the missing
cross term.

The height Hessian is the displayed diagonal minus
sqrt(g_0 g_1)11^T/2. Weighted Cauchy--Schwarz gives the negative
part constant cosh((z_0-z_1)/2)<=C_0. Along the height segment,
g_i(s)>=exp(-B)g_i(0), so the integrated height remainder is
at least (R-C_0)exp(-B)W/2.

The decision-dependent height-gradient difference has norm bound
exp(B/2)|d|sqrt(GW). Minimizing its sum with that quadratic height
reserve gives precisely
-exp(2B)G d^2/[2(R-C_0)]. The frozen-height decision remainder is
at least exp(-B/2)G d^2/2. Their quotient gives the exact factor

    kappa_R=1-exp(5B/2)/(R-C_0).

No infinitesimal receiver assumption appears in this argument.
A common height offset changes every relevant quadratic form by
the same scale and leaves the constants unchanged.

## 2. Full-mark constant floor

For each finite symmetric annulus, the source-completed expression
F9 differs from the joint Bregman only by the linear decision
increment. That increment cancels because the coefficient is one
constant source row and the old optimizer obeys F10 for each output.

After source integration, the frozen-height decision Bregman is
exactly 2sqrt(a_0a_1)[cosh(theta'-theta)-1]. This checks both the
factor two in F12 and the absence of a separately retained linear
decision term.

The source now explicitly assumes kappa_R>=1/2 in these sections.
Both relevant Bregman representations are nonnegative, so their
increasing-annulus limits are legitimate extended nonnegative
integrals. Ordinary finiteness, if needed for a differentiated
identity, remains a separate hypothesis as stated. No divergent
uncompensated first-order stable term has been assigned a value.

## 3. Actual covariance addition and scope

For the newly Gaussian-convolved arrays, testing the variational
formula with the OLD decision gives F13 after a change of variables.
The lower sign follows from concavity and homogeneity under common
convolution. Thus the comparison concerns the same fields, source
prior and old decision.

The positive Gaussian-variance representation of the stable measure
then bounds the covariance-addition generator by P_1 with its
matching normalization. A future covariance clock of intensity
kappa_R a has the opposite removal sign, so it is paid by the
source-completed constant-a row. Nonnegative truncation limits and
independent averaging preserve the comparison.

The gray and source-baseline terms have no covariance dependence.
Their material/source evolution is not replaced by a passive law.
For a nonconstant excess row the linear decision term does not
cancel, and a source inequality for a different row cannot pay the
subtracted height action. These two outstanding gates are retained
explicitly in the source.

The proof supplies a genuine finite-mark reserve tending to the
full constant-floor decision current as R increases. It does not
settle the constrained excess-row conflict, a relative signed-gap
clock, or the authoritative Holder target.

This audit was preserved directly through the GitHub blob API during
the observed execution-environment outage. No local save or ref update
is claimed.
