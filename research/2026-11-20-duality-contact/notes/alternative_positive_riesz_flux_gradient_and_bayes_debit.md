# RFG35 — A differentiable positive Riesz flux and a linear ordinary-posterior debit

20 November 2026. Author: /root/duality_alternative.
**New scoped kernel and posterior estimates; independent audit requested.**
The unrestricted target remains open.

The exact positive flux itself is inherited PMF34, blob
`9118ee3414d7ab4a1ebade973c811acc6a8279bc`, and PMP5, blob
`acee395e411e60a62718f520ee30ed6fba4bf6bd`.
PRF, blob `25c02c2cf7231b903ba6a001ce7b90b949aace81`,
already states the fractional-mass obstruction. I read PMF and PRF completely.
The new statement below is the first spatial derivative of PMF's particular
posterior-mean gauge, followed by an ordinary-observer Bayes-risk estimate.
No local kinetic equation is assigned to the Riesz potential.

## R1. PMF gauge and the range

Let \(d\ge1\), \(0<\sigma<2\), and \(d+\sigma>2\). Put
\(a=\sigma/2\), \(\beta=2-\sigma\), so \(0<\beta<d\).
Freeze a measurable even row \(\lambda\le k(w)\le\Lambda\).
Using PMF's Gaussian \(\gamma_q\), set

\[
h_q=P_qk,\qquad
V_q(\xi)=\xi+q\nabla\log h_q(\xi),\qquad
J_q=DV_q,
\]
\[
R_a(q,\xi)=\int_0^\infty(q+\ell)^{-1-a}\gamma_\ell(\xi)\,d\ell.
\]

PMF proves that \(J_q\) has fixed positive upper and lower matrix bounds,
\(V_q\) is a global bi-Lipschitz diffeomorphism, and its oddness gives
\(|V_q(\xi)|\asymp|\xi|\). With \(\xi_q(w)=V_q^{-1}(w)\), its positive
matrix gauge is

\[
P_k(q,w)=R_a(q,\xi_q(w))
 \frac{h_q(\xi_q(w))J_q(\xi_q(w))^2}{\det J_q(\xi_q(w))},
\qquad
N_k(w)=c_a\int_0^\infty P_k(q,w)\,dq.                 \tag{R1}
\]

The inherited identity and comparison are

\[
L_k\phi(v)=\frac12\int N_k(w):D_v^2\phi(v+w)\,dw,
\qquad
c|w|^{\beta-d}I\le N_k(w)\le C|w|^{\beta-d}I.         \tag{R2}
\]

All source or history parameters can remain in \(k\); it is only the
receiving increment \(w\) that is differentiated below.

## R2. A first derivative exists despite the rough original mark row

For every fixed derivative order \(j\), Gaussian differentiation gives
\[
|D^jh_q|\le C_jq^{-j/2},\qquad
|D^j\log h_q|\le C_jq^{-j/2}.
\]
The constants use \(\lambda,\Lambda\). Consequently
\[
|D J_q|\le Cq^{-1/2},\qquad
\left|D_\xi\left(h_qJ_q^2/\det J_q\right)\right|
 \le Cq^{-1/2}.                                    \tag{R3}
\]
The inverse Jacobian \(D_w\xi_q\) is uniformly bounded.

For \(r=|\xi|>0\), the scalar kernel satisfies
\[
|\nabla_\xi R_a(q,\xi)|\le C r^{-1}R_a(q,\xi)
\quad\hbox{uniformly in }q>0.                       \tag{R4}
\]
One direct verification changes variables \(u=r^2/(2\ell)\). The
resulting gamma-type density is proportional to
\[
u^{(d+\sigma)/2-1}e^{-u}(qu+r^2/2)^{-1-a}.
\]
Its last factor is decreasing. Its mean \(u\) is therefore no larger
than that of the underlying gamma law. Since the logarithmic radial
derivative has magnitude \(2E[u]/r\), R4 follows. The monotone-tilt
mean comparison follows by the elementary covariance inequality for
an increasing and a decreasing function.

Use PMF's radial comparison \(R_a(q,\xi_q(w))\asymp R_a(q,w)\), R3,
R4 and the inverse-Jacobian bound. For \(w\ne0\),

\[
|D_wP_k(q,w)|
 \le C\left(|w|^{-1}+q^{-1/2}\right)R_a(q,w).         \tag{R5}
\]

