# Audit of the signed future-Gaussian current payment

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `stable_diagnostic_signed_gaussian_current_payment.md`, blob
`99c20e1abeb76e862df0aef85bb82006cb25defb`, complete SGC1--3.
Verdict: NO_GAP_FOUND in the natural-cutoff, positive-background scope.

The physical Gaussian current has sign
-tr(A1 J_xx)+tr(A0 J_vx). This agrees with the opposite Gaussian
correction in RFS/GHC. Pointwise square completion in the spatial
score gives exactly (1/4)A0 A1^(-1) A0 in the velocity-score block;
commutation of A0 and A1 is unnecessary. The fixed rational velocity
factor bounds J_vv by C N/R^2 even when the latent terminal weights
depend on the retained clock. A finite clock's A0 and A1 have the
same span because all its ages are positive, which verifies the
pseudoinverse convention as well.

Under q=ell^(1/alpha)z and age=ell u, the matrix product has factor
tau ell^(1/alpha-1). The unit truncated clock has all positive
moments of its total z mass. Restricting to the second half of the
age interval and finitely many small spanning caps bounds the
smallest eigenvalue of M1 below by a constant times the minimum cap
mass. Each mass has Laplace decay exp(-c lambda^alpha), hence every
negative moment. Cauchy--Schwarz pays the correlated product
lambda_min(M1)^(-1)(tr M0)^2 without an independence assumption.

The actual future-only recent mass has the required uniform bound:
its physical current part is independent of the future clock and has
the bounded compensator-rate mass; its future-source value is bounded
by a structural constant times 1-exp(-ell/h). Thus the clock-dependent
mass can be replaced by N_* in the upper estimate. The exponent
2/sigma-1 is positive for every sigma<2.

This audit concerns a SIGNED upper bound. It supplies neither an
absolute-current estimate nor a bound for the residual Student
spatial commutator. The source correctly restricts its vanishing
matrix-moment estimate to the natural cutoff, keeps the positive
observation during the convergence argument, and does not claim
uniform inverse moments for finite bands. RCA's Student shear formula
with the Gaussian covariance held fixed is compatible with the
stated separation and retains its own unresolved spatial-scale cost.
