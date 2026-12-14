# A common space of signed measures for all orders

Use O = `research/2026-12-13-characterization/proof/overlap.tex`, §§1–2,
for the same kinetic estimate, observation and rule conventions. Write
$b=2s$, $J_b(dw)=|w|^{-d-b}dw$, $T=\partial_t+v\cdot\nabla_x$,
$z=(x,v)$ and
$$
 D_w\phi(t,z)=\tfrac12[\phi(t,x,v+w)+\phi(t,x,v-w)-2\phi(t,z)],
 \qquad L_b\phi=\int D_w\phi\,J_b(dw).
$$
Fix $0<\lambda\le\Lambda$ and $K=\{r\le |w|\le R\}$ with
$0<r<R<\infty$. Let $A_{b,K}$ be the infimum of the observation
overlap in O over all Borel even common rules with multipliers in
$[\lambda,\Lambda]$ equal to $\lambda$ off $K$.
The two initial laws have signed difference
$\delta=\delta_{(0,0)}-\delta_{(e_1,0)}$. Observation means $(U,X_U)$
with $U$ independent uniform on $[1,2]$. Hence by O the full-order
parameter is bad exactly when $A_{b,K_n}\downarrow0$ for
$K_n=\{1/n\le|w|\le n\}$, $n\ge2$.

The first two sections give exact tests. In particular one can hold
the optimization domains fixed across orders with all parameter
dependence confined to ordinary integrals against $J_b$. The last
section gives a limitation of independent clocks even when one rebuilds
the position by continuous transport. None of these arguments yet
establishes quasiconvexity of the critical ratio.

## 1. An exact defect for arbitrary signed measures

Write $G$ for smooth compactly supported $g(t,x)$ in
$(1,2)\times\mathbb R^d$ with $0\le g\le1$, extended by zero.
Write $\mathcal H$ for real terminal-zero functions $0\le\phi\le1$
on $[0,2]\times\mathbb R^{2d}$ of class $C^1$ with continuous second
velocity derivatives, such that $T\phi$, $\nabla_v\phi$ and
$\nabla^2_v\phi$ are bounded. Use one-sided derivatives at the
endpoints. For any finite signed Borel measure $\mu$ on this space put
$h=d\mu/d|\mu|$, taking signs arbitrarily off the support measure.
Define
$$
\begin{split}
 E_{b,K}(\mu)=\sup_{\phi\in\mathcal H}
 \bigg\{&-\delta\phi(0)-\mu(T\phi+\lambda L_b\phi)\\
       &-(\Lambda-\lambda)\iint_K(hD_w\phi)_+\,J_b(dw)d|\mu|\bigg\}.
\end{split}
$$
Here and below $\mu g$ evaluates $g$ independently of $v$.
The value of $E$ belongs to $[0,+\infty]$ since $\phi=0$ is allowed.

**Proposition 1.**
$$
 1-A_{b,K}=\sup_{\mu}\sup_{g\in G}\big(\mu g-E_{b,K}(\mu)\big),             \tag{1}
$$
where $\mu$ runs over all finite signed measures. One may restrict
to $\|\mu\|_{\rm var}\le4$, or to $|\mu|\le m$ for any finite $m$
dominating the variations of all true signed phase occupations.
A measure need satisfy no positivity, initial, marginal or evolution
constraint in (1). A large defect is simply subtracted.

**Proof.** For an annular common rule $k$ write
$L_{b,k}\phi=\int k D_w\phi\,J_b(dw)$. The true signed occupation
$\mu_k$ is the difference of the two phase laws integrated in
time. The jump formula of O §2 gives
$-\delta\phi(0)=\mu_k(T\phi+L_{b,k}\phi)$.
Localization and boundedness of the indicated derivatives and
transport term justify the formula for $\mathcal H$. At each
sender the supremum over even rows is the integrated positive part
in $E$, so $E_{b,K}(\mu_k)=0$. Taking the supremum over $g$
gives one minus the overlap for this rule, by regularity of finite
Borel measures and the absence of observation mass at the end times.
Also $\|\mu_k\|_{\rm var}\le4$.

Conversely fix $\mu$ with finite $E$. There is one Borel even row
$k$ with the prescribed bounds, equal to $\lambda$ off $K$, such that
$$
 -\delta\phi(0)-\mu(T\phi+L_{b,k}\phi)\le E_{b,K}(\mu)
               \quad(\phi\in\mathcal H).                              \tag{2}
