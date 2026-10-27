# Exact full-dimensional elliptic coupling of two stable-like Lévy measures

**Date:** 2026-10-27.  
**Status:** proved auxiliary measure-theoretic lemma; author and independent focused audit completed. The lemma supplies a useful joint operator, not a contracting coupling and not a resolution of the kinetic Hölder problem.  
**Target:** the complete statement in \`launch_message.txt\`.  
**Related files:** \`actual_holder_contact_20261026.md\`, \`zero_exponent_contact_fibre_purity_20261027a.md\`, \`sharp_fibre_purity_projected_separation_20261027a.md\`.

## ELC1. Statement

Fix \(d\ge1\), \(0<\sigma<2\), and \(0<\lambda\le\Lambda\).
For \(i=1,2\), let
\[
 \nu_i(w)=k_i(w)|w|^{-d-\sigma},\qquad
 \lambda\le k_i(w)\le\Lambda,\qquad k_i(-w)=k_i(w)
 \tag{ELC1.1}
\]
almost everywhere. There is a measurable joint Lévy density
\(J(w_1,w_2)\) on \(\mathbb R^{2d}\) such that

1. its two marginals are exactly \(\nu_1,\nu_2\);
2. it is even in each coordinate separately;
3. for constants \(0<\lambda_* \le \Lambda_*<\infty\) depending only on
   \(d,\sigma,\lambda,\Lambda\),
   \[
   \lambda_*|(w_1,w_2)|^{-2d-\sigma}
   \le J(w_1,w_2)\le
   \Lambda_*|(w_1,w_2)|^{-2d-\sigma};
   \tag{ELC1.2}
   \]
4. the construction is jointly measurable in any measurable parameters
   of the two input densities. In particular predictable input densities
   give a predictable joint density.

No regularity in the parameters or in the angular variables is required.

The exact marginal statement concerns the Lévy measures, including their
infinite masses near the origin. It is not a finite-probability coupling.

## ELC2. Reserve an isotropic baseline

Set
\[
 C_{d,\sigma}
 :=\int_{\mathbb R^d}
       (1+|z|^2)^{-(2d+\sigma)/2}\,dz
 \in(0,\infty),\qquad
 a:=\frac{\lambda}{2C_{d,\sigma}}.
\]
The density
\[
 J_0(w_1,w_2)
 =a(|w_1|^2+|w_2|^2)^{-(2d+\sigma)/2}
 \tag{ELC2.1}
\]
has each marginal equal to
\((\lambda/2)|w|^{-d-\sigma}\), by the substitution
\(w_2=|w_1|z\), or its symmetric counterpart.

Define the residual densities
\[
 m_i(w):=\nu_i(w)-\frac\lambda2|w|^{-d-\sigma}.
\]
With
\[
 \ell=\frac\lambda2,\qquad U=\Lambda-\frac\lambda2,
\]
they obey
\[
 \ell |w|^{-d-\sigma}\le m_i(w)\le U|w|^{-d-\sigma}.
 \tag{ELC2.2}
\]

## ELC3. Match finite blocks by radial tail rank

Write \(\omega_{d-1}=|\mathbb S^{d-1}|\) and
\(A_c=c\omega_{d-1}/\sigma\). Define
\[
 T_i(r)=\int_{|w|>r}m_i(w)\,dw,\qquad r>0.
\]
This is continuous and strictly decreasing from \(+\infty\) to \(0\),
and
\[
 A_\ell r^{-\sigma}\le T_i(r)\le A_Ur^{-\sigma}.
 \tag{ELC3.1}
\]
Continuity follows from absolute continuity of the radial distribution
on every annulus; strict decrease follows from the positive lower bound.

For \(n\in\mathbb Z\), put
\[
 E_{i,n}:=\{w\ne0:2^n\le T_i(|w|)<2^{n+1}\}.
 \tag{ELC3.2}
\]
The map \(w\mapsto T_i(|w|)\) sends the measure \(m_i(w)\,dw\) to
Lebesgue measure on \((0,\infty)\). Indeed, inverse images of intervals
\([a,b)\), with \(0<a<b<\infty\), are radial annuli with mass \(b-a\);
the endpoint spheres have zero measure. Consequently
\[
 \int_{E_{i,n}}m_i(w)\,dw=2^n. \tag{ELC3.3}
\]

Define
\[
 J_{\rm r}(w_1,w_2)
 =\sum_{n\in\mathbb Z}
   \frac{\mathbf1_{E_{1,n}}(w_1)\mathbf1_{E_{2,n}}(w_2)}
        {2^n}\,m_1(w_1)m_2(w_2),
 \qquad J:=J_0+J_{\rm r}.
 \tag{ELC3.4}
\]
For a fixed nonzero \(w_1\), exactly one summand can be nonzero.
Integrating in \(w_2\) and using (ELC3.3) gives \(m_1(w_1)\).
The other marginal is identical. Tonelli justifies these statements
without assuming finite total mass.

The sets \(E_{i,n}\) are radial and the \(m_i\) are even. Thus \(J_{\rm r}\),
and hence \(J\), is even under either \(w_1\mapsto-w_1\) or
\(w_2\mapsto-w_2\).

## ELC4. The joint upper bound

If \(w_i\in E_{i,n}\), (ELC3.1) implies
\[
 \left(\frac{A_\ell}{2^{n+1}}\right)^{1/\sigma}
 \le |w_i|
 \le\left(\frac{A_U}{2^n}\right)^{1/\sigma}.
 \tag{ELC4.1}
\]
In particular the two radii are comparable with
\[
 R:=\left(\frac{2A_U}{A_\ell}\right)^{1/\sigma}\ge1,
 \qquad R^{-1}\le |w_1|/|w_2|\le R.
\]
Moreover
\(2^{-n}\le(2/A_\ell)|w_1|^\sigma\). Therefore
\[
 J_{\rm r}(w_1,w_2)
 \le \frac{2U^2}{A_\ell}
        |w_1|^{-d}|w_2|^{-d-\sigma}
 \le
 \frac{2U^2}{A_\ell}
 (1+R^2)^{(2d+\sigma)/2}
 |(w_1,w_2)|^{-2d-\sigma}. \tag{ELC4.2}
\]
Off these matched blocks the residual is zero. Thus (ELC1.2) holds with,
for example,
\[
 \lambda_*=a,\qquad
 \Lambda_*=a+\frac{2U^2}{A_\ell}
                    (1+R^2)^{(2d+\sigma)/2}.
 \tag{ELC4.3}
\]
These constants are not asserted to be sharp. Their deterioration at
extreme ellipticity ratio is harmless for the structural assertion.

The upper bound implies
\(\int_{\mathbb R^{2d}}(1\wedge|h|^2)J(h)\,dh<\infty\).
Thus \(J\) is indeed a Lévy density.

## ELC5. Measurable and predictable dependence

Suppose \(k_i=k_i(q,w)\) is jointly measurable on
\(Q\times(\mathbb R^d\setminus\{0\})\), where \(Q\) is any measurable
parameter space. All the displayed formulas are pointwise formulas in
\(q\). In particular
\[
 (q,r)\longmapsto
 \int\mathbf1_{\{|w|>r\}}m_i(q,w)\,dw
\]
is measurable by parameter integration of a nonnegative measurable
function. Hence each rank-bin indicator, the countable sum in
(ELC3.4), and \(J(q,w_1,w_2)\) are jointly measurable.

If \(q=(\omega,t)\) and the input maps are measurable with respect to
the predictable sigma-field times the Borel sigma-field in \(w\), the
same argument with that predictable sigma-field as the parameter
sigma-field proves predictability of \(J\). No measurable choice of a
radial inverse, angular transport, or exceptional representative is
needed. Null-set versions of the input bounds can be corrected by a
fixed admissible value before this construction if pointwise bounds
are desired.

## ELC6. Exact generator identity and the cutoff convention

For a bounded function \(\phi\) which is \(C^2\) near the evaluation
point, use the even-generator convention
\[
 L_\nu\phi(v)
 =\frac12\int
    [\phi(v+w)+\phi(v-w)-2\phi(v)]\nu(w)\,dw.
 \tag{ELC6.1}
\]
The integral is absolutely convergent. It equals the symmetric
principal value of the uncompensated first-difference integral.

For a separable function
\(G(v,u)=\phi_1(v)-\phi_2(u)\), its centered joint difference is
\[
 \delta^2_{(w_1,w_2)}G(v,u)
 =\delta^2_{w_1}\phi_1(v)-\delta^2_{w_2}\phi_2(u).
\]
The marginals and Fubini therefore give
\[
 L_JG(v,u)=L_{\nu_1}\phi_1(v)-L_{\nu_2}\phi_2(u).
 \tag{ELC6.2}
\]
Absolute integrability can be checked directly:
\[
 \iint|\delta^2_{w_1}\phi_1(v)|J(w_1,w_2)\,dw_1dw_2
 =\int|\delta^2_{w_1}\phi_1(v)|\nu_1(w_1)\,dw_1<\infty,
\]
and similarly for the second term.

One must not assert exact equality of the separately cut off generators
at a common positive Euclidean cutoff:
\[
 \{|(w_1,w_2)|>\varepsilon\}
 \ne \{|w_1|>\varepsilon\}\times\{|w_2|>\varepsilon\}.
\]
The identity is for the full absolutely convergent centered integrals,
or for their limits as the appropriate cutoffs tend to zero. This
distinction prevents a spurious drift or boundary-annulus error.

The same identity holds for functions with integrable stable tails and
local \(C^2\) regularity. For viscosity-patched evaluations, patch each
function near its own receiving point and use the resulting separable
joint function before applying (ELC6.2). A joint test-function patch in
a \(2d\)-dimensional ball need not itself be separable, so that different
operation requires its own limiting argument.

## ELC7. Consequence and scope

At two actual receiving points of a kinetic solution, take the two
original increment kernels as the marginals. Their difference equation
then admits a joint operator in the ordinary uniformly elliptic,
increment-even stable class on the \(2d\) pair-velocity variables.
This eliminates a specific obstacle in
\`actual_holder_contact_20261026.md\`: a purely axes-supported product
operator is not required.

The coupling does **not** promise a negative generator on a chosen
kinetic distance, a common spatial winner, or any critical-density
estimate in physical kinetic spacetime. It therefore does not evade
the saved proper-cost coupling obstructions. Its potential use is to
apply a correctly sourced ordinary nonlocal parabolic extremal estimate
to a pair envelope once that envelope has been justified, including
its spatial boundary, tails, and one-sided equation.

**Verification record:** direct author check of exact marginals,
structural lower/upper bounds, joint measurability, predictability,
and centered-generator identity. A parent inspection independently
confirmed the rank-bin and comparability mechanism before this note
was written. The focused independent reconstruction in part B of
`stationary_plateau_and_joint_coupling_audit_20261027a.md` checked the
frozen version `d08f3a4dc47100278b2c31325b494b0ec6406fbe` and reported
`NO_GAP_FOUND`, including the infinite-mass marginals, joint upper bound,
predictability, and centered/PV convention. This is a mathematical audit,
not formal verification.

