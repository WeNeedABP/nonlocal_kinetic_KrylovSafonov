# The upper positive band and an anchored oscillation argument

**13 December 2026, written review by a separate Codex agent.** I checked
the local diffusion inputs, the viscosity bridge and the weighted blowup
against the original classical problem. I give a direct replacement for
the level-set part of the proof. The question here concerns fixed
dimension and ellipticity bounds, with no smallness requirement.

## Result and source versions

For each fixed $d$ and $0<\lambda\le\Lambda<\infty$ the original
estimate holds for all $\bar s<s<1$ with some $\bar s<1$. The positive
Hölder exponent can be chosen uniformly on that band. The unnormalized
estimate can have an $s$-dependent constant. One can choose the band and
exponent using just $d$ and $R=\Lambda/\lambda$. A time and space change
fixes the lower bound of the normalized equation, as detailed below.

The following versions are at commit
`9b557aaa38d399566df570f936dc87d4e5db4812`. The October notes are in
`research/legacy-root/notes/2026-10-26b/`.

| Source | Git blob |
|---|---|
| VP, `local_kinetic_viscosity_pucci_bridge_20261026b.md` | `04ffb067a9eeee263f6c70ec7e6af0c090d9b868` |
| NLB, `near_local_weighted_holder_blowup_20261026b.md` | `2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879` |
| NTC, `near_local_exact_target_corollary_20261026b.md` | `bb2b49a6f8421da2b1f8f40affb84e95fa748009` |
| `research/2026-10-28/manuscripts/near_local_kinetic_regularity.tex` | `621639d6efa003c342f5ef6207654057561c1ab9` |
| `research/legacy-root/notes/2026-10-27a/near_local_chain_fresh_audit_20261027a.md` | `cbe11c4e743ce0feb0936271858df6a4984d5fdd` |

NTC's introductory list cites the older NLB version beginning
`641f2d21`. The October manuscript identifies the updated version
above, with the essential-norm clarification. I used this updated text.
The local convention for classical solutions is that of the manuscript,
including continuity of the inner extremal integrals on interior sets.
Local $C^1$ in time and position and $C^2$ in velocity suffices. These
regularity bounds need not be uniform.

