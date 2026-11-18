# Time-monotone scalar phases with spatially rough gradients (RSP29)

Write \(\sigma=2s\). A time-monotone scalar phase may have an
arbitrary bounded measurable spatial gradient. The following theorem
extends the physical-coordinate part of
[the stationary grazing argument CSP29](geometry_critical_curved_scalar_phase_holder.md).
The hypotheses are on the form of a solution, with the original full
range of even measurable rows.

## Statement

Assume the original classical solution has, locally on uniformly
sized cylinders around the output region, the representation
\[
                   f(t,x,v)=F(\psi(t,x),v),\qquad |v|<7/8.       \tag{1}
\]
The phase and \(F\) may differ between cylinders. Each chart contains
an interval \((t_-,t_+)\) times a spatial ball about the base point.
Both its spatial radius and the past margin \(t_0-t_-\) at an output
base are bounded below by a fixed positive number. The top \(t_+\)
is strictly later than \(t_0\), with no uniform future margin
required. For close pairs one can use a single chart around the pair
with these properties at either endpoint. Uniform neighborhoods
intersected with the physical time domain have this property.

The phase is jointly Lipschitz with bound \(M\). After a possible
sign change, \(m\le\psi_t\le M\) almost everywhere, for some \(m>0\).
At almost every fixed \(x\), the first-order weak derivative vector
\((\psi_t,\nabla_x\psi)\) has a representative which is
\(C^\kappa\) as a function of **time**, with uniform seminorm \(L\),
where
\[
                    \frac1{1+\sigma}\le\kappa\le1.                 \tag{2}
\]
There is no continuity assumption on these derivatives in space.
Then the Euclidean conclusion in the authoritative problem holds
on this class. Its constant may depend additionally on the uniform
chart sizes and phase bounds. For strict inequality in (2), the
exponent can be chosen only in terms of \(d,\sigma,\lambda,\Lambda\).
At the endpoint it can additionally depend on the chart bounds.

In particular \(\psi(t,x)=t+\phi(x)\) is allowed with any Lipschitz
\(\phi\), including phases with discontinuous spatial derivatives.
More generally \(\psi=a(x)t+b(x)\) is allowed with Lipschitz
\(a,b\) and a uniform positive lower bound for \(a\). The original
exterior values in velocity remain unrestricted.

## 1. Genuine time slices

Apply the velocity cutoff from CSP29 §3, at cost
\(H=\|h\|_\infty+C\|f\|_\infty\) on \(B_{3/4}\). Write \(F\) for
the resulting common function, now defined on all receiving
velocities. The Lipschitz phase extends continuously to \(t_-,t_+\).
Put
\[
                   S(x)=\psi(t_-,x),\qquad \Phi(x)=\psi(t_+,x).
\]
For almost every \(x\), \(t\mapsto\psi(t,x)\) is \(C^1\), has
derivative at least \(m\), and has a \(1/m\)-Lipschitz inverse
\(u_x:(S(x),\Phi(x))\to(t_-,t_+)\). The monotonicity inequality
extends to every spatial point by continuity. For a good slice set
\[
     a_x(y)=\psi_t(u_x(y),x),\qquad
     B_x(y)=\nabla_x\psi(u_x(y),x).
\]
These functions are \(C^\kappa\) in \(y\) with bound \(L m^{-\kappa}\).
On every covered compact subinterval, (1) and the \(C^1\) inverse
give the classical \(F_y\) by composition on one good slice. This
also gives its local velocity regularity from the original classical
solution. The chain rule at physical differentiability points,
the bi-Lipschitz time change and Fubini give, on almost every slice,
\[
 \mathcal M^-F-H
       \ \le\ (a_x(y)+B_x(y)\cdot v)F_y
       \ \le\ \mathcal M^+F+H
             \quad\hbox{for a.e. }(y,v),\quad |v|<3/4.             \tag{3}
\]
The two velocity extremals use the original \(\lambda,\Lambda\).
Their integrands and \(F_y\) do not depend on the chosen good slice.
This derivation uses solely the physical almost-everywhere inequality,
so exceptional representatives of the kernel on a given slice carry
no information. The compact-velocity cutoff supplies the continuity
needed for applying the classical extremal comparison, as in CSP29.

## 2. Uniform scalar margins or an averaged positive stream

Fix the endpoint with the later scalar value \(y_0=\psi(t_0,x_0)\)
of a close output pair, orienting the common phase first. Use the
ball \(B_R(x_0)\) compactly inside the chart for a fixed \(R>0\).
Take a fixed \(d_0>0\) so small that
\[
  4d_0<m(t_0-t_-),\quad 32d_0/R<m/8,\quad
                 L (3d_0/m)^\kappa<m/8.                            \tag{4}
\]
In a family of charts use the uniform lower past margin in (4).
The constant \(d_0\) can be decreased below any previous interior
chart size. There are three cases.

* If \(\Phi(x_0)\ge y_0+d_0\), a positive-volume neighborhood of
  \(x_0\) has both \(\Phi(x)>y_0+d_0/2\) and \(S(x)<y_0-d_0\).
* If \(\Phi(x_0)< y_0+d_0\) and
  \(\sup_{B_R}\Phi\ge y_0+2d_0\), continuity along a spatial
  segment provides an open set where \(y_0+d_0<\Phi(x)<y_0+2d_0\).
  Here \(S(x)\le\Phi(x)-m(t_+-t_-)<y_0-d_0\).
