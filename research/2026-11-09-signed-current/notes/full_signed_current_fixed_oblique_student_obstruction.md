# A complete signed-current test for the transported fixed velocity observation

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: FSC.
Status: **frozen observation obstruction; independent audit requested**.

This gives a positive COMPLETE phase-integrated instantaneous current,
not merely a positive part on a readout neighborhood. The row is the
actual FPR selector of one bounded smooth field. The example does not
satisfy the native small-source hypothesis over a physical-time interval.

## 1. The precise observation and its limiting geometry

Use \(d=1,\sigma=1\), \(\nu(dw)=|w|^{-2}dw\). Fix
\(0<A<\lambda/2\) and an even bounded smooth positive Student density
\(r_H\), with \(H>0\) fixed. Let
\[
\widehat g_\tau(\xi,\eta)
=\exp[-A\pi\int_0^\tau|\eta-r\xi|dr],\qquad
k_\tau=g_\tau*(D_{-\tau})_\#r_H,\quad
D_{-\tau}w=(-\tau w,w).
\tag{FSC1}
\]
This is exactly TFV's observation. The Fourier convention uses
\(\int(1-\cos(\xi w))|w|^{-2}dw=\pi|\xi|\).

Put \(g=g_1\), \(h(\zeta,\eta)=g(\zeta-\eta,\eta)\). In the coordinates
\[
\zeta=(x+\tau v)/\tau^2,\qquad v=v,
\]
the density of the observation noise is
\[
\tau^2 k_\tau(\tau^2\zeta-\tau v,v)
=\int h(\zeta,\eta)\,r_H(v-\tau\eta)d\eta.
\tag{FSC2}
\]
Consequently, as \(\tau\downarrow0\),
\[
\tau^2 k_\tau(\tau^2\zeta-\tau v,v)
\longrightarrow s_b(\zeta)r_H(v),\qquad
s_b(\zeta)=\frac{b}{\pi(b^2+\zeta^2)},\quad b=A\pi/2.
\tag{FSC3}
\]
Indeed the \(\zeta\)-marginal of \(h\) has Fourier transform
\(\exp[-A\pi|\xi|/2]\), by setting \(\eta=\xi\) in FSC1 at age one.
Boundedness of \(r_H\) and integrability of \(h(\zeta,\cdot)\) prove
pointwise convergence. Both sides are probability densities, so
Scheffe's lemma also gives \(L^1(d\zeta\,dv)\) convergence. The same
conclusion holds after any of the finitely many spatial translations
used below.

The independent coarse velocity observation disappears from the thin
coordinate \(x+\tau v\). In these coordinates a PURE observed velocity
translation by \(w=\tau z\) acts as
\[
(\zeta,v)\longmapsto(\zeta+z,v+\tau z).
\tag{FSC4}
\]

## 2. One common FPR row from a smooth near-bit field

Fix a small \(a>0\). At the frozen physical time give tag zero mass \(1/2\)
at \((0,0)\), and tag one mass \(1/4\) at each \((\pm a\tau^2,0)\).
Choose a smooth \(\chi_\tau:\mathbb R\to[0,1]\), zero near the central
atom and one near the other two atoms. Choose one fixed nonnegative
smooth compactly supported \(\phi\), equal to \(v^2\) for \(|v|\le r_0\).
For all sufficiently small \(\alpha>0\), set
\[
U_{\alpha,\tau}(x,v)
=\alpha+(1-2\alpha)\chi_\tau(x)+\alpha^2\phi(v).
\tag{FSC5}
\]
It is bounded, smooth, and takes values in \([0,1]\). Let
\(H=\min(U_{\alpha,\tau},1-U_{\alpha,\tau})\), and use the literal FPR row
\[
q=m-\frac{\Lambda}{2}
 \psi\!\left(\frac{\delta_w^2H}{\alpha^2\min(w^2,1)}\right),
\quad
m=(\Lambda+\lambda)/2,\qquad
\psi(a)=a/\sqrt{1+a^2}.
\tag{FSC6}
\]
This is one common pointwise row, not a tag-dependent prescription.
The tags select different spatial fibers of the same field.

