# A spacetime L log L estimate for scalar kinetic stable generators

Auxiliary result SE1, 2026-10-23. Scope: the scalar subclass
\(K(t,x,v,v+w)=a(t,x,v)|w|^{-d-\beta}\), \(\beta=2s\in(0,2)\).
This is an auxiliary result, not a resolution of the target, whose coefficient
may depend arbitrarily on the jump vector \(w\). Written by the `proof_route`
worker. `scalar_audit.md`, Audit C, records an actual independent-worker
full read and reconstruction with verdict NO_GAP_FOUND for this auxiliary
a priori theorem. It is not a fresh-context or formal audit and does not
resolve the target. The audited proof is unchanged by this status update.

## 1. Precise a priori statement

Put \(z=(x,v)\in\mathbb R^{2d}\) and
\[
 A_0u(z)=\operatorname{P.V.}\int_{\mathbb R^d}
 [u(x,v+w)-u(x,v)]\nu(dw),\qquad
 \nu(dw)=|w|^{-d-\beta}dw.
\]
Let \(a:[0,T]\times\mathbb R^{2d}\to[\lambda,\Lambda]\) be measurable.
Suppose \(\mu_t\) is a narrowly continuous family of probability measures,
with arbitrary initial probability \(\mu_0\), satisfying
\[
 \partial_t\mu+v\cdot\nabla_x\mu=A_0(a\mu) \tag{SE1}
\]
in distributions, including its initial trace. In weak form the generator on
test functions is \(v\cdot\nabla_x+aA_0\).

Then the spacetime measure \(dt\,\mu_t(dz)\) has a density \(\rho(t,z)\),
and
\[
 \int_0^T\!\int_{\mathbb R^{2d}}
 (1+\rho)\log(1+\rho)\,dz\,dt
 \leq C(d,\beta,\lambda,\Lambda)(1+T). \tag{SE2}
\]
No moment of \(\mu_t\), derivative of \(a\), or density/entropy of
\(\mu_0\) enters the bound. The integrand vanishes at \(\rho=0\).
This is an a priori assertion about an existing weak probability solution;
the construction of such a solution for arbitrary measurable \(a\) is not
claimed here.

For \(T\leq1\), (SE2) implies uniform integrability of occupation measures.
For a measurable spacetime set \(E\) and \(K>0\),
\[
 \int_E\rho\leq K|E|+
 \frac{C}{\log(1+K)}. \tag{SE3}
\]
Taking \(K=|E|^{-1/2}\) shows the right side tends to zero with \(|E|\).
This is not itself a Hölder estimate or a hitting-probability theorem.

## 2. The triangular kinetic smoothing family

For \(r\geq0\), let \(L_rw=(-rw,w)\), and let \(A_r\) be the symmetric
translation invariant jump generator with jumps \(L_rw\) and intensity
\(\nu(dw)\). Its Fourier symbol is \(-\psi_r\), where
\[
 \psi_r(\xi,\eta)=c_{d,\beta}|\eta-r\xi|^\beta,
 \qquad c_{d,\beta}>0.
\]
Fix \(c=\lambda/2\), and define, for \(0<h\leq1\),
\[
 \Phi_h=c\int_0^h(1-r/h)\psi_r\,dr,
 \qquad \widehat{S_hu}=e^{-\Phi_h}\widehat u. \tag{SE4}
\]
This is convolution with a nonnegative probability density \(g_h\). Define
\[
 M_h=\frac ch\int_0^h A_r\,dr,
 \qquad B_h=\frac c{h^2}\int_0^h rA_r\,dr. \tag{SE5}
\]
The corresponding symmetric Lévy measures satisfy \(\nu_{B_h}\leq\nu_{M_h}\).
Also
\[
 \partial_hS_h=B_hS_h. \tag{SE6}
\]

Here are the kernel facts used below, with their reasons.

* \(\Phi_h\) is a Lévy exponent, since it is a positive mixture of the
  exponents \(\psi_r\). Restricting \(r/h\) to \([0,1/2]\), and using
  compactness on the unit sphere in the finite-dimensional space of affine
  functions (a quasinorm comparison when \(\beta<1\)),
  gives
  \(\Phi_h\geq c_1h(|\eta|^\beta+h^\beta|\xi|^\beta)\).
  Thus its characteristic function is integrable, and its density is smooth.
