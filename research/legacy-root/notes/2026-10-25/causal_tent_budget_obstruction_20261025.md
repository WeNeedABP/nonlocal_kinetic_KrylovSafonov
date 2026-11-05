# Rounded tents defeat every finite-norm canonical envelope budget

Version CTB1, 2026-10-25. **Complete auxiliary counterexample candidate,
author checked; separate whole review requested.** This refutes a proposed
geometric maximum estimate for the canonical Legendre budget of the causal
velocity-concave envelope. It does **not** refute the original Holder estimate.
The constructed obstacles do not satisfy the original PDE throughout the
cylinder with a uniformly bounded source.

Dependencies inspected in full:

* CCE1–2, `causal_concave_envelope_20261025.md`, frozen
  `a8e05967a60e1445c4d611c3e30fcb98b4a2068f`;
* CLM1–3, `causal_legendre_measure_20261025.md`, frozen
  `5b702ce666c262b0d5c1540ae499447bf34a2727`.

The use of their nonsmooth canonical interface is explicit below. In
particular, no ordinary a.e. Hessian product is substituted for singular
curvature of the envelope.

## CTB1 — Exact statement

Work in d=1, outer velocity radius R=1, and time interval[0,T] with
T=1/4. Fix any a in(0,1/8). There are smooth nonnegative obstacles u_n,
zero initially and supported in

    |x|<1/n,       |v|<2a,

whose least causal velocity-concave envelopes Gamma_n satisfy

\[
 0\le\Gamma_n\le1,\qquad
 \sup\Gamma_n\longrightarrow1,                  \tag{CTB1.1}
\]

and whose **canonical** budgets

\[
 F_n(t,x,p)=\max_{|v|\le1}\{\Gamma_n(t,x,v)-pv\},
 \qquad A_n=(F_n)_t-(F_n)_p(F_n)_x,
 \qquad J_n(t,x)=\int_{\mathbb R}A_n(t,x,p)\,dp
                                                        \tag{CTB1.2}
\]

obey

\[
 0\le J_n(t,x)\le C_a\,1_{\{|x|<1/n\}}
          \quad\hbox{for almost every }(t,x).     \tag{CTB1.3}
\]

Consequently, for every fixed0<q<infinity,

\[
 \|J_n\|_{L^q((0,T)\times\mathbb R)}
          \le C_a(2T/n)^{1/q}\longrightarrow0,
 \qquad \sup_n\|J_n\|_\infty<\infty.             \tag{CTB1.4}
\]

This excludes every geometric height estimate whose right side tends to
zero with one of these finite norms while the budget's essential supremum
stays bounded. In particular adding a fixed power of ||J_n||_infinity
does not repair such an estimate. The parameter a can be chosen arbitrarily
small once and for all. Thus a restriction that the obstacle be supported
in a small fixed central velocity ball does not prevent the obstruction.

## CTB2 — A smooth tent with negative curvature only at its tip

Choose a nonnegative even smooth probability density rho supported in(-1,1).
Let

\[
 \psi_0(v)=(1-|v|/a)_+,
 \qquad \delta_n={a\over16n^2},
 \qquad \psi_n=\rho_{\delta_n}*\psi_0.
                                                        \tag{CTB2.1}
\]

Then psi_n is smooth, nonnegative, bounded by one, supported in
[-a-delta_n,a+delta_n], and globally Lipschitz with constant1/a. Moreover

\[
 \psi_n(0)=1-{\delta_n\over a}\int|z|\rho(z)\,dz
                      \ge1-{1\over16n^2}.        \tag{CTB2.2}
\]

The distributional second derivative of the unsmoothed tent is

    psi_0''=-(2/a)delta_0+(1/a)delta_a+(1/a)delta_(-a).

Convolution therefore gives the exact smooth formula

\[
 \psi_n''(v)=-{2\over a}\rho_{\delta_n}(v)
       +{1\over a}\rho_{\delta_n}(v-a)
       +{1\over a}\rho_{\delta_n}(v+a).           \tag{CTB2.3}
\]

The three supports are disjoint. In particular,

\[
 \psi_n''(v)<0\quad\Longrightarrow\quad|v|<\delta_n,
 \qquad \psi_n''(v)\ge0\quad(|v|\ge\delta_n).
                                                        \tag{CTB2.4}
\]

Away from the rounded tip and the two rounded outer corners, psi_n is
affine. The outer corners have nonnegative curvature. This distinction
is the mechanism of the example.

Choose a fixed smooth phi with 0<=phi<=1, phi(0)=1, and support in(-1,1).
For example the even bump in CEB1 can be used. Set eta(t)=t/T=4t and

\[
 u_n(t,x,v)=\eta(t)\phi(nx)\psi_n(v).             \tag{CTB2.5}
\]

This obstacle meets the CCE/CLM assumptions. By the finite-tree definition,
u_n<=Gamma_n<=1, and the envelope vanishes for |x|>1/n+t. Hence, for n>=4,
it also vanishes near the spatial boundary of(-1,1) throughout[0,T]. Its
initial and outer velocity boundary values are zero. At(T,0,0),

    Gamma_n>=u_n=psi_n(0)>=1-1/(16n^2),

