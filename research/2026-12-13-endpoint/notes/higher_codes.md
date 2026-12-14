# Spatial oscillations along the actual trajectories

13 December 2026. Working result, self-reviewed. This rules out a
particular way to make collective spatial codes. It does not decide
the original problem at high orders.

## The result

Take $1<\sigma=2s<2$ and $P=1/\sigma$. Let $V$ be a pure-jump
martingale on $[0,1]$ with even predictable mark density between
$\lambda |w|^{-d-\sigma}$ and $\Lambda |w|^{-d-\sigma}$ on
$0<|w|\le1$ and zero beyond. Allow history-dependent feedback and
put $X_t=X_0+\int_0^t V_a\,da$. These assumptions include the
auxiliary laws with the truncated background in the two-pulse
construction at each fixed choice of design, uniformly in its stage.
Constants in this note can depend on $d,\lambda,\Lambda,\sigma$.

For $0<h\le1$ tile $[0,1]$ by intervals $I$ of length $h$, allowing
a partial last interval. For each nonzero spatial frequency $\xi$,

$$
 \mathbb E\sum_I \sup_{J\subseteq I}
 \left|\int_J e^{2\pi i\xi\cdot X_t}\,dt\right|
 \le C\min\{1,(h^P+(h|\xi|)^{-1})^{\sigma-1}\}.
 \tag{1}
$$

The supremum is over subintervals. In particular one may pick a
different phase and subinterval for each cell after seeing the
entire path. A time-dependent phase of bounded variation in each cell
costs at most one plus its variation there, by integration by parts.
The estimate is uniform in the direction, time tiling and initial
state. A shifted tiling with two partial ends satisfies the same bound.

For natural scales $h=b^{-j}$ and $|\xi|\ge b^{(1+P)j}$ the right side
is $C b^{-(1-P)j}$. Thus even choosing the best direction and frequency
from a list of $o(b^{(1-P)j})$ such vectors separately on each cell
cannot produce appreciable mean phase coherence. This applies also if
the list is random and fixed before running the trajectory, with the
assumptions above conditionally on that list. It is a bound about
time averages along the controlled paths. No assertion is made about
the phase at a prescribed time.

## Proof of (1)

For a unit $e$ write $U=e\cdot V$. We first have, uniformly in $z$,

$$
 \int_0^1 \Pr(|U_t-z|\le a)\,dt\le C a^{\sigma-1}
 \qquad(a>0).                                                \tag{2}
$$

Indeed apply the jump formula to
$f(u)=\sqrt{a^2+(u-z)^2}$. Its derivative is bounded by one and
all centered remainders are nonnegative. For $a\le1$,
$|u-z|\le a$ and $|w|\le a$ the second derivative along the segment
from $u$ to $u+e\cdot w$ is at least $5^{-3/2}/a$. Integrating the
Taylor lower bound against the lower mark density gives at least
$c a^{1-\sigma}$. The net expected increase is at most
$\mathbb E|U_1-U_0|\le C$ by the martingale isometry.
One can subtract $f(U_0)$ before taking expectations.
For $a>1$ enlarge the constant. This is the one-dimensional version
of the convex occupation argument in [allorders](../../2026-12-13-characterization/notes/allorders.md).
Dyadic annuli in (2) give

$$
 \int_0^1 \mathbb E\min(1,A/|U_t|)\,dt
 \le C\min(1,A^{\sigma-1})                               \tag{3}
$$

because $\sigma<2$. The minimum is interpreted as one at $U_t=0$.

Take $e=\xi/|\xi|$. In a window of length at most $h$, uniformly
conditional on any deterministic starting time $a$ and the history
there,

$$
 \mathbb E\left[\sup_{a\le t\le(a+h)\wedge1}|U_t-U_a|
                 \mid\mathcal F_a\right]\le C h^P .
 \tag{4}
$$

The jumps below $h^P$ have conditional variance at most
$C h(h^P)^{2-\sigma}=C h^{2P}$, and the expected absolute sum above
$h^P$ is at most $C h(h^P)^{1-\sigma}=C h^P$. Evenness removes the
large-bin compensator. Use the maximal inequality on the small part.

Fix a cell $I$ and any deterministic $a$ in it. On each subinterval
$J=[u,v]\subseteq I\cap[a,1]$, write $E_t=e^{2\pi i\xi\cdot X_t}$.
The identity

