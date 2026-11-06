# Independent audit of the kinetic Green focusing obstruction

Date: 2026-10-25. Auditor: /root/phase_selection/audit_pas/audit_cantor.
Verdict: **NO GAP FOUND in the integrated-potential obstruction.**
For each fixed \(\kappa>0\) and \(m-\sigma<p\le m\), the specified
future-focus sequence makes the full generator/source ratio tend to
positive infinity. This remains true after kinetic dilation to bounded
raw velocities. It disproves the proposed pointwise Green inequality
for this explicit potential, not a critical Gaussian-cluster theorem
or the kinetic regularity target.

## 1. Frozen sources and provenance

| Source | SHA256 | Git blob |
|---|---|---|
| kinetic_green_focusing_obstruction_20261025c.md (KFO) | 0ee873c1d202fef1cc2b4ec957d7cbbf8ae4342151dd69ecf7681dec5d01aab0 | b0fa79894c44806c0d04fe2082e8f4ece80971af |
| fixed_population_kinetic_green_20261025c.md (KGP) | 9b65dddfda572124e969f82f11cd6755930ba7e1579ae5734b57c4d2b4bf7ee4 | 638789a49bc9d8d0431ebd8d33423ed245689302 |
| fixed_population_kinetic_green_audit_20261025c.md | a3ae5096ba075e1372daf194e6456dc60b3a1d61fa512838bdceaa9d5535c8ba | 856d2dfdff6bf6b4f5282a74803e1b257f7395b5 |

I read the complete candidate, KGP, and the existing KGP audit, and
independently checked the local bytes and Git blob identifiers.
The LTA construction was fetched directly from the repository
lukasniebel/nonlocal_kinetic_KrylovSafonov at pinned commit
d6bad21a0c0023af9102b8f5b9270936961c94df:

- linear_tail_all_dimensions_20261025b.md, returned Git blob
  cf326d07f7142ba1774f7650de70aa2f9098cf60.

That complete dependency was read to check the constant-model
realization. The new rescaling, limiting generator sign, Fatou
argument, and dilation were reconstructed independently. The prior
KGP audit establishes context but is not a substitute for these checks.
No numerical test, source edit, or shared-index edit was made.

The claim concerns physical dimension one, \(N=m+1\), \(m\ge3\),
\(0<\sigma<2\), the centered population subspace of dimension \(m\),
and one constant admissible coefficient model. It is a pointwise
statement about a specific bounded regularized potential, with
\(r\downarrow0\). It does not require the configurations to be iid
samples, and it does not establish an averaged failure under an
actual population law.

## 2. The constant centered stable model is an actual LTA subclass

Choose the constant one-coordinate kernel at the LTA baseline value,
for example \(\lambda|w|^{-1-\sigma}\). Its tail map is exactly
\(T(u)=\lambda^{1/\sigma}u\), so the small-\(q\) baseline and
large-\(q\) update agree at every scale. This explicit choice ensures
that the constant model is genuinely stable for every approximation
parameter, rather than a two-slope modification at a cutoff.

In physical dimension one the direction variable is a sign, which
does not alter a centered Gaussian mark. At a common \(q\) event,
the raw population displacement is a constant multiple of
\(\sqrt q(G_1,\ldots,G_N)\), with independent standard Gaussian
coordinates. Its characteristic increment is
\(\exp(-c q|\xi|^2)\). Integrating
\(1-\exp(-c q|\xi|^2)\) against \(q^{-1-\sigma/2}dq\) gives a
positive constant times \(|\xi|^\sigma\).
Thus the raw population noise is isotropic symmetric stable noise
in \(\mathbb R^N\).

