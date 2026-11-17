# An actual product-born fast write tests velocity-variance potentials

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **VFW26**, version 1.
Status: quantitative necessity test for a proposed signed potential.
This is not a fixed-future-gap native family or a target counterexample.

The inherited XVW construction already writes a spatial bit into microscopic
velocity using one full original row on a shrinking time interval. Here a
single annular modulation suffices to make a fixed positive drop in VSA's
revealed-variance risk. The initial receiver is the identical FULL Student
law under both pure spatial colors, the physical row is the same for both
colors, the natural tails are retained, and its true self-reset remains
present. The drop occurs too fast to be paid by VSA's bounded
transport-plus-self-reset clock. Consequently a general bound on the
remaining velocity current needs a nontrivial signed potential or an
additional native premise.

## 1. Fixed parameters and the one original row

Fix dimension \(d=1\), ONE order \(1<\sigma<2\), and
\[
 \nu(dw)=c_\sigma|w|^{-1-\sigma}dw
\]
normalized so \(L_0\cos v=-\cos v\). Choose \(a_0>0\) and
\(0<\zeta<a_0/2\). Let \(b\) be a nonzero smooth even function with
\[
 0\le b\le1,\qquad
 {\rm supp}\,b\Subset\{1<|w|<2\}.
\]
Use a fixed \(a>0\), and a smooth bounded function \(\vartheta\), with
\(|\vartheta|\le1\), equal to \(c\) in a neighborhood of \(ca\) for
each \(c\in\{-1,1\}\). For \(0<\epsilon<1\), set
\[
 q_\epsilon(x,v,w)
  =a_0+\zeta\,\vartheta(x/\epsilon)
                    \cos(v/\epsilon)b(w/\epsilon).     \tag{VFW1}
\]
This is ONE row on the full real phase space. It is even in the original
increment \(w\), smooth at each fixed \(\epsilon\), and
\[
 a_0-\zeta\le q_\epsilon\le a_0+\zeta.                  \tag{VFW2}
\]
Every tail outside the displayed annulus is the full constant stable
row \(a_0\), not zero. The structural tuple is independent of
\(\epsilon\); individual derivative norms are not.

Take
\[
 g(v)=c_g\langle v\rangle^{-1-\sigma},\qquad
 \eta(v)=Z^{-1}g(v)^2 ,
\]
and let the ACTUAL natural law use
\[
 Q_\epsilon(x,v,w)
      =q_\epsilon(x,v,w)\frac{g(v+w)}{g(v)},\qquad
 dX_t=V_t\,dt,                                        \tag{VFW3}
\]
with its canonical ground convention. Existence can be obtained from
the smooth original additive-stable-plus-finite-annulus construction
and its positive ground transform, or directly from NLA's fixed-stage
construction. No receiver-dependent future conditioning is used.

The elementary full Student estimates give uniformly in the original row
\[
 |L_{q_\epsilon}g|\le Cg,\qquad
 \sup_v\int_{|w|>1}Q_\epsilon(x,v,w)\nu(dw)\le C.        \tag{VFW4}
\]
For the first bound use relative second differences of \(g\) on small
marks and its full tail convolution on large marks. For the second,
split large \(|v|\) at \(|w|=|v|/2\); the near part has a bounded
ground ratio and in the far part \(|w|^{-1-\sigma}\le Cg(v)\).
The bounded-\(v\) region is immediate.

Exactly as in RSO10, one fixed \(a_*>0\) satisfies
\[
 a_*\eta(v+w)\,dw
          \le Q_\epsilon(x,v,w)\nu(dw)                 \tag{VFW5}
\]
for every \(\epsilon,x,v,w\). Thus the SAME full natural law has the
genuine constant-rate reset to \(\eta\); the remaining physical
generator and compensation are retained.

## 2. Genuine pure spatial colors with a full common receiver

Put \(P(I=0)=P(I=1)=1/2\), write \(c=2I-1\), and start at
\[
 X_0=ca\epsilon,\qquad V_0\sim\eta,\quad
 V_0\hbox{ independent of }I.                         \tag{VFW6}
\]
Both colors are pure functions of the original position, and their
velocity receiver is exactly the same full Student probability.
These are actual product births; no initial velocity cutoff is made.

Let \(W(v)=1/g(v)\). The exact ground identity is
\[
 L_{q_\epsilon}^{g}W
             =-\frac{L_{q_\epsilon}g}{g}\,W .
\]
Localization, VFW4, and Gronwall show that
\[
 \sup_{\epsilon<1}\sup_{0\le t\le1}E W(V_t)\le C.
\]
The initial integral is finite since
\(\int W\eta=Z^{-1}\int g<\infty\).
In particular
\[
 \sup_{\epsilon<1,t\le1}E|V_t|\le C.                   \tag{VFW7}
\]
All these statements concern the unconditioned full natural law.