proving CTB1.1.

## CTB3 — The positive canonical budget sees only the rounded tip

CLM2 supplies joint local semiconvexity of F_n and hence Alexandrov
differentiability almost everywhere. Its semiconvexity constant may depend
on n; no uniform bound is claimed or needed. CLM2–3 imply A_n>=0 a.e.
and identify every positive-A_n Alexandrov point with an interior actual
contact v_* of Gamma_n with u_n.

A useful strict consequence of the CLM proof is that such a contact has

\[
 (u_n)_{vv}(t,x,v_*)<0.                            \tag{CTB3.1}
\]

Indeed the partial Legendre transform of the strict quadratic upper test
P for F_n is a smooth upper test varphi for Gamma_n, touching at v_*, with
varphi_vv=-(P_pp)^(-1)<0. Since u_n<=Gamma_n<=varphi and equality holds at
that point, the ordinary second derivative test gives

    (u_n)_vv<=varphi_vv<0.

This uses the canonical Alexandrov/Legendre interface itself, not an
unjustified smooth-envelope approximation. By CTB2.4 and u_n>0 at the
contact, CTB3.1 forces

\[
 |v_*|<\delta_n,
 \qquad |x|<1/n.                                  \tag{CTB3.2}
\]

The same upper test touches u_n in all its variables, so CLM3 gives

\[
 p=(u_n)_v(t,x,v_*),\qquad
 A_n=T u_n(t,x,v_*).                               \tag{CTB3.3}
\]

Since |psi_n'|<=1/a,

    |p|<=1/a.

Using the tip restriction and the explicit transport derivative,

\[
 \begin{split}
 0<A_n
 &=4\phi(nx)\psi_n(v_*)
      +\eta(t)n v_*\phi'(nx)\psi_n(v_*)\\
 &\le4+n\delta_n\|\phi'\|_\infty
 \le4+(a/16)\|\phi'\|_\infty=:C_*.
 \end{split}                                          \tag{CTB3.4}
\]

At every other a.e. point the nonnegative integrand A_n is zero.
Fubini and integration over the only possible positive slope range give

\[
 J_n(t,x)\le(2/a)C_*\,1_{\{|x|<1/n\}},
\]

which proves CTB1.3 and CTB1.4.

Equivalently, the affine tent branches have only finitely many slope
values on each(t,x) fiber and thus zero Lebesgue p-image; convex outer
roundings cannot be concave upper contacts. The strict-upper-test argument
above handles both observations at once and also accounts for possible
singular curvature of the envelope at noncontact points through CLM3.

## CTB4 — Relation to the actual nonlocal collision operator

The geometric obstruction CTB1–3 does not depend on sigma. For the extra
range0<sigma<1, its rounded tips also have a uniformly bounded full stable
collision integral. For any target-admissible kernel,

\[
 |L_K\psi_n(v)|
 \le\Lambda\int_{\mathbb R}
      \min(|w|/a,2)|w|^{-1-\sigma}\,dw
 \le C_{\sigma}\Lambda a^{-\sigma},             \tag{CTB4.1}
\]

uniformly in n and v. The first-difference integral is absolutely
convergent here because sigma<1. Multiplication by eta(t)phi(nx) gives
the same uniform bound for L_Ku_n. Thus even the nonlocal contact-source
quantity Tu_n-L_Ku_n stays bounded at the p-a.e. contacts carrying
positive canonical budget.

If desired, choose a so small that2a is less than the fixed central
radius in CLM4/CNC; the entire construction still works. However **the
full source hypothesis of CLM4 is not satisfied uniformly throughout
the cylinder**. At a fixed incoming velocity, for example v=-a/2, psi_n
is an affine positive branch for large n. At a point z in(0,1) where
phi'(z)<0, with x=z/n and t>=T/2,

    T u_n(t,z/n,-a/2)>=c_a n,

while CTB4.1 stays bounded. Hence the actual source
h_n=Tu_n-L_Ku_n grows at least linearly in n at those points. For
sigma>=1 this uniform collision bound is not asserted, and the rounded
tip collision generally grows as its width tends to zero.

This is why the example does not refute the original Holder estimate.
It refutes only the claim that the canonical projected budget J_L alone,
in any finite Lq norm even with a bounded essential supremum, controls
the height of a general least causal concave envelope.

## Consequence for the research route

The implication “nonlocal source controls J_L” may remain correct in its
stated full-PDE scope. What fails is the proposed geometric next step
that uses only J_L and causal velocity concavity. A successful replacement
must retain information from velocities discarded by the normal map, or
some other additional PDE structure. Merely increasing the integrability
exponent of J_L cannot repair this route.

In particular a **mixed estimate retaining a bound G on T Gamma at EVERY
genuine obstacle contact**, including contacts on affine velocity branches,
is a different premise and is not refuted here. CTB3.4 only bounds the
p-a.e. contacts with positive A_n. It neither supplies a uniform all-contact
G nor discards the potentially large transport values on affine branches.
The full original source inequality supplies information at those contacts
that J_L forgets. A route retaining that information remains open.