Orthogonal projection onto the zero-sum subspace has rank \(m=N-1\).
In an orthonormal basis of that subspace the projected Gaussian
covariance is still a scalar multiple of the identity, so the
centered velocity generator is exactly
\[
 L\phi(v)=\frac c2\int_{\mathbb R^m}
 [\phi(v+w)+\phi(v-w)-2\phi(v)]|w|^{-m-\sigma}\,dw,
 \qquad c>0.
\]
Each raw coordinate has the original constant admissible stable
marginal. The coordinates need not be independent unconditionally;
the common-clock coupling is precisely the LTA one. Their coefficient
rule is constant and therefore an own-coordinate rule.
Subtracting population means also preserves \(X'=V\).

## 3. Parameters and the exact focusing rescaling

Set \(b=2+2/\sigma\). Since \(m\ge3\), \(\sigma<2\), and
\(p>m-\sigma\), necessarily \(p>1\). Therefore
\[
 \frac{1+\sigma}{p+\sigma-1}
       <\frac{1+\sigma}{\sigma}=\frac b2 ,
\]
so the proposed interval for \(\theta\) is nonempty. Fix any
\(\theta\) strictly between these endpoints. Let
\[
 \eta=R^{-\theta},\qquad r_R=\eta^2,\qquad
 X=e_1,\qquad V_R=R(-e_1+\eta e_2).
\]
Here \(e_1,e_2\) are orthonormal vectors in the centered subspace.
All parameters other than \(R\) are fixed.

For
\[
 U_r(X,V)=\int_0^\infty
 [r^2+|X+hV|^2+\kappa h^b]^{-p/2}\,dh,
 \qquad
 f_R(z)=R\eta^{p-1}U_{r_R}(e_1,V_R+R\eta z),
\]
first substitute \(t=Rh\), then \(t=1+\eta s\).
The vector inside the power becomes
\[
 \eta[-s e_1+(1+\eta s)(e_2+z)]
\]
and \(dh=\eta\,ds/R\). Factoring the power of \(\eta\) gives exactly
\[
 f_R(z)=\int_{s>-1/\eta}
 \left[
 \eta^2+|-s e_1+(1+\eta s)(e_2+z)|^2
 +\kappa R^{-b}\eta^{-2}(1+\eta s)^b
 \right]^{-p/2}ds .
\]
Both regularizers vanish: \(\eta^2\to0\), and
\(R^{-b}\eta^{-2}=R^{-b+2\theta}\to0\).
The strict upper bound on \(\theta\) is exactly what is needed for
the second limit.

## 4. Pointwise convergence and the local uniform Hessian bound

Write \(z=z_1e_1+z_\perp\), \(u=e_2+z\), and
\(u_\perp=e_2+z_\perp\). For each fixed \(z\) with
\(u_\perp\ne0\), the limiting affine vector is
\[
 (z_1-s)e_1+u_\perp .
\]
For bounded \(z\) and sufficiently small \(\eta\),
\[
 |-s e_1+(1+\eta s)u|
     \ge \tfrac12|s|-C.
\]
Hence the integrand is bounded by \(C|s|^{-p}\) for large \(|s|\),
an integrable bound because \(p>1\).
On a fixed compact \(s\)-interval, transverse separation supplies a
strict lower bound for the denominator, uniform on compact \(z\)
sets separated from \(u_\perp=0\).
The expanding domain \(s>-1/\eta\) tends to the full real line.
Dominated convergence yields
\[
 f_R(z)\longrightarrow
 F(z)=\int_{\mathbb R}
 [(s-z_1)^2+|e_2+z_\perp|^2]^{-p/2}ds
 =c_p|e_2+z_\perp|^{1-p},
\]
where \(c_p=\int_{\mathbb R}(1+s^2)^{-p/2}ds>0\).

The derivative domination is also valid. A first \(z\) derivative
introduces a factor \(1+\eta s\); a second introduces at most
\((1+\eta s)^2\). On the tails, the second derivative of the
integrand is bounded by
\[
 C(1+\eta|s|)^2|s|^{-p-2}\le C|s|^{-p}
\]
for \(|s|\ge1\) and \(\eta\le1\).
On compact \(s\)-intervals the transverse lower bound again applies.
The temporal regularizer is nonnegative and independent of \(z\),
so it cannot worsen these estimates.

In particular the ball \(|z|\le1/4\) stays a distance at least
\(3/4\) from the transverse singular plane. The numbers \(f_R(0)\)
and all Hessians \(D_z^2f_R\) on that ball are uniformly bounded for
large \(R\). Each \(f_R\) is nonnegative. These are the precise facts
needed for the generator argument; no global uniform bound or
global dominated convergence of its positive part is asserted.

## 5. Fatou is justified by an integrable common negative part

For \(|w|\le1/4\), the uniform local Hessian estimate gives
\[
 f_R(w)+f_R(-w)-2f_R(0)\ge-C|w|^2 .
\]
For \(|w|>1/4\), nonnegativity gives the lower bound
\(-2f_R(0)\ge-C\).
The resulting common lower-bound magnitude is integrable against
\(|w|^{-m-\sigma}dw\): near zero its radial integral is
\(\int_0^{1/4}r^{1-\sigma}dr<\infty\), and at infinity it is
\(\int_1^\infty r^{-1-\sigma}dr<\infty\).

Outside the two receiving planes
\(w_\perp=\pm e_2\), which have \(m\)-dimensional measure zero,
both \(f_R(w)\) and \(f_R(-w)\) converge to their limiting values.
Adding the integrable lower-bound magnitude, applying Fatou, and
subtracting its finite integral proves
\[
 \liminf_{R\to\infty}Lf_R(0)\ge LF(0),
\]
where \(+\infty\) on the right is permitted. This remains valid
even if remote peaks of \(f_R\) contribute extra positive mass.
There is no subtraction of two uncontrolled infinite quantities.

## 6. The transverse generator is positive below the endpoint

Let \(n=m-1\) and \(q=p-1\). Because \(F\) is independent of \(z_1\),
integrating out \(w_1\) gives the positive kernel factor
\[
 \int_{\mathbb R}(w_1^2+|w_\perp|^2)^{-(m+\sigma)/2}dw_1
 =\frac{\sqrt\pi\,\Gamma((m+\sigma-1)/2)}
         {\Gamma((m+\sigma)/2)}
      |w_\perp|^{-n-\sigma}.
\]
Thus \(LF(0)\) is a positive constant times the \(n\)-dimensional
stable generator of \(|y|^{-q}\) evaluated at the unit vector \(e_2\).

When \(m-\sigma<p<m\),
\[
 0<q<n,\qquad \alpha=q+\sigma-n=p+\sigma-m\in(0,\sigma)\subset(0,2).
\]
The pointwise centered generator integral is absolutely convergent:
the source is smooth away from zero; the receiving singularity is
locally integrable because \(q<n\); and its far tail is integrable
against the stable kernel.

For completeness, the sign can be derived directly. The Laplace
representation of \(|y|^{-q}\), followed by Gaussian Fourier
integration, gives
\[
 \widehat{|y|^{-q}}(\xi)
 =\frac{\pi^{n/2}2^{n-q}\Gamma((n-q)/2)}{\Gamma(q/2)}
                 |\xi|^{q-n}.
\]
The coefficient is strictly positive. Multiplication by the stable
generator symbol \(-c_{n,\sigma}|\xi|^\sigma\) therefore gives
a negative constant times \(|\xi|^\alpha\).
For \(0<\alpha<2\), the centered Lévy representation of
\(|\xi|^\alpha\) shows that its inverse Fourier transform, away
from zero, is a negative constant times \(|y|^{-n-\alpha}\):
the constant term of \(1-\cos(\xi\cdot w)\) contributes only at zero,
and the cosine term contributes the negative kernel elsewhere.
Hence
\[
 L_n|y|^{-q}=C_{n,\sigma,q}|y|^{-q-\sigma}>0
 \quad\text{for }y\ne0 .
\]
The distributional calculation agrees with the finite pointwise
integral away from the receiving singularity. It proves
\(LF(0)>0\) with no ambiguous endpoint convention.

## 7. At \(p=m\), the positive receiving contribution diverges

At the endpoint \(q=n\), use the integral rather than a Riesz
distribution extension. The function \(F(w)\) has the singularity
\(c_p|w_\perp+e_2|^{-n}\).
Restrict \(w_1\) to a fixed bounded interval and \(w_\perp\) to a
small ball around \(-e_2\). This region is separated from the source
\(w=0\), and the stable kernel has a positive lower bound there.
The receiving integral contains
\[
 \int_{|y|<\delta}|y|^{-n}dy=+\infty
\]
with logarithmic radial divergence. Its negative part remains bounded
by the integrable majorant in Section 5. Therefore \(LF(0)=+\infty\)
in precisely the extended-integral sense used by Fatou.

In either case \(m-\sigma<p\le m\), there is \(c_*>0\) such that
\(Lf_R(0)\ge c_*\) for all sufficiently large \(R\).
At \(p=m\), the stronger statement
\(\liminf_RLf_R(0)=+\infty\) also holds.

## 8. Stable scaling gives divergence for legitimate regularized tests

The definitions give
\[
 f_R(z)=A_R U_{r_R}(e_1,V_R+B_Rz),
 \qquad A_R=R\eta^{p-1},\quad B_R=R\eta.
\]
Stable scaling implies \(Lf_R(0)=A_RB_R^\sigma
L_VU_{r_R}(e_1,V_R)\). Thus
\[
 L_VU_{r_R}(e_1,V_R)
 =R^{-1-\sigma}\eta^{1-p-\sigma}Lf_R(0)
 \ge c_*R^{-1-\sigma+\theta(p+\sigma-1)}
 \longrightarrow+\infty.
\]
The exponent is strictly positive by the lower bound on \(\theta\).
This verifies both scaling powers, including the factor contributed
by the velocity argument \(R\eta z\).

For each fixed \(r>0\), the potential is globally bounded:
\[
 U_r\le\int_0^\infty(r^2+\kappa h^b)^{-p/2}dh<\infty,
\]
since \(p>1>2/b\). Its velocity Hessian is bounded by the integral of
\[
 Ch^2(r^2+\kappa h^b)^{-(p+2)/2},
\]
which is integrable at zero and infinity. The first derivatives have
the corresponding integrable bounds. Each generator value in the
sequence is therefore finite as an ordinary centered stable integral.
The proof passes through valid bounded smooth tests; it does not
apply Dynkin or a generator directly to the singular limit \(F\).

These analytic facts hold for \(p>1\), even when \(p<2\).
KGP's stronger \(p\ge2\) and population-size conditions concern its
positive collision theorem and are not needed for this identity or
the present counter-sign calculation.

## 9. Transport cannot cancel the collision growth

With \(T=V\cdot\nabla_X\), differentiate the denominator directly:
\[
 TU_r=-(r^2+|X|^2)^{-p/2}
  +\frac{pb}{2}\kappa\int_0^\infty
       h^{b-1}[r^2+|X+hV|^2+\kappa h^b]^{-p/2-1}dh.
\]
The \(h\)-endpoint at infinity vanishes, and the displayed integral
is finite for \(p>0\). Its sign is positive. At \(X=e_1\),
the first term is at least \(-1\), so \(TU_{r_R}\ge-1\).
Consequently
\[
 (T+L)U_{r_R}(e_1,V_R)\longrightarrow+\infty.
\]
Since \((r_R^2+1)^{-p/2}\to1\), its ratio to the proposed spatial
source also tends to positive infinity. This is a calculation of
the already integrated potential, not merely a bad sign at one
auxiliary flight time.

## 10. Intrinsic dilation and bounded raw velocities

Put \(a=1+1/\sigma=b/2\) and let
\[
 (X',V',r')=(\lambda^aX,\lambda^{1/\sigma}V,\lambda^ar).
\]
Substituting \(h=\lambda t\) gives exactly
\[
 U_{r'}(X',V')=\lambda^{1-ap}U_r(X,V).
\]
The transport operator has homogeneous degree one in time under
this scaling: the factor from \(V'\cdot\nabla_{X'}\) is
\(\lambda^{1/\sigma-a}=\lambda^{-1}\).
The velocity stable generator has the same degree, because
its order is \(\sigma\). Hence both full generator and source scale
by \(\lambda^{-ap}\), and their ratio is unchanged.

Choose \(\lambda=R^{-\sigma}\). Then
\[
 X'=R^{-(1+\sigma)}e_1\to0,\qquad
 V'=-e_1+\eta e_2,\qquad
 r'=R^{-(1+\sigma)}\eta^2\downarrow0.
\]
Embed these centered vectors into the raw population by setting the
raw means to zero. Each raw coordinate magnitude is bounded by the
Euclidean norm of the centered vector, so all raw velocities are
uniformly bounded, and all raw positions tend to zero.
A further fixed dilation puts the sequence strictly inside any
prescribed positive velocity radius if desired; it still preserves
the ratio. Thus the failure is not removed by merely restricting
source configurations to a bounded-velocity region.

The argument addresses the same globally defined \(U_r\) and its
generator at interior source states. It does not prove a statement
about a different potential with specially altered killing boundary
values or a time-averaged correction.

## 11. Verdict and exact method-only consequence

The frozen proof passes. For any fixed \(\kappa>0\), any
\(m\ge3\), \(0<\sigma<2\), and \(m-\sigma<p\le m\), one may take
for example \(R_j=2^j\) in the construction. The resulting positive
generator/source ratio tends to infinity, also after dilation to
bounded raw velocities and positions near the diagonal.
No source repair is required.

This closes the specific logical gap between a per-flight sign defect
and an obstruction for the integrated Green candidate: the future
almost-focus supplies the latter directly. It does not obstruct the
already proved subcritical KGP range, prove failure for
\(p\le m-\sigma\), or rule out other positive potentials.
It also does not transfer a pointwise counter-sign configuration into
an averaged failure for iid actual marginals or a persistent
occupation obstruction. Critical Gaussian-cluster estimates,
logarithmically normalized endpoints, own-coordinate averaged
identities, and the original regularity theorem remain open to this
calculation.