At the central source fiber \(H=\alpha+\alpha^2\phi\); at the two
other fibers \(H=\alpha-\alpha^2\phi\). For \(0<|w|\le\min(r_0,1)\),
\[
q_0(w)=q_0^*:=m-\frac{\Lambda}{2}\psi(2),\qquad
q_1(w)=q_1^*:=m+\frac{\Lambda}{2}\psi(2).
\tag{FSC7}
\]
In particular \(\Delta q=q_1^*-q_0^*=\Lambda\psi(2)>0\).
All rows, including all outer marks, remain in the original FPR interval
\([\lambda/2,\Lambda+\lambda/2]\).

At each of the three source atoms,
\[
A_U=\alpha^2 A_\phi(0),\qquad TU=v\partial_xU=0.
\tag{FSC8}
\]
For the usual positive correction \(G=H+B\alpha Q\), fixed \(B\ge1\)
and \(Q=(1+x^2+v^2)^{\beta/4}\), this gives \(A_U/G=O(\alpha)\),
uniformly for small \(\tau\). The same holds for \(A_H/G\) on these
source fibers and under every copied conditional mixture of them.
For every admissible comparison row, the original equation's residual
at the atoms is also \(O(\alpha^2)\).

Across the spatial transition, however,
\[
TU=(1-2\alpha)v\chi_\tau'(x).
\tag{FSC9}
\]
There is no small full physical-time source/transport premise. FSC8
cannot be substituted for CPB's time-integrated hypothesis.

## 3. The entire signed current has a one-dimensional limit

Let \(P_\tau,u_\tau\) be the observed mixture and tag posterior.
Write \(\bar q_\tau=E[q_I(w)\mid O]\) and
\(c_\tau=u_\tau(1-u_\tau)(q_1(w)-q_0(w))\).
The complete source-penalized TFV current equals
\[
\mathcal C_\tau
=\int P_\tau(do)\int\nu(dw)
 \left[2c_\tau(o,w)\Delta_wu_\tau(o)
       -(\bar q_\tau(o,w)-A)(\Delta_wu_\tau(o))^2\right].
\tag{FSC10}
\]
If TFV splits off a fixed genuine source \(f_Hr_H\), this is exactly
\(\mathcal T_H-f_H\mathcal D_{r_H}\). The source is not omitted.

Set
\[
s_0(\zeta)=s_b(\zeta),\quad
s_1(\zeta)=\tfrac12[s_b(\zeta-a)+s_b(\zeta+a)],\quad
p_a=(s_0+s_1)/2,\quad u_a=s_1/(s_0+s_1),
\]
\[
\bar q_a=q_0^*(1-u_a)+q_1^*u_a,\qquad
c_a=\Delta q\,u_a(1-u_a).
\]
Then FSC3--4 and FSC7 give
\[
\boxed{\quad
\lim_{\tau\downarrow0}\tau\mathcal C_\tau
=\mathcal C(a):=
\int p_a(\zeta)d\zeta\int |z|^{-2}dz
 \left[2c_a(\zeta)\Delta_z u_a(\zeta)
       -(\bar q_a(\zeta)-A)(\Delta_z u_a(\zeta))^2\right].
\quad}
\tag{FSC11}
\]

Here is a domination check for the FULL receiving tail. Pair the first
term at \(z,-z\). The genuine-copy relative first and second velocity
scores pass through the independent coarse convolution and through
each positive colored prior. Therefore, uniformly in small \(\tau\),
the posterior's first derivative in the rescaled physical velocity
has a structural bound, and its second derivative has a structural
bound. The paired integrand in FSC10, after \(w=\tau z\), is bounded
in absolute value by \(C\min(z^2,1)\). Coefficients are uniformly bounded.
This is integrable against \(|z|^{-2}dz\).
For each fixed \(z\), the scaled density converges in \(L^1\), the
posteriors at the two translated outputs converge pointwise, and their
values are bounded. Thus the inner expectation converges; dominated
convergence in \(z\) proves FSC11. No receiver tail was discarded.

The fixed true-source square separately satisfies
\(0\le f_H\mathcal D_{r_H}\le f_H\), so multiplication by \(\tau\)
also makes its limit zero. This agrees with the exact cancellation
in FSC10, rather than supplying an additional debit.

## 4. An explicit positive leading coefficient

