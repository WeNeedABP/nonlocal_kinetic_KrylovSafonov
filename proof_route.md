# Affirmative route: jump mixing and a posterior entropy identity

Status: partial results only; the exact target in `checkpoint.md` is unresolved.
Author/reviewer: the independent `proof_route` worker; calculations below were
self-checked, not formally verified. The repository procedure was read in full.

Write \(\beta=2s\in(0,2)\), \(j(w)=|w|^{-d-\beta}\). After the shear
\(y=x-tv\), velocity jumps act in \(z=(y,v)\in\mathbb R^{2d}\) along
\(L_t w=(-tw,w)\). No assertion of existence for the rough-coefficient
martingale problem is made below: the identities apply to smooth densities
when the displayed integrals and differentiations are justified, and exactly
to suitable integrable finite-cutoff approximations. Removing these provisos
is an additional obligation for a probabilistic proof of the target.

## PR1 — CHECKED: the two-jump mixing calculation

For deterministic jump times \(0<r_1<r_2<t\), free transport with velocity
jumps \(w_1,w_2\) gives
\[
 V_t=v+w_1+w_2,\qquad
 X_t=x+tv+(t-r_1)w_1+(t-r_2)w_2.
\]
The absolute determinant of the map \((w_1,w_2)\mapsto(X_t,V_t)\) is
\((r_2-r_1)^d\). Thus two independent velocity jump marks with positive
densities produce a full-dimensional endpoint density on their affine image.
This is a concrete mechanism for kinetic mixing, but not a proof for the
target kernel: arbitrary residual state-dependent dynamics intervene between
the jumps and can depend on both marks.

The often proposed replacement “make the residual path uniformly small” does
not by itself repair that argument. A uniformly small perturbation of a map
with a density need not preserve any density: in one coordinate,
\(F_\delta(u)=\delta\lfloor u/\delta\rfloor\) satisfies
\(|F_\delta(u)-u|\leq\delta\), yet its image is countable. This example
does not construct an admissible kinetic counterexample. It pinpoints why
small path error alone cannot yield a uniform lower bound for arbitrary
measurable target sets.

For comparison, an even residual jump process with jumps of size at most
\(\delta\), and upper intensity \(\Lambda j(w)dw\), has quadratic
variation rate at most
\[
 C(d,\beta)\Lambda\delta^{2-\beta}.
\]
The elementary martingale maximal inequality consequently controls its
displacement by \(C\Lambda t\delta^{2-\beta}/\eta^2\). This supports
accessibility of open boxes, subject to construction of the process, but
does not supply the missing measurable-set estimate.

## PR2 — CHECKED: posterior KL defect for arbitrary jump coefficients

Let \(\mu\) be a probability measure on \(\mathbb R^n\), let \(g>0\)
be a probability density, and put \(p=\mu*g\). For each \(z\), define
the probability measure
\[
 \pi_z(dy)=\frac{g(z-y)}{p(z)}\mu(dy).
\]
Let \(b_w(y)\in[\lambda,\Lambda]\) be an arbitrary measurable family,
with no regularity or shared finite-dimensional parametrization in \(w\),
and put \(a_w(z)=\int b_w(y)\pi_z(dy)\). For a translation vector \(h\),
write \(g_h(z)=g(z+h)\), and similarly for \(p_h\). Whenever the KL
integrals are finite, Fubini gives the exact identity
\[
 \int p(z)\,\mathrm{KL}(\pi_z\Vert\pi_{z+h})\,dz
 =\mathrm{KL}(g\Vert g_h)-\mathrm{KL}(p\Vert p_h). \tag{PR2.1}
\]
Indeed the logarithm inside the left side equals
\(\log[g(z-y)/g(z+h-y)]+\log[p(z+h)/p(z)]\). Integration of the first
term gives the first KL divergence, while the second gives minus the second.

