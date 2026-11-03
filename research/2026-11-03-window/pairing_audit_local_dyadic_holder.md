# Independent audit of the local dyadic additive smoothing upgrade

Date: 3 November 2026. Auditor: /root/intrinsic_pairing.
Verdict: **NO_GAP_FOUND in the stated proper-class scope.**
This is not an audit of a complete resolution of the unrestricted target.

## QDA1. Exact versions and scope

The following two files were read completely, and the analytic and local
steps were reconstructed independently:

- QHD, `root_local_dyadic_additive_holder_upgrade.md`,
  blob `d9d72ba92d94f6f17b1a8e6c1a011084a4dd6b5c`.
- QHT, `root_quadratic_reference_classical_holder.md`,
  blob `a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5`.

The prior independent QHT audit is
`pairing_audit_quadratic_reference_classical_holder.md`,
blob `71b5e896f7132f6ba8903bc71ecb5d3be33a866f`.
QHT's exact path construction, occupation absolute continuity and true
classical exit comparison are premises here, not replaced by a smooth-row
approximation.

QHD proves a local analytic implication from one SAME additive evolution
and one globally bounded extension:
\[
 |u(t,z)-R_{t,h}G(t-h)(z)|\le A h^\delta,\qquad
 0<\delta\le\tfrac12.
\]
It then uses QHT's additional uniform quadratic-reference budget to set
\(\delta=1/2\). It does not assert that such an approximation holds for
an arbitrary target row.

## QDA2. Weighted derivative tails really are available

After kinetic normalization, QHT's small-mark characteristic function
and every frequency derivative are uniformly rapidly decreasing.
The exponent's first derivatives have polynomial growth by sine
cancellation; derivatives of order at least two use finite bounded-mark
moments. Fourier inversion therefore gives uniform Schwartz seminorms
of the small-mark density, not merely the unweighted first derivative
bound stated in QHT.

The independent normalized large-mark endpoint is compound Poisson.
Its marks have the form \((-q w,w)\), \(0\le q\le1\), and its intensity is
bounded uniformly. For every \(p<\sigma\), its \(p\)-moment is bounded
uniformly. Subadditivity suffices for \(p\le1\); for \(p>1\) the elementary
finite-sum inequality and the Poisson moments suffice. Convolution
therefore gives exactly
\[
 \int(1+|y|^p)|\nabla p_{t,h}(y)|\,dy\le C_p .
\]
No first physical velocity moment was introduced when \(\sigma\le1\).

For a start in \(U_0\), an endpoint outside \(U_1\) lies at normalized
distance at least \(c h^{-1/\sigma}\). A position-only exit has a
larger normalized distance, so using the weaker one is legitimate.
Markov's inequality applied to the WEIGHTED ABSOLUTE DERIVATIVE gives
the factor \(h^{p/\sigma}\). The initial-velocity derivative is the
terminal-velocity derivative minus \(h\) times the terminal-position
derivative. Both have scale \(h^{-1/\sigma}\). Consequently QHD6
has the correct two powers; it does not replace a derivative tail by
an ordinary probability tail.

## QDA3. The local semigroup telescope closes

For the time-dependent additive evolution, the actual adjacent-time
composition is
\[
 F_h(t)-F_{2h}(t)
 =R_{t,h}\bigl[G(t-h)-R_{t-h,h}G(t-2h)\bigr].
\]
There is no time derivative of the reference coefficient in this
identity. Its inner error is \(O(Ah^\delta)\) on \(U_1\) and \(O(M)\)
globally. Differentiating only the outer kernel and using the preceding
tail estimate pays the uncontrolled exterior error.

Choose \(\delta\sigma<p<\sigma\). Since \(h^{p/\sigma}\le h^\delta\)
for \(h\le1\), the resulting difference bounds are
\[
 \|\nabla_v(F_h-F_{2h})\|_{L^\infty(U_0)}
 \le C A h^{\delta-1/\sigma},
\qquad
 \|\nabla_x(F_h-F_{2h})\|_{L^\infty(U_0)}
 \le C A h^{\delta-1-1/\sigma}.
\]
The local approximation separately gives the \(O(Ah^\delta)\)
amplitude bound and uniform convergence of the dyadic telescope.

For either derivative exponent \(\kappa\), the sum of
\[
 A\min(h_j^\delta,rh_j^{\delta-\kappa})
\]
is \(C A r^{\delta/\kappa}\), splitting at
\(h_j\asymp r^{1/\kappa}\). The strict inequality \(\kappa>\delta\)
holds even in the velocity direction because \(\sigma<2\).
The coarse initial smoothing term has a structural gradient and is
paid by the same Hölder power. This proves precisely the equal-time
exponents
\[
 \beta_v=\delta\sigma,\qquad
 \beta_x=\frac{\delta\sigma}{1+\sigma}.
\]
The coordinate segments and intermediate phase remain in the product
balls. The enlarged time buffer in QHD3 is enough for all adjacent
intervals used in the telescope.

## QDA4. Time and the final local estimate

For a time difference \(h\), the additive endpoint leaves the retained
phase interior with probability \(O(h)\), using fixed margins and the
upper-row maximal estimate. On the retained event the just-proved
anisotropic spatial estimate applies. Both powers are strictly below
\(\min(1,\sigma)\), so the endpoint moment bounds give
\[
 E|V_h-v|^{\beta_v}\le C h^\delta,\qquad
 E|X_h-x|^{\beta_x}
 \le C(h^{\beta_x}+h^\delta).
\]
The first position term is the bounded initial ballistic displacement
and is correctly retained. Since \(\beta_x<\delta\), the resulting
time exponent is \(\beta_x\). The extension and true exit faces are
those already paid in QHT; no global equation or artificial boundary
value is used.

For QHT, \(\delta=1/2\) gives
\[
 \alpha_*=\frac{\sigma}{2(1+\sigma)},\qquad
 C(1+\sqrt B)(M+H).
\]
The quadratic coefficient budget \(B\) remains an additional
hypothesis. The proof does not bound it from the original profile
energy or identify a signed nonlinear current for the unrestricted
problem.