Fix a small \(T>0\), independent of \(\epsilon\), and set the
physical terminal age
\[
 t_\epsilon=T\epsilon^\sigma .
                                                               \tag{VFW8}
\]
Since \(\sigma>1\), VFW7 gives
\[
 E\sup_{0\le s\le T}
   \left|\frac{X_{\epsilon^\sigma s}}{\epsilon}-ca\right|
 \le C T\epsilon^{\sigma-1}\longrightarrow0.           \tag{VFW9}
\]
The full initial receiver contributes to this estimate. Its initial
macroscopic velocity is not silently set to zero.

## 3. Full ground-rescaling error, including large marks

For a smooth \(2\pi\)-periodic \(\phi\), define
\[
 (L_b\phi)(z)=\int b(w)[\phi(z+w)-\phi(z)]\,\nu(dw),
\]
\[
 ({\cal G}_c\phi)(z)
     =a_0L_0\phi(z)+\zeta c\cos z\,L_b\phi(z).
                                                               \tag{VFW10}
\]
The torus generators \({\cal G}_c\) retain the full stable baseline.
They have fixed smooth coefficients and a bounded finite-annulus
perturbation of \(a_0L_0\). Their semigroups \(P_s^c\) preserve smooth
periodic tests, with each required norm bounded on fixed \(0\le s\le T\).

The rescaled ACTUAL natural velocity generator is
\[
 \epsilon^\sigma L_{q_\epsilon}^g
          [\phi(\,\cdot\,/\epsilon)](x,v)
 =a_0L_0\phi(z)+\zeta\vartheta(x/\epsilon)\cos z\,L_b\phi(z)
       +{\cal E}_\epsilon\phi(x,v),\qquad z=v/\epsilon.
                                                               \tag{VFW11}
\]
Its complete ground correction is
\[
 {\cal E}_\epsilon\phi
 =\int [a_0+\zeta\vartheta(x/\epsilon)\cos z\,b(w)]
       [\phi(z+w)-\phi(z)]
       \left[\frac{g(v+\epsilon w)}{g(v)}-1\right]\nu(dw).
                                                               \tag{VFW12}
\]
There is no additional omitted drift: VFW12 is the absolutely convergent
ground correction to the original paired generator.

For \(\epsilon|w|\le1\), the relative ground difference is at most
\(C\epsilon|w|\). Hence this part is bounded by
\[
 C\epsilon\|\phi\|_{C^2}
 \left[\int_0^1r^{1-\sigma}dr+
                   \int_1^{1/\epsilon}r^{-\sigma}dr\right]
 \le C_\sigma\epsilon\|\phi\|_{C^2}.
\]
Here the second integral is uniformly bounded precisely because
\(\sigma>1\). On \(|w|>1/\epsilon\), change back to the physical
increment \(\epsilon w\), and use BOTH the full natural large-mark
rate in VFW4 and the original stable large rate. This part is
at most \(C\epsilon^\sigma\|\phi\|_\infty\).
Consequently
\[
 \|{\cal E}_\epsilon\phi\|_\infty
              \le C\epsilon\|\phi\|_{C^2}.             \tag{VFW13}
\]
The estimate is uniform in the actual sender velocity. It does not
condition on a bounded velocity event or delete a receiving tail.

## 4. The actual phase has a nonzero opposite-color signal