$$
To see this, take the weak-star compact convex set of eligible
multipliers on $|\mu|\otimes J_b|_K$. One can use classes because
the measure is finite and completed measurable functions have Borel
versions. Symmetrize and clip to impose the bounds everywhere.
Each left side is continuous affine in this set, and its minimum at
fixed $\phi$ is precisely the quantity inside the supremum for $E$.
For a finite family, if the simultaneous inequalities failed, the
compact convex vector of left sides would be disjoint from the
closed lower orthant with top corner $(E,\ldots,E)$. Strict separation
uses a nonzero vector of nonnegative coefficients. Normalizing their
sum to one gives a convex combination of the tests, still in
$\mathcal H$, with minimum strictly above $E$, impossible.
Compactness proves (2) for all tests.

Approximate $k-\lambda$ in $L^1(|\mu|\otimes J_b|_K)$ by smooth
compactly supported even excesses valued in $[0,\Lambda-\lambda]$
interior to the mark annulus, as in O §2. Trimming the mark
boundaries is harmless since their $J_b$ measure is zero. For
$g\in G$ independent of velocity,
the sheared source $g(t,y+tv)$ need not be continuous in $t$ in
the global sup norm. To stay exactly within O's hypotheses first
multiply $g$ by smooth compact velocity cutoffs $\psi_M$ valued in
$[0,1]$ and tending pointwise to one. The corresponding smooth-row
backward payoff $\phi_{j,M}$ with zero terminal data and source
$g\psi_M$ belongs to $\mathcal H$ by O §2 and satisfies
$(T+L_{b,k_j})\phi_{j,M}=-g\psi_M$. Its bound by one uses the
time support of $g$, of length one. Thus (2) gives
$$
 \mu(g\psi_M)\le\delta\phi_{j,M}(0)+E_{b,K}(\mu)
          +\|k_j-k\|_{L^1(|\mu|\otimes J_b|_K)}.
$$
At fixed $j$ let $M\to\infty$ by bounded convergence under the
finite measure $|\mu|$ and the two true laws for $k_j$.
The resulting difference of expected time-position payoffs for
$k_j$ is at most $1-A_{b,K}$. Now let $j\to\infty$. This proves
the upper bound in (1) for every $\mu$. Only the cutoff payoffs
$\phi_{j,M}$ were needed. $\square$

### Consequence for replaying policies at a new order

Take a Poisson input of intensity $dt\,du\,d\theta\,dq$ with
$u>0$, $\theta$ on the unit sphere with surface measure and
$0\le q\le\Lambda$. Use the deterministic mark map
$$
            w_b(u,\theta)=(bu)^{-1/b}\theta .
$$
Indeed $u=|w|^{-b}/b$, so $du\,d\theta$ pushes forward to $J_b$.
For each of the two initial states fix a separate predictable
intensity $a_c(t,u,\theta)\in[\lambda,\Lambda]$, even in
$\theta$, equal to $\lambda$ outside some common compact subinterval
of $u>0$. Intensities can be functionals of the raw Poisson history
and independent randomness. Keep the marks with $q\le a_c$,
compensating small jumps as usual, and transport positions by the
integrated velocity. The same functionals can be reused verbatim
for all orders, with the trajectory recomputed by the mark map.
This includes policies evaluating a shadow trajectory at some
other order. Such policies need not themselves be common state
rules at the new order.

For a fixed $b$ use $K$ containing the image annulus of the excess.
Let $\mu_c$ be the two occupations, $m'=\mu_0+\mu_1$,
$p_c=d\mu_c/dm'$ and $M=p_0-p_1$. Denote by $\bar a_c(t,z,w)$
the density of the occupation weighted by the intensity at the
pre-state and mark, relative to $\mu_c\otimes J_b|_K$.
It exists, is even and obeys the same bounds by domination and
symmetrization. Define
$$
 D_b=\iint_K\operatorname{dist}
    \big(p_0\bar a_0-p_1\bar a_1,\ M[\lambda,\Lambda]\big)
              \,J_b(dw)\,dm' .
$$
Applying the expected jump formula to the two input policies,
then clipping the signed row pointwise to this interval and
using $|D_w\phi|\le1$, gives
$E_{b,K}(\mu_0-\mu_1)\le D_b$. If $B_b$ is the observation overlap
for these two policies, (1) gives
$$
 A_{b,K}\le B_b+E_{b,K}(\mu_0-\mu_1)\le B_b+D_b.                       \tag{3}
