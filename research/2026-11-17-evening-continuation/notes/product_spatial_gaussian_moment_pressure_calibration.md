# Spatial Gaussian moments: exact pressure identities and the activity obstruction

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **SMC28**, version 1.
Status: complete moment/entropy identities and an exact limitation of a
moment-only spatial occupation argument. No spatial absolute-continuity
or target theorem is claimed.

## 1. Actual martingale input and moment scope

Let \(V_t\) be a square-integrable cadlag martingale in \(\mathbb R^d\),
\[
 X_t=X_0+\int_0^tV_s\,ds,\qquad
 d\langle V_i,V_j\rangle_t=a_{ij,t}\,dt.
\]
The coefficient may be progressively measurable; no Markov assumption
is needed. Assume the moment and decay conditions required for the
identities below, or retain the actual cutoff boundary terms.

This is NOT automatically a finite-moment assertion for the full
stable law in the target. For \(0<\sigma<2\), its unrestricted large
marks have infinite second moment. A bounded-mark approximation, a
true stopping construction, or a bounded velocity observable with its
additional drift must be declared before importing these identities.
An exit replacement is not harmless.

Observe only position with an independent centered Gaussian of
covariance \(hI\), \(h>0\), and write
\[
 P(t,y)=\mathbb E g_h(y-X_t),\quad
 m_i(t,y)=\mathbb E[V_{i,t}g_h(y-X_t)],
\]
\[
 S_{ij}(t,y)=\mathbb E[V_{i,t}V_{j,t}g_h(y-X_t)].
\]
Thus \(P\) is a probability density. Let
\[
 u=m/P,\qquad C=S/P-u\otimes u\ge0.                  \tag{SMC1}
\]
These are the ACTUAL conditional mean and covariance of \(V_t\)
given the noisy position.

## 2. The first two moment equations are exact

Because \(X\) is continuous of finite variation, there is no
quadratic cross term between \(V\) and a smooth function of \(X\).
The martingale identity gives, distributionally and then after
Gaussian smoothing,
\[
 P_t+\operatorname{div}m=0,\qquad
 (m_i)_t+\partial_jS_{ij}=0.                         \tag{SMC2}
\]
In particular
\[
 P_{tt}=\partial_i\partial_jS_{ij}.                  \tag{SMC3}
\]

If third moments exist, define
\(T_{ijk}=\mathbb E[V_iV_jV_k g_h(y-X)]\) and
\(A_{ij}=\mathbb E[a_{ij,t}g_h(y-X)]\). Then
\[
 (S_{ij})_t+\partial_kT_{ijk}=A_{ij}.                \tag{SMC4}
\]
For \(\underline a I\le a_t\le\overline aI\),
\[
 \underline a\,P I\le A\le\overline a\,P I.
\]
The positive finite matrix source is real, but SMC4 contains the
third-moment flux. It is not a closed equation for \(P,m,S\).

At a true stopped process, the bracket density is stopped too.
For example a lower bound becomes
\(A\ge\underline a\,S_x(1_{\{t<\tau\}}\mu_t)I\),
rather than \(\underline a PI\) on the entire continued population.

## 3. Spatial entropy and velocity-pressure energy

Let
\[
 H(t,h)=\int P\log P,\qquad
 K(t,h)=\int |m|^2/P,\qquad
 \overline C(t,h)=\int P\,\operatorname{tr}C.
\]
The Gaussian parameter convention is
\(\partial_hP=\frac12\Delta P\), and the same applies to the
other frozen-time moments. Consequently
\[
 H_h=-\tfrac12\int P|\nabla\log P|^2,\qquad
 K_h=-\int P\|\nabla u\|_{\rm F}^2.                  \tag{SMC5}
\]

The physical first derivative is
\[
 H_t=\int m\cdot\nabla\log P.
\]
Differentiating once more and using SMC2 gives the exact formula
\[
 H_{tt}
 =\int\frac{(\operatorname{div}m)^2}{P}
   +\int S:D^2\log P.                               \tag{SMC6}
\]
No derivative of the rough bracket coefficient appears here.
Gaussian log-semiconvexity,
\(D^2\log P\ge-h^{-1}I\), yields
\[
 H_{tt}\ge-h^{-1}\mathbb E|V_t|^2.                   \tag{SMC7}
\]
This is a curvature bound, not an elliptic density estimate.

An equivalent identity, retaining the conditional pressure, is
\[
 H_{tt}
 =\int P\left[\operatorname{tr}((\nabla u)^2)
                        +C:D^2\log P\right].        \tag{SMC8}
\]
For \(d>1\), the trace of the square is NOT generally the squared
Frobenius norm. The antisymmetric part cannot be discarded.

