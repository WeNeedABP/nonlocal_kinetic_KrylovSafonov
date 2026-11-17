# Exact global Cauchy eigenfunctions with divergent fixed-gap receiving energy

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: LGE26, version 1.
Status: complete auxiliary candidate; independent audit requested.

This upgrades LRE's small-forcing calibration to an EXACT globally
harmonic field of the SAME actual natural law, with a fixed positive
future reward gap. The payoff is a future VELOCITY payoff. A genuine
constant product source retains its full Student receiver. Receiving
energy diverges, while ordinary and count-weighted future work and
one-color fidelity tend to zero.

The common future SPATIAL payoff and nondegenerate TWO-color coarse
face of NLA are still absent. This is not a counterexample to the
repository's Hölder target or to a trace statement using all those
native premises.

## 1. Fixed order, exact normalization, and conclusion

Throughout this note \(d=3,\sigma=1\). Normalize
\[
 \nu(dw)=\pi^{-2}|w|^{-4}\,dw,\qquad
 \mathcal L=-|D_v|,\qquad
 \int[1-\cos(\xi\cdot w)]\,\nu(dw)=|\xi|.
                                                               \tag{LGE1}
\]
Thus an original row \(q(v,w)\nu(dw)\) is a target-form kernel with
raw coefficient \(q/\pi^2\). All bounds below translate by this
ONE fixed factor.

Use the native Student ground
\[
 g(v)=c_g(1+|v|^2)^{-2},\qquad Z=\int g^2,\qquad \eta=g^2/Z,
\]
and its canonical natural generator \(L_q^g\), including the natural
drift. The positive scalar \(c_g\) will later be chosen small to reserve
a genuine product channel; it cancels from the natural row and \(\eta\).

There exist ONE fixed \(0<\lambda<\Lambda<\infty\), smooth original
even rows \(q_N\in[\lambda,\Lambda]\), bounded smooth real functions
\(F_N\), and \(G>1\), such that
\[
 \|F_N\|_\infty\le C,\qquad L_{q_N}^gF_N=-F_N
                       \quad\hbox{on all }\mathbb R^3,        \tag{LGE2}
\]
\[
 E_N:=\int\eta(v)\int q_N(v,w)\frac{g(v+w)}{g(v)}
                   |\Delta_wF_N(v)|^2\,\nu(dw)\,dv
                   \ge cG^N.                                \tag{LGE3}
\]
The rows are independent of time and position. Their individual
smooth derivative norms may diverge with \(N\); their positive
bounds and the ground do not.

For the actual natural semigroup,
\[
 P_t^{g,N}F_N=e^{-t}F_N.                                     \tag{LGE4}
\]
Consequently LGE3 survives every fixed positive backward reward gap.
Section 8 gives the literal product-source and small-fidelity
formulation. No global cutoff harmonicity is asserted or needed:
LGE2 is a global eigenfunction equation.

## 2. An explicit unperturbed bounded eigenfunction

The three-dimensional Cauchy densities are
\[
 p_a(v)=\frac{a}{\pi^2(a^2+|v|^2)^2},\qquad
 \widehat p_a(\xi)=e^{-a|\xi|}.
\]
For example the inverse Fourier integral reduces to
\((2\pi^2|v|)^{-1}\int_0^\infty r e^{-ar}\sin(r|v|)\,dr\),
which evaluates to the displayed formula. The angular identity
\(\int_{\mathbb S^2}|\theta_1|\,d\theta=2\pi\), together with
\(\int_0^\infty(1-\cos(ar))r^{-2}\,dr=\pi|a|/2\), proves LGE1.

