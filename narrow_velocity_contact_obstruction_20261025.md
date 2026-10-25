# A bound on transport at every contact still loses collision information

Version NVC1, 2026-10-25. **Complete auxiliary counterexample candidate,
author checked.** This strengthens the limitation of CTB without changing
the original Holder target. It rules out a geometric maximum estimate
using only the canonical budget J_L and a uniform bound on T u at every
actual causal concave contact. The **full nonlocal contact source**, which
also pays for the velocity collision gap, is unbounded in this example.

Dependencies: CCE1–2 in `causal_concave_envelope_20261025.md`, frozen
`a8e05967a60e1445c4d611c3e30fcb98b4a2068f`, and CLM1–3 in
`causal_legendre_measure_20261025.md`, frozen
`5b702ce666c262b0d5c1540ae499447bf34a2727`. The canonical definitions
are exactly those used in `causal_tent_budget_obstruction_20261025.md`.

## NVC1 — A relative slope bound at every positive concave contact

Suppose Gamma>=0 is concave on[-1,1], u is smooth, Gamma>=u, and
Gamma(v)=u(v)>0 at an interior point. Every supergradient p of Gamma
there must equal u'(v): the supporting affine function lies above the
smooth lower contact and touches it. Nonnegativity gives

    0<=Gamma(y)<=u(v)+p(y-v),    -1<=y<=1.

Taking the boundary point opposite the sign of p yields

\[
 |u'(v)|\le {u(v)\over1-|v|}.                     \tag{NVC1.1}
\]

This uses neither differentiability of Gamma nor a curvature-density
argument. It applies to **every** positive concave contact, including
ones with zero normal-image measure.

## NVC2 — A narrow smooth velocity bump forces all contacts near its tip

Fix T=1/4, eta(t)=4t, and a smooth phi with 0<=phi<=1, phi(0)=1,
and compact support in(-1,1). Let

\[
 \psi(z)=\begin{cases}
 \exp[-z^2/(1-z^2)],&|z|<1,\\0,&|z|\ge1,
 \end{cases}
 \quad \delta_n=1/n,\quad
 u_n(t,x,v)=\eta(t)\phi(nx)\psi(v/\delta_n),
                                                        \tag{NVC2.1}
\]

for n>=4. These obstacles are smooth, nonnegative, bounded by one,
zero initially, and supported in |x|<1/n, |v|<delta_n. Their causal
concave envelopes satisfy0<=Gamma_n<=1 and

    Gamma_n(T,0,0)=1.

They vanish outside |x|<=t+1/n, and hence near the spatial boundary
of[-1,1] throughout[0,T]; their outer velocity boundary values are zero.
The velocity support fits inside any prescribed fixed central radius
once n is sufficiently large.

For |z|<1,

\[
 |(\log\psi)'(z)|={2|z|\over(1-z^2)^2}\ge2|z|.
\]

At every positive concave contact with u_n, its time-position factor is
positive, so NVC1.1 can be divided by u_n. It gives

\[
 {2|v|\over\delta_n^2}
 \le {|(u_n)_v|\over u_n}
 \le {1\over1-|v|}\le {4\over3}.
\]

Therefore

\[
 |v|\le {2\over3}\delta_n^2,
 \qquad |p|=|(u_n)_v|\le4/3.                    \tag{NVC2.2}
\]

The bound is for all positive contacts, not only the p-a.e. contacts
that carry canonical budget. At zero contacts in the interior, u_n
has zero first derivatives by smoothness and nonnegativity.

Consequently, at every actual causal contact,

\[
 0\le T u_n
 \le4+{2\over3}n\delta_n^2\|\phi'\|_\infty
 \le4+{1\over6}\|\phi'\|_\infty=:G_*.
                                                        \tag{NVC2.3}
\]

The lower bound follows from causal monotonicity and contact, by comparing
with the immediately preceding point on the same free characteristic.
The upper bound follows directly from the derivative of NVC2.1 and
NVC2.2. Thus G_* is independent of n and bounds transport at EVERY
actual contact.

## NVC3 — The canonical budget still tends to zero in every finite norm

Let F_n,A_n,J_n be the canonical Legendre objects from CTB1.2/CLM3.
At a.e. point where A_n>0, CLM3 identifies an actual positive obstacle
contact, with

    A_n=T u_n,    p=(u_n)_v.

Equations NVC2.2–3 therefore imply

\[
 0\le J_n(t,x)\le {8\over3}G_*
                             1_{\{|x|<1/n\}}.
                                                        \tag{NVC3.1}
\]

Hence ||J_n||_infinity stays bounded and ||J_n||_(Lq) tends to zero
for every fixed finite q>0, while sup Gamma_n=1 and the all-contact
transport bound G_* is fixed. A height estimate based only on those
quantities is therefore false.

This argument does not require detailed knowledge of the contact set,
nor any claimed smoothness of Gamma_n. The relative slope inequality
forces all possible contacts into the needed velocity region.

## NVC4 — The genuine nonlocal contact cost diverges

Fix any0<sigma<2 and use the same constant kernel

    K(v,v+w)=lambda |w|^(-1-sigma)

for every n. Let L_1 be the unit stable operator with this normalization
but lambda=1. Smoothness and compact support give

\[
 L_1\psi(0)
   =\int_{\mathbb R}(\psi(w)-1)|w|^{-1-\sigma}dw
   =:-c_\psi<0.                                    \tag{NVC4.1}
\]

The integral is finite by quadratic behavior at zero and the integrable
tail. Stable scaling gives

\[
 L_K[\psi(\cdot/\delta_n)](0)
                       =-\lambda c_\psi\delta_n^{-\sigma}.
                                                        \tag{NVC4.2}
\]

At every t>0, the point(t,0,0) is an actual causal contact. Indeed all
finite-tree leaves have time no later than t, eta is nondecreasing, and
the obstacle is at most eta(t), whereas u_n(t,0,0)=eta(t). Thus
Gamma_n(t,0,0)=eta(t).

At the fixed interior time t_*=T/2,

\[
 (T u_n-L_Ku_n)(t_*,0,0)
       =4+\tfrac12\lambda c_\psi n^\sigma
                          \longrightarrow\infty. \tag{NVC4.3}
\]

For each n this source is continuous near the point, so the same growth
is an essential-supremum obstruction, not a choice of values on a null set.
The actual collision deficit at a genuine contact is indispensable.

## Exact surviving obligation

NVC refutes the proposed mixed geometry using a uniform bound only on
T Gamma=T u at all actual contacts. It does **not** refute an estimate
that retains a uniform bound on the full source Tu-L_Ku, or retains the
original nonlocal receiving/contact-gap information separately. Such a
bound is absent here by NVC4.3. The original target's right side includes
the full source norm, so these functions are not a target counterexample.