Both terms are integrable in \(q\). The first is PMF's identity
\(\int R_a(q,w)dq=C|w|^{2-d-\sigma}\). For the second, Tonelli gives
\[
\begin{split}
\int_0^\infty q^{-1/2}R_a(q,w)\,dq
&=B(1/2,a+1/2)\int_0^\infty
       \ell^{-a-1/2}\gamma_\ell(w)\,d\ell\\
&=C|w|^{1-d-\sigma}.
\end{split}                                       \tag{R6}
\]
The last integral converges at infinity when \(d+\sigma>1\), which is
already satisfied in the stated flux range.

Uniform domination on every compact set away from zero justifies
differentiation under the \(q\)-integral. Thus

\[
N_k\in C^1(\mathbb R^d\setminus\{0\}),\qquad
|D_wN_k(w)|\le C|w|^{1-d-\sigma}.                    \tag{R7}
\]

No derivative of \(k\) is assumed. A second derivative would introduce
\(q^{-1}\) near zero in this proof and is not asserted.

## R3. Convolution with the stable-tail Student observer

Let
\[
\rho_e(y)=c_{d,\sigma}e^\sigma(e^2+|y|^2)^{-(d+\sigma)/2},
\qquad e>0,
\]
a probability density. Define
\[
G_e(y)=\int |w|^{\beta-d}\rho_e(y-w)\,dw,\qquad
F_{k,e}(y)=\int N_k(w)\rho_e(y-w)\,dw.                 \tag{R8}
\]

The exact flux convention R2 retains its factor \(1/2\); \(F_{k,e}\)
is defined here without absorbing that factor. Standard radial splitting,
which is detailed next, gives

\[
G_e(y)\asymp(e+|y|)^{\beta-d},\qquad
cG_eI\le F_{k,e}\le CG_eI,                            \tag{R9}
\]
\[
|D_yF_{k,e}(y)|+|\nabla G_e(y)|
 \le C(e+|y|)^{\beta-d-1}.                            \tag{R10}
\]

For \(|y|\le2e\), scaling and the finite integral defining \(G_e\)
give R9, while \(|D\rho_e|\le Ce^{-1}\rho_e\) gives R10.
For \(r=|y|>2e\), the region \(|u|\le r/2\) in
\(\int N_k(y-u)\rho_e(u)du\) supplies the lower bound. Splitting the
remaining integral according to whether \(|y-u|\le r/2\) supplies
the upper bound; the latter region costs at most
\(Ce^\sigma r^{\beta-d-\sigma}\), smaller than \(Cr^{\beta-d}\).

For the derivative, choose a smooth cutoff \(\chi(w/r)\), equal to
one for \(|w|\le r/4\) and zero for \(|w|\ge r/2\), and keep the
number \(r\) fixed while differentiating at the point \(y\).
On its support, differentiate \(\rho_e(y-w)\); its derivative is
\(O(e^\sigma r^{-d-\sigma-1})\), and the integral of \(N_k\) costs
\(O(r^\beta)\). On the complement, integration by parts places the
derivative on \(N_k\), using R7. That derivative is bounded by
\(Cr^{\beta-d-1}\), and \(\rho_e\) has mass one. The cutoff derivative
has the same smaller \(e^\sigma r^{\beta-d-\sigma-1}\) bound.
This proves R10 without treating the singular derivative of \(N_k\)
as an absolutely integrable kernel at zero.

Since \(\beta=2-\sigma\), R9--R10 imply the decisive pointwise estimate

\[
\frac{|D F_{k,e}(y)|^2+|\nabla G_e(y)|^2}{G_e(y)}
 \le C(e+|y|)^{-d-\sigma}
 \le C e^{-\sigma}\rho_e(y).                         \tag{R11}
\]

The final \(e^{-\sigma}\) is the negative power of the observation width.
The ordinary probability observer remains \(\rho_e\); it has not been
replaced by the infinite-mass Riesz potential \(G_e\).

## R4. Actual source rows and a linear Bayes-risk square

Let \(\mu\) be any finite positive source/history measure. Write its
velocity as \(v_z\), retain its own even row \(k_z\), and let
\(0\le g(z)\le1\). Time and position may be retained as base variables;
there is no spatial convolution in this assertion.