For \(a\downarrow0\), let \(F=s_b''/s_b\). Direct Cauchy-density Taylor
expansion, with uniform bounded derivatives through order two, gives
\[
p_a=s_b+\tfrac{a^2}{4}s_b''+O_{L^1}(a^4),\qquad
u_a=\tfrac12+\tfrac{a^2}{8}F+O_{C^2}(a^4).
\tag{FSC12}
\]
The remainder in the first formula can also be taken bounded by
\(C a^4s_b\). The uniform relative derivatives of \(s_b\), and of its
small translates, justify these expansions on the whole line.

Use the CONSTANT reference operator
\(L_\nu f=\frac12\int\delta_z^2f\,|z|^{-2}dz\).
Its translation symmetry permits integration by parts; this does not
assume source--receiver symmetry of the actual FPR row.
Pairing the first term in FSC11 and applying FSC12 yields
\[
\mathcal C(a)
=\frac{\Delta q\,a^2}{16}
      \int s_bL_\nu(s_b''/s_b)\,d\zeta+O(a^4).
\tag{FSC13}
\]
The retained negative square is \(O(a^4)\), because both the supremum
norm and the first derivative of \(u_a-1/2\) are \(O(a^2)\).

The coefficient is explicit and strictly positive:
\[
L_\nu s_b=\pi\partial_b s_b,\qquad
\int s_bL_\nu(s_b''/s_b)
=\int (L_\nu s_b)(s_b''/s_b)=\frac{\pi}{2b^3}.
\tag{FSC14}
\]
For completeness, with \(y=\zeta/b\), the last integral reduces to
\[
\frac{2}{b^3}\int_{\mathbb R}
       \frac{(y^2-1)(3y^2-1)}{(1+y^2)^4}dy
=\frac{2}{b^3}\frac{\pi}{4}.
\]
The integration by parts is justified by the smooth rational decay of
the two functions, or by finite cutoffs followed by their absolute
integrable increment-product bound.

Combining FSC11--14,
\[
\mathcal C(a)
=\frac{\Delta q\,\pi}{32b^3}a^2+O(a^4)>0
\quad\hbox{for all sufficiently small fixed }a>0.
\tag{FSC15}
\]
Hence, with such an \(a\) fixed first,
\[
\mathcal T_H-f_H\mathcal D_{r_H}
=\mathcal C_\tau\ge \frac{c_a}{\tau}
\quad\hbox{for all sufficiently small }\tau.
\tag{FSC16}
\]
The bound is uniform in sufficiently small \(\alpha\).

For the frozen live field values \(U=\alpha,1-\alpha\) on the three
source atoms, its entire quadratic current is multiplied by
\((1-2\alpha)^2\). Thus the same conclusion holds for that genuine
frozen field, rather than only for an auxiliary immutable tag.

## 5. Exact scope and the surviving transport question

FSC16 rules out a scale-uniform INSTANTANEOUS upper bound for the full
signed source-penalized current by fixed multiples of \(A_U/G\),
\(A_H/G\), or \( |TU|/G\) averaged over the actual frozen source prior:
the former two are \(O(\alpha)\), and the last is zero in FSC8.
It is stronger than a local-positive-part obstruction.

It does not rule out a signed physical-time identity or a bound using
CPB's full time-integrated transport/curvature occupation. In particular
the spatial transition in FSC9 has not been paid. The priors and field
are chosen for each observation age, so FSC16 is not an integrated
divergence statement for one fixed native law across all ages.
It does not refute TFV's fine-face result, NRH, or the target.

The precise next test is therefore a temporal estimate that sees FSC9
while avoiding differentiation of the measurable row. A pointwise
replacement of the fixed oblique observation by a uniformly
pure-velocity-smoothing observation cannot provide that estimate.

Exact inputs:
- TFV, \`transported_fixed_velocity_observation_and_native_fine_face.md\`,
  for the observation, exact source/current normalization, and source flag;
- FRC, \`frozen_folded_row_relative_curvature_obstruction.md\`,
  blob \`2a420bb621c7b62e7287e01b4a9bdf37da5f0af0\`, for the common
  folded-row construction and its native-premise distinction;
- SFC, \`research/legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md\`,
  blob \`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967\`, for the genuine
  copy and the stated positive-scale relative score input.

