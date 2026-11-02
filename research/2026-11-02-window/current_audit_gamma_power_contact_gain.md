# Independent audit of the Gamma-stage power contact estimate

Date: 2026-11-02. Auditor: /root/signed_current.
Candidate: direct_gamma_power_contact_gain.md, blob
9243a0e5822a7526a92e0066e4a408e6f49c6e51.
Dependency inspected: GRC1--4 in
direct_gamma_resolvent_collision_hierarchy.md.
Verdict: NO_GAP_FOUND in the stated conditional smooth/contact scope.
The first stage and contact localization remain separate obligations.

## AGP1. Uniform increment exponents after the first stage

Choosing sigma<beta<min(2sigma,2) gives beta/sigma<2 and beta/2<1.
The GRC second-translation estimate is bounded by
C|w|^beta s^(-beta/sigma). Its Gamma integral is
r^(beta/sigma) Gamma(j-beta/sigma)/Gamma(j), bounded uniformly for
j>=2. The first-translation estimate raised to beta/2 similarly
uses the strictly smaller exponent beta/(2sigma)<1. The constant
finite-past cap has no velocity increment. Thus both GPC1.1 bounds
have the stated scaling and no j, delta or data-derivative loss.

At Q_j(v)>=b, small enough scaled marks make each relative first
increment at most one half. The lower Taylor inequality for log
controls the centered difference of -A log Q_j from above by
C_(b,M) A(r^(1/sigma)|w|)^beta: the squared first increments have
exactly the same beta order as the centered increment. Evenness
then bounds the nonlinear log collision by the integral of
min(C A rho^beta,1) at small rho and by one on the remaining marks.
Radial integration gives C r A^(sigma/beta), because beta>sigma.
This is a signed upper collision bound; no receiving positivity floor
is used in its constant.

## AGP2. Reconstruct the exact reference cancellation

Write z=Q_j(v+w)/Q_j(v). Then N_(a_ref nu)(-A log Q_j)
equals a_ref integral(1-z^A), while
A a_ref L_nu Q_j/Q_j equals A a_ref integral(z-1).
Their sum is exactly minus B_A, with B_A>=0 by convexity of z^A.
The residual-row term is therefore N_R P-B_A, as asserted.

At the receiving upper contact, TF>=TP and
N_K F=N_K P-E, where E is the actual nonnegative residual. Since
TP=-A TQ_j/Q_j and the finite-past reference inequality is
TQ_j<=a_ref L_nu Q_j+r(Q_(j-1)-Q_j), these identities yield

    A r(1-Q_(j-1)/Q_j)+E+B_A<=N_R P-h/U.

This verifies GPC3.2 including all signs. Replacing -h/U by its
absolute bound gives the displayed inequality. The lower-tail cap
has the favorable sign inherited from GRC and is not omitted.

## AGP3. Stage selection and structural denominator

Comparing a winning stage j with j-1 at the SAME physical point gives
Q_(j-1)/Q_j<=exp(-c). The shared-data input at stage two and F<=L
give Q_j>=b_* exp((j-2)c)2^(-1/A). In particular every winner j>=1
has the fixed lower bound b_* exp(-c)/2. Stage zero has the bounded
value (1-A)F<=(A-1)log M, so a sufficiently large fixed L excludes it.

With this denominator, the linear source gain A r(1-exp(-c)) exceeds
the uniform sublinear cost C r A^theta for sufficiently large fixed
A. Under the stated small-source condition, every winner j>=2 is
excluded. The remaining conclusion is exactly that a winner must be
j=1. The proof correctly does not claim the increment exponent beta
at that first stage or discard its critical initial-age integral.