* In the remaining case \(\Phi(x_0)<y_0+d_0\) and
  \(\sup_{B_R}\Phi<y_0+2d_0\). A single slice could have a large
  spatial gradient at every available top, for example at the sides
  of a Lipschitz cusp. We obtain a positive averaged multiplier on
  the entire uniform past interval \([y_0-d_0,y_0]\).

For the first two cases take one good slice from the indicated open
set. If \(|B_x(y_0)|\ge m/4\), it has \(|B_x|\ge m/8\) on a
possibly smaller scalar interval about \(y_0\) with uniform
two-sided margin. Apply the stationary grazing theorem of CSP29
§§1–2 to (3) on this interval. If \(|B_x(y_0)|<m/4\), shrink the
interval so that \(|B_x|<m/2\). In scalar time
\(s(y)=\int_{y_0}^y a_x(z)^{-1}dz\), the coefficient of \(F_s\)
in (3) lies between \(1/2\) and \(3/2\) on \(B_{3/4}\). Apply the
ordinary positive velocity-parabolic estimate used in CSP29.

We give the third case fully. Let \(\Phi_\epsilon\) be a local
spatial mollification with nonnegative smooth probability kernel
\(\rho_\epsilon\) supported on \(B_\epsilon\). Choose
\(\epsilon<R/8\) small, in particular
\(3M\epsilon<\Phi(x_0)-y_0\). This is possible since \(t_0<t_+\).
Maximize
\[
       \Phi_\epsilon(z)-64d_0|z-x_0|^2/R^2
                   \quad\hbox{on }\overline{B_{R/2}(x_0)}.
\]
For small enough \(\epsilon\), the gain over \(\Phi_\epsilon(x_0)\)
from the first term is less than \(3d_0\), whereas the penalty at
\(|z-x_0|\ge R/4\) is at least \(4d_0\). At the interior maximizer
\(z_\epsilon\),
\[
               |\nabla\Phi_\epsilon(z_\epsilon)|\le32d_0/R .
\]
Every \(x\) in the support of the probability
\(P(dx)=\rho_\epsilon(z_\epsilon-x)dx\) has
\(\Phi(x)\ge\Phi(x_0)-3M\epsilon>y_0\): use the maximizing
inequality at \(x_0\), then the Lipschitz difference from the average
at the maximizer. Also \(\Phi(x)<y_0+2d_0\). Hence almost every
such slice supports (3) on the whole \([y_0-d_0,y_0]\), since
\(S(x)\le\Phi(x)-m(t_+-t_-)\).

The spatial derivative of the upper trace is the time-limit of the
spatial derivatives for a.e. \(x\):
\[
                    \nabla\Phi(x)=B_x(\Phi(x)).
\]
Indeed, take good times tending up to \(t_+\). The weak spatial
derivatives of \(\psi(t,\cdot)\) converge locally in \(L^\infty_x\)
to those temporal representatives at the upper endpoint, by their
uniform temporal Hölder bound. Uniform convergence of the functions
identifies their distributional derivative limit with
\(\nabla\Phi\). For \(y_0-d_0\le y\le y_0\) we have
\(0\le t_+-u_x(y)\le 3d_0/m\) on the support. The averaged slice
coefficients therefore satisfy
\[
 \begin{split}
 A(y)&=\int a_x(y)P(dx)\ge m,\\
 |\bar B(y)|&=\left|\int B_x(y)P(dx)\right|
 \le |\nabla\Phi_\epsilon(z_\epsilon)|+L(3d_0/m)^\kappa<m/4.
 \end{split}                                                       \tag{5}
\]
Averaging (3) with the *same* \(P\) at every \(y\) gives its two
inequalities with \(a_x,B_x\) replaced by \(A,\bar B\). In the
scalar time \(s(y)=\int_{y_0}^y A(z)^{-1}dz\), the coefficient of
the time derivative takes values in \([3/4,5/4]\) on \(B_{3/4}\).
Both \(A,\bar B\) are continuous in \(y\) by the uniform slice
moduli. The ordinary extremal theorem applies up to \(s=0\) with
the fixed past length \(d_0/M\). Its constants do not use the
mollification radius or \(\Phi(x_0)-y_0\). In dividing by a positive
bounded multiplier the interval of even rows stays between fixed
multiples of the original ellipticity bounds, with source multiplied
by at most its reciprocal lower bound.

## 3. Pair estimate

In the two-sided grazing case CSP29 gives a power of
\(|v-v'|+|y-y'|^{1/(1+\sigma)}\) on a fixed smaller scalar-velocity
region. In either positive case the ordinary parabolic estimate
gives a power of \(|v-v'|+|y-y'|^{1/\sigma}\) on a fixed smaller
past interval. These estimates compare the chosen endpoint with the
earlier scalar endpoint whenever the physical pair is close enough.
Since \(\psi\) is Lipschitz, they give a Euclidean Hölder bound for
(1). Larger distances are covered by \(\|f\|_\infty\). All cutoffs,
interior radii, and constants can be chosen from the stated data.
The strict/critical exponent dependence is that of the stationary
grazing theorem; both positive cases used fixed numerical
multipliers after their scalar time changes.

The reduction exploits the same scalar function at whole families
of physical points. In particular (5) is an average of actual
simultaneous Pucci inequalities for that one function. The
general solution in the authoritative problem need not admit such
a representation.