$$
 U_a \int_J E_t\,dt=\frac{E_v-E_u}{2\pi i|\xi|}
                   -\int_J E_t(U_t-U_a)\,dt
$$

and (4) imply an expected conditional bound
$C h\min(1,(h^P+(h|\xi|)^{-1})/|U_a|)$ on the supremum of the
absolute integrals. To avoid a deterministic-endpoint estimate,
for every full cell after the first take $a$ anywhere in the
preceding cell instead, and use (4) with $2h$ truncated at time one.
This controls every $J$ in the desired cell. Average over $a$ in
the preceding cell, sum and use (3). With a last partial cell one
may still use a full preceding cell. The first cell and any cell
after an initial partial cell cost at most $2h$, absorbed since
$P(\sigma-1)<1$. This proves (1).

## A collective test on many consecutive levels

Here is one consequence allowing linearly many levels at once.
Set $B=b^{1+P}$ and fix a frequency digit bound $H\ge1$ with
$B-1\ge 2H$. At stage $j$ use any $m\le j$ and write

$$
 Y_t=(B^i X_t\bmod1)_{i=j-m+1}^j\in\mathbb T^{dm},
 \qquad N=(2\lfloor H\rfloor+1)^{dm}.
$$

On each cell of length $h=b^{-j}$ choose a trigonometric polynomial
$F_I$ in these variables with coordinate degrees at most $H$,
mean zero and $L^2$ norm at most one on the product torus. Its
coefficients may depend on the entire trajectory and can change
arbitrarily between cells. Then

$$
 \mathbb E\sum_I\sup_{J\subseteq I}
 \left|\int_J F_I(Y_t)\,dt\right|
 \le C\sqrt N\, b^{-\frac{\sigma-1}{2}
                    [Pj-(1+P)(m-1)]}.                         \tag{5}
$$

Indeed the largest nonzero index of a frequency yields a coordinate
of modulus at least $B^{j-m+1}/2$ in the spatial frequency, by the
geometric series bound. Let $D_{I,k}$ be the supremum in (1) for
that frequency. Parseval and Cauchy–Schwarz bound the left side by
$\mathbb E\sum_I (\sum_{k\ne0}D_{I,k}^2)^{1/2}$.
Since $D_{I,k}^2\le |I|D_{I,k}$, one more Cauchy–Schwarz and (1)
give (5). The same argument works with cellwise time-dependent
coefficient vectors of bounded variation in $\ell^2$, at the price
of their uniform norm plus their variation on a cell.

In particular (5) decays exponentially for $m\le\gamma j$ whenever

$$
 \gamma\left[(1+P)(\sigma-1)+d\log_b(2\lfloor H\rfloor+1)\right]
       < P(\sigma-1).
$$

Thus a bounded-degree spatial test on a sufficiently short
proportional band of the latest levels cannot retain a fixed
time-averaged bias away from its product-torus mean. This applies to
nonseparable polynomials and arbitrary rotations among a fixed list,
with the corresponding list factor. The position tests in this
statement cannot have their own unconstrained high-speed dependence
on time. The result does not exclude tests on a larger band, growing
Fourier complexity, or the simultaneous position and velocity tests
of the existing proof.

## Why a single well-chosen direction is insufficient

One tempting design is to choose a near-resonant spatial frequency
from a large list at each pulse. Geometrically, for $|v|\le1$,
$H$ an integer, and $B-1\ge 2H$, the vectors

$$
 n=\sum_{i=j-m+1}^j B^{i-j} k_i,\qquad k_i\in\{0,\ldots,H\}^d,
$$

have scalar products with $v$ in an interval of length $C_d H$.
Pigeonholing gives two with difference $n_*$ satisfying
$|n_*\cdot v|\le C_d H/((H+1)^{dm}-1)$. For the special case $m=1$
the top digit is nonzero, and we get
$|n_*\cdot v|\le C_d H/((H+1)^d-1)$ and $|n_*|\ge1$.
This illustrates how the dimension can help find a near-tangent
direction for one pulse. The multilevel pigeonhole argument alone
does not guarantee a nonzero top digit. In either version an
observation rule needs a way to know the chosen frequency. Estimate
(1) rules out solving this by selecting a phase from any fixed small
dictionary at every natural scale. It leaves open a construction that
also communicates a larger choice using the position state.
