# Independent audit of the actual-law covariance telescope obstruction

Date: 2026-11-05. Reviewer: /root/kjn_audit.

CANDIDATE_VERSION: [KJN](../notes/krylov_jump_actual_forward_null_telescope_obstruction.md),
Git blob 0bc93e4f9a16932038df04ae60c83b05b8ee289b.

RELATED_SOURCE_NOTE_VERSION:
[primary-source/interface note](../notes/krylov_jump_primary_source_and_interface.md),
Git blob ee9c365800e2743aa756440a6cb1a92f472f1fe7.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate worker reconstructed the
complete candidate, including the actual-law identification, weighted
Gaussian asymptotics, and parameter order. The worker read the exact target
and historical SMT source, and directly inspected the primary Hao–Zhang
HTML source. This is a written mathematical review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: KJN1–KJN7, for every fixed
\(0<\sigma<2\), \(1<p<2\), and \(0<\theta_0<\theta_1\), in one velocity
dimension, with the specified fine Gaussian observation and a smooth
random initial law. The fixed coarse velocity observation in historical
SMT is absent here. No assertion about a point initial law, every
observation scheme, the general Krylov estimate, or the exact classical
Hölder target is approved.

VERDICT: **NO_GAP_FOUND in the stated auxiliary method obstruction.**

ISSUES: no material error found. The details below make explicit the
weighted tail estimate and the measure-valued uniqueness argument, which
are the most compressed parts of the candidate. They do not change its
statement or its parameter order.

## 1. The common density and fixed normalization

The affine map from \((X_0,V_0)\) to \((X_t,V_t)\), conditional on the
additive stable path, has determinant one. Inverting it gives exactly
KJN7. Every phase derivative of the inverse shear has coefficients bounded
on \(0\le t\le1\); the derivatives of the smooth initial density are
bounded. Differentiation under expectation therefore supplies the claimed
uniform derivative bounds. Jensen followed by the determinant-one change
of variables proves KJN8 for every fixed \(p\ge1\).

On an event of positive probability where the entire stable path stays
within a fixed bound, both random translations in KJN7 are bounded.
The shear and its inverse have uniformly bounded norms. Hence

\[
 \mu_t(z)\ge c(1+|z|^2)^{-m}
 \quad(0\le t\le1)
\]

with a single \(c>0\). This also proves strict positivity everywhere.
The fact that a stable path may lack a first moment is irrelevant: its
càdlàg path is bounded on a fixed compact time interval almost surely.
All integrals defining \(X_t\) are pathwise finite.

The annular operators have finite total mass. Their scaled norms satisfy
\(\rho^\sigma\|L_{F,\rho}g_\rho\|_\infty\le 2\int F\,d\nu\).
Their outputs are supported in the fixed enlarged velocity interval when
\(\rho\le1\). Consequently one constant \(C_*\), chosen using only the
fixed compact density lower bound and the two fixed annuli, normalizes
every \(H_j\). This choice is independent of the eventual first radius,
the lacunarity, and \(N\).

## 2. The forward-null identity and the actual law

Multiplying \(H_j\) by \(\mu_t\) cancels the denominator exactly.
At fixed \(t,x\), write \(C(t,x)\) for its remaining scalar factor.
The incoming-minus-outgoing adjoint term is

\[
 C(t,x)\int\!\big[
 A(w/\rho)L_{B,\rho}g(v-w)
 -B(w/\rho)L_{A,\rho}g(v-w)
 -A(w/\rho)L_{B,\rho}g(v)
 +B(w/\rho)L_{A,\rho}g(v)\big]\,\nu(dw).
\]

Evenness of the two annular measures identifies this with
\(C(t,x)(L_{A,\rho}L_{B,\rho}-L_{B,\rho}L_{A,\rho})g\).
The operators commute as finite translation convolutions, so this
vanishes pointwise. The linear compensator term also vanishes: each row
is even and its perturbation is supported away from zero. No exchange of
two conditionally convergent integrals occurs.

The disjoint mark supports make the ellipticity bound independent of
\(N\). For each finite \(N\), the set \(E_N\) has finite Lévy measure.
The additive baseline with multiplier \(1-\varepsilon1_{E_N}\), plus
proposals of intensity \(2\varepsilon1_{E_N}\nu\) accepted with probability
\((1+H_j)/2\), has total multiplier

\[
 1-\varepsilon1_{E_N}
   +\varepsilon(1+H_j)1_{E_N}
 =1+\varepsilon\sum_{j\le N}H_j .
\]

