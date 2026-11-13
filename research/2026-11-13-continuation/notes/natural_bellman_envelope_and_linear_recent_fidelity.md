# A natural-law Bellman envelope retains the sharp linear native scale

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **NGB**. Version 2.
Revision: binds the clarified NLA v2 input and states r_0=r explicitly;
the finite-cutoff classical derivative induction is spelled out.
Status: new auxiliary construction; independent audit requested.
It pays the exact ground-state centered increment D_g and the full
natural jump bracket. It does not prove the remaining source/current gate.

## 1. Fixed native law and the controlled receiving input

Use NLA's fixed-alpha, fixed-classical-index all-mark GSM baseline q_s,
the SAME raw W_j, f_j=clip(W_j), original first-source product cohort,
immutable bit I and observed original birth S<=T0<T1<T2<H.
All receiving velocities and every subsequent physical jump are retained.
The first-source selection precedes the controls introduced below.
Its total normalization is structurally positive and independent of them.
Take its full initial velocity receiver to be r_0=r, as specified in
NLA v2, so its natural initial receiver is exactly eta.

Keep NLA's fixed natural Student weight and receiver

\[
 g(v)=\epsilon_0 r(v),\quad r(v)=c\langle v\rangle^{-d-\sigma},
 \quad a_*=\int rg,\quad \eta=rg/a_*,
 \quad \theta_j(t,x)=\int\eta(v)f_j(t,x,v)\,dv .
 \tag{NGB1}
\]

Write q_s=q_0+c_s with q_0=lambda/4, as in GSM, and fix the original-even
control margin kappa=lambda/8. To avoid conflict with the velocity
receiver eta, the Hamiltonian margin is denoted kappa.

A control b(t,history,w) is tag-blind, even in w and satisfies |b|<=kappa.
First take it supported on a finite physical annulus
delta<=|w|<=R. Its actual original law has row q_s+b. Its natural
transform, from the SAME initial product tilt, has row

\[
 Q_b(t,z,w)=(q_s(t,z,w)+b(t,w)){g(v+w)\over g(v)} .
 \tag{NGB2}
\]

The corresponding canonical small-mark drift is retained. The generator
is understood as symmetric PV, equivalently as the compensated integral
plus that drift. The full transformed row is not asserted to be even.

For every such actual control the GSM good-sender deviation from the
original folded selector is at most lambda/4. Therefore NLA's stopped
folded, sharp-overshoot and receiving argument applies with exactly its
gray and original box exits. Its constants use the structural bounds,
not derivatives of b. After the actual postbirth natural transform,
the endpoint g(V_t) gives

\[
 E^{g,b}\int_S^H|\theta_j(t,X_t)-I|\,dt
                 \le C\alpha+e_j ,
 \tag{NGB3}
\]

uniformly over these controls. Here e_j>=0 is the retained original
classical/exit error, tending to zero at fixed alpha. A fresh decoder
or a different original birth law is not introduced.

For clarity, this extension of NLA3 is obtained on each controlled
original law, not by comparing its occupation with the baseline:
g(v)|theta_j-I|<=C int g(v)r(y)|f_j(t,x,y)-I|dy; the right side
is its actual even-channel receiving deficit. Its natural prefix
density is g(V_t)/a_0 times exp(-int V_g^b), with |V_g^b|<=C uniformly.
The original-even pointwise folded margin and the same sharp overshoot
pay that receiving deficit. Gray continuation costs O(alpha), and the
original box continuation retains e_j. The fixed first-source birth
has multiplicity at most one; controls act only after that birth.

Choose a bounded smooth mollification theta_tilde_j with uniform error
e_theta, and a smooth a>=0 supported in (T1,T2), int a=1. Put

\[
 A(t)=\int_t^H a,\qquad
 Y=\int_S^H a(t)\widetilde\theta_j(t,X_t)\,dt,\qquad
 d_j=C\alpha+C e_j+C e_\theta .
 \tag{NGB4}
\]

The exact constant can absorb ||a||_infinity. Binary affinity and NGB3
give E^{g,b}|Y-I|<=d_j for every controlled law above.
The original theta_j remains the sharp-modulus decoder; its modulus is
not assigned to the new Bellman functions.

## 2. The exact transformed control operator

For a scalar field V define the ground-state centered increment

