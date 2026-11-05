# A bounded full source at every causal concave contact is still insufficient

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Complete auxiliary counterexample candidate; author checked, separate
review requested.** This strengthens CTB1--CTB4 in
`causal_tent_budget_obstruction_20261025.md`, frozen
`9cfefc25be91f20a54bccf1511f7ac46e81d2482`. The relative-slope exclusion
below was independently recognized by this author and
`/root/backward_coupling` during coordination; that worker had already
isolated the general contact slope bound in NVC1.

The conclusion concerns a proposed ABP estimate using the source only
at contacts of the causal velocity-concave majorant. It does **not**
refute the original Holder estimate, whose PDE/source bound is imposed
throughout the cylinder. Off-contact transport derivatives in this
construction are unbounded as n tends to infinity.

## CTC1 — A relative slope bound at every positive concave contact

Let Gamma be a nonnegative concave function on [-1,1]. Let u be smooth
near an interior point v, with u<=Gamma and u(v)=Gamma(v)>0. Then
Gamma has the unique supergradient u'(v) at this point. Indeed the
supporting upper line of Gamma and the smooth lower contact u have
the same first derivative, by testing increments of both signs.

Evaluating that upper supporting line at the two velocity endpoints,
and using Gamma(1),Gamma(-1)>=0, gives

