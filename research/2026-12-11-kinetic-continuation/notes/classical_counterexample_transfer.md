# A test for a classical counterexample using two auxiliary laws

**CLB39, version 1. Conditional reduction.** This note proves the full
transfer from the conditions below to failure of the exact target.
It does not establish the existence of laws satisfying them. In
particular, singular laws by themselves do not suffice.

## Hypotheses

Fix $d$, $0<\sigma=2s<1$ and $0<\lambda<\Lambda<\infty$ once for
the sequence. Write $J(dw)=|w|^{-d-\sigma}dw$ and
$c_\lambda=\lambda|\mathbb S^{d-1}|/\sigma$. Assume $c_\lambda<1/8$.
For each $n$ and $i=0,1$ let $Z^i=(X^i,V^i)$ be two auxiliary
kinetic laws on $[0,1]$ with $X_t=X_0+\int_0^t V_s ds$, $V_0=0$,
$X^0_0=0$, $X^1_0=\delta_n e_1$, $0<\delta_n\to0$. Velocity is
the sum of its jumps, with predictable compensator
$$
       [\lambda 1_{\{|w|\le1\}}+a^i_t(w)]J(dw)\,dt.         \tag{1}
$$
The excess multipliers may depend on the full past. They are even
in $w$, lie in $[0,\Lambda-\lambda]$, and have support on a common
finite annulus $A_n=\{r_n\le|w|\le R_n\}$ with $r_n>0$,
$R_n<\infty$. Their integrated rates are at most $M_n$ at each time.
A small integrable neighborhood of zero in an extra row can instead
be deleted with error charged to its expected total deleted rate
before applying the argument below. No regularity of the auxiliary laws'
marginals is assumed. Assume:

1. There exist $0<t_n<1$ with
$\Pr_i(\sup_{0\le t\le t_n}|X^i_t-X^i_0|\ge\delta_n/3)=o(1)$.
2. There is a common Borel decoder $D_n(t,x,v)\in\{0,1\}$ with
$$
 M_n\int_{t_n}^1 \Pr_i(D_n(t,Z^i_t)\ne i)\,dt=o(1),
 \qquad \Pr_i(D_n(1,Z^i_1)\ne i)=o(1).                       \tag{2}
$$
It suffices to impose these hypotheses in expectation over an
environment fixed before running the laws. By summing the nonnegative
errors one may choose one environment per $n$, common to both laws.
The predictable compensator bounds must hold conditional on that
environment.

## A common row by measure projection

Stop each auxiliary law at the first displacement in condition 1
through $t_n$, setting $T_i=1$ if there is no such hit. A stopped
path need not be continued for the following calculation, but all
probability bounds in (2) refer to the original auxiliary laws.
For $t\le t_n$ replace $D_n$ by the closer initial position, ties
chosen measurably. This makes the early decoding error exactly zero
on $t<T_i$, with no factor $M_n$ on the probability of a hit.

Write $\mu_i(dt,dz)=\mathbb E_i[1_{t<T_i}\delta_{Z^i_{t-}}(dz)]dt$.
On the finite space-time-mark measure $\mu_i J|_{A_n}$ form the
Radon--Nikodym density $\bar a_i(t,z,w)$ of the expected pre-state
measure weighted by $a^i_t(w)$. Take an even representative in
$[0,\Lambda-\lambda]$, setting the whole row to zero wherever
$\int\bar a_i J>M_n$, and extending by zero off $A_n$.
These operations preserve the identity by (1), conditional
integration and the pointwise rate bound. Define
$a(t,z,w)=\bar a_{D_n(t,z)}(t,z,w)$. Then for each $i$
$$
        \int |a-\bar a_i|\,d\mu_i\,dJ
             \le 2M_n\int_{t_n}^1\Pr_i(D_n(t,Z^i_t)\ne i)dt=o(1).    \tag{3}
$$
The integration over the mark in this notation concerns the
finite annulus. At ordinary times left and right states agree almost
everywhere, by Fubini.

Approximate $a$ in $L^1((\mu_0+\mu_1)J|_{A_n})$ by a smooth
function $a_n^*$ compactly supported in $(t,z,w)$, even in the
mark, supported inside the annulus and taking values between zero
and $\Lambda-\lambda$, to error at most $1/n$. To see this, cut
away thin boundary layers of the annulus (the mark law has no mass
on those spheres), restrict the base to a large compact, approximate
bounded simple functions by continuous functions using inner/outer
regularity, clip to the interval, then mollify and symmetrize.
We work on the full time line for this approximation. Derivative
bounds are only needed separately for each fixed $n$. No supremum
bound on derivatives uniform in $n$ is used. Similarly choose a
smooth compactly supported terminal $g_n(z)\in[0,1]$ with
$\mathbb E_i|g_n(Z^i_1)-D_n(1,Z^i_1)|\le1/n$ for both terminal
laws. Here and in (3) approximation is on the original measures.
We do not assert a total variation approximation of any new processes.