The mean-velocity energy has
\[
 K_t=2\int P\,C:\nabla u,                            \tag{SMC9}
\]
where the symmetry of \(C\) makes only the symmetric gradient
contribute. Since
\[
 \overline C=\mathbb E|V_t|^2-K,
\]
one obtains
\[
 \overline C_t=\mathbb E\operatorname{tr}a_t
                         -2\int P\,C:\nabla u.       \tag{SMC10}
\]
Combining SMC5 and SMC8 gives the useful exact lower comparison
\[
 H_{tt}-K_h
 =2\int P\|\operatorname{sym}\nabla u\|_{\rm F}^2
       +\int PC:D^2\log P
 \ge-h^{-1}\overline C.                             \tag{SMC11}
\]

If the actual velocity is bounded by a declared \(R\), then
\(\operatorname{tr}C^2\le R^2\operatorname{tr}C\), and Cauchy--Schwarz
gives
\[
 \left|\int PC:\nabla u\right|
 \le R\sqrt{\overline C\,(-K_h)}
 =R\sqrt{\overline C\,\overline C_h}.                 \tag{SMC12}
\]
With a stopped bounded velocity, the source in SMC10 remains its
actual stopped bracket source. An unconditional ellipticity lower
bound after the stop is not introduced.

## 4. The exact posterior covariance cone

Let \(Y=X+\sqrt h\,G\), with \(G\) independent standard Gaussian.
At every output,
\[
 D^2\log P=-h^{-1}I+h^{-2}\operatorname{Cov}(X\mid Y),
\]
\[
 \nabla u=h^{-1}\operatorname{Cov}(V,X\mid Y).
\]
Thus the complete conditional covariance matrix yields
\[
 \begin{pmatrix}
 I+hD^2\log P & \sqrt h\,(\nabla u)^T\\
 \sqrt h\,\nabla u & C
 \end{pmatrix}\ge0.                                 \tag{SMC13}
\]
This relation is a genuine same-observation constraint. It does
not give a positive lower bound on \(C\), nor on an eigenvalue of
the observed spatial density's Hessian. Any use of such a lower
bound needs a new argument.

## 5. Why predictable covariance alone cannot give spatial AC

Fix \(0<\epsilon<1/2\), and let \(V\) be the symmetric compound
Poisson process with Levy measure
\[
 \nu_\epsilon(dw)
 =1_{\{\epsilon<|w|<1\}}|w|^{-d-\sigma}\,dw,
 \qquad X_0=V_0=0.
\]
Its predictable covariance is the constant matrix
\[
 a_\epsilon
 =\int ww^T\nu_\epsilon(dw)
 =c_{d,\sigma}(1-\epsilon^{2-\sigma})I.
\]
It is bounded above and below by fixed positive matrices uniformly
over \(0<\epsilon<1/2\). On every finite strip, all positive integer
moments of the velocity are finite; their bounds can also be taken
uniformly in \(\epsilon\), since the jumps are bounded and their
second-moment integral is uniformly bounded.

Nevertheless, with \(r_\epsilon=\nu_\epsilon(\mathbb R^d)<\infty\),
\[
 \mathbb P(X_t=0,V_t=0)\ge e^{-r_\epsilon t}.         \tag{SMC14}
\]
The event of no jump supplies this mass. Hence the spatial
occupation has a nonzero atom:
\[
 \int_0^T\mathbb P(X_t\in\cdot)\,dt
 \ \ge\ \left(\int_0^T e^{-r_\epsilon t}dt\right)\delta_0.
\]
For every \(\eta>0\), the spatial Gaussian density therefore obeys
\[
 \int P(t,y)^{1+\eta}\,dy
 \ge c_{d,\eta}e^{-(1+\eta)r_\epsilon t}
                          h^{-d\eta/2}.             \tag{SMC15}
\]
The same divergence persists after integrating over any fixed
positive physical-time interval.

This process satisfies all the moment equations above, with a
uniformly positive predictable covariance matrix. It disproves an
AC or uniform fine-floor power bound based ONLY on those equations,
that covariance bound, and finite moment control. It does not
satisfy the target's lower stable bound at the missing small marks,
and is not a counterexample to the target.

As \(\epsilon\downarrow0\), the resting-atom weight disappears.
A valid full-stable argument may exploit that entire small-scale
activity, but must do so quantitatively and in the correct order
relative to \(h\). Replacing all small jumps by their covariance
matrix discards precisely this distinction.

## 6. Remaining executable direction

The spatial route has an exact finite-dimensional moment source
and the posterior cone SMC13, but the third-moment transport flux
and the conditional-pressure term remain. A successful argument
must use full small-jump activity, a declared smooth-velocity birth,
or another genuine native input that excludes SMC14 while retaining
the complete large-tail and receiving ledger.

The current identities alone do not close a spatial occupation
estimate, a binary overlap current, or the exact Holder target.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