\[
 -{u(v)\over1-v}\le u'(v)\le {u(v)\over1+v},
 \qquad
 {|u'(v)|\over u(v)}\le {1\over1-|v|}.
 \tag{CTC1.1}
\]

Zero endpoint values are not required for this inequality; nonnegativity
suffices. Also a smooth lower contact with a concave function satisfies
u''(v)<=0, by the centered second-difference comparison.

## CTC2 — Every positive contact of the rounded narrow tent lies at its tip

Use CTB's parameters R=1, T=1/4 and any fixed 0<a<1/8. Choose the even
smooth mollifier rho to be strictly positive on (-1,1), zero outside
[-1,1], and have unit integral. This is a permitted particular choice
in CTB. Define

\[
 \psi_0(v)=(1-|v|/a)_+,\qquad
 \delta_n={a\over16n^2},\qquad
 \psi_n=\rho_{\delta_n}*\psi_0,
 \qquad u_n(t,x,v)=4t\,\phi(nx)\psi_n(v),
 \tag{CTC2.1}
\]

where phi is CTB's fixed smooth nonnegative spatial bump, with phi(0)=1
and nonzero only on (-1,1). Let Gamma_n be its least causal
velocity-concave majorant on [-1,1]. CTB/CCE give existence,
0<=Gamma_n<=1, the zero initial and velocity boundary values, compact
spatial support, and sup Gamma_n->1.

Fix any positive contact Gamma_n(t,x,v)=u_n(t,x,v)>0. On either affine
branch delta_n<|v|<a-delta_n, evenness and unit mass of the mollifier
give exactly

    psi_n(v)=1-|v|/a,     |psi_n'(v)|=1/a.

Consequently

\[
 {|(u_n)_v|\over u_n}={1\over a-|v|}
                         >{1\over1-|v|},
 \tag{CTC2.2}
\]

contradicting CTC1.1. Thus no positive affine-branch point can be a
contact, regardless of t,x or the causal property.

On the two open outer rounding intervals
|v-a|<delta_n and |v+a|<delta_n, the exact formula

    psi_n''=-(2/a)rho_delta(v)
              +(1/a)rho_delta(v-a)+(1/a)rho_delta(v+a)

is strictly positive. Such a point cannot be a lower contact with a
concave function. At the inner endpoints of those intervals the
affine value and derivative still satisfy CTC2.2; at the outer
endpoints psi_n=0. Outside the tent support u_n=0. These cases exhaust
all velocities except the rounded tip. Hence EVERY positive contact
satisfies

\[
 |v|\le\delta_n,\qquad |x|<1/n.                  \tag{CTC2.3}
\]

This conclusion does not discard p-null contacts or assume Alexandrov
differentiability of the envelope. It follows directly from concavity,
nonnegativity, and smoothness of the obstacle.

## CTC3 — Uniform transport and full nonlocal source on the whole contact set

At the contacts in CTC2.3,

\[
 |T u_n|
 \le4+n\delta_n\|\phi'\|_\infty
 \le4+(a/16)\|\phi'\|_\infty=:C_*.
 \tag{CTC3.1}
\]

At an interior contact where u_n=0, all first derivatives of the
nonnegative smooth obstacle vanish, so T u_n=0. In particular the
transport source is uniformly bounded at EVERY genuine contact, not
only at the contacts carrying the canonical Legendre budget.

Now fix 0<sigma<1 and any target-admissible increment-even kernel K,
with bounds lambda,Lambda at the equation bases. The uniform global
velocity Lipschitz constant 1/a and amplitude bound on psi_n imply

\[
 |L_K\psi_n(v)|
 \le\Lambda\int_{\mathbb R}\min(|w|/a,2)|w|^{-1-\sigma}dw
 \le C_\sigma\Lambda a^{-\sigma}.                \tag{CTC3.2}
\]

This first-difference integral is absolutely convergent because sigma<1.
There is no limit exchange, smoothness assumption on K, or hidden
microscopic cutoff. Multiplication by 4t phi(nx), which is independent
of receiving velocity, gives the same bound for L_K u_n.

Thus there is C=C(a,sigma,Lambda,phi), independent of n, such that at
EVERY positive contact,

    T u_n-L_Ku_n <= C 1_(|x|<1/n).

At a zero contact, u_n(v)=0 is a global receiving-velocity minimum,
so L_Ku_n(v)>=0 and the same inequality holds. Therefore, with

\[
 g_n(t,x)=C\mathbf1_{\{|x|<1/n\}},
 \tag{CTC3.3}
\]

one has the complete all-contact source inequality

\[
 T u_n(t,x,v)-L_Ku_n(t,x,v)\le g_n(t,x)
 \quad\text{at every actual obstacle contact in }(0,T]\times\mathbb R\times(-1,1),
 \tag{CTC3.4}
\]

while

\[
 \sup\Gamma_n\longrightarrow1,
 \qquad \sup_n\|g_n\|_\infty\le C,
 \qquad \|g_n\|_{L^p((0,T)\times\mathbb R)}
       \le C(2T/n)^{1/p}\longrightarrow0
 \quad(0<p<\infty).                               \tag{CTC3.5}
\]

The same conclusion holds with the nonlocal maximal extremal operator
in place of L_K, since the uniform bound applies to every permitted
kernel. A prescribed small central obstacle-support requirement is
respected by first choosing a small enough fixed a.

## CTC4 — Exact negative conclusion and surviving target

Equations CTC3.4--5 refute any proposed geometric ABP/height estimate for
the causal velocity-concave envelope whose right side tends to zero with
a finite L^p norm of a projected source imposed only at its genuine
obstacle contacts, even if the source's essential supremum is uniformly
bounded. This includes a mixed all-contact transport/source-supremum
repair of the canonical-budget estimate in the stated sigma<1 regime.

For all sigma in (0,2), CTC2--3 still give the bounded all-contact
transport quantity. The uniform nonlocal source bound CTC3.2 is asserted
only for sigma<1. Nothing here supplies it at or above one.

The full-cylinder source is large. At a fixed incoming velocity v=-a/2,
the obstacle lies on an affine tent branch for all large n. Choose a
fixed z in (0,1) with phi'(z)<0. At x=z/n and t>=T/2,

    T u_n >= c_a n,

whereas L_Ku_n remains bounded by CTC3.2 when sigma<1. These points are
not contacts, by CTC2.2. The same lower bound holds on a positive-volume
neighborhood, so the full essential source norm diverges. The original
PDE hypothesis therefore fails uniformly, and the construction gives
no counterexample to the target Holder estimate.

The geometric route would have to retain information away from these
concave contacts or use an envelope whose contact geometry does not
discard the steep affine velocity branches. Merely restoring the
source at every contact of this same envelope does not suffice below
sigma=1.