There are only finitely many proposals on the time interval. Interlacing
them with the additive Lévy path is therefore a conservative construction,
including when the acceptance rule is merely Borel. Its transport is
exactly \(X'=V\); no Brownian component or compensating velocity drift is
introduced.

For completeness, the perturbation operator on bounded tests has norm at
most \(2\varepsilon\nu(E_N)\). The candidate's Duhamel formula is valid
first against smooth compact terminal tests: the baseline backward
semigroup is smooth in phase, the stopped jump formula applies, and
\(\partial_r+{\cal L}_0\) cancels. The remaining integrand is bounded by
the perturbation norm times the test supremum. Conservativity and bounded
convergence remove the stopping.

Equality against these tests determines a finite Radon measure. Taking
the total-variation norm of the difference between two such mild
solutions gives

\[
 \|\eta_t-\widetilde\eta_t\|_{\rm TV}
 \le 2\varepsilon\nu(E_N)
       \int_0^t\|\eta_r-\widetilde\eta_r\|_{\rm TV}\,dr .
\]

Gronwall gives uniqueness for this fixed \(N\). The baseline density
curve itself satisfies the same mild equation because the just-checked
adjoint perturbation is zero. It is therefore the one-time law of the
constructed process. The \(N\)-dependent finite-rate norm is used only
for this identification, not in the uniform estimates.

## 3. The covariance mode has the stated sign and size

On \((0,\pi)\), differentiating
\((1-\cos r)/r^2\) and using \(\tan(r/2)>r/2\) gives strict decrease.
Every radius in the \(A\) annulus lies below every radius in the \(B\)
annulus. Thus the two normalized weighted averages in KJN11 are
strictly ordered and \(d_*>0\).

Applying \(L_{F,\rho}\) to
\(\chi_v(v)\cos(v/\rho)\), the constant-cutoff part is
\(-\rho^{-\sigma}\psi_F(1)\chi_v(v)\cos(v/\rho)\).
The cutoff commutator has scaled supremum \(O(\rho)\). This gives KJN13
with the stated sign. Integrating \(w^2H_j\nu/2\) then yields exactly
the factor \((\rho_j/R)^{2-\sigma}D_{\rho_j}\) in KJN18; the factor
\(1/2\) and the baseline value \(b_0=1/(2-\sigma)\) are consistent.

For \(h=u\rho_j^\sigma\), the three powers in the quadratic form satisfy

\[
 \rho_j^{-2(1+\sigma)}h^{q+3}=u^{q+3},\quad
 \rho_j^{-(2+\sigma)}h^{q+2}=u^{q+2},\quad
 \rho_j^{-2}h^{q+1}=u^{q+1}.
\]

Therefore KJN22 is exact. Both \(E_+\) and \(E_-\) are positive continuous
functions on the fixed \(u\)-interval, with positive minima there.

## 4. Reconstructed weighted Gaussian estimate

This is the most fragile analytic step. Write \(\rho=\rho_j\) and
\(G\sim N(0,2\theta\Sigma_{u\rho^\sigma})\).
The trace of this covariance is at most \(C\rho^2\), so
\(E|G|\le C\rho\), uniformly for the stated \(u,\theta\).
The polynomial lower bound on \(\mu_t\), restricted to \(|G|\le1\),
gives

\[
 P_{t,h}^{\theta}(z)\ge c'(1+|z|^2)^{-m}.
\]

The probability of that Gaussian event is uniformly bounded below after
fixing \(\rho_1\le1\). Since \(p<2\), this bounds the weight from above:

\[
 (P_{t,h}^{\theta})^{p-2}
 \le C(1+|z|^2)^{m(2-p)}.
\]

For any frequency \(\xi\), subtracting \(\chi(z)\) inside the convolution
gives

\[
 (\chi e^{i\xi\cdot z})*g(z)
 -\chi(z)e^{i\xi\cdot z}
       e^{-\theta\xi^{\mathsf T}\Sigma_h\xi}
 =e^{i\xi\cdot z}
   E[(\chi(z-G)-\chi(z))e^{-i\xi\cdot G}].
\]

On any fixed compact set, its absolute value is at most
\(\operatorname{Lip}(\chi)E|G|\le C\rho\), independently of the large
frequency. Outside a larger fixed compact set, \(\chi(z)=0\). The
Gaussian density there is bounded by

\[
 C\rho^{-(2+\sigma)}
 \exp[-c\,\operatorname{dist}(z,\operatorname{supp}\chi)^2/\rho^2].
\]

Here the prefactor follows from the exact determinant scaling
\(\det\Sigma_{u\rho^\sigma}\asymp\rho^{4+2\sigma}\);
the exponent follows from its largest eigenvalue being at most
\(C\rho^2\). Squaring and integrating this tail against the displayed
polynomial weight gives a quantity smaller than every fixed power of
\(\rho\). Thus the entire weighted norm of the error is \(O(\rho)\),
as claimed in KJN23. The compact \(O(\varepsilon\rho)\) input error has
the same estimate by the identical compact/tail decomposition.

The uniform first derivative bound for \(\mu_t\) also gives
\(\|P_{t,h}^\theta-\mu_t\|_\infty\le C\rho\). On the compact support,
the negative powers of these functions are uniformly Lipschitz in their
positive arguments. Hence the weight can be replaced by \(\mu_t^{p-2}\)
with an \(O(\rho)\) integrated error.

Expanding
\(\cos(n_jx)\cos(v/\rho_j)
 =(\cos(\xi_+\cdot z)+\cos(\xi_-\cdot z))/2\)
then gives the coefficient \(1/8\) in KJN24: each squared cosine has
average \(1/2\). All other terms have at least one frequency of order
\(\rho_j^{-1}\); integrating by parts against the compact smooth weight
shows that they tend to zero uniformly in \(t\).
The same weighted norm estimate and Cauchy–Schwarz control the
convolution errors in the baseline cross term. Its remaining compact
oscillatory integral also tends uniformly to zero.

In particular, the asymptotic error is uniform over all the parameters
used before \(N\), rather than only pointwise in physical time.

## 5. Tail removal, monotonicity, and parameter order

The later annuli contribute a geometric series with exponent \(2-\sigma>0\).
On their common compact support, division by \(\mu_t\) is uniformly
bounded. After convolution this gives
\(|q_{\rm tail}*g|\le C\varepsilon\delta^{2-\sigma}P\).
The coefficient quotient for the baseline plus the single retained
annulus is also uniformly bounded. Expanding the square therefore bounds
the potential error by \(C\varepsilon\delta^{2-\sigma}\int P^p\).
The last integral is uniformly bounded by KJN8.

For arbitrary \(h\), the amplitude difference is nonnegative, not merely
on the selected scale bands. With \(a=2-p\in(0,1)\),
the Hessian of \(z^2r^{-a}\), \(r>0\), has nonnegative diagonal entries
and determinant

\[
 2a(1-a)z^2r^{-2a-2}\ge0 .
\]

It is convex. Applying Jensen to the common extra Gaussian convolution
of \(P\) and \(Q\), then integrating, proves the claimed monotonicity.
The pointwise covariance bounds give
\({\cal V}\le(\Lambda/(2-\sigma))^2H\), so all edges stay uniformly
bounded.

The fixed order is legitimate: choose the annuli, cutoffs, \(\mu_0\),
\(C_*\), and \(\varepsilon\); then choose \(\rho_1\) so that the uniform
single-mode errors are below the fixed positive band loss; then choose
one sufficiently small \(\delta\) to control the geometric tail and
separate the bands. The same geometric sequence works for every finite
\(N\). Each included band has logarithmic length \(\log(1+\gamma)\),
and the nonnegative remainder cannot subtract its contribution. This
proves KJN5 with \(c>0\) fixed before \(N\).

## 6. Source and scope checks

The historical SMT source, blob
a98afafafa1f59fd6a70da92a939130e3b78ace5, uses a static monokinetic prior
and an additional coarse velocity observation. KJN correctly distinguishes
both features and does not extend its conclusion to that extra observation.

The reviewer directly inspected [Hao–Zhang, arXiv:2609.15534v1,
Section 2.1](https://arxiv.org/html/2609.15534v1), including equations
(2.11)–(2.24) and Theorems 2.7–2.8. The numerator used in its covariance
potential is fixed as observation covariance changes. Its density theorem
concerns continuous kinetic Itô processes; the subsequent drift extension
uses Girsanov. The source note's comparison is accurate. No theorem from
that paper is used to construct or identify the KJN jump laws.

The conclusion is a failure of this specified covariance-label telescope
under ellipticity and actual forward evolution alone. Every constructed
one-time density is the same smooth function. There is no persistent
native two-color profile, no separated spatial decoder, and no admissible
classical family violating the target estimate. The unrestricted target
remains unresolved.