## Classical solution of the smoothed problem

Use the full multiplier $\lambda+a_n^*$ on **all** marks and set
$L_s$ equal to the corresponding velocity generator. There is a
bounded classical whole-space solution
$$
 \partial_s U+v\cdot\nabla_x U+L_s U=0,\qquad U(1)=g_n,
 \qquad 0\le U\le1.                                           \tag{4}
$$
For completeness, set $Y=(x-sv,v)$ and
$G(s,y,v)=U(s,y+sv,v)$. The mark direction becomes
$D_s w=(-sw,w)$. The additive background in these coordinates has
propagator $P_{s,t}$ given by convolution by the sum of $D_l w$
over the Poisson background on $(s,t]$. This is defined by absolute
summability for small marks since $\sigma<1$, and finitely many
large marks. The propagator contracts each bounded uniformly
continuous spatial $C^m$ norm, and is strongly continuous there
by uniform continuity and stochastic continuity. Its generator
$A_s$ in the new coordinates has norm from that $C^{m+1}$ space
to $C^m$ bounded by a constant depending on the fixed parameters,
by the integrable first-order increment at zero. It is continuous
in $s$ on each fixed such input by dominated convergence. The
backward derivative of $P_{s,t}$ is $-A_s P_{s,t}$ on these inputs:
apply the finite variation jump formula on the short left interval,
use independent increments, and pass to the limit by these bounds.

The remaining transformed operator $B_s$ uses the finite extra row
$a_n^*(s,y+sv,v,w)$. It is bounded on each of the same $C^m$
spaces and continuous in $s$ there on each fixed input by compact
support and smoothness. Solve
$$
 G(s)=P_{s,1}G(1)+\int_s^1 P_{s,t}B_t G(t)\,dt,\quad
 G(1,y,v)=g_n(y+v,v)
$$
by successive substitution. In each spatial norm the $j$th iterate
term is bounded by $\|G(1)\|_{C^m}\sup_t\|B_t\|_{C^m\to C^m}^j/j!$.
Differentiate using the next spatial norm to obtain
$\partial_sG=-(A_s+B_s)G$ continuously. Transforming back gives
(4) pointwise. Construct the actual process for this row by
finite-rate thinning on top of the full stable background. Applying
the jump formula along it and taking expectations gives the
representation by its terminal payoff and hence $0\le U\le1$.
Equivalently apply the formula in the transformed coordinates where
all needed derivatives are bounded. No finite first moment of
the large background jumps is assumed.

## Comparison and exact quantifiers

Apply the stopped jump formula for this same $U$ to (1).
Subtract (4). Projection to $\bar a_i$ is legitimate since
the increment of $U$ is a deterministic bounded function of the
pre-state, time and mark. The integrated extra-row error is $o(1)$
by (3) and smoothing. The omitted large background marks cost at
most $c_\lambda$ over the unit interval because each increment is
at most one in absolute value. Thus
$$
 |U(0,Z_0^i)-\mathbb E_i U(T_i,Z_{T_i}^i)|
      \le c_\lambda+o(1),\qquad
 |U(0,Z_0^i)-i|\le c_\lambda+o(1).
$$
The second estimate uses the small **probability** of an early
stop, (2) and the terminal approximation. The stopping event is
paid only once and need not have probability $o(1/M_n)$.

Finally $f_n(t,x,v)=U(1-t,-x,v)$ solves exactly the equation in
the target with $h=0$ and
$$
 K_n(t,x,v,v+w)=[\lambda+a_n^*(1-t,-x,v,w)]|w|^{-d-\sigma}.
$$
Define the diagonal arbitrarily nonnegatively. The equation holds
classically even at the top face by the one-sided derivative.
The principal value is absolutely convergent, the true velocity
exterior is retained, and the restrictions to $D$ have norm at
most one. At $t=1$ the two interior phase values differ by at
least $1-2c_\lambda-o(1)$. By continuity from below, for each
large $n$ a time strictly between $1/2$ and $1$ still gives gap
at least $1/2$. Hence for every $\alpha>0$ the Euclidean seminorm
is at least $\delta_n^{-\alpha}/2$ for all sufficiently large
$n$, at the **same fixed tuple**. This is the full negation of
the target under the hypotheses of this reduction.

The unresolved obligation for use of this note is an actual sequence
satisfying (1)--(2), with constants fixed before taking $n$ large.
A static collection of concentrated measures, or a decoder with
unweighted error merely $o(1)$ on the late interval, does not meet it.