I checked the primary source [Hao and Zhang, arXiv:2609.15534v1](https://arxiv.org/html/2609.15534v1),
particularly Theorem 2.8, Definition 2.11, Lemmas 2.12–2.14 and the geometry
in §4.1 and Appendix A.2. Their PDE statements concern strong solutions.
The definition of the cylinder in Appendix A.2 has a mismatch between
its group image and its printed spatial shift. There is no need to
interpret that formula or to invoke their geometric corollary below.
The proof here uses VP2–4 and replaces the relevant portions of VP5–6.
It proves the required fixed-earliest-time contraction directly. It does
not claim the full weak Harnack inequality of VP5.

## 1. Inputs and their application

Use $T=\partial_t+v\cdot\nabla_x$. For $0<l\le L$ write
$P^-(H)=\inf_{lI\le A\le LI} A:H$, and use the supremum for $P^+$.
In backward orientation a continuous lower supersolution satisfies
$Tw+P^-(D_v^2w)\le0$ at lower test contacts.

For compact source $S$ and compact target $B$ containing an interior
point later than every point of $S$, take a bounded open neighborhood
of the control paths of Lemma 2.12. The following two implications
hold for every nonnegative lower supersolution in a neighborhood of
this region. They hold also when all sets are mapped by

$$
 G_{a,r}(t,x,v)=(a_t+r^2t,a_x+r^2t a_v+r^3x,a_v+rv),\qquad 0<r\le1.
$$

* If $w\ge H>0$ on the target, then $w\ge cH$ on the source.
* For a fixed such pair there is $\mu\in(0,1/2)$ such that the
  same conclusion, possibly with smaller $c>0$, holds if $w\ge H$
  on a subset of the target of relative measure at least $1-\mu$.

The constants are uniform for the scaled copies. For the first
implication one may use any bounded family of source and target pairs
with a common positive lower bound on the interior radius and time gap.
One common bounded neighborhood then suffices.

Here is my check of the inputs. For smooth coefficients with generator
$T+A:D_v^2$, time increases at unit speed and $dV=\sqrt{2A}\,dW$.
The drift-free occupation and tube bounds of the October manuscript,
Appendices A and B, give these implications by the following argument.
The occupation bound has the form

$$
 \mathbb E\!\int_0^h |F(t,X_t,V_t)|\,dt
 \le C h^{1-(2d+1)/p}\|F\|_{L^p}
$$

for some $p>2d+1$, with arbitrary deterministic start and time
translation. In Appendix A the shear $Y=X-tV$ gives noise direction
$(-tI,I)^\top$ in block notation. The covariance Gramian $G(h)$
over a time interval of length $h$ obeys $2G(h)\le G(8h)$ at fixed
left endpoint. Removing the shear gives the two-block difference
with diagonal entries $170h^3,6h$ and cross term $-31h^2$,
of determinant $59h^4$ in each coordinate. Consequently the
decreasing smoothed coefficient functional $\mathcal F$ satisfies
the required telescoping inequality upon integrating the difference
at covariances $\theta G(h)$ and $2\theta G(h)$ against $dh/h$.
The sign of its derivative follows by completing the square in the
density and coefficient gradients, with leftover coefficient
$2(2-q)/q$ on the squared coefficient gradient. The resulting
absorption factor is
$4d^2L^2q^2(q-1)2^{dq}\log(8)/((2-q)l^2)$.
It is less than $1/2$ for $q>1$ sufficiently close to one, with
$2d(q-1)<1$. The identification of the limiting occupation density
by weak compactness then gives the displayed bound with $p=q/(q-1)$.
There is no use of a Gaussian conditional law for the original process.

The stopped polynomial $(1-|y|^2)^2$ of Appendix B gives a positive
survival bound in a velocity ball, uniform over $A$. Girsanov with
integrand $(\sqrt{2A})^{-1}\dot\phi$ costs bounded energy for each
deterministic velocity path $\phi$ of bounded energy. The quadratic
velocity controls of §3 reach the interior point in bounded time and
then spend a fixed positive time $\kappa$ in the target. Thus the
diffusion has a uniform positive probability $\ell$ to spend at least
$\kappa r^2$ in the scaled target before exit. Missing a nearly full
subset on this event would cost at least $\kappa r^2$ in occupation
of its complement there. By the displayed estimate after scaling,
the corresponding probability is at most $C(\mu|B|)^{1/p}/\kappa$.
Take $\mu$ small enough to retain $\ell/2$. For measurable subsets
allow a factor of two for compact inner approximation. The specialized
diffusion inputs thus have derivations within the repository.

To pass to viscosity supersolutions, VP2–4 uses left-translated
inf convolution. Its minimizing shifts stay local and commute with
$T,D_v$, and the convolution is Euclidean semiconcave on compact
interior sets. At Alexandrov points its quadratic expansion minus
an arbitrarily small positive quadratic is a lower test. Subsequent
ordinary mollification yields smooth $u$ with positive residual
$(Tu+P^-(D_v^2u))_+$ tending to zero in $L^p$ at fixed inf-convolution
parameter. Indeed measure differentiation gives a.e. convergence of
the mollified Hessians, their upper bound is uniform, and negative
eigenvalues only reduce the residual. The smooth spectral selector
of VP3 has generator excess at most $d(L-l)\tau/2$ for selector
parameter $\tau>0$. Apply stopped Itô at target hitting or exit
to this smooth approximant. Its starting value is bounded below by
the hit probability times the target infimum minus the expected
positive residual and selector error. The occupation estimate bounds
the residual uniformly over the selected coefficients. Let the
mollification radius, $\tau$ and then the inf-convolution parameter
tend to zero. No common limiting diffusion or viscosity interpretation
of a strong-solution theorem is needed.

## 2. A finite level-set argument

Write $E_A=[0,A^2]\times\overline B_{A^3}\times\overline B_A$ and
$Q=[4,5]\times\overline B_1\times\overline B_1$. We claim that for
some fixed $A>3$ and $c_*>0$ every nonnegative lower supersolution
on a neighborhood of $E_A$ satisfies

$$
 |\{w>H\}\cap Q|\ge |Q|/2
 \quad\Longrightarrow\quad \inf_{E_1} w\ge c_* H,\qquad H>0. \tag{1}
$$

All boxes in the next definitions are closed. For $z\in Q$ define

$$
 C_r(z)=\{|t-t_z|\le r^2/2,\quad
         |x-x_z-(t-t_z)v_z|\le r^3,\quad |v-v_z|\le r\}.
$$

This is $G_{a,r}B$ with
$a=(t_z+r^2/2,x_z+r^2v_z/2,v_z)$ and
$B=[-1,0]\times\overline B_1\times\overline B_1$. Put
$S=[-3/4,-1/2]\times\overline B_1\times\overline B_1$.
The second implication of §1 applies from $S$ to $B$ with fixed
$\mu,c_1>0$, since $-1/4$ is an available interior target time.
For integer $m\ge1$ put

$$
 W_m=[-(m+1),-1]\times\overline B_{m+2}\times\overline B_1.
$$

The first implication applies from $W_m$ to $S$ with $c_2(m)>0$.
Consequently whenever $w>H'$ occupies at least $1-\mu$ of $C_r(z)$,

$$
 \inf_{G_{a,r}S}w\ge c_1 H',\qquad
 G_{a,r}W_m\subset\{w>\beta H'\}, \quad
 0<\beta<\min(1,c_1 c_2(m)). \tag{2}
$$

For $z\in Q$ and sufficiently small fixed $r_0>0$, all sources at
$r\le r_0$ have time at least $3$. At $r=r_0$ one further application
from $E_1$ to $G_{a,r_0}S$ gives
$\inf_{E_1}w\ge c_3(r_0)c_1 H'$ with $c_3(r_0)>0$ uniform in $z$.
The target has a fixed interior radius and lies at a fixed positive
time separation. Only this last application starts as early as zero.
A single $E_A$ can contain all the needed neighborhoods apart from
an arbitrarily small margin below zero. For starts at nonnegative times
one may intersect the open stopping sets with $\{t>-\varepsilon\}$
without any change in hitting and exit events, since time increases.
Take the approximation limits in §1 before decreasing this margin.

We give two geometric estimates for arbitrary finite families of
$C_r(z)$ with $r\le r_0$.

1. If two cylinders intersect and $r\le R$, the smaller lies in the
   cylinder with the larger center and radius $4R$. To check this,
   route a point in the smaller cylinder through a common point.
   The time and velocity deviations relative to the larger center
   are at most $3R^2/2$ and $3R$. The spatial error relative to
   the larger flight line is at most $R^3+2r^3+2Rr^2\le5R^3$.
   Greedy selection in decreasing radius thus gives disjoint
   cylinders of total volume at least $c_d$ times the union
   volume, where $c_d=4^{-(4d+2)}$.
2. If $U$ is the union of the cylinders and $V$ the union of the
   corresponding $G_{a,r}W_m$, then
   $|U|\le(1+1/m)|V|$. Slice in $(t,y,v)$ with $y=x-tv$,
   a volume-preserving change of variables. On a fixed flight
   line meeting one cylinder at time $t$, every time $s$ in
   $[a_t-(m+1)r^2,a_t-r^2]$ belongs to its stack on that line.
   Indeed the spatial deviation is at most
   $r^3+|s-t|\,|v-v_z|\le(m+2)r^3$. This interval has length
   $mr^2$ and its right endpoint is within $r^2$ to the left of $t$.
   Thus the slice of $U$ is contained in the union of the connected
   interval components of the slice of $V$ extended to the right
   by $1/m$ of their respective lengths. Integration proves the claim.

Choose $m$ large enough that
$\gamma=(1-c_d\mu)^{-1}/(1+1/m)>1$. Then choose $r_0$ small enough
to meet the time requirement above and to ensure that the union of
all stacks with $z\in Q$, $r\le r_0$ has volume outside $Q$ at most
$(\gamma-1)|Q|/4$. Indeed those stacks lie in the product of
$[4-(m+1)r_0^2,5]$, the ball of radius
$1+(m+1)r_0^2+(m+2)r_0^3$ in position and the ball of radius $1+r_0$
in velocity. This bound tends to the volume of $Q$ as $r_0\downarrow0$.
These choices fix the remaining constants in (2).

Suppose $E=\{w>H'\}\cap Q$ has measure at least $|Q|/2$.
If any $C_{r_0}(z)$, $z\in Q$, has at least fraction $1-\mu$ in $E$,
the direct propagation at $r_0$ applies. Otherwise for each
$z$ in the interior of $E$, choose $0<r(z)<r_0$ so that
$|C_{r(z)}(z)\cap E|=(1-\mu)|C_{r(z)}(z)|$.
Small radii lie entirely in $E$, and the volume fraction is
continuous in the positive radius by null boundaries. The interiors
of these cylinders cover the interior of $E$, which has full measure
in $E$ since $w$ is continuous and $\partial Q$ is null.

Cover any compact subset of this interior by a finite subfamily,
with unions $U,V$ as above. The first geometric estimate gives
$|U\setminus E|\ge c_d\mu|U|$ by counting the missing fractions
in the selected disjoint cylinders. The second gives
$|V|\ge\gamma |U\cap E|$. By (2), $V\subset\{w>\beta H'\}$.
Exhausting the interior by compact subsets and using the leakage
bound gives

$$
 |\{w>\beta H'\}\cap Q|
 \ge\gamma |E|-(\gamma-1)|Q|/4
 \ge (1+(\gamma-1)/2)|E| .
$$

Starting at $H'=H$, such strict growth cannot continue for $N$
steps once $(1+(\gamma-1)/2)^N>2$. Thus the fixed-radius case
must occur at some threshold at least $\beta^N H$. This proves
(1) with $c_*=\min(1,c_1 c_3(r_0)\beta^N)$.

## 3. Oscillation, limit and exact band

For a continuous member $u$ of the two-sided Pucci class of VP1,
both $u-\inf u$ and $\sup u-u$ are lower supersolutions. Take the
extrema on $E_A$ enlarged by a small closed neighborhood in the
domain, so nonnegativity holds throughout the approximation.
At least one of the two functions strictly exceeds one third of
the oscillation on at least half of $Q$, unless the oscillation is
zero. Apply (1) and then shrink the extra neighborhood by continuity.
This gives
$\operatorname{osc}_{E_1} u\le(1-c_*/3)\operatorname{osc}_{E_A}u$.
Iterating with the earliest time fixed gives the exponent
$\alpha_0=-\log(1-c_*/3)/\log A>0$. For growth $O(1+r^\alpha)$ with
$\alpha<\alpha_0$, the oscillation on each fixed such box is zero
by enlarging the outer box to infinity. Move the earliest time
strictly inside the future half-space, then let it decrease to its
boundary. Reflection $(t,x,v)\mapsto(-t,-x,v)$ gives exactly the
ancient Liouville input in NLB1, including any continuous final trace.

For clarity, the passage back to the nonlocal problem uses the
following quantitative points of NLB and NTC.

* Put $\sigma=2s$ and normalize the multiplier bounds to $1,R$.
  For the equation with prefactor $2-\sigma$, local angular limits
  have matrix bounds $l=|\mathbb S^{d-1}|/(2d)$ and $L=Rl$.
  The full Pucci class contains this angular class.
* Fix $0<\alpha<\min(1,\alpha_0)$ before taking a sequence
  $\sigma_n\uparrow2$. If the normalized interior estimate failed
  uniformly, the NLB2 weighted seminorms $M_n$ would tend to infinity
  for normalized inputs. A half-maximizing pair with later point
  as center has amplitude $a_n\ge M_n(r_n/b_n)^\alpha/2$, where
  $r_n$ is kinetic distance and $b_n$ the lesser boundary weight.
  Thus $r_n/b_n\to0$. After dilation by $r_n$ and division by $a_n$,
  the same seminorm bounds the functions in kinetic $C^\alpha$
  on expanding backward balls of radius $D_n=c b_n/r_n$. This
  yields compactness up to the cap, growth $O(1+r^\alpha)$ in the
  limit and a surviving unit increment. The source costs at most
  $2/M_n$. For fixed inner test radius $\xi$, the intermediate
  velocity tail is bounded by
  $C(2-\sigma_n)\int_\xi^\infty(1+r^\alpha)r^{-1-\sigma_n}\,dr$,
  and the far tail by $C(2-\sigma_n)M_n^{-1}D_n^{\alpha-\sigma_n}$.
  Both vanish. Clipping exterior values to the essential bound
  changes the equation only on a null set of base points by Fubini.
  Removing the exterior by these uniform tail bounds leaves continuous
  inner extremals and transport derivative, so the inequalities extend
  from a.e. points to the test contacts.
* On smooth upper or lower tests the centered second difference and
  $(2-\sigma_n)\int_0^\xi r^{1-\sigma_n}\,dr=\xi^{2-\sigma_n}$
  give the angular inequalities. The factor $1/2$ in $l$ comes from
  pairing opposite increments at one sender. The limit therefore
  contradicts the preceding Liouville theorem. This proves a normalized
  band $\bar\sigma(d,R)<\sigma<2$, with $\bar\sigma>1$ if desired.
* In NTC2 one can take $\rho=\min(1,\lambda)/16$ and
  $a=(2-\sigma)\rho^\sigma/\lambda$. Then $a,\rho\le1/16$ and
  $g(t,y,w)=f(t_0+at,x_0+atv_0+a\rho y,v_0+\rho w)$
  satisfies exactly the normalized equation with dimensionless
  multiplier between $1$ and $R$. The source is multiplied by $a$.
  The original whole-velocity strip and all required margins are
  preserved. Taking a later core point as center covers every
  sufficiently close pair. The Euclidean exponent can be $\alpha/3$
  by NTC3, with constants depending on the allowed fixed tuple.
  Larger separations use boundedness. The constants are independent
  of a cap chosen below the final time.

**Assessment.** I find no material gap in the upper positive band
with this geometric argument and the stated classical convention.
The two numerical endpoints of the equation remain excluded.
The band is existential, and the calculation gives neither its
optimal lower endpoint nor connectedness of the failure set.
This is a written reconstruction and an additional proof of (1),
without formal verification or external review.