* Exact scaling gives, with \(\kappa=d(1+2/\beta)\),
  \[
   g_h(x,v)=h^{-\kappa}
   g_1(x/h^{1+1/\beta},v/h^{1/\beta}),\qquad
   \|g_h\|_\infty\leq C_g h^{-\kappa}. \tag{SE7}
  \]
* The density and each of its derivatives are integrable. One way to see the
  derivative assertion is to split the Lévy measure in (SE4) into bounded
  jumps and a finite measure of large jumps. The bounded-jump part still has
  characteristic decay \(\exp(-c|\zeta|^\beta+C)\) at high frequency.
  All derivatives of that characteristic function have this decay times a
  polynomial: bounded jumps give all moments in derivatives of the exponent,
  and symmetry handles its first derivative at the origin. Its density is
  therefore Schwartz. The full density is its convolution with a probability
  law, which preserves all derivative L1 bounds. In particular
  \(A_rg_h\in L^1\) for fixed \(h>0\), uniformly in \(r\in[0,1]\): split
  the jump integral at \(|w|=1\), use second derivatives for small jumps and
  the L1 bound for large jumps.
* The density is strictly positive. For a direct support argument, retain
  independent compound-Poisson jumps in two separated intervals of shear
  parameters \(r\). Two nonzero jump marks have a full-rank endpoint map,
  whose determinant is the difference of the two shear parameters to the
  power \(d\). If an endpoint requires a zero mark, a third jump avoids it.
  Marks in small neighborhoods yield a density positive on a neighborhood
  of that endpoint. The remaining independent noise has positive probability
  in some bounded neighborhood. Convolution gives positivity at every point.
  Equivalently, all identities below can first use positive density
  regularizations and pass to the limit.

## 3. The exact commutator, including its sign

Write \(\mathcal T=\partial_t+v\cdot\nabla_x\). The Fourier transport is
\(\partial_t-\xi\cdot\partial_\eta\). Since
\(\xi\cdot\partial_\eta\psi_r=-\partial_r\psi_r\), integration by parts
in \(r\) gives the continuous symbol identity
\[
 \xi\cdot\partial_\eta\Phi_h
 =c\psi_0-\frac ch\int_0^h\psi_r\,dr. \tag{SE8}
\]
Consequently, with
\[
 p_h=S_h\mu,\qquad
 Q_h=S_h((a-c)\mu),\qquad
 b_h=Q_h/p_h,
\]
one has
\[
 \lambda-c\leq b_h\leq\Lambda-c,
 \qquad
 \mathcal T p_h=A_0(b_hp_h)+M_hp_h. \tag{SE9}
\]
In particular, the extra averaged diffusion has a positive sign.

There is no first-velocity-moment assumption hidden in this computation.
A safe weak justification is to establish the commutator first on compact
smooth test functions. Formula (SE8), or regularization in frequency, gives
the identity in distributions. The resulting commutator is a combination of
\(A_0S_h\) and \(M_hS_h\), whose kernels are in L1 by Section 2. Therefore
\(v\cdot\nabla_xS_h\varphi\) is bounded and vanishes at infinity: express
it as \(S_h(v\cdot\nabla_x\varphi)\) plus that commutator. Such a test is
admissible in the weak equation by multiplying it by
\(\chi(v/R)\chi(x/R^2)\). The transport cutoff error is \(O(R^{-1})\),
because \(|v|\leq2R\) on its support. The jump cutoff errors tend uniformly
to zero, using the bounded first and second velocity derivatives and the
integrable large-jump tail. Thus passage to the original weak equation is
valid without integrating \(|v|\) against \(\mu\).

For \(\beta\leq1\), individual derivatives of \(\psi_r\) at its zero
set need not be continuous. They are locally integrable, and (SE8) is the
continuous integrated expression. The calculation uses this distributional
identity; it does not multiply an arbitrary distribution by a nonsmooth
symbol without justification.