$$
For policies induced by a common annular rule, both costs vanish.
Thus infimizing the last expression over all policy pairs confined
to this mark annulus gives $A_{b,K}$ exactly. Choosing the common
row of the more likely label at each state also gives
$$
 D_b\le\iint_K\min(p_0,p_1)|\bar a_0-\bar a_1|\,J_b(dw)\,dm'.
$$
This charges only discrepancies of the two conditional actions.
A common policy in the raw noise coordinates need not have common
conditional actions in the projected phase coordinates.

## 2. A fixed reference measure and a dual test

Fix any compact full-order interval $I=[a,c]\subset(0,2)$.
There exists one finite measure $m=m_{I,K}$ on
$[0,2]\times\mathbb R^{2d}$ dominating all $|\mu_k|$, for
$b\in I$ and every annular rule supported as above. The bound
need not be uniform as the annulus expands.

For the construction, fix $0<t\le2$ and either initial state.
Over $[0,t]$ use independent excess proposals of measure
$(\Lambda-\lambda)1_K J_b\,ds$. For any nonnegative function
of the phase endpoint, its realized value is bounded by the sum
over all subsets of the proposed marks, applying each chosen subset
additively to the free background. Indeed a jump at time $s$
contributes $((t-s)w,w)$ to the pair at $t$. The expectation of
this sum equals $e^{tH_b}$ times the expectation under the additive
law accepting every proposal, where
$H_b=(\Lambda-\lambda)J_b(K)$. This follows by summing the Poisson
series, or independently coloring each point with two colors after
doubling the sending intensity. The factor is bounded in terms of
$I,K,\lambda,\Lambda,d$. It suffices to dominate these additive laws.

For each $t$, subdivide $I$ into at most $C(1+|\log t|)$ subintervals
of length at most $1/(1+|\log t|)$. Use an equal subdivision and
the midpoint $b_0$ of each nonempty piece. Put
$r_t=t^{1/b_0}$ and take normalized coordinates at the launch
$(x_*,0)$ given by
$$
           ((x-x_*)/(tr_t),\ v/r_t).
$$
Then $t r_t^{-b}$ is bounded above and below by positive constants
uniformly for $b$ in the piece. A normalized jump at normalized time
$u$ contributes $((1-u)y,y)$, $y=w/r_t$, and the additive intensity
on $0\le u\le1$ is even in $y$ and between
$c_1 |y|^{-d-b}$ and $C_1 |y|^{-d-b}$ times $dy\,du$.

The component $|y|\le1$ has a density bounded by
$C(1+|z|)^{-2d-2}$ in normalized coordinates. Indeed its characteristic
exponent with positive sign is the integral of
$1-\cos((\eta+(1-u)\xi)\cdot y)$ against the normalized intensity.
Restoring the large tail in the lower comparison costs at most a
constant. By radial scaling and compactness the exponent is bounded
below by $c_2 |(\xi,\eta)|^a-C_2$, since the integral of
$|\eta+(1-u)\xi|^b$ on the unit frequency sphere is strictly positive
uniformly for $b\in I$. Its first derivatives grow at most linearly
by $|\sin z|\le|z|$ and all higher derivatives are bounded by uniform
small-mark moments. Fourier inversion, integrating by parts through
order $2d+2$, gives the asserted envelope. For $|y|>1$ the intensity
is dominated by $C_1 |y|^{-d-a}dy\,du$ there. Termwise comparison
of the two Poisson series dominates the law of this independent
component by a fixed finite measure (the larger intensity law times
the exponential of its mass). Convolve the two envelopes and return
to physical variables. Each piece thus costs a uniformly bounded
mass. Sum over both launches and pieces and integrate in $t$.
The result is measurable by the explicit subdivision, finite by
integrability of $1+|\log t|$, and has the required domination.

**Proposition 2.** With this fixed $m$, for every $b\in I$,
$$
\begin{split}
1-A_{b,K}
=\sup_{h,g}\inf_{\phi\in\mathcal H}
\left\{\delta\phi(0)+
\int\left[
 h(g+T\phi+\lambda L_b\phi)
 +(\Lambda-\lambda)\int_K(hD_w\phi)_+\,J_b(dw)
 \right]_+dm\right\}.                                                \tag{4}
\end{split}
$$
Here $g\in G$ and $h$ is any measurable sign on time and phase.
Only the Mellin powers in the jump integrals vary with $b$.

