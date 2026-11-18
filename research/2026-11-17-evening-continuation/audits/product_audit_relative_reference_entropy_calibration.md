# Independent audit: relative-reference heat entropy and coarse dilation

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: RRC28 v1, \`notes/root_relative_reference_entropy_current_calibration.md\`.
Exact candidate blob: **ea511f4b939e3d02e450b8ae4f74e8a8a1045c7e**.
Verdict: **NO_GAP_FOUND in the stated common-heat calibration.**

## Exact heat identity

Set \(f=PF(u)\), \(s=\log(P/R)\), \(g=\partial_y\log P\),
\(k=\partial_y\log R\). With generator \(\partial_{yy}\),
\[
 f_h=f_{yy}-PF''(u)u_y^2,\qquad
 s_h=s_{yy}+g^2-k^2.
\]
Thus
\[
 Q_h=\int f[2s_{yy}+(g+k)s_y]-\int PsF''u_y^2.
\]
One integration by parts in \(2s_{yy}\), using
\(f_y=P(Fg+F'u_y)\), gives exactly
\[
 -Q_h=\int P[F(g-k)^2+2F'(g-k)u_y+sF''u_y^2].
\]
The cross term and the coefficient of the relative radial square
are both correct. The formula also follows from the homogeneous
joint perspective Hessian in the three densities \((P_0,P_1,R)\).

If the reference evolves at speed \(a\), differentiating its logarithm
adds \(+(a-1)\int PF R_{yy}/R\) to \(-Q_h\).
Since \(R_{yy}/R=k_y+k^2\), integration by parts gives
\[
 -(a-1)\int P[F(g-k)k+F'u_yk],
\]
with the displayed sign. This is a leading reference-score term,
not merely a scalar mass correction.

## Constant ceiling and actual domination

For \(F=[u(1-u)]^\theta\),
\[
 \frac{F'^2}{-FF''}
 =\frac{\theta(1-2u)^2}
 {(1-\theta)(1-2u)^2+2u(1-u)}
 \le\frac{\theta}{1-\theta}.
\]
The two-by-two Hessian with entries \(F,F',sF''\) is therefore
positive semidefinite for \(s\le-\theta/(1-\theta)\).
The potential itself is negative in that region.

Taking \(R=MP\) in the same-speed identity gives \(g-k=0\);
it removes the raw density-score reserve exactly. The note correctly
does not infer that an arbitrary dominating reference pays the
physical coefficient covariance.

## Coarse scaling

For the declared dilation family,
\[
 \int K_h\log K_h=\int K_1\log K_1-D\log h.
\]
Substitution of \(P_i=m\pi_iK_h\) gives
\[
 Q(ah)-Q(h)=-mD F(\pi_1)\log a.
\]
This nonzero difference persists in the perfectly uninformative
constant-posterior experiment. Hence merely broadening the coarse
observation cannot invoke the degree-one posterior flattening
argument for this density-logarithm potential.

All integrations are under the stated decay/integrability conditions,
or with the explicitly retained cutoff terms. The candidate correctly
claims neither a full stable jump analogue nor a finite-factor
physical-current inequality. Those are separate obligations.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
