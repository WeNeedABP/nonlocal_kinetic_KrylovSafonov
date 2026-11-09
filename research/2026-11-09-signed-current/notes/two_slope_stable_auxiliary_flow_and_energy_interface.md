# A two-slope stable auxiliary flow with a positive physical commutator

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: TSA.
Status: **exact positive auxiliary-flow construction; coefficient-energy interface open**.
Independent audit requested.

The direct fractional power of a full elliptic hypocoercive matrix has
a signed off-vertical commutator kernel. A positive mixture of two
kinetic slopes avoids that issue. Its physical common generator actually
dominates the auxiliary jump generator as a Lévy measure. The remaining
analogue of the local coefficient-gradient estimate is still unpaid:
Fourier coercivity does not give a source-weighted vertical jump-energy
comparison.

## 1. Stable conventions and the auxiliary probability convolution

Fix d>=1 and 0<sigma<2. Let

\[
\nu(dw)=|w|^{-d-\sigma}dw,\qquad
\psi(\eta)=\int(1-\cos(\eta\cdot w))\nu(dw)
=c_{d,\sigma}|\eta|^\sigma.
\tag{TSA1}
\]

For a linear map D from velocity marks to phase increments, write

\[
\mathcal L_D f(z)=\frac12\int
\{f(z+Dw)+f(z-Dw)-2f(z)\}\nu(dw).
\tag{TSA2}
\]

Its Fourier symbol is -psi(D^T k). Let \(D_vw=(0,w)\).
Choose distinct positive slopes zeta1,zeta2 and positive amplitudes
a1,a2. For auxiliary age r set

\[
D_i(r)w=(-\zeta_i r w,w),\qquad
\mathcal A_r=\sum_{i=1}^2 a_i\mathcal L_{D_i(r)},
\qquad
p_r(\xi,\eta)=\sum_i a_i\psi(\eta-\zeta_i r\xi).
\tag{TSA3}
\]

Let k_h be the probability convolution with characteristic function

\[
\widehat k_h(\xi,\eta)=\exp[-F_h(\xi,\eta)],
\qquad F_h=\int_0^h p_r\,dr.
\tag{TSA4}
\]

Each integrand is a symmetric stable characteristic exponent, so TSA4
defines a positive probability convolution. The operators commute as
convolutions, and \(\partial_h(f*k_h)=\mathcal A_h(f*k_h)\).
The copy has the usual kinetic scaling: its velocity width is
h^(1/sigma) and spatial width h^(1+1/sigma), with fixed parameter
constants. Fourier integrability gives a smooth density at h>0 and

\[
\|k_h\|_\infty\le C h^{-d-2d/\sigma}.
\tag{TSA5}
\]

For example, the exponent after the corresponding frequency rescaling
is bounded below by a positive multiple of
\(|\eta|^\sigma+|\xi|^\sigma\). This proves the stated bound directly.
No pointwise relative derivative estimate is assumed in TSA5.

## 2. The exact transport commutator has a positive jump decomposition

Let \(\mathcal T=\partial_t+v\cdot\nabla_x\). Auxiliary h is independent
of physical t. In Fourier variables the spatial transport is
\(-\xi\cdot\nabla_\eta\). Therefore

\[
\mathcal T(f*k_h)
=(\mathcal Tf)*k_h+\mathcal C_h(f*k_h),
\tag{TSA6}
\]
where the multiplier of C_h is

\[
\begin{aligned}
C_h(\xi,\eta)
&=\xi\cdot\nabla_\eta F_h\\
&=\sum_i\frac{a_i}{\zeta_i}
\{\psi(\eta)-\psi(\eta-\zeta_i h\xi)\}.
\end{aligned}
\tag{TSA7}
\]

The second line follows by the fundamental theorem in r. It remains
valid for sigma<=1: the derivative of the one-dimensional restriction
of |eta-zeta r xi|^sigma is locally integrable across its possible
zero, and the final identity is continuous in frequency. Equivalently,