To prove this, write $\mu=h\rho m$ in (1) with $0\le\rho\le1$.
For fixed $h,g$, the functional after expanding $-E$ has the form
$\delta\phi(0)+\int\rho F_\phi\,dm$, where $F_\phi$ is the
expression inside the outer positive part in (4).
It is convex in $\phi$ and affine weak-star continuous in $\rho$.
The supremum over $\rho$ exchanges with the infimum over $\phi$.
Indeed if the right infimum of suprema exceeds $l$, the closed
superlevel sets in the compact space of $\rho$ have the finite
intersection property at height $l$. Otherwise strict separation
from the upper orthant as in (2) gives a convex combination of tests
whose functional stays strictly below $l$ for every $\rho$, by
convexity. Let $l$ increase to the infimum. Maximization over
$\rho$ now gives exactly the outer positive part. $\square$

One consequence is a test by *two signs* independent of any
choice of trial trajectory. In (4) one may let $g$ range over
indicators of Borel subsets of $(1,2)\times\mathbb R^d$.
Indeed (1) has the same supremum for these indicators, by finite
measure regularity and approximation on the open observation
domain, and the exchange does not use any regularity of $g$.
Thus one sign specifies the spacetime observation decision and one
the sign of the unobserved phase difference. This does not justify
exchanging either sign optimization with the infimum in (4).
The positive part inside the mark integral and the signed baseline
remain different terms.

## 3. Independent clocks tested on position alone

A direct way to lower the jump order is to subordinate the velocity
and then rebuild the position by continuous transport. For constant
rows a stable subordinator of index $b/a$ converts a stable velocity
of order $a$ to one of order $b<a$, up to a constant. Even for smooth
annular excesses the same operation does not preserve the class of
observation laws, as shown next.

**Proposition 3.** Fix any $0<a<2$ and $\lambda<\Lambda$.
Let $S$ be an independent subordinator consisting of drift $d_0\ge0$
and a Poisson sum of positive jumps with nonzero measure $\nu$,
$\int(1\wedge s)\nu(ds)<\infty$, and $S_0=0$. There is a smooth
annular rule of order $a$, depending only on the prevelocity and mark,
whose particle started at rest at the origin gives
$$
 W_t=V_{S_t},\qquad Y_t=\int_0^t W_u\,du,\qquad
 \mathbb E\sin(Y_t^1/t)=-c t+o(t),\quad c>0.                           \tag{5}
$$
For any fixed target full order $b\in(0,2)$ and finite upper bound
on its multiplier, every admissible increment-even process from the
same start satisfies $|\mathbb E\sin(X_t^1/t)|=O(t^{1+\epsilon})$
uniformly, for some $\epsilon>0$. This includes predictable rows.
Consequently the law of $(U_h,Y_{U_h})$, $U_h$ independent uniform
on $[h,2h]$, has variation distance at least $ch/2$ from every such
target observation law for sufficiently small $h$. The usual kinetic
dilation converts this separation to a separation on $[1,2]$.

For the target bound use the test
$\sin(x_1/t+(1-u/t)v_1)$ at elapsed time $0\le u\le t$.
Its transport derivative vanishes. The paired jump increment is the
test times $\cos((1-u/t)w_1)-1$, whose latter factor integrates
absolutely with a uniform bound. The absolute test is at most
$1\wedge (2\sup_{r\le t}|V_r|)$ along each path. The tail estimate
O §2, valid also by the same compensator proof for predictable rows,
bounds its expectation by $C t^{\rho/b}$ for
$0<\rho<\min(1,b)$. Integration in $u$ proves the claim.

For (5) choose $0\le g\le1$ smooth even, nonzero and supported
inside a fixed annulus in mark space. For small $\delta'>0$ take
$$
            k(v,w)=\lambda+\delta'(1+\sin v_1)g(w),
            \qquad 2\delta'\le\Lambda-\lambda .