\[
 D_gV(t,x,v,w)=
 {g(v+w)[V(t,x,v+w)-V(t,x,v)]
  +g(v-w)[V(t,x,v-w)-V(t,x,v)]\over g(v)} .
 \tag{NGB5}
\]

It is even in w and D_g 1=0. Because b is even BEFORE transformation,

\[
 {\cal L}_b^g V
   ={\rm PV}\int b(w){g(v+w)\over g(v)}[V(v+w)-V(v)]\nu(dw)
   ={1\over2}\int b(w)D_gV(w)\nu(dw).
 \tag{NGB6}
\]

This identity keeps both receiving ratios and the actual odd drift.
It is not the ordinary centered difference delta_w^2 V.

For delta>0, R<infinity and eps>0 put r0(w)=min(|w|^2,1) and

\[
 J_{\delta,R,\varepsilon}(V)
  ={\kappa\over2}\int_{\delta\le|w|\le R}
   [\sqrt{(D_gV)^2+\varepsilon^2r_0(w)^2}
                         -\varepsilon r_0(w)]\,\nu(dw).
 \tag{NGB7}
\]

Its exact convex duality is

\[
 J(V)=\sup_b\{ {\cal L}_b^g V-c_\varepsilon(b)\},\quad
 c_\varepsilon(b)={1\over2}\int_{\delta\le|w|\le R}
 r_0(w)\varepsilon
 [\kappa-\sqrt{\kappa^2-b(w)^2}]\,\nu(dw).
 \tag{NGB8}
\]

The controls in NGB8 are precisely the even annular controls with
|b|<=kappa. The penalty is nonnegative and at most C eps, uniformly
in both cutoffs. The maximizing feedback is
b=kappa D_gV/sqrt((D_gV)^2+eps^2 r0^2).

## 3. Classical Bellman construction on the unchanged natural baseline

Let Q=Q_0 be the full natural baseline. NLA4 constructs its actual law,
small compensated flow, explicit drift, and full large-mark backward
evolution, with fixed-j C_b^k bounds. For fixed delta,R,eps solve

\[
 (\partial_t+v\cdot\nabla_x+{\cal L}^{g})V
       +J_{\delta,R,\varepsilon}(V)
       =-a(t)\widetilde\theta_j(t,x),\qquad V(H)=0 .
 \tag{NGB9}
\]

The finite-annulus nonlinear Duhamel construction used in IRB applies
to NLA4's evolution. On that annulus, the ratios g(v+/-w)/g(v), and
all their phase derivatives, have finite global bounds depending on R;
the mark mass is finite. The smooth Hamiltonian is locally Lipschitz
on each bounded C_b^k set. The bounded-function equation is globally
Lipschitz, so continuation gives a unique bounded mild solution.
For first derivatives the differentiated Hamiltonian is linear in the
highest derivative, with bounded coefficient at these fixed cutoffs.
At order k its highest derivative still appears linearly; all other
terms involve lower derivatives already bounded by induction. The
linear evolution bounds and Gronwall therefore give finite C_b^k norms
on the full fixed strip. Constants may depend on j,delta,R,eps. NLA's local-in-phase time differentiation
then gives the classical pointwise equation.

The OUTER control cutoff is intentional. Without it, products of
higher derivatives of D_gV inside a nonlinear tail Hamiltonian need
not have uniform C_b^k bounds merely because the linear natural row
has finite total tail rate. No such unproved inference is used.

The physical baseline is never truncated at delta or R. These cutoffs
only restrict the CONTROL Hamiltonian. Every physical receiving mark
remains in Q throughout the construction and the square identities.

Verification with NGB8 gives the value representation

\[
 V(t,z)=\sup_b E^{g,b}_{t,z}
   \int_t^H[a(s)\widetilde\theta_j(s,X_s)
                              -c_\varepsilon(b_s)]\,ds .
 \tag{NGB10}
\]

The annular optimizing feedback is smooth at the fixed construction and
gives an actual finite-rate perturbation. Copied predictable controls are
also legitimate. Choosing b=0 and using the bounded reward show

\[
 0\le V(t,z)\le A(t)\le1 .
 \tag{NGB11}
\]

The SAME optimizing rule is used for both colors; it has no I argument.
NGB3--4 and the bounded penalty, applied to this actual feedback, give

\[
 E^g|V(S,Z_S)-I|\le C(d_j+\varepsilon).
 \tag{NGB12}
\]