Since \(\mathcal Lp_a=\partial_a p_a\), at \(a=1\), writing
\(z=|v|^2\),
\[
 V_g=\frac{\mathcal Lg}{g}=1-\frac4{1+z}.
\]
Differentiating in \(a\), or expanding the ground identity, gives
\[
 L_1^g V_g
 =-1-\frac{4(z-1)}{(1+z)^2}.                                \tag{LGE5}
\]
Put
\[
 z_*=-3+2\sqrt3,\quad A=1+\sqrt3,\quad B=3+2\sqrt3,
\]
\[
 F_0=V_g+\sqrt3=\frac{A(z-z_*)}{1+z},\qquad
 a(v)=\frac{A(1+z)}{z+B}.
\]
Because
\[
 1+\frac{4(z-1)}{(1+z)^2}
       =\frac{(z-z_*)(z+B)}{(1+z)^2},
\]
we obtain
\[
 L_a^gF_0=a(v)L_1^gF_0=-F_0,\qquad
 0<a_{\min}=A/B\le a(v)\le A=a_{\max}<3.                     \tag{LGE6}
\]
There is no division by a vanishing nodal value in this formula.

Fix \(v_*=(\sqrt{z_*},0,0)\). Then \(F_0(v_*)=0\).
For any smooth \(F\), the paired natural increment
\[
 \mathscr D_F(v,w)
 =\frac{g(v+w)}{g(v)}[F(v+w)-F(v)]
  +\frac{g(v-w)}{g(v)}[F(v-w)-F(v)]                         \tag{LGE7}
\]
has quadratic coefficient
\[
 \mathcal H_F(v)
   =D^2F(v)+\nabla\log g(v)\otimes\nabla F(v)
                       +\nabla F(v)\otimes\nabla\log g(v).
\]
For \(F_0\),
\[
 \mathcal H_{F_0}(v)
 =\frac8{(1+z)^3}\big[(1+z)I-12v\otimes v\big].             \tag{LGE8}
\]
At \(v_*\) it has one strictly negative and two strictly positive
eigenvalues. Choose a fixed positive diagonal matrix \(T\) such that
\[
 \mathcal H_{F_0}(v_*)=TMT,\qquad M=\operatorname{diag}(-1,1,1).
                                                               \tag{LGE9}
\]

Two global baseline facts will be used. Set
\[
 S_0(v)=\int|\mathscr D_{F_0}(v,w)|\,\nu(dw).
\]
Then
\[
 0<s_*\le S_0(v)\le C_*<\infty \quad\hbox{for every }v.       \tag{LGE10}
\]
For positivity at each finite \(v\), take \(|w|>2|v|\): both
receiving radii exceed \(|v|\), and \(F_0\) is strictly increasing
in the radius, so the paired increment is positive. Continuity
then gives a positive minimum on compact sets. At infinity,
\(S_0\ge2|L_1^gF_0|\longrightarrow2\), by LGE5.
The upper bound follows from bounded derivatives on small marks
and the full Student large-mark rate, proved below.

At the nodal point,
\(\int\mathscr D_{F_0}(v_*,w)\,\nu(dw)=0\), but the integrand is
not identically zero. Hence there exist two fixed compact mark
sets, away from zero, with positive measure on which it is
respectively bounded strictly above zero and strictly below zero.
Their signs persist for \(v\) in a fixed neighborhood of \(v_*\).

## 3. A localized finite-template hierarchy

Use only the finite amplification template recorded in LRE26
Section 2, from Le--Sun--Tran v1, Lemma 3.1. Its primary source is
linked there. The input is one \(V\in C_c^\infty(Q)\),
\(Q=(-1/2,1/2)^3\), with a fixed finite child configuration:
\[
 \rho=\kappa/\sqrt c,\quad
 \kappa=63/2000000,\quad
 \phi=\frac{3^{12}7^3}{2^{36}5^6},
\]
\[
 M+D^2V\ \hbox{uniformly indefinite},\qquad
 M+D^2V=-cM\ \hbox{near the children}.
\]
The children have side \(\rho\), total volume at least \(\phi\),
and fixed positive collars. Freeze this ONE template and repeat
only its scaled copies.

Choose \(c=2^{160}\), or any fixed \(c\) with
\[
 D=c\rho=\kappa\sqrt c>1,\qquad
 G=\phi c^2\rho^3=\phi\kappa^3\sqrt c>1.                    \tag{LGE11}
\]
For the displayed choice,
\(G=382349674946639167488/59604644775390625>1000\).
This is an exact rational check. No fractional-order limit occurs.