The initial wrapped phase \(V_0/\epsilon\bmod2\pi\) converges to Haar
measure \({\mathsf H}\). One direct proof uses the density
\[
 h_\epsilon(z)=\epsilon\sum_{k\in\mathbb Z}
                  \eta(\epsilon(z+2\pi k)).
\]
A shifted Riemann-sum estimate with \(\eta'\in L^1\) gives
\(\|h_\epsilon-(2\pi)^{-1}\|_\infty\le C\epsilon\).
Thus no uniform initial velocity phase was inserted by hand.

Apply the actual smooth-test formula on scaled time to
\(P_{T-s}^c\phi(V_{\epsilon^\sigma s}/\epsilon)\).
Equations VFW9 and VFW11--13 show, conditional on each original color,
\[
 E\phi(V_{t_\epsilon}/\epsilon)
   =\int P_T^c\phi\,d{\mathsf H}
                 +O_{\phi,T}(\epsilon^{\sigma-1}+\epsilon).
                                                               \tag{VFW14}
\]
The coefficient error is paid by
\(E|\vartheta(X_{\epsilon^\sigma s}/\epsilon)-c|
 \le C E|X_{\epsilon^\sigma s}/\epsilon-ca|\).
The backward torus tests have fixed \(C^2\) bounds, so the generator
calculation uses no derivative bound depending on \(\epsilon\).

Let
\[
 \ell_b=\int b(w)(\cos w-1)\nu(dw)<0,\qquad
 m(T)=\int P_T^+\cos z\,d{\mathsf H}.
\]
Translation by \(\pi\) conjugates the two torus generators. Therefore
\[
 \int P_T^-\cos z\,d{\mathsf H}=-m(T),\qquad
 m'(0)=\frac{\zeta\ell_b}{2}\ne0.                      \tag{VFW15}
\]
Fix \(T>0\) sufficiently small that \(m(T)\ne0\).
This signal is independent of \(\epsilon\), although the physical
time \(t_\epsilon\) shrinks. Only a weak nonzero write is needed;
the inherited XVW obtains much stronger near-pure short-time writes.

## 5. Risk reduction for the revealed Gaussian-variance observer

Use VSA's raw observation with the SAME spatial Student density \(k\):
\[
 Y=X+\epsilon Z_x,\qquad Z=V+\sqrt b\,N,\qquad
 b\sim{\rm Uniform}(0,B_\epsilon),\quad
 B_\epsilon=\beta\epsilon^2,\quad \beta>0\hbox{ fixed}.
                                                               \tag{VFW16}
\]
The variance \(b\) is revealed. It is convenient to write
\(s=b/\epsilon^2\in(0,\beta)\). At birth the velocity observation
is independent of the color and noisy position, so the exact risk is
\[
 \bar r_\epsilon(0)=r_*,
\quad
 u_*(y)=\frac{k(y-a)}{k(y-a)+k(y+a)},
\quad
 m_*(y)=\tfrac12[k(y-a)+k(y+a)],
\]
\[
 r_*=\int m_*u_*(1-u_*)\,dy>0,\qquad
 J_*=\int m_*[u_*(1-u_*)]^2\,dy>0.                     \tag{VFW17}
\]
These constants are independent of \(\epsilon\). Thus the initial
raw-X coarse risk survives at its declared noise scale.

At time \(t_\epsilon\), the observer may use the feature
\[
 F_\epsilon=\cos(Z/\epsilon)
\]
in addition to \(Y/\epsilon\) and \(s\). In the limiting two-color
experiment, conditional on \(I\), the position observation is
\(ca+Z_x\), independent of the velocity phase and the Gaussian copy.
Equations VFW14--15 give
\[
 E(F\mid I)=c\,m(T)e^{-s/2}.
                                                               \tag{VFW18}
\]
Let \(m_s=m(T)e^{-s/2}\). Conditional on the noisy position \(y\),
\[
 E(F\mid y)=(2u_*(y)-1)m_s,\qquad
 {\rm Cov}(I,F\mid y)=2u_*(y)(1-u_*(y))m_s.            \tag{VFW19}
\]
Use the bounded candidate predictor
\[
 u_*(y)+{\rm Cov}(I,F\mid y)
                         [F-E(F\mid y)].
                                                               \tag{VFW20}
\]
Clipping it to \([0,1]\), if desired, only improves its squared loss.
Since \({\rm Var}(F\mid y)\le1\), its improvement over \(u_*(y)\)
is at least \({\rm Cov}(I,F\mid y)^2\). Averaging \(s\) gives the
strict lower improvement
\[
 \Delta_*
   =4m(T)^2 J_*\frac{1-e^{-\beta}}{\beta}>0.            \tag{VFW21}
\]
This candidate is a function of the actual revealed observation.
Its coefficients are smooth bounded functions of \(y\) with bounded
derivatives; its phase dependence is a polynomial in \(\cos(Z/\epsilon)\).
VFW9 replaces the true scaled position by \(ca\) in its expected loss.
VFW14 for the finitely many resulting trigonometric tests then passes
the loss to the limiting experiment. The estimates are uniform in
\(0\le s\le\beta\); the two observation noises remain independent
before the feature is formed. It follows that
\[
 \bar r_\epsilon(t_\epsilon)
       \le r_*-\Delta_*+o(1),
\qquad
 \bar r_\epsilon(0)-\bar r_\epsilon(t_\epsilon)
       \ge\Delta_*/2
               \quad\hbox{for all sufficiently small }\epsilon .
                                                               \tag{VFW22}
\]
Only an upper bound on the optimal terminal risk is needed. No
convergence of unknown optimal predictors or densities is asserted.

The same argument works for ANY revealed positive distribution of
\(b/\epsilon^2\) with a uniformly bounded first moment: the improvement
contains \(E e^{-b/\epsilon^2}\), which is at least
\(\exp[-E(b/\epsilon^2)]\). Thus merely changing the positive
variance-averaging weights at this scale does not remove the write.
The uniform distribution is retained for the exact VSA transport bound.

## 6. Exact generator/source time accounting

Choose \(\beta=\kappa a_*^2\), with the same fixed reset rate as VFW5.
At every physical time, VSA15 applies to this actual law. With the
noise scales fixed throughout \([0,t_\epsilon]\),
\[
 \int_0^{t_\epsilon}(\bar T_\epsilon+\bar S_\epsilon)\,dt
       \le C t_\epsilon=O(\epsilon^\sigma).           \tag{VFW23}
\]
Here the currents are reverse physical-time contributions, and
\(\bar S_\epsilon\) is the genuine marked SELF-reset contribution.
Its residual physical velocity generator is the full natural
generator minus exactly that marked reset, including the correct
remaining compensation.

Let \(\bar C_\epsilon^{\rm res}\) be the reverse physical-current
contribution of that residual velocity generator. The complete ledger
at fixed observation scales gives
\[
 \bar r_\epsilon(0)-\bar r_\epsilon(t_\epsilon)
     =\int_0^{t_\epsilon}
          [\bar T_\epsilon+\bar S_\epsilon
                            +\bar C_\epsilon^{\rm res}]\,dt.
                                                               \tag{VFW24}
\]
A safe full-tail/zero-noise reading is to first average only over
\(b\in[b_0,B_\epsilon]\), with normalization \(1/B_\epsilon\), and
use the complete smooth observed generator there. All physical marks
remain. Let \(b_0\downarrow0\) afterward. The endpoint risks converge
by bounded convergence, and the transport and source integrals
converge absolutely by VSA's Fisher/variance estimate and bounded
source losses. Hence the signed time-integrated residual current has
the limit defined by VFW24. No separate absolute integrability of its
unaveraged \(b=0\) current is claimed.

Combining VFW22--24 yields
\[
 \boxed{\quad
 \liminf_{\epsilon\downarrow0}
     \int_0^{T\epsilon^\sigma}
                   \bar C_\epsilon^{\rm res}\,dt
       \ge\Delta_*/2>0 .
 \quad}                                                \tag{VFW25}
\]
The numerical fraction can be reduced once more without changing
the conclusion. Thus its average rate on this actual interval grows
at least as a constant times \(\epsilon^{-\sigma}\).
There cannot be a structural bounded-clock estimate
\(\bar C^{\rm res}\le C\bar r\), or
\(\bar C^{\rm res}\le C\bar r\log(e/\bar r)\), valid for ALL such
actual product-born two-color laws and these observations.
Both right sides have bounded time integrals \(O(\epsilon^\sigma)\).

## 7. Scope, provenance, and next action

This is a necessity test for a proposed collision potential. The row,
the natural law, the two pure spatial colors, the full common receiver,
the actual reset, and the physical interval are explicit. The current
singularity is not blamed on a change of prior or an omitted source.

The interval \(T\epsilon^\sigma\) tends to zero. No common future
SPATIAL reward at a fixed positive distance from the source strip is
provided, and no native near-perfect-fidelity family is asserted.
A terminal velocity cosine has a genuine smooth finite-stage harmonic
predictor, but that is a different, shrinking-buffer scope.
Nothing here defeats every Hölder exponent at one fixed target tuple.

Exact sources:

- XVW,
  ../../legacy-root/notes/2026-10-26b/spatial_to_velocity_full_kernel_write_20261026b.md,
  blob 8ffe8ae0b42bb625c41d5dd6ddc4844e228ff194; matching audit
  0f4dbe891e6059a5d47ffdf5d79afb33ec62ff10. Its full-kernel write,
  actual classical short-time predictor, and residence limitation
  were read. The existence of fast writing is inherited, not new.
- VSA26 v1,
  challenge_velocity_noise_average_and_actual_self_reset_transport_bound.md,
  blob 00dcd96b05902b1d29efdff39286fe677b237974.
- RSO26 v1,
  challenge_self_reset_information_sign_and_kinetic_copy_geometry.md,
  blob 30a26c3672c65b569434d2a4b8c6d0b2179c816a:
  full natural reset domination and the exact source convention.
- NLA v2, blob a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  fixed-stage actual-law construction and canonical full-tail convention.

The parent requested this quantitative VSA specialization of the write
mechanism. A useful next potential must account for the finite information
stored in microscopic velocity during VFW25 without counting that same
storage a second time as favorable reset dissipation. The fixed-gap,
same-future-field native premises remain available to a stronger argument.