\[
\mathcal C_h=\sum_i b_i
\{\mathcal L_{D_i(h)}-\mathcal L_{D_v}\},
\qquad b_i=a_i/\zeta_i.
\tag{TSA8}
\]

Suppose the actual increment-even row is in [lambda,Lambda]. Split its
constant lambda stable part. If

\[
b_1+b_2\le\lambda,
\tag{TSA9}
\]

then the common part of the physically flowed equation is the positive
Lévy generator

\[
\mathcal G_h=(\lambda-b_1-b_2)\mathcal L_{D_v}
+b_1\mathcal L_{D_1(h)}+b_2\mathcal L_{D_2(h)}.
\tag{TSA10}
\]

Precisely, for every actual colored forward measure mu_j,

\[
\mathcal T P_j
=\mathcal G_hP_j+
\{\mathcal L_{q-\lambda}^*\mu_j\}*k_h,
\qquad P_j=\mu_j*k_h.
\tag{TSA11}
\]

The rough remainder keeps the original row at its actual source and
keeps every original vertical receiving mark. No source--receiver
symmetry has been introduced. Conditional observed remainder rows may
differ between colors; TSA11 does not identify them as one common
physical generator after conditioning.

Moreover the Lévy measure in G_h dominates that in A_h with constant

\[
\mathcal G_h\text{ has jump measure at least }
\min_i(\zeta_i^{-1})\text{ times that of }\mathcal A_h.
\tag{TSA12}
\]

This is stronger than a Fourier comparison. It gives the corresponding
pointwise nonnegative carré-du-champ comparison for any scalar field,
at the SAME source. If TSA9 is strict, a positive vertical stable part
is retained as well. One concrete choice is zeta1=1, zeta2=2,
a1=lambda/8, a2=lambda/4: then b1+b2=lambda/4.

## 3. Full phase Fourier coercivity of the instantaneous auxiliary flow

For h>0, let \(u=\eta-\zeta_1h\xi\) and
\(v=\eta-\zeta_2h\xi\). Then

\[
h\xi=(u-v)/(\zeta_2-\zeta_1),\qquad
\eta=(\zeta_2u-\zeta_1v)/(\zeta_2-\zeta_1).
\tag{TSA13}
\]

Consequently

\[
c\{\psi(\eta)+h^\sigma\psi(\xi)\}
\le p_h(\xi,\eta)
\le C\{\psi(\eta)+h^\sigma\psi(\xi)\},
\tag{TSA14}
\]

with positive fixed constants depending on d,sigma,a_i,zeta_i. This
proves a full phase L2 fractional coercivity, unlike one instantaneous
kinetic slope. Together with TSA12 it gives both a positive physical
common jump form and a nondegenerate auxiliary Fourier form.

TSA14 is not domination of vertical Lévy measures. Those measures have
different supports. The distinction in the next section is essential.

## 4. The missing source-weighted vertical coefficient comparison

For one fixed actual mark w, let
\(Q_w=(q_w\mu)*k_h\), \(P=\mu*k_h\), and \(A_w=Q_w/P\).
The label q_w is held fixed in auxiliary h. Its Pearson identity is

\[
-\partial_h\int Q_w^2/P
=\sum_i a_i\int P(z)\nu(du)
\{A_w(z+D_i(h)u)-A_w(z)\}^2.
\tag{TSA15}
\]

This is an actual fixed-prior, positive jump identity. Its source
weight is P at the outgoing point. The nonlocal coefficient current
in TSA11 instead contains vertical differences of these labels.
One cannot replace those differences using TSA14 alone.

The exact two-step geometry makes the missing prior explicit. Put

\[
c_1=\frac{\zeta_2}{\zeta_2-\zeta_1},\qquad
c_2=-\frac{\zeta_1}{\zeta_2-\zeta_1}.
\]

Then \((0,w)=D_1(h)c_1w+D_2(h)c_2w\). For any field A,

