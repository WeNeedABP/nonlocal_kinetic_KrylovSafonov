# A subexponential ground state gives one polynomial current constant in fixed dimension

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **SPC**, version 1.
Status: proved pointwise auxiliary inequality and exact weighted-law interface;
independent audit requested. No transport bound or target resolution is claimed.

The new point is that one fixed ground state admits every finite polynomial
moment and one degree-independent upper bound for the COMPLETE nonconservative
physical squared-loss current. The positive reaction and the large receiving
term must be combined before integration. This is not a uniform bound for the
conservative natural generator alone.

## SPC1. Ground state, row, and true drift

Fix dimension n, 0<sigma<2, and 0<beta<1. Write
\[
 \nu(dw)=|w|^{-n-\sigma}dw,\qquad
 g(v)=\exp[-\langle v\rangle^\beta].
 \tag{SPC1}
\]
Let q=q(t,x,v,w) be increment-even and satisfy fixed positive lower and
upper bounds. All assertions below are uniform in the frozen source point;
no derivative of q is used. Put
\[
 Q(v,w)=q(v,w)\frac{g(v+w)}{g(v)},\qquad
 {\cal V}(v)=g(v)^{-1}L_qg(v).
\]
The elementary inequalities
\[
 |\langle v+w\rangle^\beta-\langle v\rangle^\beta|
       \le |w|^\beta,\qquad
 |\nabla\log g|+|D^2\log g|\le C
\]
give
\[
 Q(v,w)\ge\lambda e^{-|w|^\beta},\quad
 c\le Q(v,w)\le C\ (|w|\le1),\quad
 |b^{sm}(v)|\le C,
 \tag{SPC2}
\]
where the actual compensated drift is
\[
 b^{sm}(v)=\int_{|w|\le1}wq(v,w)
                \left(\frac{g(v+w)}{g(v)}-1\right)\nu(dw).
 \tag{SPC3}
\]
The drift is retained. Pairing w and -w before taking the principal value
shows
\[
 |{\cal V}_{sm}(v)|\le C,\qquad
 {\cal V}_{lg}(v)
   =\int_{|w|>1}Q(v,w)\nu(dw)-\int_{|w|>1}q(v,w)\nu(dw)\ge-C.
 \tag{SPC4}
\]
Hence \({\cal V}\ge-C\). The full positive potential and the full natural
large-mark rate need not be bounded uniformly in v. They are finite and
uniformly bounded on compact velocity sets: g is positive there and
the original large-mark measure is finite.

## SPC2. A self-contained Gevrey reproducing kernel

Choose beta<gamma<1. There is a real even smooth function psi with
\[
 \widehat\psi=1\text{ on a neighborhood of }0,\quad
 \widehat\psi\text{ compactly supported},\quad
 |\partial^a\psi(y)|\le C_a e^{-c_a|y|^\gamma}
 \tag{SPC5}
\]
for every fixed derivative order a. Consequently P*psi=P for EVERY
polynomial P: \(\int\psi=1\) and every nonzero polynomial moment of psi
vanishes.

