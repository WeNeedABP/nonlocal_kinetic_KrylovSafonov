# Restarting on the same lattice

13 December 2026. This note uses the notation, list meshes and
moment method of [S](startup2.md) and [W](explicit2.md). The
[original problem](../../../docs/research/TARGET.md) and [Q] as
specified in [S] are unchanged. In particular there is no added
regularity assumption on the multiplier.

**Theorem.** For each integer $d\ge2$ and every compact interval
$$
                I\subset\left(0,\frac{5d-1}{6d+2}\right)
$$
there is a finite $R_0(d,I)$ such that every $s\in I$ and
$\Lambda/\lambda\ge R_0(d,I)$ admit the counterexamples of [Q],
Theorem 1, with these bounds in dimension $d$. Thus the upper
endpoints in dimensions two, three and four are respectively
$9/14,7/10,19/26$. In particular one pair of bounds in dimension
two works on a whole interval about $1/2$.

The construction restarts at multiples of the recovery duration.
A translation of each new spatial target by the common fractional
velocity makes all the recovery times equivalent in the position
test. Thus hidden restarts cost nothing in the list. A coarse jump
only has to be charged if it is recent enough to prevent a restart.

## 1. Margins

Put $P=1/(2s)$. We use [W] with changed parameter margins. Take
$\beta>1/d$ and choose
$$
 \begin{gathered}
   0<\gamma<\ell_0-\beta,\quad \ell_0<1,\quad \gamma+\beta<1,\\
   \ell_0+\chi<a<\delta<P-1/2+\ell_0/2,\qquad
   a-\gamma-\chi>\beta,\qquad\chi>0,\\
   T_0=2a+\gamma,\qquad dT_0>(d+1)P .
 \end{gathered}
$$
To see existence take the limiting choices
$\beta=1/d$, $\ell_0=\min(2P-1,1)$, $\gamma=\ell_0-1/d$,
$a=\delta=P-1/2+\ell_0/2$. Here $\ell_0>1/d$ by
$(5d-1)P>3d+1$ and $d>1$. Indeed at the lower endpoint for
$P$ the difference $2P-1-1/d$ equals
$(d-1)^2/(d(5d-1))$. The margin in the last inequality is
$(5d-1)P-3d-1$ if $P\le1$, and $(d-1)P+d-1$ otherwise.
Decrease $\ell_0$ slightly, increase $\beta$ slightly, then
choose $\gamma$ just below $\ell_0-\beta$ and $a,\delta$ just
below the new upper bound, with $\chi$ sufficiently small.


As in [W] take $C_*=(d+1)P+\varepsilon$ and $\rho>0$,
$0<\omega,\kappa<1$ and $q>1$ with
$$
    \kappa dT_0(1-\omega)>1,\qquad q\kappa T_0<\beta,\qquad
    z_*=q\kappa(C_*+\rho)<1.
$$
Here $dT_0>(d+1)P>1$. We work on a small closed $P$ interval
with uniform strict margins as in [W], using finitely many
such intervals for $I$. Use all remaining choices of [W] with
$\beta'=\ell_0-\gamma$. In particular $H=(J+1)K$, with
$J=\lceil b^{\ell_0-\gamma}\rceil$ and $K$ dyadic of order
$b^\gamma$. Take $L>100(P_{\max}+2)$ and $B$ as large as in
[W], also $B>10$ and $6dT_0/B<\rho$. Use the same $F$,
background, truncation, offsets, independent shifts, cell and
block lengths, clocks, jitters, caps and high clock mean as in
[W]. Increase the sign array size constant so $m>(a+5)\log_2 b$.
All implicit constants below may depend on these fixed margins
and choices, independently of $n,b$.

## 2. Predictable restarts

Work on one axis at level $j$ with one block starting at $u$.
Divide it into $J+1$ successive segments of $K$ cells each.
Every cell, including an inactive one, has a potential Poisson
clock on its slot as in [W]. Use full clocks for upper bounds,
but only the first $m$ points in the slot can trigger anything.
Generate clocks also in incomplete blocks and on the entire
grids. Use independent full sign arrays, with separate arrays
for regular and recovery use. Unused signs may be revealed at
the end of the cell. The first segment is recovery. Use recovery
also whenever either of the following happened in the preceding
segment of this block.

* On this axis at some level $i<j$ with $j-i\le B$ one of the
  first $m$ clock points of its slot occurred, even if unused.
* One of the regular arrays for that segment began with more
  than $(a-\chi)\log_2 b$ negatives, whether or not used.


