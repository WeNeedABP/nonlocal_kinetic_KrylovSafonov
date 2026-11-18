# Independent audit: concave binary finite-edge density-score test

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: CSE28 version 1, \`notes/receiving_concave_binary_finite_edge_density_score_test.md\`.
Exact candidate blob: **12465788fe017c9f54ec3f781d947f972dedf161**.
Verdict: **NO_GAP_FOUND in the stated local finite-edge scope.**

## Direct reconstruction

For CSP's entropy with \(r=1+\delta\), the linear monotonicity repair has zero Hessian. On \(P_0=P_1=P/2\),
\[
 D^2\widetilde H=r2^{-\delta}P^{\delta-1}
 \begin{pmatrix}-1&1\\1&-1\end{pmatrix}.
\]
With \(a_0=a-c,a_1=a+c\) and
\(\xi_0=P(g/2-d),\xi_1=P(g/2+d)\), direct multiplication gives
\[
 -\sum_i a_i\xi_i(D^2\widetilde H\,\xi)_i
 =r2^{-\delta}P^{1+\delta}(2cgd+4ad^2).
\]
The choice \(d=-cg/(4a)\) yields the stated strictly negative
\(-r2^{-\delta}P^{1+\delta}c^2g^2/(4a)\).
Taylor expansion of the complete symmetric finite-edge current has this quadratic leading term. Positive densities persist for sufficiently small edge length.

The within-color coefficients are constant. At \(u=1/2\),
\[
 d[u(1-u)(a_1-a_0)]=0,\qquad dA=2cd.
\]
The note correctly distinguishes the vanishing conditional/covariance gradients from the nonzero total posterior coefficient gradient. A square of the latter alone is quadratic in \(d\), while the adverse density-score cross term is linear in \(d\) for a fixed nonzero \(g\).

For \(\Phi_r(p,n)=n^2p^{r-2}\), an affine joint direction has
\[
 D^2\Phi_r=
 2p^r(dA)^2+4\delta p^r A g\,dA
 +r\delta p^r A^2g^2.
\]
The two colored potentials with constant \(A_i\) supply only the last term. With \(g=1,d=-\sqrt\delta\), the entropy current is a negative constant times \(\sqrt\delta+O(\delta)\), whereas the two colored and the total quadratic Hessians are all \(O(\delta)\). This proves precisely the stated failure of uniformly bounded absolute coefficients on that collection. It is not a proof that every signed completion requires \(1/\delta\).

## Realization and product scope

Gaussian source centers and positive masses realize the two positive density values and the two sufficiently small log-density slopes. Assigning the common latent row distinct values on two distinct spatial source slices realizes the constant color-conditional coefficients without an output-dependent row.

For the two-oblique stable kernel, its positive integrable Fourier multiplier and controllability give a smooth positive kernel and a strictly negative velocity second derivative at the origin. The local inverse-function argument therefore realizes sufficiently small prescribed velocity scores. Distinct spatial slices can be retained while making this local adjustment. The test requires only such small scores, since the negative quadratic is homogeneous in their scale.

These are local jets on the actual observed common-prior manifold. The note explicitly does not infer a negative whole-space integral or a complete native trajectory from them.

A common-original-bit conditional product preserves the one-block local formula at a balanced joint posterior. The physical mark is still a genuine block-axis mark. An \(h\)-mask cannot remove the rank-one constant-mark special case. If a different potential differentiates the mask itself, those derivatives remain an additional obligation; the candidate correctly does not suppress them.

## Scope boundary

CSE is an exact diagnostic for specified gradient-only and bounded quadratic payments. It does not refute a signed integrated rectangle, an explicit observation-dependent potential, a native-history estimate, or the exact research target. The complete density/coefficient cross term remains the term a successful current must address.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