\[
\begin{aligned}
|A(z+(0,w))-A(z)|^2\le{}&
2|A(z+D_1c_1w)-A(z)|^2\\
&+2|A(z+D_1c_1w+D_2c_2w)-A(z+D_1c_1w)|^2.
\end{aligned}
\tag{TSA16}
\]

After integration with source P(z), the second term has, in its own
source coordinate z', the weight \(P(z'-D_1c_1w)\). TSA15 has P(z').
The change is a receiving-prior refit. Translation invariance alone
removes it only for the unweighted Lebesgue quadratic form.

A proved uniform kernel moderation on a bounded natural mark range
could pay the restricted comparison there. For the complete stable
tail, the displaced weight and every outer mark must remain. No
global relative kernel bound or source-refit estimate is asserted here.
The independent problem of integrating infinitely many radial labels
q_w into a finite bounded potential also remains.

## 5. Why the naive elliptic fractional power does not give TSA10

For comparison, the direct proposal

\[
\widetilde p_r(\xi,\eta)
=(a r^2|\xi|^2+2br\xi\cdot\eta+c|\eta|^2)^{\sigma/2},
\quad ac>b^2,
\tag{TSA17}
\]

defines a full-dimensional elliptic stable auxiliary generator at each
r>0. Its physical commutator is still
\(\xi\cdot\nabla_\eta\int_0^h\widetilde p_rdr\). If the latter
integrated Lévy density is \(\widetilde\nu_h(y,w)\), the signed
commutator GENERATOR Lévy density off the origin is
\(+w\cdot\nabla_y\widetilde\nu_h(y,w)\). Thus the physical baseline
PLUS this commutator, as in TSA6, has off-vertical density

\[
w\cdot\nabla_y\widetilde\nu_h(y,w).
\tag{TSA18}
\]

For a fixed nonzero w this derivative changes sign: along a line
parallel to w, the positive elliptic stable density tends to zero in
both y directions and is not constant. The original vertical Lévy
measure, supported on y=0, cannot repair negative portions away from
that plane. The resulting multiplier may still be coercive in L2;
it is not a positive jump generator. TSA3--10 avoid this particular
failure by the exact endpoint difference of the two kinetic slopes.

Likewise, merely adding a fixed positive vertical stable component to
the auxiliary convolution is not free. Its physical commutator contains
a normal derivative of a measure on y=0, rather than an additional
positive Lévy measure. Kernel-level vertical domination and a positive
physical commutator cannot both be inferred from that addition.

## 6. Provenance and the next executable interface

The local motivation was checked directly in Loher--Mooney--Mouhot--
Niebel--Silvestre--Zhu, *An Aleksandrov estimate for kinetic equations
with rough coefficients*, arXiv:2610.13921v1, Section 7, equations
(32)--(42):
https://arxiv.org/html/2610.13921v1 . The local construction uses a
matrix-valued Gaussian auxiliary diffusion and a positive physical
commutator matrix. TSA is an independent stable-jump construction;
no nonlocal theorem is attributed to that paper.

Targeted repository checks included current APPROACHES/OPEN_PROBLEMS,
GCR and CSM, and historical KCR
`krylov_jump_coarse_fractional_smoothing_criterion.md`, blob
`6e00719a9c40c373e326cdeb74fe7d4c7ca93376`. These do not supply the
weighted comparison in TSA16. This is not a claim that every historical
file has been searched or that the construction is new in the literature.

The next exact action is to combine TSA11--12 with a same-current
nonlocal coefficient potential, retaining TSA16's shifted prior and
the complete stable mark range. The companion finite-jump monomial
identity addresses the nonlinear sign at one aligned mark, not this
alignment by itself. The target remains unresolved.

Version 1, blob `9699019619216ac1234683dba9e260eced823696`, is preserved
at `../versions/two_slope_stable_auxiliary_flow_and_energy_interface_v1.md`.
Version 2 corrects the GENERATOR Lévy-density sign in Section 5 after
/root's independent reconstruction. The multiplier convention in
TSA6--8, the positive two-slope construction, and the sign-changing
conclusion in TSA18 are unchanged.