$$
Denote its velocity semigroup by $P_s^{\delta'}$ and the baseline
one by $P_s^0$. Put $f_\xi(v)=\exp(i\xi v_1)$, $0\le\xi\le1$,
$P_s^0 f_\xi=e^{-C_a \xi^a s} f_\xi$, with $C_a>0$, and
$D(\xi)=\int(1-\cos(\xi w_1))g(w)J_a(dw)$.
For $0<\xi\le1$, $0<D(\xi)\le C\xi^2$.
Applying the jump formula to the baseline backward evolution and
taking imaginary parts at launch zero gives
$$
 \frac{\operatorname{Im}P_s^{\delta'} f_\xi(0)}{\delta'}
 =-D(\xi)\int_0^s e^{-C_a \xi^a(s-r)}
 P_r^{\delta'}[(1+\sin v_1)\sin(\xi v_1)](0)\,dr.                     \tag{6}
$$
The right side is bounded by $C\min(s,1)$ uniformly, since
$D(\xi)/\xi^a$ stays bounded. At fixed $s$ one may let
$\delta'\downarrow0$ under the integral, as any excess proposal
before $s$ has probability $O(\delta' s)$. The limiting semigroup
factor is
$$
 \tfrac12\left[e^{-C_a(1-\xi)^a r}-e^{-C_a(1+\xi)^a r}\right],
$$
strictly positive for $r,\xi>0$. Therefore
$$
 \int_0^1\int_0^\infty
       \operatorname{Im}P_s^{\delta'}f_\xi(0)\,\nu(ds)\,d\xi <0       \tag{7}
$$
for all sufficiently small positive $\delta'$, by dominated
convergence after division by $\delta'$.

Here are details relating (7) to position, without any velocity
moment at infinity. Suppress $\delta'$ and put $Q_t f=\mathbb E P_{S_t}f$.
Uniformly in $v$ and $0\le\xi\le1$,
$$
 t^{-1}(Q_t f_\xi-f_\xi)\longrightarrow
 B_\xi=d_0 L_{a,k} f_\xi+\int_0^\infty(P_s f_\xi-f_\xi)\,\nu(ds).
$$
Indeed $L_{a,k}f_\xi$ are uniformly bounded and Lipschitz in
$v$. The jump formula and the tail bound imply uniform first-order
expansion of $P_s f_\xi$ at $s=0$, and Lipschitz dependence on
$s$ for all $s$ by contraction. For clock jumps above a positive
cutoff the expansion follows by conditioning on zero or one jump.
Ignoring the smaller jumps costs at most $C t\int_0^{\rm cutoff}
s\,\nu(ds)$, proving the convergence. The family $B_\xi(v)$ is
jointly continuous and bounded. For fixed $s$ the transition
expectation is continuous in $v$ by coupling the additive background
and finite excess proposals up to their first discrepant decision,
whose probability is bounded by $C s|v-v'|$ for two initial
velocities. Joint continuity in frequency follows by bounded
convergence, and the clock integral has the same
$C\min(s,1)$ majorant.

The process $W$ has semigroup $Q$ by conditioning on the independent
clock increments. For $n$ equal subintervals of length $l=t/n$,
use $Y_j^n=l\sum_{i<j}W_{il}$ and $\xi_j=1-j/n$.
Telescope expectations of
$\exp(i(Y_j^n)^1/t) f_{\xi_j}(W_{jl})$. The $j$-th expected
increment equals
$$
 \mathbb E\left[e^{i(Y_{j+1}^n)^1/t}
       (Q_l f_{\xi_{j+1}}-f_{\xi_{j+1}})(W_{jl})\right],
$$
by exact cancellation of the free flight. Letting $n\to\infty$
by the uniform expansion and bounded Riemann convergence along
càdlàg paths gives
$$
 \mathbb E e^{iY_t^1/t}-1
       =\int_0^t\mathbb E[e^{iY_u^1/t} B_{1-u/t}(W_u)]\,du.
$$
As $t\downarrow0$, $\sup_{u\le t}|W_u|\to0$ almost surely, and
the same supremum bounds $|Y_u|/t$. Divide by $t$ and take the
imaginary part. The drift term in $B_\xi(0)$ is real by symmetry.
The limit is exactly (7), proving (5). The variation statement uses
the bounded test $\sin(x_1/u)$ on $[h,2h]$.
Under $(u,x)\mapsto(u/h,x/h^{1+1/b})$ the test becomes
$\sin(h^{1/b}x_1/u)$ in the new coordinates, and the admissible
target laws retain their bounds. $\square$

This excludes a universal replay by independent subordination of
the old velocity, even allowing a fresh admissible rule to match
only time and position. It leaves open a transfer specially designed
for near-minimizers of overlap. In (3) such a transfer would need
to make both the observation error and the signed defect small.
In (4) it would suffice to transfer two high-value pairs of signs
at the outer orders to a high-value pair at the intermediate order.
No one-step interpolation with the signs held fixed is assumed here.
