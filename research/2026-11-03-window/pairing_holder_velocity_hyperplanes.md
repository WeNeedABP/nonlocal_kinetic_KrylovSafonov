# Regular moving velocity hyperplanes have zero actual terminal mass

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new extension of BGS from full vector graphs to velocity
hyperplanes with spatially regular normals. Independent audit requested.
No arbitrary Borel hyperplane exclusion is asserted.

Exact inputs:

- BGS, `pairing_burgers_straightening_graph_tubes.md`,
  `a935b84da29d86a1e3d7c55344cef92f1fe33aad`.
- HPG, `pairing_holder_piece_graph_carrier_exclusion.md`,
  CORRECTED `873354fc47879f636f852ff04d460d1189db5bbb`.
- PTC, `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
- PWI, `../../projected_weighted_compensated_integrability_20261027a.md`,
  `1d762b3b0f152ea96e8d4ef8a0125599f144223c`, read completely for
  its determinant-zero singular-part and conditional-covariance statements.
- SBG, `communication_small_floor_burgers_graph_tubes.md`,
  `0bd2280dd819daf034483a513641f8f91fe6c024`, with its mandatory
  Holder-scope companion `8ca8aa822c4a52996c8dd7b7f9edd231b0f4fec4`.

All process estimates below concern the same original kinetic law.
The bounded terminal-velocity event used for variable normals is
only an event restriction, not a killing or a changed future.

## HPT1. A fixed-normal scalar tube estimate

Use BGS's original actual full-row law in any dimension and order.
Let \(T>0\), let \(e\) be a fixed unit vector, and let
\(g:\mathbb R^d\to\mathbb R\) be globally \(L\)-Lipschitz.
Let \(\beta>0\) be the PTC exponent after the bounded BGS matrix
transformation, and put
\[
                    \gamma_0=\frac{\beta\sigma}{\beta+\sigma}.
\]
For every sufficiently short available \(\delta>0\), with
\(\delta L\le c_*\) and \(\delta\le T\), one has
\[
 \boxed{\quad
 P(|e\cdot V_T-g(X_T)|\le r)
 \le C\left[(r\delta^{-1/\sigma})^\beta
                          +(\delta L)^{\gamma_0}\right].
 \quad}                                               \tag{HPT1}
\]
The right side may always be capped by one. If \(L=0\), the second
term is zero. The same statement is conditional on an actual
incoming history at \(T-\delta\), and allows \(e,g\) to have been
chosen from that history with the displayed deterministic slope
bound.

This differs from the full vector graph estimate: only one velocity
component is constrained, so the transverse increments must be paid.

## HPT2. The transverse payment is an actual maximal estimate

At \(S=T-\delta\), define the full vector terminal graph
\[
 G_S(x)=e\,g(x)+(I-e\otimes e)V_S.                    \tag{HPT2}
\]
It is \(L\)-Lipschitz and known from the incoming history.
Apply BGS's backward Burgers construction and the matrix equation
\(A'=A\,D_xB\), \(A_S=I\), to this graph. Its actual transform
\(Z=A(V-B(t,X))\) has an increment-even stable-comparable row, and
\[
 \|A_T-I\|\le C\delta L.                             \tag{HPT3}
\]
The graph's terminal field is \(B(T,x)=G_S(x)\).

Let \(F_T=V_T-G_S(X_T)\). On the scalar tube and the actual event
\[
       \sup_{S\le t\le T}|V_t-V_S|\le M\delta^{1/\sigma},
\]
its parallel component is at most \(r\) and its transverse component
at most \(M\delta^{1/\sigma}\). Therefore
\[
 |e\cdot Z_T|
 \le r+C\delta L(r+M\delta^{1/\sigma}).               \tag{HPT4}
\]
PTC applies in direction \(e\), conditional on the incoming history.
The original maximal estimate pays the complementary event:
\[
 P(|e\cdot V_T-g(X_T)|\le r)
 \le C\left[
       (r\delta^{-1/\sigma}+M\delta L)^\beta+M^{-\sigma}
       \right].                                     \tag{HPT5}
\]
For \(0<\delta L\le c_*\), choose
\(M=(\delta L)^{-\beta/(\beta+\sigma)}\).
The last two terms have the same power \((\delta L)^{\gamma_0}\).
This proves HPT1. For \(L=0\), take \(M\to\infty\).

The transverse components of the terminal graph are frozen at the
ACTUAL incoming velocity. There is consequently no unpriced term
involving \(|V_S|\). PTC does not require \(Z\) to be the velocity
of the original physical position.

For a merely Lipschitz \(g\), first mollify it with the same uniform
slope bound. The scalar terminal tube is enlarged by the uniform
mollification error; passage to the limit uses HPT5. No convergence
of the random Burgers matrices is required.

## HPT3. Scalar Holder graphs and the critical little-Holder class

Let \(g\) be globally \(\gamma\)-Holder with constant \(H\),
\(0<\gamma\le1\). At mollification scale \(\varepsilon\),
\[
 \|g-g_\varepsilon\|_\infty\le C H\varepsilon^\gamma,
 \qquad
 L_\varepsilon\le C H\varepsilon^{\gamma-1}.         \tag{HPT6}
\]
HPT1 gives the exact useful bound
\[
 P(|e\cdot V_T-g(X_T)|\le r)
 \le C\left[
 ((r+CH\varepsilon^\gamma)\delta^{-1/\sigma})^\beta
     +(\delta CH\varepsilon^{\gamma-1})^{\gamma_0}
 \right]                                             \tag{HPT7}
\]
whenever \(\delta L_\varepsilon\le c_*\).

For \(r=0\), take \(\delta=\varepsilon^a\), where
\[
                         1-\gamma<a<\sigma\gamma.
\]
Such an \(a\) exists exactly when
\(\gamma>1/(1+\sigma)\). Both terms in HPT7 then tend to zero:
\[
            P(e\cdot V_T=g(X_T))=0.                 \tag{HPT8}
\]
For fixed \(H,T\), optimizing the same bound with
\(\varepsilon\asymp(r/H)^{1/\gamma}\) gives, for small \(r\),
\[
 P(|e\cdot V_T-g(X_T)|\le r)\le C_{H,T}r^{\eta_\gamma},
 \qquad
 \eta_\gamma=
 \frac{\beta\sigma[\gamma(1+\sigma)-1]}
      {\gamma(\beta+\sigma+\sigma^2)}>0.             \tag{HPT9}
\]
No optimality of this exponent is claimed.

At \(\gamma_*=(1+\sigma)^{-1}\), suppose instead that
\[
 |g(x)-g(y)|\le\omega(|x-y|)|x-y|^{\gamma_*},
 \qquad\omega(r)\to0.
\]
Then the mollification error is \(o(\varepsilon^{\gamma_*})\)
and the slope is \(o(\varepsilon^{\gamma_*-1})\).
Choose \(\delta=\varepsilon^{1-\gamma_*}\).
Both \(r_\varepsilon\delta^{-1/\sigma}\) and
\(\delta L_\varepsilon\) tend to zero. HPT8 therefore holds
also in this critical little-Holder class.

## HPT4. Variable normal fields: exact terminal statement

Let \(E\subset\mathbb R^d\) be Borel, and let
\[
 n:E\to\mathbb S^{d-1},\qquad b:E\to\mathbb R
\]
be given. Suppose, for some
\[
               \frac1{1+\sigma}<\gamma\le1,
\]
both \(n\) and \(b\) are \(\gamma\)-Holder on \(E\), with finite
constants. Then
\[
 \boxed{\quad
 P\{X_T\in E,\ n(X_T)\cdot V_T=b(X_T)\}=0.
 \quad}                                               \tag{HPT10}
\]
The same holds if both maps have a common critical little-Holder
modulus on each bounded piece of \(E\). More generally, one map
may be supercritical and the other critical little-Holder, since
the former is little-Holder at the lower exponent locally.

This includes regular restrictions of a Borel velocity hyperplane
field to a positive-mass base set. It is stronger than requiring
all components of \(V_T\) to be functions of \(X_T\).

## HPT5. Freeze the normal at a history-known focal position

First exhaust by \(|V_T|\le R\) and, if needed, bounded pieces of
\(E\). This loses no mass in the union. Extend \(b\) and every
component of \(n\) from \(E\) by HPG's Holder extension. Denote the
extensions by \(\widetilde b,\widetilde n\).
The extension of \(n\) need not be unit length away from \(E\);
no such assertion is used. Their constants remain finite.
Mollify only \(\widetilde b\), to obtain \(b_\varepsilon\)
with the HPT6 error and slope bounds.

At \(S=T-\delta\), set
\[
 C=X_S+\delta V_S,\qquad
 e_C=
 \begin{cases}
 \widetilde n(C)/|\widetilde n(C)|,&|\widetilde n(C)|\ge1/2,\\
 e_*,&|\widetilde n(C)|<1/2,
 \end{cases}                                         \tag{HPT11}
\]
where \(e_*\) is any fixed unit vector.
This is measurable from the original incoming history.
Use the vector graph
\[
 G_S(x)=e_C b_\varepsilon(x)+(I-e_C\otimes e_C)V_S
\]
in the BGS construction. It again has slope \(L_\varepsilon\)
independently of the incoming phase.

On the actual maximal event
\(\sup_{S\le t\le T}|V_t-V_S|\le M\delta^{1/\sigma}\),
\[
 |X_T-C|\le M\delta^{1+1/\sigma}.                    \tag{HPT12}
\]
If \(X_T\in E\), then \(|\widetilde n(X_T)|=1\).
For sufficiently small
\(H_n(M\delta^{1+1/\sigma})^\gamma\), it follows that
\(|\widetilde n(C)|\ge1/2\) and
\[
 |e_C-n(X_T)|\le C H_n
                         (M\delta^{1+1/\sigma})^\gamma.
\]
On the terminal hyperplane event with \(|V_T|\le R\),
\[
 |e_C\cdot V_T-b_\varepsilon(X_T)|
 \le C H_b\varepsilon^\gamma
       +C R H_n M^\gamma\delta^{\gamma(1+1/\sigma)}
        =:\mathfrak r_{\varepsilon,\delta,M}.        \tag{HPT13}
\]
There is no derivative of \(n\), and no stochastic change of the
physical velocity row caused by it: \(e_C\) is frozen on the
whole interval and is known at its start.

The same matrix computation as HPT4 now gives
\[
 \begin{split}
 &P\{X_T\in E,\ |V_T|\le R,\
                 n(X_T)\cdot V_T=b(X_T)\}\\
 &\quad\le C\Big[
   \big(
      H_b\varepsilon^\gamma\delta^{-1/\sigma}
      +R H_n M^\gamma
                \delta^{[\gamma(1+\sigma)-1]/\sigma}
      +M\delta L_\varepsilon
   \big)^\beta
      +M^{-\sigma}\Big].                           \tag{HPT14}
 \end{split}
\]
The harmless factor \(1+C\delta L_\varepsilon\) in the first
two terms is absorbed when \(\delta L_\varepsilon\le c_*\).

Choose \(a\) as in HPT3 and \(\delta=\varepsilon^a\).
Then choose a fixed small \(m>0\) satisfying
\[
 m<a+\gamma-1,\qquad
 m<\frac{a[\gamma(1+\sigma)-1]}{\gamma\sigma},
\]
and set \(M=\varepsilon^{-m}\).
Every term in HPT14 tends to zero. The normalization condition
in HPT11 also holds on the relevant event for all sufficiently
small \(\varepsilon\), by the same exponents.
This proves HPT10 at fixed \(R\), and \(R\to\infty\) completes it.

## HPT6. The critical little-Holder normal

For the critical case, HPG supplies componentwise global extensions
on each bounded piece with a concave modulus
\(\rho(r)=o(r^{\gamma_*})\). This is the proved extension in the
corrected HPG version, not the unsupported extension of an arbitrary
raw modulus. Write \(\rho(r)=\omega(r)r^{\gamma_*}\), with a
nondecreasing majorant for \(\omega\) near zero if necessary.

Take
\[
       \delta=\varepsilon^{1-\gamma_*}.
\]
Then \(\delta^{1+1/\sigma}=\varepsilon\), and the three normalized
errors in HPT14 are bounded by constants times
\[
 \omega_b(C\varepsilon),\qquad
 R M^{\gamma_*}\omega_n(CM\varepsilon),\qquad
 M\omega_b(C\varepsilon).                            \tag{HPT15}
\]
Choose \(M=M(\varepsilon)\to\infty\) sufficiently slowly that
\(M\varepsilon\to0\), and that the latter two expressions tend
to zero. Such a diagonal follows directly from both moduli
tending to zero: choose successively integer bounds \(M=j\)
on sufficiently small nested intervals of \(\varepsilon\).
The maximal tail \(M^{-\sigma}\) also tends to zero.
This proves the critical little-Holder case of HPT10.

For restrictions with Holder exponent greater than one, exhaust
bounded spatial pieces and use the elementary Lipschitz estimate
with constant \(H\,\operatorname{diam}(E)^{\gamma-1}\), exactly
as corrected HPG does. No metric \(|x-y|^\gamma\) is used when
\(\gamma>1\).

## HPT7. Time occupation and the determinant-degeneracy interface

All arguments apply at each fixed positive terminal time.
Thus jointly Borel fields \(n(t,x),b(t,x)\) satisfying the stated
spatial conditions on a Borel spacetime carrier give zero occupation
on that carrier, by Tonelli. No temporal regularity is needed.
One may exhaust countably many pieces with finite spatial constants,
bounded terminal velocity, and positive-time buffers.

Under the same small-jump lower floor as SBG, repeat the BGS
completion AFTER the graph straightening. The added finite tail is
used only in the scalar PTC bound; the no-added-tail event retains
the original \(X,V\) and future. The extra fixed short-time
restriction is harmless in the limits above.

PWI/PSH identify an affine velocity hyperplane as the possible
conditional support on a singular projected component.
HPT proves that such a component cannot have positive mass on
pieces where its normal and offset enjoy the stated supercritical
Holder or critical little-Holder regularity. This is a genuine
extension of the earlier full-vector graph exclusion.

It does not prove that arbitrary measurable conditional hyperplane
fields admit those pieces. The rank-one tensor, convex-potential,
and ordinary Lusin-continuity statements do not automatically
supply the required Holder modulus. Accordingly neither general
projected absolute continuity nor the target estimate is claimed.