For fixed \(h>0\), the right side of (SE9) belongs to
\(L^\infty(0,T;L^1(dz))\). Along the measure-preserving characteristics
\((x,v)\mapsto(x+tv,v)\), \(p_h\) is therefore absolutely continuous in
time with values in L1. The chain rules below follow along these
characteristics. This avoids a spatial integration-by-parts argument that
would incorrectly require a finite first velocity moment.

## 4. The two elementary inequalities

Put \(\Psi(q)=(1+q)\log(1+q)\), \(q\geq0\), and
\(\mathscr H(p)=\int\Psi(p)\). For a symmetric jump generator \(J\), write
\[
 E_J(p)=\frac12\iint
 [p(z+\ell)-p(z)]
 [\log(1+p(z+\ell))-\log(1+p(z))]\,\nu_J(d\ell)\,dz,
\]
\[
 F_J(p,b)=\iint p(z)[b(z+\ell)-b(z)]^2\nu_J(d\ell)\,dz.
\]
Let \(m=\lambda-c=\lambda/2\) and \(M=\Lambda-c\).

First, for \(p,p'\geq0\), \(b,b'\geq m\),
\[
 (b'p'-bp)\,[\log(1+p')-\log(1+p)]
 \geq\frac m2(p'-p)[\log(1+p')-\log(1+p)]
 -\frac{\min(p,p')}{2m}|b'-b|^2. \tag{SE10}
\]
To verify this, suppose \(p'\geq p\). Expand
\(b'p'-bp=b'(p'-p)+(b'-b)p\), and apply Young's inequality. The square
error coefficient is bounded by
\(p^2[\log(1+p')-\log(1+p)]/(p'-p)\leq p^2/(1+p)\leq p\).
The other ordering follows by symmetry; equality of the densities is harmless.

Second, define the vertical minimum-weight coefficient energy
\[
 N_0(p,b)=\int\nu(dw)\int
 \min(p(z),p(z+L_0w))[b(z+L_0w)-b(z)]^2dz.
\]
Then, for arbitrary positive \(p\) and arbitrary \(b\),
\[
 N_0(p,b)\leq \frac{2^{\beta+5}}c F_{B_h}(p,b). \tag{SE11}
\]
Here is the full weighted path argument. For \(r\in[h/4,h/2]\),
\(L_0w=L_r(2w)+L_{2r}(-w)\). At the three successive points use
\[
 \min(p_0,p_2)|b_2-b_0|^2
 \leq2p_0|b_1-b_0|^2+2p_2|b_2-b_1|^2.
\]
Integrate in the first endpoint and reverse the second edge. Changing
\(w\) to \(2w\) in the first term multiplies the stable intensity by
\(2^\beta\), and gives
\(N_0\leq2^{\beta+1}F_{A_r}+2F_{A_{2r}}\).
Average over \([h/4,h/2]\). On \([h/4,h]\), the weight
\(cr/h^2\) of \(B_h\) is at least \(c/(4h)\), which proves (SE11).
No comparison of translated densities, and no small-jump restriction, is used.

## 5. The bounded variance dissipation

At each fixed physical time \(t\), both \(p_h\) and \(Q_h\) solve the same
auxiliary evolution \(\partial_hu=B_hu\). Set
\[
 R_h(t)=\int\frac{Q_h(t,z)^2}{p_h(t,z)}dz
       =\int p_h b_h^2dz.
\]
Because \(p_h\) has mass one,
\(m^2\leq R_h(t)\leq M^2\). Moreover,
\[
 \int_\varepsilon^1 F_{B_h}(p_h,b_h)\,dh
 \leq R_\varepsilon(t)-R_1(t)
 \leq M^2-m^2. \tag{SE12}
\]
For positive smooth functions the derivative identity is
\(\partial_hR_h=-F_{B_h}(p_h,b_h)\). To justify (SE12) without a bound
on \(1/p_h\), replace the denominator by \(p_h+\delta\), and write
\(b_{h,\delta}=Q_h/(p_h+\delta)\). Direct differentiation and symmetry give
\[
 \partial_h\int\frac{Q_h^2}{p_h+\delta}
 =-\iint(p_h(z)+\delta)
 [b_{h,\delta}(z+\ell)-b_{h,\delta}(z)]^2
 \nu_{B_h}(d\ell)dz.
\]
Here the added constant is annihilated by the jump generator. All derivative
terms are integrable for fixed \(\delta,\varepsilon>0\), by Section 2 and
\(0\leq b_{h,\delta}\leq M\). Integrate in \(h\), let \(\delta\downarrow0\),
use dominated convergence at the endpoints and Fatou for the nonnegative
dissipation. This proves exactly the inequality required in (SE12).

## 6. Physical entropy and integration over smoothing scales

Apply the chain rule from Section 3 to (SE9). Symmetry of each jump generator
and (SE10) give
\[
 \partial_t\mathscr H(p_h)
 +\frac m2 E_{A_0}(p_h)+E_{M_h}(p_h)
 \leq\frac1{4m}N_0(p_h,b_h). \tag{SE13}
\]
The constant term in \(\Psi'\) contributes zero because mass is conserved.
The jump integration identities are absolutely integrable for fixed \(h\):
for small jumps use the L1 first derivatives of \(Q_h\) and bounded first
derivatives of \(p_h\), and for large jumps use their L1 bounds and the
bounded function \(\log(1+p_h)\).

The auxiliary flow also gives
\[
 -\partial_h\mathscr H(p_h)=E_{B_h}(p_h)
 \leq E_{M_h}(p_h). \tag{SE14}
\]
Combine (SE11)–(SE14), integrate physical time from \(0\) to \(T\), then
integrate \(h\) from \(\varepsilon\) to \(1\). With
\(C_0=2^{\beta+5}/(4mc)\), one obtains
\[
 \int_0^T\mathscr H(p_\varepsilon(t))dt
 \leq \int_\varepsilon^1\mathscr H(p_h(0))dh
      +\int_0^T\mathscr H(p_1(t))dt
      +C_0(M^2-m^2)T. \tag{SE15}
\]
The terminal term \(\int_\varepsilon^1\mathscr H(p_h(T))dh\) was dropped
because \(\Psi\geq0\). There is no negative entropy to estimate.

For any probability density \(p\) with \(\|p\|_\infty\leq B\),
\[
 \mathscr H(p)\leq1+\log(1+B),
\]
since \(\log(1+p)\leq p\). Applying (SE7),
\[
 \mathscr H(p_h(t))
 \leq1+\log(1+C_g)+\kappa\log(1/h),\qquad 0<h\leq1.
\]
This bound is integrable in \(h\) at zero. Substitution in (SE15) proves a
bound \(C(1+T)\) independent of \(\varepsilon\), of \(a\), and of the
initial probability measure.

Finally, \(g_\varepsilon\) is an approximate identity. The spacetime
measures \(p_\varepsilon(t,z)dt\,dz\) converge weakly to
\(dt\,\mu_t(dz)\). The uniform bound for the nonnegative superlinear convex
function \(\Psi\) implies absolute continuity of the limit and the same
integral bound. This can be seen locally by uniform integrability, or by the
dual representation of a convex integral and lower semicontinuity under
weak convergence of measures. Thus (SE2) follows. Splitting \(E\) into
\(\{\rho\leq K\}\) and \(\{\rho>K\}\) proves (SE3).

## 7. Scope and exact limitations

The coefficient \(a\) in this lemma is merely measurable, but it is a
single scalar field independent of jump size and direction. This independence
is used in (SE11)–(SE12): the same posterior field \(b_h\) appears for every
jump vector, and one bounded variance \(R_h\) controls all its differences.
For the target's arbitrary family \(a(t,x,v,w)\), the corresponding fields
\(b_{h,w}\) depend on \(w\). The diagonal coefficient-difference energy is
not the dissipation of the one bounded functional in Section 5.

The lemma also assumes a weak probability solution of the adjoint equation;
it does not construct one, prove uniqueness, establish a weak Harnack
inequality, or prove the target's Hölder estimate. Its concrete gain is the
uniform occupation-density integrability estimate for the scalar subclass,
without first-moment or coefficient-continuity assumptions.