The initial distribution is common to all the controlled natural laws.
Thus NGB12 does not exchange an expectation and an arbitrary supremum.

## 4. Linear native work and global conditional potentials

All expectations in this section are on the ONE unchanged natural
baseline Q. Dynkin's formula and V(H)=0 yield

\[
 E^g\int_S^H J(V)(t,Z_t)\,dt
      =E^g V(S,Z_S)-E^gY\le C(d_j+\varepsilon).
 \tag{NGB13}
\]

For the truncated exact curvature

\[
 {\cal C}_{g,\delta,R}V
     =\int_{\delta\le|w|\le R}|D_gV(w)|\,\nu(dw),
\]

the scalar inequality in NGB7 gives

\[
 {\cal C}_{g,\delta,R}V
       \le {2\over\kappa}J(V)
                     +\varepsilon\int r_0\,d\nu .
 \tag{NGB14}
\]

The native first moment of its time integral is therefore linear.

Let Gamma_Q V=int |Delta_w V|^2 Q(z,w)nu(dw), with the COMPLETE
physical natural row. For Z_t^V=V(t,Z_t)-A(t)I, the exact drift is
-J(V)+a(t)(I-theta_tilde_j). The full jump square identity gives

\[
 E^g\int_S^H\Gamma_Q V\,dt\le C(d_j+\varepsilon).
 \tag{NGB15}
\]

This is the natural non-even bracket, not an old even-row compensator.
The canonical drift is present in the linear drift equation and cancels
from the quadratic carré-du-champ identity in the usual exact way.

From every starting state/time, the bounded backward equation also gives

\[
 E^g_{t,z}\int_t^H[J(V)+a\widetilde\theta_j]\,ds=V(t,z)\le1,
 \qquad
 E^g_{t,z}\int_t^H\Gamma_Q V\,ds\le2V(t,z)\le2 .
 \tag{NGB16}
\]

Together with NGB14 these are bounded global future potentials.
The BPF ordered-integral argument consequently gives, for every p>1,

\[
 E^g K^p\le C_p(d_j+\varepsilon)
 \tag{NGB17}
\]

for K equal to the time integral of J, of C_{g,delta,R}, or of Gamma_Q.
These estimates have no individual phase derivative norm.

Before the reward support, binary affinity and the drift -J give
sup_{S<=t<=T1} E|V(t,Z_t)-I|<=C(d_j+eps). The same full energy
on that interval is bounded by NGB15.

## 5. Remove the control cutoffs without changing the physical law

Choose delta_n decreasing to zero, R_n increasing to infinity and
eps_n decreasing to zero. The value functions V_n increase, because
the control class expands and the penalty decreases. They are bounded
by A. A fixed-j modulus independent of these control cutoffs can be
proved directly; its details matter for the non-even transform.

Split the controlled original row as (q0+b)+c_s, then transform both.
For the first small-mark piece, a_b(v,w)=(q0+b(w))g(v+w)/g(v),
|w|<1. When the SAME predictable even b is copied to two processes,
its only phase dependence is through g, and

