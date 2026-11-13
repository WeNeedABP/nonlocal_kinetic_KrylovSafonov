# Full natural velocity dissipation, pressure production, and pair curvature

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **NDP**, version 1.
Status: auxiliary full-law estimates and moment identities;
independent audit requested. No inverse-pressure or communication bound
is claimed.

NML makes any prescribed finite number of natural velocity moments
available, by an exact fixed dimension lift if necessary. This note
records the resulting full-tail moment calculus and a useful structural
fact: the natural velocity drift is inward for every original even row.
The pressure source contains a genuine positive mean-velocity term.
The third centered-moment transport flux remains explicit.

## 1. Fixed actual row and notation

In dimension n, put m=n+sigma, 0<sigma<2,
g(v)=c< v >^(-m), with <v>=(1+|v|^2)^(1/2), and
nu(dw)=|w|^(-n-sigma)dw. At every source phase/time assume
ell<=q(t,x,v,w)<=L and q(t,x,v,w)=q(t,x,v,-w).
The actual natural multiplier is
\[
 Q(t,x,v,w)=q(t,x,v,w)\frac{g(v+w)}{g(v)}.
 \tag{NDP1}
\]
All source phase/time arguments are retained. No derivative of q is used.

Let a_Q denote the FULL velocity drift in the compensated-all-marks
representation, when the large-mark first moment is finite:
\[
 a_Q(v)=b_Q^{sm}(v)+\int_{|w|>1}wQ(v,w)\nu(dw)
       ={1\over2g(v)}\int wq(v,w)[g(v+w)-g(v-w)]\nu(dw).
 \tag{NDP2}
\]
The small part b_Q^{sm} is GSR5. The last integral is absolutely
convergent in its displayed paired form; it is not an unpaired
absolutely convergent small-mark integral.

Write
\[
 M_2(v)=\int w\otimes w\,Q(v,w)\nu(dw)
 \tag{NDP3}
\]
when n+2sigma>2. The source phase/time dependence is suppressed only
to keep formulas legible.

## 2. Full large-mark moments and Lyapunov dissipation

For every fixed 0<p<n+2sigma,
\[
 \int_{|w|>1}|w|^pQ(v,w)\nu(dw)\le C_p\langle v\rangle^p.
 \tag{NDP4}
\]
For |v| bounded this follows directly from the tail
|w|^(p-2m). For R=|v| large, write y=v+w. On |y|<=R/2,
|w| is comparable to R, so the integral is bounded by
C R^p int g(y)dy. On |w|<=R/2, the ratio g(v+w)/g(v) is bounded,
and the remaining annular integral is at most C(1+R^p).
On the remaining region with |y|<=2R both |y| and |w| are
comparable to R, giving C R^(p-sigma). On |y|>2R,
\[
 g(v)^{-1}\int_{|y|>2R}|y|^{p-2m}dy
 \le C R^{p-\sigma}.
\]
The last integral is finite exactly in the stated range.
These pieces prove NDP4.

A stronger pointwise Lyapunov estimate is available. For
F_p(v)=<v>^p and each such p,
\[
 L_QF_p(v)\le C_p-c_pF_p(v),\qquad c_p>0.
 \tag{NDP5}
\]
To prove it, first take R=<v> large and split marks at R/2.
On the small piece use original evenness:
\[
 \begin{split}
 &g_+(F_+-F)+g_-(F_--F)\\
 &\quad ={g_++g_-\over2}\delta_w^2F
             +{g_+-g_-\over2}(F_+-F_-).
 \end{split}
 \tag{NDP6}
\]
The second term is nonpositive because g is radial decreasing
and F_p is radial increasing. The first is at most
C g(v)R^(p-2)|w|^2. Its integral is therefore at most
C R^(p-sigma).

For the large piece, the receiving ball |y|<=1 has a uniformly
positive natural rate: q(v,y-v)g(y)g(v)^(-1)|y-v|^(-m)>=c
for all sufficiently large |v|. On this ball F_p(y)-F_p(v)
is at most -c_p R^p. Its contribution is at most -c_p R^p.
The only positive remaining increments have |y|>|v|. The
same middle/far-region estimate used in NDP4 bounds all of
them by C_p R^(p-sigma). Hence
L_QF_p<=-c_pR^p+C_pR^(p-sigma), which gives NDP5 outside a
fixed ball. On that ball its paired small part and its full
large part are uniformly bounded. This proves NDP5 globally.

On the actual natural law, NML's path moments justify localization
and removal of the polynomial test cutoffs. Thus
\[
 E F_p(V_t)\le e^{-c_pt}E F_p(V_0)+C_p/c_p .
 \tag{NDP7}
\]
For the natural product start this is uniform over arbitrarily long
finite horizons in its endpoint moment. It does not give a
horizon-independent path-supremum moment.