For completeness, one construction needs no analytic kernel theorem.
Choose r>0 with r/(r+1)=gamma. The one-sided flat function
\(\zeta(t)=e^{-t^{-r}}\) for t>0 and zero otherwise has, on a fixed compact
interval,
\[
 |\zeta^{(k)}|\le C^{k+1}(k!)^{1+1/r}.
\]
To verify this, take a complex disk of radius c_r t around positive t.
Its argument can be kept in a sector on which
\(\operatorname{Re}z^{-r}\ge c'_r t^{-r}\). Cauchy's estimate bounds the
k-th derivative by \(k!(c_rt)^{-k}e^{-c'_rt^{-r}}\). Optimizing in t
gives the displayed bound. Away from zero ordinary analytic bounds
suffice. Products and reciprocals of functions bounded away from zero
preserve this derivative bound by Leibniz' rule and induction.

Thus \(\zeta(t)/[\zeta(t)+\zeta(1-t)]\), extended by zero and one at
the ends, is a compact-transition Gevrey cutoff of order 1/gamma.
An even tensor-product cutoff equal to one on [-1,1]^n and zero outside
[-2,2]^n supplies \(\widehat\psi\). For the inverse Fourier transform,
integrate k times in a coordinate of maximum |y_i|. The estimate
\[
 |\partial^a\psi(y)|\le C_a C^k(k!)^{1/\gamma}|y_i|^{-k}
\]
and k of order |y_i|^gamma prove SPC5. Multiplication by a fixed
frequency monomial gives the same argument for each derivative a.

For the frozen source row define
\[
 H_v(y)=-b^{sm}(v)\cdot\nabla\psi(y)
 +\int_{|w|\le1}
 [\psi(y-w)-\psi(y)+w\cdot\nabla\psi(y)]Q(v,w)\nu(dw).
 \tag{SPC6}
\]
Taylor's formula, SPC2, and SPC5 show
\[
 \int H_v(y)dy=0,\quad
 |H_v(y)|\le C e^{-c|y|^\gamma},\quad
 \sup_v\int
   \frac{|H_v(y)|^2}{e^{-|y|^\beta}|y|^{-n-\sigma}}dy<\infty.
 \tag{SPC7}
\]
The last integral is finite near zero because its reciprocal density
vanishes like |y|^(n+sigma); at infinity gamma>beta dominates.
All constants in SPC7 are independent of polynomial degree.

For every polynomial P, reproduction and Fubini give
\[
 L_Q^{sm}P(v)
     =\int[P(v+y)-P(v)]H_v(y)dy.
 \tag{SPC8}
\]
Here \(L_Q^{sm}\) includes SPC3 and the compensated integral on
|w|<=1. Polynomial growth causes no problem in SPC8 because H_v
decays as in SPC7. This is the same exact convolution mechanism as
RKU, with the stronger tail choice needed for all finite degrees.

## SPC3. The complete physical inequality

Fix a real label i, a polynomial P, and put r(v)=i-P(v). Set
\[
 \Gamma_{sm}P(v)=\int_{|w|\le1}Q(v,w)
                       |P(v+w)-P(v)|^2\nu(dw),
\]
\[
 {\cal R}_{lg}(i,P;v)=\int_{|w|>1}Q(v,w)|i-P(v+w)|^2\nu(dw).
\]
Both quantities are finite at every fixed v for every finite degree:
the receiving factor g(v+w) has all polynomial moments.

There is a single constant C=C(n,sigma,beta,lambda,Lambda) such that
\[
 \boxed{\quad
 -\,g(v)^{-1}L_q\!\left[g(i-P)^2\right](v)
 \le C|i-P(v)|^2-\tfrac12\Gamma_{sm}P(v)
                      -\tfrac12{\cal R}_{lg}(i,P;v).
 \quad}
 \tag{SPC9}
\]
C is independent of i, P, and its degree.

Here is the full sign and compensation calculation. The small part of
the left side is
\[
 2r L_Q^{sm}P-\Gamma_{sm}P-{\cal V}_{sm}r^2.
 \tag{SPC10}
\]
For the large part, combine the reaction and receiving pieces FIRST:
\[
 -g^{-1}L_q^{lg}[g r^2]
       =-{\cal R}_{lg}
          +r(v)^2\int_{|w|>1}q(v,w)\nu(dw).
 \tag{SPC11}
\]
The natural rate multiplying r(v)^2 cancels exactly.

By SPC8,
\[
 L_Q^{sm}P
 =\int_{|y|\le1}\Delta_yP\,H_v(y)dy
   -\int_{|y|>1}r(v+y)H_v(y)dy
   +r(v)\int_{|y|>1}H_v(y)dy.
 \tag{SPC12}
\]
SPC2 and SPC7 bound both small and large integrals of
\(|H_v|^2/[Q(v,y)|y|^{-n-\sigma}]\) by the SAME structural constant.
Cauchy--Schwarz and \(2ab\le\frac12b^2+2a^2\) therefore give
\[
 2r\int_{|y|\le1}\Delta_yP\,H_v
       \le\tfrac12\Gamma_{sm}P+C r^2,
\]
\[
 -2r\int_{|y|>1}r(v+y)H_v
       \le\tfrac12{\cal R}_{lg}+C r^2.
\]
The final term of SPC12, SPC4, and the original bounded large rate
cost at most C r^2. Combining SPC10--12 proves SPC9.

No estimate of the form \(|L_QP|^2\le C\Gamma_QP\) is asserted here.
SPC9 uses the potential with its exact sign; dropping that potential
would discard the large-rate cancellation.

## SPC4. Two distinct legitimate law interfaces

Let mu_t be the original actual common kinetic law, possibly a finite
colored cohort with an observed or hidden genuine birth. On a product
birth r0 choose \(a_0=\int r_0g>0\).

The nonconservative endpoint-weighted measure is
\[
 \widetilde\mu_t=\frac{g(v)}{a_0}\mu_t.
 \tag{SPC13}
\]
It satisfies, distributionally,
\[
 \partial_t\widetilde\mu
  =(v\cdot\nabla_x+L_Q)^*\widetilde\mu
       +{\cal V}\widetilde\mu
\]
with the correspondingly weighted literal source if births are present.
This is just the identity
\[
 \int \widetilde\mu[(v\cdot\nabla_x+L_Q+{\cal V})\phi]
   =a_0^{-1}\int\mu[v\cdot\nabla_x(g\phi)+L_q(g\phi)].
 \tag{SPC14}
\]
Its mass is uniformly bounded, and at every fixed physical time it has
ALL polynomial velocity moments in this one dimension:
\[
 \int |v|^p\,d\widetilde\mu_t
 \le a_0^{-1}\sup_v(|v|^p g(v))\,\mu_t(1).
 \tag{SPC15}
\]

For this measure the reverse physical current of the frozen squared
prediction loss \((i-P(v))^2\) is EXACTLY the left side of SPC9.
Its small square and full large receiving loss may therefore be
retained in a regression ledger with the same constant C at every degree.

A second, different interface is the conservative ground-state law:
\[
 {\cal M}_t=\frac{g(V_t)}{g(V_0)}
                 \exp\!\left[-\int_0^t{\cal V}(s,Z_s)ds\right].
 \tag{SPC16}
\]
For each fixed starting point this is a bounded local martingale on
every finite prefix, because \({\cal V}\ge-C\) and g is bounded.
Thus it is a true martingale. The ordinary stopped Itô proof is legal
because \({\cal V}\) is bounded on compact velocities and càdlàg paths
have bounded range on compact time intervals. Its law is conservative
and has generator \(v\cdot\nabla_x+L_Q\).

With product starting density r0*g/a0, the likelihood relative to the
original complete product-born path law is
\[
 \frac{g(V_t)}{a_0}e^{-\int_0^t{\cal V}}
             \le C_H g(V_t).
 \tag{SPC17}
\]
Optional stopping at a velocity exit shows
\[
 {\mathbb P}^{g}\{\sup_{s\le H}|V_s|>R\}
       \le C_H e^{-\langle R\rangle^\beta};
 \tag{SPC18}
\]
use strict exit levels or a decreasing-radius limit for a càdlàg
supremum. Hence this conservative law also has every finite path-sup
moment. Every fixed physical cutoff count has all moments by SPC17
and the original uniformly bounded cutoff proposal intensity.
These facts do not turn SPC9 into a conservative current inequality:
SPC9 continues to require the reaction in SPC13.

## SPC5. Native fidelity and limits of the result

For the same original product-born law, let g_S be the previously
audited Student ground state of GSR/NLA. Its potential is bounded on
both sides. Since \(\sup_v g(v)/g_S(v)<\infty\), SPC13 is dominated,
on every fixed prefix, by a structural multiple of the conservative
Student endpoint law:
\[
 \widetilde\mu_t\le C_H\mu_t^{g_S}.
 \tag{SPC19}
\]
Consequently nonnegative SAME-profile ordinary fidelity observables
transfer from NLA to SPC13, with a constant independent of polynomial
degree. This is an endpoint-measure comparison, not an identification
of posteriors or of conservative generators. Literal weighted product
births still have a positive smooth receiver r0*g/a0 and the preserved
two-color spatial birth measures.

SPC9 is a pointwise statement and hence is directly valid with compact
output/time localization in a polynomial regression experiment. Any
global regression current must justify its own coefficient integrability
and cutoff passage. In particular one must NOT integrate
\(-{\cal V}r^2\), \(2rL_QP\), and the full \(-\Gamma_QP\) separately
under SPC13 without checking them: incoming heavy tails of the original
law can make such separated terms divergent although the combined
original expression \(L_q[g r^2]\) is meaningful.

This note does not supply the transport bound for PGRS. Subexponential
tails can have large polynomial multiplication constants, and no
degree-uniform or summably weighted bound for that multiplication is
claimed. It also does not import GSR's two-sided source-record comparison,
the old uniform large natural rate, or NLA's classical adjoint construction
to this new conservative law. Those assertions require their own proofs
if used.

Exact dependencies:
- RKU, reproducing_kernel_uniform_natural_polynomial_generator.md,
  8b01af2e73168634b05d9cdff1469b252cb72211, for the earlier fixed-Student
  reproducing idea; SPC2--3 give the new proof in full.
- GSR, 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, for the exact old
  Student law used ONLY in SPC19.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, for the SAME
  original product-born cohort and ordinary decoder fidelity.
- PGRS, 3c8c348a7e3b15516f1748669c431284c87ee92b, only to identify
  the still-unresolved regression transport interface.

Provenance: /root proposed compact/Gaussian ground states and the
nonconservative cancellation. The author derived the subexponential
choice, Gevrey weighted reproducer, and degree-independent inequality
above. No external regularity theorem is assumed.
