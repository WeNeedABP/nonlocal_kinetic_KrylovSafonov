# Transported mixed barriers preserve a nonvertical sharp pair and separate spatial fibres

Date: 2026-11-19. Author: kinetic-mollification workstream.
Status: complete auxiliary barrier calculation under explicit native
martingale/sharp-modulus premises. Independent audit requested.
A general bad-pair cone reduction and the source/communication gate
must be supplied separately.

## 1. Exact hypotheses and the changed anisotropy

Use the original source-even row, its actual kinetic law, and the saved
native profile \(U\), with \(0<\alpha\leq\alpha_0<\min(1,\sigma)\).
The same-time sharp modulus is
\[
 |U(t,z)-U(t,z')|\leq d_0(z-z')^\alpha,\qquad
 d_0(x,v)=(|v|^8+|x|^{8/(1+\sigma)})^{1/8}.
\]
The normalized birth points are
\[
 z_0=(0,0),\qquad z_1=(X_*,V_*),\qquad
 d_0(z_1)=1,\quad U(0,z_i)=i,\qquad X_*\ne0.                  \tag{B1}
\]
Retain the original native martingale/comparison provenance used in
`root_small_floor_barriers_and_two_colour_contact_compactness.md`,
blob `dbcd04ebd430f3ff726be9009ba895f32bc24c99\):
at each fixed classical stage the actual row and complete receivers
are used, and the source residual is removed in the declared
classical-index-first order. In particular the original process born
at \(z_j\) represents \(U(0,z_j)\) by \(U(t,Z_t)\), up to that vanishing
fixed-stage residual. Stable moments of order \(\alpha<\sigma\)
justify the native growth tests.

Choose a linear map \(B:\mathbb R^d\to\mathbb R^d\) with
\[
 B X_*=V_*,
 \quad\text{for example }B=V_*\otimes X_*/|X_*|^2.             \tag{B2}
\]
Put \(q_*=1+\sigma\), and for \(L\geq1\) define
\[
 R_L(x,v)=
 \left(|v|^8+|x|^{8/q_*}+L^8|v-Bx|^8\right)^{1/8}.            \tag{B3}
\]
Then \(R_L\geq d_0\), and \(R_L(\pm z_1)=1\).
Thus enlarging this mixed direction preserves BOTH opposite birth
barrier values. Enlarging \(v\) alone would not do that when \(V_*\ne0\).

Let \(\ell_\delta\) be the saved smooth small-floor logarithm:
it equals \(\log r\) for \(r\geq1-\delta\), vanishes below
\(1-2\delta\), is at least \(\log r\), has value zero at \(r=1\),
and is bounded below by \(-c_\delta\).
Take \(0<\delta<1/4\), and set
\[
 F_L(x,v)=\exp[\alpha\ell_\delta(R_L(x,v))].                    \tag{B4}
\]
It majorizes \(d_0^\alpha\), is at least \(e^{-c_\delta\alpha}\),
and \(F_L(\pm z_1)=1\).

## 2. Full nonlocal source of the transported barrier

For \(0\leq t\leq T\), define
\[
 {\cal B}_j(t,x,v)=F_L(x-tv-x_j,v-v_j).                        \tag{B5}
\]
Its material derivative \((\partial_t+v\cdot\nabla_x){\cal B}_j\)
is exactly zero. Its nonlocal receiving increment, however, is
\((-tw,w)\) in the arguments of \(F_L\); it is NOT a pure velocity
increment.

Let
\[
                K=1+T+L(1+T\|B\|).
\]
For the fixed floor \(\delta\),
\[
 \sup_{\xi}\int_{\mathbb R^d}
       |\delta^2_{(-tw,w)}F_L(\xi)|\,|w|^{-d-\sigma}\,dw
                     \leq C_{\delta,d,\sigma,\alpha_0}
                                  \alpha K^\sigma,          \tag{B6}
\]
uniformly for \(t\in[0,T]\). This includes all receivers.

Here is a direct proof. Write \(m=8/q_*>2\). On \(R_L=r\geq1-2\delta\),
\[
 |v|\leq r,\quad |x|\leq r^{q_*},\quad L|v-Bx|\leq r.
\]
Differentiating \(R_L^8\) in direction \((-tw,w)\) gives
\[
 |D R_L|\leq C_\delta K|w|,\qquad
 |D^2R_L|\leq C_\delta K^2r^{-1}|w|^2.                        \tag{B7}
\]
For the \(x\)-term, its first derivative contributes
\(t r^{-\sigma}\) to \(D R_L\), and its second contributes
\(t^2r^{-1-2\sigma}\); both are covered by (B7) on the floor region.
The mixed term contributes \(L\|I+tB\|\) to the first derivative
and its square to the second. These are the explicit
transported-position source terms.

The floor makes \(F_L\) constant below \(1-2\delta\).
The radial chain rule in the remaining region gives
\[
 |D^2F_L|\leq C_\delta\alpha K^2
                  \max(1,r)^{\alpha-2}|w|^2
                   \leq C_\delta\alpha K^2|w|^2.             \tag{B8}
\]
For a large directional shift with \(K|w|\geq1\), the same derivative
bounds imply the uniform increment estimate
\[
 |\delta^2_{(-tw,w)}F_L(\xi)|
 \leq C_\delta\alpha\log(2+K|w|)
                         (1+K|w|)^{\alpha_0}.                \tag{B9}
\]
To see the uniformity in \(\xi\), truncate the radius below the floor;
it is \(C_\delta K\)-Lipschitz along this direction. If the initial
radius is at most \(C(1+K|w|)\), both values of the logarithm range
between a fixed lower constant and \(\log(C(1+K|w|))\);
the mean-value formula for the exponential supplies the factor
\(\alpha\). If the initial radius is larger, the whole segment stays
at a comparable radius and its first derivative is bounded by
\(C_\delta\alpha K r^{\alpha-1}\), which gives (B9) as well.
Use B8 below \(K|w|=1\), B9 above it, and substitute \(u=Kw\).
The tail is integrable because \(\alpha_0<\sigma\), proving B6.

For \(T\leq1\) and \(T\|B\|\leq1/2\), \(K\leq C L\).
Thus the normalized source certificate is \(C_\delta L^\sigma\)
on that declared time strip. Its dependence on \(\delta\) is retained.

## 3. Future nonnegativity uses the original law, not a forward comparison shortcut

Put \(r_-=1-2\delta>0\), and use only for this comparison the
Lipschitz clipped ordinary power
\[
             F_{\rm clip}(x,v)=\max(d_0(x,v),r_-)^\alpha.
\]
It majorizes \(d_0^\alpha\) and satisfies \(F_{\rm clip}\leq F_L\).
Indeed, if \(d_0\geq r_-\), use \(R_L\geq d_0\) and
\(\ell_\delta(R_L)\geq\log R_L\). If \(d_0<r_-\), use
\(\ell_\delta(R_L)\geq\log r_-\), which follows directly from
the stated floor construction, including its transition region.

Its global shear estimate is
\[
 F_{\rm clip}(x+tv,v)
                   \leq F_{\rm clip}(x,v)+C_\delta\alpha t.  \tag{B10}
\]
Where \(d_0>r_-\), its material derivative is bounded by
\(C_\delta\alpha d_0^{\alpha-\sigma}\leq C_\delta\alpha\);
where \(d_0<r_-\), it is zero. Integrating this a.e. derivative along
the shear proves B10. No nonlocal generator is applied to
\(F_{\rm clip}\); it is only a comparison function here.
This choice avoids assuming that the smooth small-floor logarithm
is monotone in its transition region.

For the ACTUAL process born at \(z_j\), define
\[
 \Xi_s=(X_s-sV_s-x_j,\ V_s-v_j).
\]
It starts at zero, has zero material drift, and its jumps are
\((-sw,w)\). Applying the source-even paired generator and B6 to the
fixed test \(F_L(\eta-\Xi_s)\) yields
\[
                  {\mathbb E}_jF_L(\eta-\Xi_t)
                    \leq F_L(\eta)+C_\delta\alpha K^\sigma t. \tag{B11}
\]
Localization is removed by the original stable moment bound and the
complete tail in B6.

For \(\eta=(x-tv-x_j,v-v_j)\), the exact identity is
\(z-Z_t=M_t(\eta-\Xi_t)\). The sharp modulus, B10, and B11 therefore give
\[
 U(t,z)\leq U(0,z_j)+{\cal B}_j(t,z)+C_L\alpha t,
\]
and the corresponding reversed inequality for \(U(0,z_j)-U(t,z)\),
where \(C_L\leq C_\delta(1+K^\sigma)\).
This is the same original-law future-test mechanism as the saved
small-floor argument. It is not an invalid inference of a forward
maximum principle for a backward native equation.

Define
\[
 H_0(t,z)=\frac{U(t,z)-1+{\cal B}_1(t,z)+C_L\alpha t}{\alpha},
 \quad
 H_1(t,z)=\frac{{\cal B}_0(t,z)-U(t,z)+C_L\alpha t}{\alpha}.     \tag{B12}
\]
They are nonnegative on the declared strip and have EXACT zero own
births. Using the original equation and B6,
\[
                 (\partial_t+v\cdot\nabla_x+L_{\rm orig})H_i
                       \leq S_L,\quad
                 S_L\leq C_\delta(1+K^\sigma).               \tag{B13}
\]
The original residual divided by \(\alpha\) and original cutoff errors
are removed at fixed \(\alpha,L,B,T,\delta\), as in the input construction.

## 4. A spatial fibre gap for this general nonvertical pair

Take two points \(z^i=(x^i,v^i)\) at the same time and
\(|x^0-x^1|\leq\eta\). Let \(R_0\) and \(R_1\) be their opposite-anchor
radii in B5, and \(M=\max(R_0,R_1)\).
The mixed deviations of BOTH anchors share the same centre, since
\(v_j-Bx_j=0\). Their difference is exactly
\[
                    (I+tB)(v^0-v^1)-B(x^0-x^1).
\]
If \(T\|B\|\leq1/2\), then
\[
 |v^0-v^1|\leq 4M/L+2\|B\|\eta,\qquad
 d_0(z^0-z^1)\leq \varepsilon\max(1,M),                       \tag{B14}
\]
where
\[
                  \varepsilon=4/L+2\|B\|\eta+\eta^{1/q_*}.
\]
For \(\varepsilon<1\), the sharp modulus and the two barrier floors
give the same exact two-radius calculation as ee167:
\[
 H_0(t,z^0)+H_1(t,z^1)
              \geq\frac{1-\varepsilon^\alpha}{\alpha}
                                      -2c_\delta.           \tag{B15}
\]
The favorable \(2C_Lt\) is dropped. If \(M\geq1\), use the larger
barrier \(M^\alpha\) and the other floor; if \(M<1\), use both floors.
No expansion of an unbounded radius in \(\alpha\) is used.

Thus for every FIXED finite height \(H\), choose fixed \(L\) and then
fixed \(\eta>0\) so
\(\log(1/\varepsilon)>2H+2c_\delta+1\).
At sufficiently small fixed \(\alpha\), opposite points of height at
most \(H\) have spatial separation greater than \(\eta\), uniformly
over all their original velocities. This supplies the explicit
spatial projection-gap premise of
`mollification_spatial_fibre_gap_mirror_tail.md`,
blob `0e8c8374715f94f7442e09ef3f80c9defdb05dac\).