## 3. The drift is pointwise inward; the full pressure is coercive

For every v,
\[
 |a_Q(v)|\le C|v|,\qquad
 v\cdot a_Q(v)\le-c|v|^2.
 \tag{NDP8}
\]
Indeed, for every mark,
\[
 (v\cdot w)[g(v+w)-g(v-w)]\le0 .
 \tag{NDP9}
\]
The drift dot product in NDP2 is therefore nonpositive mark by
mark. For large |v|, restrict w to v-y with |y|<=1: then
v.dot.w is comparable to |v|^2 and
g(v-w)-g(v+w) is bounded below. The ratio of the stable density
to g(v) is bounded below there. This gives the strict
-c|v|^2 estimate at large velocities.

For bounded nonzero v, compare the nonnegative integrand of
-v.dot.a_Q with its lower constant row ell. The latter divided
by |v|^2 is continuous, strictly positive, and has a strictly
positive limit in every direction as v tends to zero. At zero
this last claim follows from radial symmetry and
-g'(r)/r>0 in the integral of w tensor w. Compactness proves the
same lower constant on bounded velocities. Together with the
large-velocity estimate this proves the second part of NDP8.

For |v|>=1, the first part follows from NDP4 at p=1 and the
uniformly bounded canonical small drift. For |v|<=1 use
g(v+w)-g(v-w)=g(w+v)-g(w-v). On bounded marks its magnitude is
at most C|v||w|; on |w|>2 it is at most
C|v||w|^(-m-1). Both are integrable after multiplication by
|w|nu(dw), and g(v) is bounded below. This proves the
linear bound down to v=0.

Assume now n+2sigma>2. In the sense of symmetric matrices,
\[
 c(I+v\otimes v)\le M_2(v)
       \le C(1+|v|^2)I,\qquad
 a_Q(v)\otimes a_Q(v)\le C M_2(v).
 \tag{NDP10}
\]
The upper bound is NDP4 at p=2 plus the small-mark bound.
For large |v| integrate NDP3 over receiving y in B_(1/2).
The natural density there is bounded below, and
\[
 \int_{B_{1/2}}(y-v)\otimes(y-v)dy=c_0v\otimes v+c_1I .
\]
For bounded |v| the uniformly stable small marks give M_2>=cI,
which is comparable to I+v tensor v on that bounded set.

To prove the last inequality, the canonical small drift is bounded,
so its square matrix is at most CI<=C M_2. The large-mark rate
is uniformly bounded by GSR7. Cauchy--Schwarz therefore gives,
for every vector xi,
\[
 \left|\xi\cdot\int_{|w|>1}wQ\nu\right|^2
 \le C\int_{|w|>1}|\xi\cdot w|^2Q\nu
 \le C\,\xi\cdot M_2\xi .
\]
Combining the two drift pieces proves NDP10. In particular all
statements concern the full natural row, with no removal or
replacement of its large jumps.

## 4. Actual smoothed moment equations and the mean-velocity source

Choose a fixed dimension with n+2sigma>3, as NML permits for any
original target dimension. This supplies a third moment and a
little extra integrability. Convolve ONLY the spatial variable
of the actual ordinary natural population with a Gaussian
of positive variance. Retain the original observed birth time
fiber and then integrate it without normalization if desired.
Let
\[
 \rho,\quad j,\quad P,\quad R^{(3)}
\]
be its zeroth, first, second and third raw spatial moment densities.
Put
\[
 b=j/\rho,\qquad
 \Sigma=P/\rho-b\otimes b,\qquad
 C_{ijk}=\rho E[(V_i-b_i)(V_j-b_j)(V_k-b_k)\mid O].
 \tag{NDP11}
\]
All conditional expectations here use the SAME actual law and
the Gaussian observation O of X. In particular a_Q and M_2
inside those expectations are evaluated at the actual incoming
phase (t,X,V), not at the blurred spatial point O.

The exact distributional moment equations, classical in the
spatial variable after convolution, are
\[
 \partial_t\rho+\operatorname{div}j=0,\quad
 \partial_tj+\operatorname{div}P=\rho E[a_Q\mid O],
 \tag{NDP12}
\]
\[
 \partial_tP+\operatorname{div}R^{(3)}
 =\rho E[V\otimes a_Q+a_Q\otimes V+M_2\mid O].
 \tag{NDP13}
\]
Polynomial cutoffs pass by NML and NDP4. These are full-law
identities, not equations for a newly frozen conditional row.