In a recovery segment ending at $T=u+\nu K\tau_j$ use just
the dyadic pulses of [S] forecasting to time $T$, with target
lattice
$$
                K\ell_j(A+\nu D+\mathbb Z).
$$
Each regular segment immediately following recovery starts
with the [S] velocity pulse toward $r_j(D+\mathbb Z)$. As in
[S], write $X_*,V_*$ for the anchors obtained at the last
recovery pulse and that velocity pulse. Use [S]'s line pulses
in every remaining regular cell, keeping this line across
consecutive regular segments until the next recovery. Use
the same defaults as [S] with the translated position offset.
All choices are predictable and excess jumps remain even.
Importantly,
$$
              X_*-(T-u)V_*\in K\ell_j(A+\mathbb Z).
$$
The decoder can thus test the nearest velocity lattice point
and the congruence for $x-(t-u)V_*$ using the known block
start alone. No segment index or hidden mode is needed.

## 3. High moments

Keep the cutoff and $W_j$ of [W]. As there let $U$ count
eligible pairs with some current-block slot having fewer
than $m$ potential points, and $V$ levels failing the [S]
small disturbance estimate. With $q'=q/(q-1)$ we have
$$
           \mathbb E b^{q'\kappa T_0(U+dV)}\le\exp(o_b(1)n).
$$
The clock argument is identical. We detail the only change
to the martingale bound for $V$.

Conditional on all shifts and offsets, each emitting pair
and block has at most $1+2Bm$ recovery segments caused by
initialization and coarser clocks. Indeed a block of length
$H\tau_i$ at the emitting level $i$ meets at most two slots
of each coarser level, since $H<b$. Each such recovery and
its possible velocity reset cost $C(\log b)^2r_i^2$ in jump
squares. Bound all these costs deterministically on the block.


Charge any additional recovery and reset to a regular array
with the long negative run in the preceding segment. Include
for **each** regular array in the block its [S] line-pulse
bound $Y$ plus $C(\log b)^2$ times the long-run indicator,
in units $r_i^2$. These combined bounds are independent across
arrays, of size $O((\log b)^2)$ and mean
$O((\log b)^2 b^{-a+\chi})$. The same array is charged for at
most one restart. This bounds the entire block even if many
segments are affected. For a selected cell at level $j$, use
every such bound in each finer block meeting the cell. With
$i=j+p$ there are at most $2+b^p/H$ blocks per axis, each
with expected bound $O((\log b)^3)$, since $a-\chi>\ell_0$.
Thus the normalized mean bound from all finer pulses is at most
$$
 C(\log b)^3 b^{2\delta}\sum_{p\ge1}
           b^{-2Pp}(2+b^p/H)
   \le C(\log b)^3 b^{2\delta+1-2P-\ell_0}.
$$
A single array's bound, combined across selected levels, is
$O((\log b)^2 b^{2\delta-2P})$ by geometric summation.
Both vanish by fixed powers up to logarithms. The background
and exponential martingale of [S] are unchanged. In particular
the clock and sign outcomes are not conditioned upon in using
that martingale. The subset expansion and Cauchy–Schwarz
in [W] give the assertion.

## 4. Joint distribution of defects

Use the same full potential points as in [W] with original
lengths based on $W_j$ to classify short and long. Keep $W,Z$
as in [W], the sum of short background lengths and the sum
of all long lengths. Short background marks still erase all
affected pairs.


For each source pair at level $i$ replace its short proposal
charge by the maximum $L_i'$ of $j-i$ over $i<j\le n$
such that a **short** point from this pair has age at most
$2K\tau_j$. Use zero for an empty maximum. Erase this axis
on the next $L_i'$ levels. Uniform cell shift gives
$$
       \Pr(L_i'\ge p)\le C(\log b)K b^{-p},\qquad p\ge1.
$$
Consequently $\mathbb E b^{\beta L_i'}=1+o_b(1)$ since
$\beta+\gamma<1$. The $L_i'$ are independent over pairs
(including the suppressed axis index).

Also charge one pair for each of the following two events.

1. The current segment is the first in its block. Its probability
   is $K/H=o(b^{-\beta})$, and its indicator is independent of
   $L_i'$ since every cell carries the same full potential clock.
   In detail the shift modulo $\tau_i$ and the index within
   the block are independent. Given the former, the full clocks
   and their lengths as seen in absolute time have the same law
   for all such indices, even where unused.
2. The time is within $4H\tau_{i+4}$ after the latest cell start.
   This costs $O(b^{\ell_0-4})$ in probability, and excludes
   observation inside the pulse slot. Even charging simultaneously
   for $L_i'$ is harmless. Indeed for $p\ge1$ the intersection
   probability is at most
   $C(\log b)\min(b^{\ell_0-4},b^{\gamma-p})$.


Take $\beta<0.55$, possible for every $d\ge2$. For $0\le p\le3$
the cost exponent from the second event is at most
$\ell_0-4+4\beta<0$, and for $p\ge4$ it is at most
$\gamma-p+(1+p)\beta$, strictly negative and decreasing.
Thus the sum $M_0$ of the new proposal charges and the two
indicators satisfies $\mathbb E b^{\beta M_0}\le\exp(o_b(1)n)$,
using independence of the first indicator from the other
two variables together. As in [W] the conditional moment
of $Z$ given all shifts and all short points is bounded by
$\exp(o_b(1)(n+1))$ at $z_*$. The peak rate is unchanged and
the Poisson time regions are disjoint. The short background
is independent of the proposal and grid data.

Condition next on all shifts and all clocks and background
points. Charge at most one further unit per pair, counted
by $M_1$, if any of these sign defects occurs in its current
block.

* A full array of either kind contains no plus.
* A regular array in the current or preceding segment of this
  block has the long run triggering a restart.
* A refining pulse ($f<K$ in the dyadic schedule $T-f\tau_i$)
  in any scheduled recovery segment has more than
  $(a-\gamma-\chi)\log_2 b$ initial negatives.

The scheduled recovery segments are determined by the shifts,
clocks and regular arrays alone. Their conditional expected
number before revealing the regular arrays is at most
$1+2Bm+C H b^{-a+\chi}=O(\log b)$.


Given the schedule, independent recovery arrays apply. Thus
the conditional sign defect probability per pair is bounded by
$$
       C H2^{-m}+C K b^{-a+\chi}
           +C(\log b)^2 b^{-a+\gamma+\chi}=o_b(b^{-\beta}).
$$
The signs used in these conditional events are disjoint across
pairs, because triggering by coarser clocks never checks
execution. Therefore the conditional $\beta$ moment of $M_1$
is at most $\exp(o_b(1)n)$. Integrating in reverse order,
then applying Hölder to the high moments, proves [W] (1) with
$M=M_0+M_1$.

## 5. Pathwise check and decision

For every long point, **including unused potential points**,
erase the last four affected levels. Use the original [S] list
correction at the others for actual long marks only.
Indeed at a surviving affected $j$ the age is at most
$2H\tau_{j+4}$. By event 2's exclusion the jump is strictly
after the current slot. Thus it can be removed without undoing
any reset. The endpoint deletions cost at most $4d Z/B$ pairs and the
rounding deletions at most $2d Z/B$, within $\rho Z/T_0$ in total.

Consider a surviving pair at level $j$. Every short coarser
pulse jump on that axis in the current block has source $i$
with $j-i\le B$. If it is in the current or preceding segment
its age is at most $2K\tau_j$ and its source charge would
have erased the pair. Otherwise it forced recovery in the
next segment. Thus the current segment is regular. Indeed
it is not the first, the preceding segment contains no
triggering sign run, and every triggering clock point
in the preceding segment would be short and charged or
long and already excluded by its time. This also applies
to unused points.


Starting at the last recovery segment there can be no
unremoved short proposal jump on the axis from any coarser
level up to observation, since that would force a later
recovery or erase the pair. Nor can there be a long negative
run in any intervening regular segment, by the same argument
using the sign flag and the restart rule. The latest recovery
itself starts from arbitrary data. Short coarser jumps on
other axes contribute only jitter with $j-i\le B$, as in [W].
Thus the pathwise induction of [S] applies from this recovery,
including the first regular cell after its velocity reset.
The refining bound uses $b^{a-\gamma-\chi}K b^{-\delta}=o(1)$
and the line bound uses $b^{a-\chi} b^{-\delta}=o(1)$.
After correcting and rounding, the nearest velocity point
is $V_*$. Hence the position test with the block start in
place of $T$ uses the exact anchor and incurs no extra error.
The total true-score bound is precisely [W] (2) in expectation.

Use the [W] finite maximum with its same prices. At every
time-eligible pair after its current slot offer the two
congruences as one test, irrespective of the hidden mode.
For each list and each wrong pair, conditioning first on
$D$ to fix the nearest velocity point before testing $A$
gives the same probability bound $4b^{-T_0}$. Conditional
independence over pairs and the summation in [W] give
$b^{-(1+c)n}$ for the averaged error for some $c>0$. The
design selection and stopped occupation projection in [S]
give the asserted conclusion via [Q] §7, since $d>\sigma$.
All strict margins can be fixed on finitely many subintervals
as above. No monotonicity in $s$ is used.
