# Independent audit of finite velocity regression and full collision closure

Date: 2026-11-17 UTC. Reviewer: /root/fourier_contrast.
Candidate: RGR26 v1,
`../notes/root_finite_velocity_regression_full_collision_and_transport_gate.md`.
Frozen candidate blob: `46e047b40da47b982f42af832f53b7aa57bff0ad`.
Verdict: **NO_GAP_FOUND at the fixed-feature, fixed-positive-ridge,
ordinary-actual-law scope.** The transport and native face gate remains
open exactly as stated.

The candidate was retrieved completely from the exact GitHub blob after
the local execution environment became unavailable. Its algebra was
reconstructed independently. This audit is saved directly as a GitHub
blob for the parent to attach to the research tree; no branch change
is made by the reviewer. NLA's full actual-law and ground conventions
were read completely during the preceding RFO audit. The reviewer also
authored LCS, which is a cited input, but did not co-derive RGR.

## 1. Actual full-row feature estimates

For a fixed finite vector \(\beta\in C_b^2\), the original even small
marks are controlled by its second differences. The natural correction
has integrand
\((g(v+w)/g(v)-1)\Delta_w\beta=O(|w|^2)\) on small marks, uniformly
in the sender. The full natural large-mark rate is uniformly bounded,
so boundedness of \(\beta\) pays all its large receiving tails.
These give the asserted uniform \(L_Q\beta\) and matrix jump-square
upper bounds with no coefficient derivative.