Define the centered source matrix
\[
 A_{\rm cent}
 =E[M_2+(V-b)\otimes a_Q+a_Q\otimes(V-b)\mid O].
 \tag{NDP14}
\]
NDP10 and matrix Young's inequality give
\[
 \boxed{\quad
 A_{\rm cent}\ge c(I+b\otimes b)-C\Sigma.
 \quad}
 \tag{NDP15}
\]
For completeness, for each xi apply
2(xi.dot.(V-b))(xi.dot.a_Q)
>=-(1/2)xi.dot.M_2xi-C|xi.dot.(V-b)|^2.
After conditional expectation, retain half of M_2 and use
E[V tensor V|O]=Sigma+b tensor b. This proves NDP15
without a lower bound for Sigma itself.

The exact central-moment equation is
\[
 \begin{split}
 (\partial_t+b\cdot\nabla)\Sigma_{ij}
 ={}&(A_{\rm cent})_{ij}
       -\rho^{-1}\partial_k C_{ijk}\\
    &-\Sigma_{ik}\partial_k b_j
       -\Sigma_{jk}\partial_k b_i.
 \end{split}
 \tag{NDP16}
\]
Thus the full natural source produces both a positive identity
matrix and a positive mean-velocity square, up to a structural
linear covariance loss. No derivative of the microscopic row
has entered the equation.

For q>1 let kappa=(q-1)/2 and
H_q=rho^q(det Sigma)^(-kappa), first on a region where all
quantities and the boundary passage are legitimate. The same
compression cancellation as MPE gives
\[
 \begin{split}
 \partial_t H_q+\operatorname{div}(bH_q)
 &+c\kappa H_q\{
       \operatorname{tr}(\Sigma^{-1})
                   +b\cdot\Sigma^{-1}b\}\\
 &\le C\kappa n H_q
   +{\kappa H_q\over\rho}
                      (\Sigma^{-1})_{ij}\partial_k C_{ijk}.
 \end{split}
 \tag{NDP17}
\]
The third centered-moment flux is retained with its exact sign
and coefficient. NDP17 supplies no uniform bound on its
positive part, no inverse-pressure estimate at zero spatial
smoothing, and no automatic boundary passage. The positive
mean-velocity production is an additional structural term
available for such a future argument, not a proof that the
old MPE/IPR obstruction has disappeared.

## 5. A full-natural-law pair curvature bound

With the second moment available, take two independent actual
natural paths on one common finite time interval and a fixed
unit vector e. Set
\[
 Z_t=e\cdot(X_t-X'_t),\qquad U_t=e\cdot(V_t-V'_t),
 \qquad \varphi_\epsilon(z)=\sqrt{z^2+\epsilon^2}.
\]
Since Z is continuous with derivative U, the exact product formula is
\[
 d[\varphi_\epsilon'(Z)U]
 =\varphi_\epsilon''(Z)U^2dt
   +\varphi_\epsilon'(Z)e\cdot(a_Q-a'_Q)dt+dM_t.
 \tag{NDP18}
\]
The martingale term is integrable: NDP10 and NML give a finite
second bracket on the fixed interval, while |varphi'|<=1.
The first-moment bound, NDP8, and the endpoint terms yield
\[
 \boxed{\quad
 E\int_0^H {1\over\epsilon}
       1_{\{|e\cdot(X_t-X'_t)|\le\epsilon\}}
       |e\cdot(V_t-V'_t)|^2dt\le C_H .
 \quad}
 \tag{NDP19}
\]
There is no large-jump deletion or transfer to another law.
The bound follows because varphi''>=c/epsilon on that strip.
It is an L1 pair-curvature estimate, not uniform integrability
of an unweighted rank derivative or a matching-time overlap.

## Sources and exact remaining scope

- NML v2, sharper_natural_path_moments_and_fixed_dimension_lift.md,
  4e3c82f3e99140dcb5623cce6f500514d923e758;
  independent audit 860cc0e6c2ec920fe27f9508092543a28ddb3759.
- GSR, 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4:
  canonical natural drift, full finite large-mark rate, actual law.
- MPE, research/2026-10-29-window/root_matrix_pressure_entropy.md,
  2cfd792ddee298a6fb368978e95f2f5f427ad6a4:
  the earlier compression-free determinant entropy and its
  unresolved third-moment/inverse-pressure flux.
- IPR, research/2026-10-28-window/inverse_pressure_rank_trace_criterion.md,
  1bef2bc4c52807268a3714e3459bfad669186ad8:
  the distinction between an L1 pair estimate and the stronger
  rank-trace uniform-integrability requirement.

The useful changes here are the unchanged FULL natural law,
its sharp admissible moment range, its pointwise inward drift,
the coercive full jump matrix, and the additional b tensor b
pressure production. The original target and HSF's common
transport current remain unresolved.