## 5. Scope and unresolved substitution

This construction works for every normalized birth pair with
\(X_*\ne0\), and preserves its exact births. Quantitative constants
depend on \(\|B\|=|V_*|/|X_*|\), and the available strip requires
\(T\|B\|\leq1/2\). It does not claim that these are structural for
a general bad pair without citing and applying an appropriate proved
cone exclusion.

For example, IF one already knows
\(|X_*|\geq\eta_*|V_*|^{1+\sigma}\) with \(\eta_*>0\), then
\(d_0(z_1)=1\) implies a positive lower bound on \(|X_*|\):
if \(|V_*|\geq1/2\), use the displayed cone condition; otherwise
use \(|X_*|^{8/(1+\sigma)}=1-|V_*|^8\).
Hence \(\|B\|\) is bounded in that conditional class. This elementary
implication does not itself prove the requisite native cone theorem.

As before, the height gap is logarithmic in \(L\), whereas the honest
source certificate grows as \(L^\sigma\) on the fixed strip.
Taking \(H\) proportional to an increasing logarithmic scale would
force \(L\) to grow exponentially. The new mixed geometry removes
the equal-anchor-velocity restriction of ee167; it does not remove
the genuine source/height/coarse-mass tradeoff, or supply a complete
resolution of the exact target.