For probabilities \(P,Q\) and \(b\) with range length \(R\),
\(|\int b(dP-dQ)|\leq R\|P-Q\|_{\mathrm{TV}}\). Pinsker's elementary
inequality \(\|P-Q\|_{\mathrm{TV}}^2\leq\mathrm{KL}(P\Vert Q)/2\)
therefore yields
\[
 \int p(z)|a_w(z+h)-a_w(z)|^2dz
 \leq \frac{(\Lambda-\lambda)^2}{2}
 \big[\mathrm{KL}(g\Vert g_h)-\mathrm{KL}(p\Vert p_h)\big]. \tag{PR2.2}
\]
The right side is independent of \(w\). This matters because the target
allows a different coefficient field for every jump vector; summing separate
bounded variances against the infinite measure \(j(w)dw\) would diverge.
PR2.2 can instead be used with \(h=L_t w\), followed by integration in \(w\).

## PR3 — CHECKED: an entropy production inequality

For \(p,p'>0\), \(a,a'\geq\lambda\), one has
\[
 (p'a'-pa)(\log p'-\log p)
 \geq \frac\lambda2(p'-p)(\log p'-\log p)
 -\frac{\min(p,p')}{2\lambda}|a'-a|^2. \tag{PR3.1}
\]
Proof: by symmetry assume \(p'\geq p\). Expand
\(p'a'-pa=a'(p'-p)+(a'-a)p\), use \(a'\geq\lambda\), and apply Young's
inequality to the second term. Its square-error coefficient is bounded using
\(p\log(p'/p)/(p'-p)\leq1\). The case \(p'=p\) follows directly.

For a fixed injective linear map \(L:\mathbb R^d\to\mathbb R^n\), set
\[
 \mathcal E_L(q)=\frac12\int j(w)\int
 [q(z+Lw)-q(z)][\log q(z+Lw)-\log q(z)]\,dz\,dw.
\]
Symmetry in \(w\) gives
\(\mathcal E_L(q)=\int j(w)\mathrm{KL}(q\Vert q_{Lw})dw\).

Suppose a density \(\mu\) evolves by the adjoint jump generator with even
coefficient \(b_w(y)=b_{-w}(y)\in[\lambda,\Lambda]\), and smooth it by
\(g\). The smoothed density \(p\) has the exact adjoint coefficient
\(a_w=((b_w\mu)*g)/p\). For \(H(p)=\int p\log p\), change of variables
and evenness give
\[
 H'(p)=-\frac12\int j(w)\int
 [p'a_w'-pa_w][\log p'-\log p]dz\,dw.
\]
Combining PR3.1, \(\min(p,p')\leq p\), and PR2.2 proves
\[
 H'(p)\leq A\mathcal E_L(g)
 -(A+\lambda/2)\mathcal E_L(p),
 \qquad A=\frac{(\Lambda-\lambda)^2}{8\lambda}. \tag{PR3.2}
\]
If the smoothing kernel simultaneously evolves backward by the constant
coefficient jump generator \(\sigma\mathcal L_L\), its contribution is
\(+\sigma\mathcal E_L(p)\). Hence
\[
 H'(p)\leq A\mathcal E_L(g)
 -(A+\lambda/2-\sigma)\mathcal E_L(p). \tag{PR3.3}
\]
For \(0<\sigma\leq\lambda/4\), the last coefficient is at least
\(A+\lambda/4\). In the kinetic application \(L=L_t\) changes with time;
the same calculation is pointwise in time. The identities do not require
pair symmetry of the original kernel.

## PR4 — CHECKED: the alternative quadratic posterior identity

Let \(p_\sigma,A_\sigma\) evolve under the same symmetric translation
invariant smoothing generator \(J\), and write \(a_\sigma=A_\sigma/p_\sigma\).
Differentiation and self-adjointness give
\[
 \partial_\sigma\int\frac{A_\sigma^2}{p_\sigma}
 =-\int p_\sigma(z)\int
 [a_\sigma(z+h)-a_\sigma(z)]^2\nu_J(dh)\,dz. \tag{PR4.1}
\]
This follows from \(2aJa-J(a^2)=-\int(\delta_h a)^2\nu_J(dh)\).
For the original adjoint operator, the quadratic density calculation is
\[
 \partial_t\int p^2
 =-\int j(w)\int a_w(\delta_{Lw}p)^2
   -\int j(w)\int p'\delta_{Lw}a_w\,\delta_{Lw}p.
\]
Young's inequality controls the second term by a density energy plus a
weighted coefficient difference energy. A direct adaptation of a local
matrix-gradient proof would have to dominate this instantaneous directional
energy by the energy of the full future kinetic smoothing law. Such a
domination is not established; the underlying jump measures live on different
planes. PR2–PR3 avoid that specific coefficient-energy comparison, at the
price of a new entropy forcing term.

## PR5 — CHECKED: minimum-weight energies permit two-edge paths

The coefficient error in PR3.1 has the useful weight
\(\min(p(z),p(z+h))\), not merely \(p(z)\). For a decomposition
\(h=h_1+h_2\), at the three successive points,
\[
 \min(p_0,p_2)|a_2-a_0|^2
 \leq2p_0|a_1-a_0|^2+2p_2|a_2-a_1|^2.
\]
After integration, reverse the second edge. This controls the direct
minimum-weight energy by the two ordinary weighted edge energies without
requiring any density ratio. In particular
\(L_0w=L_r(2w)+L_{2r}(-w)\). Averaging \(r\in[h/4,h/2]\) controls the
vertical minimum-weight energy by
\[
 \frac{2^{\beta+5}}c\int p(z)\int
 [a(z+\ell)-a(z)]^2\nu_{B_h}(d\ell)dz,
 \qquad B_h=\frac c{h^2}\int_0^h rA_rdr.
\]
The full proof and exact constants are in `scalar_entropy.md`, Section 4.
This repairs the weighted-direction comparison for a *single* posterior
coefficient field. It does not identify the diagonal energy of the arbitrary
family \(a_w\) with the derivative of one bounded variance functional.

There is also a power-version scalar inequality for \(1<q\leq2\):
\[
 (p'a'-pa)(p'^{q-1}-p^{q-1})
 \geq\frac\lambda2(p'-p)(p'^{q-1}-p^{q-1})
 -\frac{q-1}{2\lambda}\min(p^q,p'^q)|a'-a|^2.
\]
For \(p'\geq p\), its proof is the same Young inequality, using
\((r^{q-1}-1)/(r-1)\leq q-1\) for \(r\geq1\).

## Exact unresolved bridge for the full target

PR3.3 is not an interior regularity estimate. For the natural future kinetic
stable smoothing law, dimensional scaling suggests
\(\mathcal E_{L_t}(g_{t,T})\asymp(T-t)^{-1}\). Integrating the positive
term in PR3.3 up to \(T\) therefore gives a logarithmic divergence. No
argument removing this divergence and yielding a uniform entropy bound on
the unsmoothed law has been supplied.

The tempting information functional
\(I=H(g)-H(\mu*g)\) is nonnegative, but need not remain bounded as the
smoothing scale tends to zero. Thus it cannot simply replace a uniformly
bounded coefficient-variance functional in a logarithmic telescoping argument.
An entropy estimate uniform in the cutoff would imply uniform integrability
of occupation densities; that could be sufficient for a fixed large-set
hitting threshold, but both this estimate and the subsequent quantitative
kinetic growth argument remain open obligations here.

For the scalar subclass, `scalar_entropy.md` gives a full auxiliary a priori
spacetime L log L lemma by combining PR5 with triangular smoothing, the
bounded scalar variance, and the nonnegative entropy
\((1+p)\log(1+p)\). That result is conditional only on existence of a weak
probability solution of the scalar adjoint equation; it does not construct
the solution or establish a Hölder theorem.

For arbitrary jump-dependent coefficients, the root's
`dyadic_obstruction.md` supplies a concrete obstruction to an arbitrary-law
bounded diagonal-variance functional. This does not refute the target.
The next mathematical task must use additional PDE structure or a different
mechanism, rather than assuming that the scalar variance argument transfers
unchanged to the full family of kernels.