\[
 |a_b(v,w)-a_b(v',w)|\le C|v-v'||w|,
 \quad c\le a_b\le C .
 \tag{NGB18}
\]

Its radial-tail inverse is globally phase Lipschitz with amplitude
bound C min(|auxiliary mark|,1), uniformly in b and its annulus.
Indeed the two tail integrals differ by at most
C|v-v'|(r^{-sigma}-1); their positive radial derivatives and the
structural inverse-radius comparison give
|R(v)-R(v')|<=C|v-v'|min(|auxiliary mark|,1).
This uses monotonicity of the radial integral, not mark derivatives of b.

The small canonical drift of this piece is
int_{|w|<=1}w(q0+b(w))[g(v+w)/g(v)-1]nu(dw).
It is bounded and phase Lipschitz uniformly in b, because each first
phase derivative of the ratio minus one is O(|w|). The c_s piece
has NLA4's fixed-j L2-Lipschitz amplitude and drift.

Couple the small compensated noises through these radial maps. Before
the first unmatched large proposal the phase difference satisfies

\[
 E\sup |Z-Z'|^2\le C_{j,H}|z-z'|^2 .
 \tag{NGB19}
\]

For the large marks, the integrated difference of the two copied-control
kernels is at most C_j|z-z'|. This follows from the bounded derivatives
of q_s and
int_{|w|>1}|D_v[g(v+w)/g(v)]|nu(dw)<=C.
Maximal coupling of the finite large-jump measures therefore has
unmatched probability at most C_j|z-z'|. Matched large increments
leave the phase difference unchanged. No large first moment is used
for this coupling estimate.

The copied penalties agree exactly. Use the fixed reward Lipschitz
bound before mismatch and its bounded total mass afterward. Taking the
optimal control from each starting point gives a fixed-j phase modulus
for V_n independent of delta_n,R_n,eps_n. The usual short-time dynamic
programming comparison gives a local time modulus: small compensated
increments are uniformly square integrable, the canonical drift is
bounded, and a large proposal has probability O(h) on a short interval.
The kinetic drift is treated locally in phase. No global sup-norm
strong-continuity assertion is needed.

Thus V_n converges locally uniformly to a continuous V_infinity on
the SAME full natural baseline. Fatou at each fixed nonzero physical
mark gives

\[
 E^g\int_S^H\int|D_gV_\infty|\,\nu(dw)\,dt\le C d_j,\qquad
 E^g\int_S^H\Gamma_Q V_\infty\,dt\le C d_j .
 \tag{NGB20}
\]

The near-bit statements pass in the same fixed-law order.
A classical equation or derivative for V_infinity is not asserted.

For comparison only, on |w|<=1,

\[
 |\delta_w^2V|
 \le |D_gV|+
 C|w|(|\Delta_wV|+|\Delta_{-w}V|).
\]

The lower small natural row and Cauchy--Schwarz therefore imply

\[
 \int_{|w|\le1}|\delta_w^2V_\infty|\nu(dw)
 \le\int_{|w|\le1}|D_gV_\infty|\nu(dw)
                       +C[\Gamma_Q V_\infty]^{1/2}.
 \tag{NGB21}
\]

Its native time-integrated first moment is at most C(d_j+sqrt(d_j)).
No full unweighted A_V bound is claimed for the large marks.
NGB20, rather than an unidentified ordinary centered curvature, is the
exact paid Bellman object.

## 6. A final-count work bound on the natural law

Reserve the same genuine original EVEN channel
g(v)[r(v+w)+r(v-w)]dw and let N^ev count both halves after S.
Its natural transform has physical receiving density

  g(v+w)[r(v+w)+r(v-w)]dw,

whose total rate is uniformly bounded. Its product half has rate a_*.
Choose a fixed gamma>1 so that the original-even perturbation
b_gamma=(gamma-1)a_ch has norm kappa'<kappa. This is one fixed actual
law, independent of n. It remains within NGB3's native controlled family.

The likelihood on the natural marked space is exactly
gamma^{N_H^ev} exp[-(gamma-1)int ell_ch^g(V_t)dt].
The second factor has structural bounds. Hence final-count weighted
nonnegative functionals transfer to that actual changed natural law.

Dynkin for V_n under this fixed changed law gives

\[
 E^{g,b_\gamma}\int_S^H[J_n-{\cal L}_{b_\gamma}^gV_n]dt
                    \le C(d_j+\varepsilon_n).
\]

On its control annulus the integrand dominates
(kappa-kappa') C_{g,delta_n,R_n}/2-C eps_n.
The omitted small channel has mass O(delta_n^d), uniformly in state.
For its outer part, for any fixed 0<p<d+sigma,

\[
 E^{g,b_\gamma}\int_S^H
 \int_{|w|>R_n}|b_\gamma(w)|{g(v+w)\over g(v)}\nu(dw)dt
                                      \le C R_n^{-p}.
 \tag{NGB22}
\]

To verify the last estimate, the product part can lie at large |w|
only if |v|>R_n/2 or its receiver |v+w|>R_n/2. The natural endpoint
moment E|V_t|^p<=C and the fixed receiver tail pay these two cases.
For the reflected part, |w|>R_n forces one of |v+w| or |v-w| to exceed
R_n, and one Student factor supplies a uniform vanishing tail.
The natural endpoint moment follows from the bounded original-even
potential and sup_v |v|^p g(v)<infinity, uniformly on this fixed
product-start family. This is an averaged tail bound; no false
uniform-in-sender tail cutoff is asserted.

It follows, with e_n=eps_n+delta_n^d+R_n^{-p}, that

\[
 E^g(1+N_H^{ev})\int_S^H J_n\,dt\le C(d_j+e_n).
 \tag{NGB23}
\]

The analogous counted truncated exact-curvature bound holds.
This argument uses the final-count likelihood, not an incoming count
inserted into a drift formula. All original and transformed receivers
remain present.

## 7. Uniform recent Bellman fidelity without an absolute-supremum logarithm

Let U_j be NLA's classical harmonic value for the SAME reward and
SAME natural baseline. Subtract its linear equation from NGB9. Exactly,

\[
 0\le V_n(t,z)-U_j(t,z)
       =E^g_{t,z}\int_t^H J_n(s,Z_s)\,ds .
 \tag{NGB24}
\]

This is a nonnegative future-work potential, not an instantaneous
curvature density. It is the extra structure missing from a generic
absolute-supremum estimate.

For the actual seeded recent weight L_h(c) of NLA21, with the product
count N^prod and physical times S+c<=T1, adapted conditioning and Tonelli
give

\[
 \begin{split}
 E^g\int_0^A L_h(c)[V_n-U_j](S+c,Z_{S+c})dc
 &\le E^g(h+N_H^{prod}/a_*)\int_S^H J_n\,dt\\
 &\le C(d_j+e_n),\qquad 0<h\le1 .
 \end{split}
 \tag{NGB25}
\]

The age kernel is integrated before the count is bounded. Since
N^prod<=N^ev, NGB23 pays the right side. Combining NGB25 with NLA22,

\[
 \boxed{\displaystyle
 E^g\int_0^A L_h(c)|V_n(S+c,Z_{S+c})-I|\,dc
       \le C(d_j+e_n),\qquad\hbox{uniformly in }0<h\le1 .}
 \tag{NGB26}
\]

The same bound holds for the squared error because 0<=V_n<=1.
The seed may be removed if an unseeded family is desired.
No recent birth timestamp is exposed to the observation.

At the fixed native stage, local-uniform V_n convergence, integrable
final counts, and the same pathwise kernel bound pass NGB26 to
V_infinity uniformly in h. This uses the SAME U_j and baseline law.
It does not transfer the original theta_j modulus to V_infinity.

After the native classical passage, d_j is O(alpha). Consequently the
original immutable RPI/LFB fine budget can be combined with NGB26
on logarithmic intervals z<=c_*/alpha without losing a power of alpha.
The initial near-bit error NGB12 preserves the original positive
coarse product-birth face. Every intended current must still retain
its exact source, score, field drift and all full jump squares.

## 8. What is gained and what remains open

The Bellman construction now lives on the natural law where the original
sharp spatial decoder has LINEAR fidelity. Its exact curvature is D_g,
its bracket is the full non-even natural bracket, and its recent live
error is linear uniformly in source age. This is a distinct improvement
over importing the unweighted GSM Bellman error alpha^kappa and then
assigning that field the original decoder's modulus.

No sign is proved for RPI21's pure-recent birth/death source, for the
original retained-half heterogeneous current, or for the full true
conditional-variance current. A proposed use of the selected profile
must work with NGB5, including its receiving g ratios. Ordinary physical
marks and observation translations cannot be identified by notation.

Exact sources:

- NLA v2, natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 (shared construction input).
- GSM v2, 56bc611c05c4d75045a0b37a1f0ff2e354fced1a;
  IRB v1, cc549deae27a08acc7e6b4fc69692714527c0c41;
  BPF v1, 8e762cf83639c06a399b61a1e9e24fbe2ea8870d;
  FRT v1, 8043f6a74c4fccd4a6772301cd2063ccba6fdb4a;
  PRS v2, f120a649cca1330799b33b2e262f122b671f4a2d.
  These are under research/2026-11-13-continuation/notes/.
- Original CWF 41e902b8db9f8a77f6255e2abbb16c97e4156c9e,
  GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, and
  RRP v2 af4902ae2fb3a7182a5275638cf8fa503bb8298c are used at their
  exact existing scopes as identified in NLA/GSM.

The next action is an independent audit of the natural control identity,
cutoff-independent copied-control coupling, counted outer-tail passage,
and future-potential recent fidelity. Then test the paid D_g curvature
against the SAME-law signed source/variance identity; no target resolution
has been obtained here.

Version record: v1 is preserved at
versions/natural_bellman_envelope_and_linear_recent_fidelity_v1.md,
Git blob 2d8461435be30fe4d38c05a7b2e800b3a2e11f9a.