The actual constant-rate reset contributes
\[
 a_*\int\eta(v')[\beta(v')-\beta(v)]
                     [\beta(v')-\beta(v)]^T\,dv'
 =a_*\{\Sigma_\eta+(\bar\beta_\eta-\beta(v))
                         (\bar\beta_\eta-\beta(v))^T\}.
\]
Hence \(\Gamma_Q(\beta)\ge a_*s_0I\) is a genuine pointwise full-row
energy bound. It is not a lower bound for the conditional covariance
of \(\beta(V)\) given the observation. The reset is included once in
the complete generator throughout.

## 2. Regression, singular covariances, and the envelope

The conditional minimization first gives
\(a=u-b\cdot A\), then
\((\Sigma+\theta I)b=C\). Its normal equations are exactly
\(E_y e=0\) and \(E_y(e\beta)=\theta b\). The covariance block matrix
implies
\[
 C=\Sigma^{1/2}z,\qquad |z|^2\le\operatorname{Var}_yU,
\]
with \(z\) chosen in the range when \(\Sigma\) is singular. Maximizing
\(\sqrt{s}/(s+\theta)\) gives the stated
\(|b|\le\sqrt{\operatorname{Var}_yU}/(2\sqrt\theta)\).
In particular the complete predictor is bounded at a fixed positive
ridge. No inverse unregularized conditional covariance is used.

The minimized value is
\(r_X-\int m C^T(\Sigma+\theta I)^{-1}C\). Since
\(\Sigma\le B^2I\), the removed fraction is at most
\(B^2/(B^2+\theta)\operatorname{Var}_yU\). This proves both sides
of RGR6, including singular conditional laws.

The Student relative score satisfies
\[
 |\nabla_y\log k_\epsilon(y-x)|
 =\frac{2p|y-x|}{\epsilon^2+|y-x|^2}\le p/\epsilon.
\]
Differentiating only this kernel gives bounded spatial derivatives of
every normalized bounded moment. Differentiating the regularized
matrix inverse therefore gives bounded \(a,b\) derivatives at fixed
\(\epsilon,\theta\). The coefficients may depend on these parameters,
as explicitly permitted in the candidate.

For the time-envelope justification, the moment equations do not
require derivatives of the rough row. For example, with the position
kernel denoted by \(K\), the physical part of the derivative of
\(E[U\beta K]\), after using the harmonic equation, is
\[
 E[K\{U L_Q\beta+\Gamma_Q(U,\beta)\}].
\]
The cross form is controlled by the ordinary \(\Gamma_Q U\) and the
bounded feature energy. The other transport terms use the actual
first velocity moment. Local positivity of the smoothed output
density and localization justify the fixed-stage absolute continuity.
The envelope cancellation then removes all optimizer time derivatives.

## 3. Exact full live ledger and its signs

On the augmented law with the same fixed independent position noise,
a physical velocity jump changes \(V\) but leaves \(Y\) unchanged.
Thus \(b(Y)\) is fixed inside its jump square. With \(e=U-F\), harmonicity
gives the forward physical contribution
\[
 -2e\,b(Y)\cdot L_Q\beta+\Gamma_Q(U-b(Y)\cdot\beta).
\]
Reversing time gives precisely the collision expression in RGR8.

The forward transport contribution of the loss is
\(-2eV\cdot\nabla_yF\), and that of the ridge penalty is
\(+2\theta b\cdot(V\cdot\nabla_y)b\). Their reverse signs are those
displayed in RGR8. Explicit optimizer derivatives cancel as
\[
 -2E[e(a_t+b_t\cdot\beta)]+2\theta E[b\cdot b_t]=0
\]
by the conditional normal equations. The ridge is integrated against
the actual output law, which is why its transport derivative must be
retained. No constant output prior or posterior refit is inserted.

The elementary inequality
\[
 |\Delta U-b\cdot\Delta\beta|^2
 \ge\tfrac12|b\cdot\Delta\beta|^2-|\Delta U|^2
\]
and the reset floor yield
\[
 \Gamma_Q(U-b\cdot\beta)\ge(c_0/2)|b|^2-\Gamma_Q U.
\]
Young's inequality with coefficient \(c_0/4\) gives exactly RGR9:
\[
 C_\theta\le(4L_0^2/c_0)R_\theta+W_U
                   -(c_0/4)\int m|b|^2.
\]
The replacement \(Ee^2\le R_\theta\) uses the nonnegative penalty.
This complete collision bound is independent of the spatial noise
width and the positive ridge. Its constants retain the fixed feature
family, full-row bounds, and true reset rate. It is ordinary work,
not receiving-source work, on the right.

## 4. Centered transport reconstruction

Write
\(F=u+b\cdot(\beta-A)\). Then
\[
 \partial_jF=\partial_ju-b\cdot\partial_jA
                          +\partial_jb\cdot(\beta-A).
\]
The first conditional coefficient is
\[
 E_y(eV_j)=d_j-\sum_lS_{jl}b_l.
\]
For the second,
\[
 E_y[eV_j(\beta_l-A_l)]
   =H_{jl}+\bar v_j E_y[e(\beta_l-A_l)]
   =H_{jl}+\bar v_j\theta b_l.
\]
The last term cancels exactly with the ridge transport derivative.
This proves RGR10 with the current optimizer and the actual conditional
old velocity. Only first velocity moments are needed for these bounded
features. Neither a fresh \(\eta\) mean nor a conditional covariance
floor has entered.

The unbounded formal choice \(\beta(V)=V\) would require further
moments, generator bounds, and control of its optimizer. Algebraically
it gives \(d-Sb=C-\Sigma b=\theta b\), as stated, but the bounded
feature theorem does not authorize that substitution or the
zero-ridge limit. The mixed-pressure derivative remains even in the
formal calculation.

## 5. Same-prior transfer and exact limitations

Inserting each bounded optimizer into the other same-prior
variational problem proves RGR11. The penalty is unchanged, and the
squared-loss difference is
\((U-G)(U+G-2F)\), uniformly bounded by a constant times \(|U-G|\)
at fixed \(\theta,B\). A genuine product birth makes \(C=0\), so its
immutable value is exactly \(r_X(I)\). The same equality for a reset
source is only at that source's own optimizer; the candidate does
not use it to replace a current source loss.

The fixed-ridge lower comparison and the upper bound by \(r_X\) give
exactly the conditional coarse and fine statements in Section 6.
They do not create a coarse face uniform in a shrinking spatial
width. The derivatives in RGR10 and any moving-scale terms still
require a native estimate. VSA's favorable transport term belongs
to a different observation/potential and cannot be added to RGR9.

The candidate therefore supplies a valid uniform full-collision
closure for this finite regression potential and an exact, still
unpaid transport expression. That is the full accepted scope.