Define the ordinary posterior and variance numerator
\[
P_e(y)=\int\rho_e(y-v_z)\mu(dz),\quad
p_e(y)=\int g(z)\rho_e(y-v_z)\mu(dz),\quad b_e=p_e/P_e,
\]
\[
\mathcal R_e(y)=\int(g(z)-b_e(y))^2
                         \rho_e(y-v_z)\mu(dz).
\]
Define the positive matrix fluxes and their scalar comparison carrier
\[
\mathsf F_j(y)=\int g(z)^jF_{k_z,e}(y-v_z)\mu(dz),\quad j=0,1,
\qquad
\mathsf G(y)=\int G_e(y-v_z)\mu(dz).
\]

For the actual ordinary divergence combination
\[
J_e=\operatorname{div}_v\mathsf F_1
                         -b_e\operatorname{div}_v\mathsf F_0,  \tag{R12}
\]
the derivative is taken BEFORE division and does not differentiate
\(b_e\). Thus
\[
J_e(y)=\int(g(z)-b_e(y))
                 \operatorname{div}F_{k_z,e}(y-v_z)\mu(dz).
\]
Cauchy--Schwarz with weight \(G_e(y-v_z)\), followed by R11, yields

\[
\frac{|J_e(y)|^2}{\mathsf G(y)}
 \le C e^{-\sigma}\mathcal R_e(y),\qquad
J_e^\top\mathsf F_0^{-1}J_e
 \le C e^{-\sigma}\mathcal R_e(y).                    \tag{R13}
\]

The integrated bound is therefore exactly linear in the ordinary
observer Bayes risk. It has no infinite noise second moment and no
sublinear power of that risk. Zero-mass fibers use the zero convention.
For nonzero mass, positivity makes the denominators positive.

The same calculation without the centered label gives
\[
\frac{|\operatorname{div}\mathsf F_0|^2}{\mathsf G}
 \le C e^{-\sigma}P_e.
\]
Similarly the bounded matrix
\(\mathsf A=\mathsf F_0/\mathsf G\) satisfies
\[
\mathsf G\,|D\mathsf A|^2\le C e^{-\sigma}P_e.         \tag{R14}
\]
The right side is integrable despite the infinite total mass of
\(\mathsf G\).

## R5. What this pays in a real color current

For two immutable actual populations with their original rows, the
full stable collision after velocity observation is exactly
\[
\partial_tP_i\big|_{\rm collision}
 =\frac12\operatorname{div}_v\operatorname{div}_v\mathsf F^{(i)}.
\]
Here \(\mathsf F^{(i)}\) is the individual color-i flux; set
\(\mathsf F_0=\mathsf F^{(0)}+\mathsf F^{(1)}\) and
\(\mathsf F_1=\mathsf F^{(1)}\) to match R12.
For their Brier overlap and ordinary posterior \(b=P_1/(P_0+P_1)\),
one integration by parts gives the collision contribution
\[
\int\nabla_v b\cdot
      (\operatorname{div}\mathsf F_1
                   -b\operatorname{div}\mathsf F_0)\,dy,       \tag{R15}
\]
where \(\mathsf F_0\) in R15 denotes the TOTAL flux, consistently with
R12, and \(\mathsf F_1\) the color-one flux. This notation is distinct
from labeling an individual color-zero flux.

If a separate genuine positive term pays
\(\int\mathsf G|\nabla_vb|^2\), then R13 and Young's inequality bound
the absolute R15 by
\[
\varepsilon\int\mathsf G|\nabla_vb|^2
 +C\varepsilon^{-1}e^{-\sigma}\int\mathcal R_e.        \tag{R16}
\]
Such a positive term is not supplied merely by R13. In particular,
rewriting \(J_e\) as a coefficient divergence does not manufacture an
additional positive Fisher term.

A full phase Student observer changes the conditional velocity tail.
At fixed transverse coordinate it need not satisfy R11 with that SAME
ordinary full phase density. A product observer preserves the velocity
estimate but leaves its true mixed transport/Stein current. The
fractional-mass equation also remains
\(D\mu=\frac12\operatorname{div}_v^2(A I_\beta^v\mu)\).
These distinctions prevent a silent application of a local Aleksandrov
theorem to the potential.

The new usable statement is R7 and its linear-risk consequence R13
on one original source law. The next concrete task is a positive
kinetic observation/current whose Fisher carrier matches \(\mathsf G\),
or a source-paid way to control its remaining mixed transport term.

