# Positive collision potentials and the unresolved projected occupation step

Written by proof_route, 2026-10-23. **Status: self-checked auxiliary
identities and precise obstructions; no projected occupation theorem.**
This note retains the full collision operator, rather than finitely many
velocity moments. The constructive reduction below is restricted to one
velocity dimension and \(1<\sigma=2s<2\). Its failure to close is not a
counterexample to the target estimate.

## PC1 — Exact positive potential for the full adjoint collision

Write
\[
L\phi(u)=\frac12\int_{\mathbb R}
 [\phi(u+w)+\phi(u-w)-2\phi(u)]K(u,w)\,dw,
\]
where \(K(u,w)=K(u,-w)\) and
\(\lambda|w|^{-1-\sigma}\le K(u,w)\le\Lambda|w|^{-1-\sigma}\).
Other base variables are suppressed. For a finite positive measure \(\mu\),
define the nonnegative, locally integrable potential
\[
N(v)=\frac12\int\mu(du)
 \int_{|w|>|v-u|}(|w|-|v-u|)K(u,w)\,dw.
\tag{PC1.1}
\]
Then
\[
L^*\mu=\partial_v^2N
\quad\hbox{as distributions in }v,
\tag{PC1.2}
\]
and, almost everywhere,
\[
\frac{\lambda}{\sigma(\sigma-1)}
 \int |v-u|^{1-\sigma}\mu(du)
\le N(v)\le
\frac{\Lambda}{\sigma(\sigma-1)}
 \int |v-u|^{1-\sigma}\mu(du).
\tag{PC1.3}
\]

Indeed,
\[
\phi(u+w)+\phi(u-w)-2\phi(u)
=\int_{-|w|}^{|w|}(|w|-|r|)\phi''(u+r)\,dr.
\]
Tonelli for the positive potential and Fubini against a compactly
supported \(\phi''\) give PC1.2. The integral of
\(|v-u|^{1-\sigma}\) over a fixed compact velocity interval is uniformly
bounded in \(u\); thus the potential is locally integrable for every
finite \(\mu\). The constants follow from
\[
\int_a^\infty(r-a)r^{-1-\sigma}\,dr
=\frac{a^{1-\sigma}}{\sigma(\sigma-1)}
\quad(a>0).
\]
This calculation uses the actual full kernel, with arbitrary measurable
dependence on both the base velocity and jump radius.

For a weak kinetic law, the same construction can be applied to the
measure \(dt\,\mu_t(dx,dv)\). It gives measures \(N(dt,dx,dv)\) and
\(g(dt,dx,dv)\) with a velocity density relative to the projected
\((t,x)\)-measure, even when that projection is singular.

Let \(\beta=2-\sigma\in(0,1)\), and let \(I_\beta\) be the normalized
one-dimensional Riesz potential with multiplier \(|\eta|^{-\beta}\)
and kernel \(\kappa_\beta|v|^{\beta-1}\). Put \(g=I_\beta\mu\).
The measure comparison PC1.3 gives a Radon–Nikodym coefficient \(a\)
such that
\[
N=ag,\qquad
\frac{\lambda}{\kappa_\beta\sigma(\sigma-1)}
 \le a\le
\frac{\Lambda}{\kappa_\beta\sigma(\sigma-1)}.
\tag{PC1.4}
\]
Thus the radial kernel dependence has been compressed into one bounded
scalar coefficient, but only after changing the transported measure.

## PC2 — The resulting transport commutator is not a bounded source

For regular data for which the indicated Fourier identities are valid,
write \(\widehat{T\mu}=\partial_t\widehat\mu-\xi\partial_\eta\widehat\mu\),
where \(T=\partial_t+v\partial_x\). Applying \(I_\beta\) to
\(T\mu=\partial_v^2(ag)\) gives, away from \(\eta=0\),
\[
\widehat{Tg}
=-|\eta|^\sigma\widehat{ag}
 +\beta\frac{\xi}{\eta}\widehat g.
\tag{PC2.1}
\]
At low frequency the last term must be defined by the original
commutator \([T,I_\beta]\mu\); multiplying arbitrary distributions by
\(\xi/\eta\) is not asserted. The identity already reveals the obstacle
on smooth Fourier packets supported away from zero.

Under kinetic scaling \(|\eta|\asymp r^{-1}\),
\(|\xi|\asymp r^{-1-\sigma}\), both multipliers
\(|\eta|^\sigma\) and \(|\xi/\eta|\) have size \(r^{-\sigma}\).
Consequently PC2.1 is not the scalar-increment adjoint equation of
scalar_entropy.md plus a bounded or lower-order source.