Let \(r_k=\rho^k\), \(s_k=(-c)^k\), and let \(\mathcal Q_k\) be
the repeated child cubes in \(Q\). Define
\[
 h_N(v)=r^2\sum_{k=0}^{N-1}\sum_{Q'\in\mathcal Q_k}
       s_kr_k^2
       V\!\left(\frac{T(v-v_*)/r-y_{Q'}}{r_k}\right),\qquad
 F_N=F_0+h_N.                                                \tag{LGE12}
\]
The root size \(r>0\) is fixed sufficiently small in the following
steps. The root is the parallelepiped
\(\mathcal R_r=v_*+rT^{-1}Q\). In particular
\[
 \|h_N\|_\infty\le C r^2\sum_{k\ge0}\kappa^{2k}\le Cr^2,
                                                               \tag{LGE13}
\]
so \(\|F_N\|_\infty\le C\), uniformly.

Here and below fixed linear changes of coordinates alter only
constants. They preserve central symmetry, finite collars, relative
child volumes, and all powers of \(r_k\).

For \(v\) inside the open root, let \(k<N\) be its last containing
open active generation. Every future perturbation vanishes in a
ball of radius \(\eta r r_{k+1}\) around \(v\), for one fixed
\(\eta>0\). This includes other branches. A point on the boundary
of a child is handled at the preceding containing generation.
At the outer root boundary all perturbations vanish in a fixed
root collar, and the outside argument below applies.

On this neighborhood, the finite prefix has
\[
 |\nabla h_N|\le Cr|s_k|r_k,\qquad
 |D^3h_N|\le C|s_k|/(rr_k).                                 \tag{LGE14}
\]
These are geometric sums of the prefix norms; future derivative
norms are never summed. The finite template identity implies that
\[
 \mathcal H_{F_N}(v)
  =s_k T(M+D^2V_{\rm current})T+\mathcal E_N(v),
 \qquad |\mathcal E_N(v)|\le Cr|s_k|.                       \tag{LGE15}
\]
More explicitly, \(D^2h_N=T(D^2 f_N-M)T\) for the corresponding
quadratic-seeded template function \(f_N\).
The remaining terms are
\(\mathcal H_{F_0}(v)-\mathcal H_{F_0}(v_*)=O(r)\) and
\(2\,\operatorname{sym}(\nabla\log g\otimes\nabla h_N)\).
Equation LGE14 bounds the latter by \(Cr|s_k|r_k\).
Since \(|s_k|\ge1\), both errors have the displayed size.

Choose \(r\) so small that the fixed-template opposite eigenvalues
survive LGE15. A paired Taylor estimate, using LGE14 and the ground
derivatives, then gives positive and negative fine cones with
\[
 \mathscr D_{F_N}(v,w)\ge c|s_k||w|^2,\qquad
 \mathscr D_{F_N}(v,w)\le-c|s_k||w|^2
\]
on their respective cones, for \(0<|w|\le\tau rr_k\).
Their solid angles and \(\tau>0\) are fixed. Consequently
\[
 \int(\mathscr D_{F_N})_\pm\,d\nu\ge c rD^k.                 \tag{LGE16}
\]
This uses the effective natural Hessian, not the ordinary Hessian
with its drift term omitted.

## 4. Coarse signs and the complete tail bound

The two fixed distant mark sets from Section 2 are disjoint from
the fine ball when \(r\) is small. For \(v\in\mathcal R_r\), their
receiving points lie outside \(\mathcal R_r\). Thus on these sets
\[
 \mathscr D_{h_N}(v,w)
       =-\frac{g(v+w)+g(v-w)}{g(v)}h_N(v)=O(r^2).
\]
The baseline paired increment varies only by \(O(r)\) as
\(v\) moves from \(v_*\). Both coarse signs therefore retain fixed
positive integral masses. Adding the fine cones gives
\[
 P_N(v),N_N(v)\ge c(1+rD^k),\qquad
 P_N=\int(\mathscr D_{F_N})_+d\nu,\quad
 N_N=\int(\mathscr D_{F_N})_-d\nu.                           \tag{LGE17}
\]

For clarity the entire tail upper estimate is recorded.
One generation has amplitude \(Cr^2|s_j|r_j^2\) and Hessian
\(C|s_j|\). The absolute paired natural increment integral of a
prefix generation is at most
\(Cr|s_j|r_j=CrD^j\). This follows by pairing after conjugation:
\[
 \mathscr D_H
   =g^{-1}\{\delta_w^2(gH)-H\,\delta_w^2g\},
\]
and splitting the first term at scale \(rr_j\). The value of \(v\)
is in one fixed compact, so \(g(v)\) is bounded below.

For future generations \(j>k\), their value at \(v\) is zero and
their supports are at least \(\eta rr_{k+1}\) away. Hence their
TOTAL contribution is at most
\[
 C(rr_{k+1})^{-1}
       \sum_{j>k}r^2|s_j|r_j^2
 \le Cr|s_{k+1}|r_{k+1}\sum_{\ell\ge0}\kappa^{2\ell}
 \le CrD^k.                                                 \tag{LGE18}
\]
The last constant includes the fixed \(D\). The baseline contributes
at most \(C_*\). Thus throughout the root,
\[
 S_N=P_N+N_N\le C(1+rD^k).                                  \tag{LGE19}
\]
Equations LGE17--19 give a fixed \(\delta>0\) with
\[
 |A_N|\le(1-\delta)S_N,\qquad
 A_N=\int\mathscr D_{F_N}\,d\nu,\quad v\in\mathcal R_r.        \tag{LGE20}
\]

Outside the root, \(h_N(v)=0\), and ALL perturbation supports are
at distance at least \(\eta r\). The complete natural mark rate
above radius \(\eta r\) is at most \(C/r\). Therefore
\[
 \int|\mathscr D_{h_N}(v,w)|\,\nu(dw)\le Cr
       \quad(v\notin\mathcal R_r),                           \tag{LGE21}
\]
uniformly even at arbitrarily large \(v\).
No receiving tail or process exit has been removed.

## 5. Global strict feasibility of the eigenvalue target

Fix the constant \(a_{\rm ref}=4>a_{\max}\).
On the baseline,
\[
 \left|A_0+\frac{2F_0}{a_{\rm ref}}\right|
 =\left|1-\frac{a(v)}{a_{\rm ref}}\right||A_0|
 \le(1-\gamma_0)S_0,\qquad
 \gamma_0=a_{\min}/a_{\rm ref}>0.                            \tag{LGE22}
\]

Inside the root, \(|F_N|\le Cr\) because \(F_0(v_*)=0\) and
LGE13 holds. Equations LGE17 and LGE20, after decreasing the fixed
\(r\), yield
\[
 \left|A_N+\frac{2F_N}{a_{\rm ref}}\right|
                    \le(1-\delta/2)S_N.
\]
Outside the root, use LGE21, \(F_N=F_0\), and \(S_0\ge s_*\).
Choosing \(Cr\le\gamma_0s_*/4\), with constants enlarged if
necessary, gives the same inequality with \(\gamma_0/2\) in
place of \(\delta/2\). We obtain globally
\[
 \boxed{\quad
 \left|A_N+\frac{2F_N}{a_{\rm ref}}\right|
       \le(1-\omega)S_N,\qquad
 S_N\ge s_{\min}>0 ,
 \quad}                                                     \tag{LGE23}
\]
for ONE \(\omega,s_{\min}>0\), independent of \(N,v\).
The choices of \(c,T,r,a_{\rm ref}\) all precede \(N\).

This is the point at which both the nodal placement and the distant
coarse signs matter. A small local Hessian contribution alone would
not uniformly pay a nonzero global eigenvalue target.

## 6. A globally smooth, strictly positive ORIGINAL selector

The natural large-mark tails are not uniformly tight as the sender
velocity tends to infinity. Therefore a denominator \(|w|^2\)
followed by a uniform far-tail discard is not used.

Define instead
\[
 \psi(w)=\frac{|w|^2}{1+|w|^2},\qquad
 H_g(v,w)=\psi(w)\frac{g(v+w)+g(v-w)}{g(v)}.                 \tag{LGE24}
\]
It is positive for \(w\ne0\), smooth, and even. Moreover
\[
 \sup_v\int H_g(v,w)\,\nu(dw)\le C_g.                        \tag{LGE25}
\]
For \(|w|\le1\), the Student ratios are bounded and \(\psi\le|w|^2\).
For larger marks, split the convolution into
\(|v+w|\ge|v|/2\), where \(g(v+w)\le Cg(v)\), and its complement,
where \(|w|\ge|v|/2\) and \(|w|^{-4}\le Cg(v)\) when \(|v|\ge2\).
The latter integral is paid by \(\int g<\infty\). Bounded \(v\)
is immediate. This proves the full uniform rate assertion used
also in LGE10 and LGE21.

The scalar inequality
\[
 |x|-x\tanh(x/(bh))\le Cbh,\qquad h,b>0,
\]
now implies for
\[
 B_{N,b}(v)=\int\mathscr D_{F_N}(v,w)
       \tanh\!\left(\frac{\mathscr D_{F_N}(v,w)}{bH_g(v,w)}\right)
                         \nu(dw)
\]
that \(0\le S_N-B_{N,b}\le CbC_g\), uniformly in BOTH \(v,N\).
Choose ONE \(b>0\) with \(CbC_g\le\omega s_{\min}/2\). Then
\[
 B_{N,b}\ge(1-\omega/2)S_N,\qquad
 C_N(v)=\frac{A_N(v)+2F_N(v)/a_{\rm ref}}{B_{N,b}(v)}
\]
satisfies
\[
 |C_N|\le\vartheta_*=(1-\omega)/(1-\omega/2)<1.
\]
Set
\[
 q_N(v,w)=a_{\rm ref}
       \left[1-C_N(v)
       \tanh\!\left(\frac{\mathscr D_{F_N}(v,w)}{bH_g(v,w)}\right)
       \right].                                             \tag{LGE26}
\]
This is ORIGINAL increment-even, and lies in the same fixed
\([a_{\rm ref}(1-\vartheta_*),a_{\rm ref}(1+\vartheta_*)]\).
Its paired integral is exactly
\[
 \tfrac12\int q_N\mathscr D_{F_N}\,d\nu
 =\frac{a_{\rm ref}}2(A_N-C_NB_{N,b})=-F_N.
\]
This proves the global identity LGE2.

Here are the fixed-stage smoothness details. Every \(F_N\) is
\(C_b^\infty\); all its individual derivative norms are finite.
On small marks, \(\mathscr D_{F_N}/H_g\), all its phase derivatives,
and its scaled mark derivatives are bounded individually in \(N\),
by paired Taylor expansion. On \(|w|\ge1\), this quotient is a
bounded weighted average of two first differences divided by
\(\psi\); its phase derivatives are bounded because all logarithmic
derivatives of \(g\) are bounded. Thus phase derivatives of the
integrand defining \(B_{N,b}\) are bounded by \(C_N^{(k)}H_g\).
Equation LGE25 justifies differentiation under the full integral.
The same small/large split applies to \(A_N\). Their denominator
has a global positive lower bound, so \(C_N\) and all its phase
derivatives are bounded individually.

No uniform large-mark SCALED mark derivative is needed for the
actual construction. The large marks have finite natural rate and
a bounded operator on each fixed \(C_b^k\) space by the phase
derivative bounds just established. Small-mark radial inversion
uses the checked small-mark scaled derivatives. These are exactly
the two separate uses in NLA4's construction.

## 7. Fractional receiving energy of the global eigenfunction

On each generation-\(N\) physical parallelepiped, the perturbation
Hessian is
\[
 D^2h_N=(s_N-1)B_*,\qquad B_*=TMT.
\]
Therefore
\[
 D^2F_N=s_NB_*+R(v),\qquad
 R(v)=D^2F_0(v)-B_*,\qquad \|R\|_\infty\le C.
\]
Its side lengths are comparable to \(\ell_N=rr_N\).

For a centrally symmetric fixed parallelepiped, the fractional
energy of a quadratic with Hessian \(s_NB_*\), plus ANY affine
function, is at least \(c s_N^2\ell_N^{6}\) when \(\sigma=1,d=3\).
Indeed the mixed quadratic/linear term vanishes under simultaneous
inversion of both receiving variables; the pure quadratic energy
is a positive finite fixed integral.

Subtracting the affine Taylor part of the remainder, its seminorm
is at most \(C\ell_N^3\), by its bounded Hessian. The triangle
inequality for the fractional seminorm therefore retains at least
\(c s_N^2\ell_N^6\) for every sufficiently large \(N\), uniformly
over all active parallelepipeds. Equivalently the energy per unit
active volume is at least \(c s_N^2\ell_N^3\).
The total active volume is at least \(c_T r^3\phi^N\), so
\[
 [F_N]_{H^{1/2}(\mathcal R_r)}^2
 \ge c r^6 c^{2N}\rho^{3N}\phi^N
 =c r^6 G^N.                                                 \tag{LGE27}
\]
The finitely many omitted small indices do not affect divergence.

All these pairs lie in a fixed compact velocity region around
\(v_*\), where \(g\) has a positive minimum. Since
\(\eta Q_N^g=Z^{-1}q_N g(v)g(v+w)\) and \(q_N\ge\lambda\),
the literal FULL receiving energy dominates these pairs and
proves LGE3. The small but FIXED factor \(r^6\) is retained in the
constant; it is not varied with \(N\).

## 8. Actual fixed-gap reward, product births, and future work

The actual natural law exists at each fixed \(N\) by NLA4's
small-mark smooth-flow construction and finite large-mark
interlacing. Its required inputs were checked in Section 6:
small-mark positive bounds and scaled regularity, bounded phase
derivatives, bounded canonical drift, and the complete finite
large-mark operator. The original even row has zero symmetric
truncation drift. No general measurable-row theorem is being used.

The bounded global equation LGE2 permits direct Dynkin
localization for \(e^tF_N(V_t)\). It is a bounded martingale on
every fixed finite horizon, proving LGE4 pointwise for the actual
law. The kinetic position \(X_t=X_0+\int_0^tV_sds\) is retained;
the field simply has no \(x\)-dependence.

Choose \(C\ge\sup_N\|F_N\|_\infty\), one fixed reward time \(T>0\),
and \(\alpha_N=G^{-N/4}\). The smooth bounded terminal velocity
reward
\[
 Y_N=\frac{\alpha_N}{2C}[C+F_N(V_T)]\in[0,\alpha_N]
\]
has the EXACT actual pre-reward harmonic field
\[
 U_N(t,v)=E[Y_N\mid V_t=v]
        =\frac{\alpha_N}{2C}
             [C+e^{-(T-t)}F_N(v)],\qquad t<T.                 \tag{LGE28}
\]
For every source strip \(0\le t\le T-\Delta\), with fixed
\(\Delta>0\),
\[
 \int\eta(v)\Gamma_{Q_N^g}U_N(t,v)\,dv
 =\frac{\alpha_N^2e^{-2(T-t)}}{4C^2}E_N
 \ge c_T G^{N/2}\longrightarrow\infty.                       \tag{LGE29}
\]
There is no vanishing reward gap.

Reserve the genuine original product channel inside the common
lower bound by choosing the scalar amplitude of \(g\) sufficiently
small. Its natural rate is one fixed \(a_*>0\), with receiver
\(\eta\). Let \(C_t\) count its actual resets following a genuine
product birth. The compensator is \(a_*t\); this does not assert
independence of future trajectories from the event times.

Take the immutable one-color label \(I=0\). Since \(0\le U_N\le
\alpha_N\) and \(0\le Y_N\le\alpha_N\), ordinary, counted, and
literal receiving absolute fidelities are at most structural
multiples of \(\alpha_N\).

Exact harmonicity yields the actual full square identity
\[
 E\int_0^T\Gamma U_N(t,V_t)\,dt
   =E[Y_N^2-U_N(0,V_0)^2]\le\alpha_N^2.                      \tag{LGE30}
\]
The reset product formula has no forcing term:
\[
 E[C_TY_N^2]
 =E\int_0^T C_{t-}\Gamma U_N(t,V_t)\,dt
       +a_*\int_0^T\int\eta(v)U_N(t,v)^2\,dv\,dt .
\]
The second term is the TRUE receiving square and is nonnegative.
Hence
\[
 E\int_0^T(1+C_t)\Gamma U_N(t,V_t)\,dt
                      \le(1+a_*T)\alpha_N^2.                \tag{LGE31}
\]
A terminal-count weight is also paid, using
\(E[C_T\mid\mathcal F_t]=C_t+a_*(T-t)\).
All later marks, true exits, and full receivers remain in the law.

On any fixed positive-mass source strip before \(T-\Delta\),
compensation multiplies LGE29 by the actual parent source mass.
The parent may be any actual spatial law: the row and field are
independent of \(x\). Thus divergent receiving energy coexists
with exact fixed-future harmonicity, literal product receiving
fidelity tending to zero, and ordinary/count-weighted future work
tending to zero.

The same construction permits a smooth time-averaged future
VELOCITY reward supported in a fixed strip \((T_1,T_2)\):
replace the exponential coefficient in LGE28 by
\(\int_{T_1}^{T_2}a(s)e^{-(s-t)}\,ds\), with \(a\ge0\) and
\(\int a=1\). It stays bounded below by a fixed positive number
on an earlier fixed source strip. Thus the issue is not the use
of one terminal time rather than the NLA reward averaging.

## 9. Exact frontier and what this does not prove

This rules out a general fresh-receiver energy estimate based only
on an arbitrary bounded fixed-future harmonic reward, genuine
Student product births, and the ordinary/counted near-bit budgets.
All of those premises hold here, for one bit value, under one fixed
fractional order and contrast.

The NLA payoff is a common future function of POSITION, whereas
LGE28 uses VELOCITY. No identity equates those payoffs. Also this
example has no nondegenerate second color and no positive native
coarse Brier face. Appending a second labeled copy with a different
reward would violate the common-reward requirement.

Therefore LGE does not refute the still-open native trace restricted
to its full spatial/two-color premises, and it does not decide the
Hölder target. A trace proof that uses only harmonicity and future
work, without using the spatial reward or the two-color structure,
would however be incompatible with LGE29--31.

The next concrete adversarial step is to determine whether the
same high-energy eigenstructure can be excited by ONE fixed later
spatial reward on the original compact two-color source family.
A replacement of a velocity payoff by a spatial payoff, or a
supremum-small approximation without an energy estimate, is not
accepted as that bridge.

## Sources, provenance, and review requests

- LRE26 v1, b236402da3c40756ede72334e86e9a4ebb00fbf1:
  finite template, collar/amplitude organization, and its explicit
  source binding. Independent root audit:
  01df9704dee97d8ecea2e4b08bfe13b4a780c4b7.
  The new global eigenfunction and nodal/coarse-mark argument are
  not claimed covered by that audit.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9,
  Sections 3--4: actual natural law and full-tail construction.
- The Cauchy formulas, global selector, energy lower bound, and
  actual future-work identities are derived in this note.

The parent independently suggested the factored baseline coefficient,
the target-matching selector, and the distant coarse signs during
development. A review by that parent would therefore be collaborative
reconstruction, not a fresh-context blind audit. A separate-agent
review is preferable for the complete frozen candidate.

Fragile points for audit: the exact raw/normalized Cauchy convention;
effective natural Hessian in the implanted hierarchy; uniform coarse
signs at the nodal patch; global \(S_0\) lower bound; the denominator
\(H_g\) retaining far natural resets; fixed-stage actual-law existence;
and the stated velocity-versus-spatial reward distinction.