A Bessel potential removes the zero-frequency singularity but not this
kinetic-order problem. If \(g_B=(1-\partial_v^2)^{-\beta/2}\mu\), then
\[
\widehat{Tg_B}
=(1+\eta^2)^{-\beta/2}\widehat{\partial_v^2N}
 +\beta\frac{\xi\eta}{1+\eta^2}\widehat g_B.
\tag{PC2.2}
\]
No global two-sided comparison of \(N\) with \(g_B\) is claimed.

There is also a direct flux interpretation. With \(j_\beta\) the positive
Bessel convolution kernel,
\[
\partial_tg_B+
 \partial_x\left(\int u\,j_\beta(v-u)\mu(du)\right)
=(1-\partial_v^2)^{-\beta/2}\partial_v^2N,
\]
whenever the first moment exists. The ratio of the displayed flux to
\(g_B\) is a posterior mean of the original velocity. For the static
prior \(\mu=\delta_{u_0}\), this ratio equals \(u_0\) at every observed
velocity \(v\). Hence this rewriting does not preserve a uniformly
nondegenerate kinetic transport field. That prior is a diagnostic of
the transformation, not an asserted full-diffusion solution.

## PC3 — Positivity on velocity strips alone loses essential information

The weaker conditions
\[
N\ge c\,m(dt,dx)\,dv\quad\hbox{on bounded velocity intervals},
\qquad
\int_{-R}^R N(dt,dx,dv)\le C_Rm(dt,dx),
\]
do not by themselves exclude singular projected mass, even together
with the complete distributional equation \(T\mu=\partial_v^2N\).

For example, fix \(u_0\in\mathbb R\), put
\[
\mu_t(dx,dv)=\delta_{u_0t}(dx)\delta_{u_0}(dv),\qquad
m(dt,dx)=dt\,\delta_{u_0t}(dx),\qquad
N(dt,dx,dv)=m(dt,dx)\,dv.
\]
Then \(T\mu=0=\partial_v^2N\). The strip lower bound holds with \(c=1\),
and the strip integral is exactly \(2R\,m\). Its projected occupation is
singular. This example fails PC1.3: the full stable potential has a
singularity at \(v=u_0\) and decays at infinity, whereas this \(N\) is
constant in \(v\). It is not an admissible kinetic diffusion. Its role is
to show precisely why the complete potential comparison, not merely
positive strip diffusion, must enter any successful argument.

## PC4 — All convex velocity entropies retain a singular production scale

For \(y=u-a\ne0\), direct symmetric integration gives
\[
L|v-a|(u)
=\int_{\mathbb R}(|w|-|y|)_+K(u,w)\,dw.
\]
Therefore
\[
\frac{2\lambda}{\sigma(\sigma-1)}|u-a|^{1-\sigma}
\le L|v-a|(u)\le
\frac{2\Lambda}{\sigma(\sigma-1)}|u-a|^{1-\sigma}.
\tag{PC4.1}
\]
At \(u=a\) the unregularized integral is infinite. Statements for actual
laws must use smooth convex approximations and justify the limiting
integral; this display is not an unqualified bounded-test Dynkin formula.
The large-jump part is integrable because \(\sigma>1\).

More generally PC1 gives the exact production
\(\int\phi''(v)N(v)\,dv\) for a smooth convex velocity test with suitable
growth. Thus all convex tests see the entire positive potential, rather
than only its finitely many polynomial moments. This is useful
structure, but no estimate is obtained here when the center
\(a=u(t,x)\) is a merely measurable conditional velocity mean: transport
differentiation of such a center is unavailable, and differentiation
cannot be interchanged with the singular/absolutely-continuous
decomposition of the projected law. The exchange mechanism exhibited
in moment_bridge.md remains an actual obligation.

## PC5 — Scope of the annular-insertion/tangent argument

The independent diagnostic reported by finite_time_audit is exact:
take a symmetric compound-Poisson velocity process with a continuous
mark density on \(1\le|w|\le2\), started at \(X=V=0\), and let
\(dX=Vdt\). Before the first jump its spacetime occupation is supported
on \(x=0\). A Palm insertion at an occupied point has a transverse
right tangent and immediately leaves that singular restriction.
Consequently the inserted point need not be an interior density point
of an Alberti representation of the singular restricted measure.

This example has no stable small-jump lower bound and is not a target
counterexample. It disproves only the inference from a finite annular
insertion and incompatible tangents to zero singular occupation.
Infinite activity would need an additional quantitative residence or
escape statement uniform over scales. Ordinary first-order tangency
alone supplies no kinetic-scale rate: its normal error is only
\(o(\tau)\), whereas a typical order-\(\sigma\) velocity fluctuation over
time \(\tau\) changes position at scale \(\tau^{1+1/\sigma}\).
No bound comparing those two rates has been proved here.
