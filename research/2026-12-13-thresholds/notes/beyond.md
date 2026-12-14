# Local activation and the startup problem

**13 December 2026. Working argument, self-reviewed only.** This concerns the
two-pulse construction in
`research/2026-12-13-order-transition/proof/order_transition.tex`,
blob `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b`, especially §§2–4,
6–7. It gives a conditional method for avoiding the correction-list
entropy. It does not construct a counterexample for $s\ge3/4$.

Write $P=1/(2s)>1/2$, $\tau_j=b^{-j}$, $r_j=b^{-Pj}$, and
$\ell_j=r_j\tau_j$. Use that manuscript's moving lattice offsets,
two pulses per period and coordinate, raw perturbation cap $2b^\nu r_j$,
independent phases, clocks, signs and noises. Choose
$0<a<P-1/2-10\nu$, $\theta=b^{-a}$, $\epsilon=b^{-\nu}$,
$\zeta=b^{-L}$ with $L>100(P+1)$, bump radii $b^{-F}r_j$ with
$F>10L$. Take $\lambda\le b^{-10}$ for the compensated background.
Adjust $b$ after all fixed constants. The order of choices matters.
No square bootstrap is required for the conditional argument.

## 1. Testing only when needed

Use all pulse levels in $[J,n]$, where $J$ is a large integer and
$n=2\cdot4^mJ-1$. Fix $\kappa=1/32$. At a level $j$ ring, before
seeing its sign and noise, allow the pulse only if at least
$\lceil\kappa d j\rceil$ of the coordinate pairs on levels
$[J,j]$ pass both **uncorrected** tests (7) to tolerance $\theta$.
Use only levels $i$ with $\tau_i\le t$. These are tests of the
current state for this label. Suppressed proposals have zero
displacement. Here we analyze a possible mechanism in isolation.
The lowest band must be supplied with some initial activation, as
explained below.

Let $p_0,p_1$ be the resulting two predictable state rates. In the
common row take $p_0+p_1$ on these gated slots. This preserves
increment symmetry and the upper bound up to doubling the excess.
Under either original law, conditional on phases, true offsets and true
drivers, the wrong offsets have independent, uniform sheared torus
coordinates for each pair. Thus the chance of an unintended active
gate at level $j$ is at most

$$
  2^{dj}(2b^{-a})^{2\lceil \kappa d j\rceil}.
$$

The level rate is at most $C(b)b^j$. Pick $d$ with
$2\kappa ad>4$ and then $b$ large. The expected integrated cost
of the extra row from all gated levels $j\ge J$ is at most
$C(b)\sum_{j\ge J} b^{-2j}$. This includes all terminal histories
of the true law irrespective of whether their raw tests pass.
It uses no enumeration of corrections and no assumptions on the
number of prior large marks. A deterministic choice of design follows
by averaging the combined errors when terminal errors are also bounded.
Approximation and comparison can then use §7 on the original stopped
occupations. Any proposed ungated supply of lower pulses has to pay
its own cost, and the conditional independence from wrong offsets
must hold for that supply as well.

## 2. A band estimate unaffected by predictable suppression

Call $[K,2K)$ a band, with $K=4^lJ$. Use cells of length
$\tau_{3K}$ in $[0,1]$. For each cell starting at $u\ge2\tau_K$
there is an event of probability at most $b^{-cK}$, with $c>0$
independent of $n,K$, outside which the following implication holds.
If all proposals on this band were allowed from
$u-2\tau_K$ through the cell, then at least $dK/2$ raw pairs
in the band pass at all times of the cell. Here probability is over
the design and drivers. Finer proposals may be suppressed predictably.

Here are details of the estimate. Work with
$W_j=[u-2\tau_j,u+\tau_{3K}]$ for $K\le j<2K$.
At most $dK/12$ pairs are lost to a latest period start too close
to $u$ (age below $4\epsilon\tau_j$), a new period in the cell,
lack of a plus, or a final minus run longer than $\nu\log_2 b$.
Indeed each probability is $O(b^{-\nu})$ and the flags are independent
across pairs before gating. All loss assertions here are outside
an event of size at most $b^{-cK}$, allowing $c$ to decrease.
Require also the number of level $j$ proposals in $W_j$ to be at most
$C_1\log b$, allowing $K/12$ levels to fail. This follows from
the conditional Poisson tail and independence by levels.

Discard all axes on a level $j$ if a coarser proposal from $i<j$
lies in $W_j$, whether executed or not. This costs at most $K/12$
levels. To see this, for each source pair take the largest
$h=j-i>0$ with such a proposal, or zero if none. The windows
are nested, so the tail at $h$ is at most $C(\log b)b^{-h}$
by averaging the intensity over its uniform phase in a window
of length at most $3\tau_{i+h}$. The source pairs are independent,
and the base-$b$ moment at $1/2$ is at most
$1+C(\log b)b^{-1/2}$. There are at most $2dK$ sources.
The exponential bound follows for large fixed $b$.

Discard another at most $K/12$ levels for background marks
larger than $r_{j+1}$ in $W_j$. A bin $r_{i+1}<|w|\le r_i$
with $0\le i\le j$ has rate at most $C\lambda b^{i+1}$.
The largest length $h=j-i+1$ it could cause per mark has
tail intensity at most $C\lambda b^{2-h}$, using the same nested
windows. The Poisson exponential moment for the sum of the lengths
at exponent $1/2$ in base $b$ is bounded by
$\exp(C K\lambda b^2\sum_{h\ge1} b^{-h/2})$.

We can lose a further $K/12$ levels each to the finer pulse
and smaller background estimates. At offset $p\ge1$, require prefix
sums in $W_j$ from level or bin $i=j+p$ to be bounded by
$x_p=b^{-a-3\nu-\nu p} r_j$. For pulses, condition on phases.
The clock count in each chosen $W_j$ at this offset has mean
at most $C b^p\log b$. Counts above $C' b^p\log b$ have
probability at most $\exp(-c' b^p\log b)$ with multiplying
bounds over chosen $j$ since the emitting levels differ.
For the remaining crossing estimate condition on design, background
and clock times. Each coordinate increment is conditionally symmetric
including when identically zero by gating. Its absolute value is
bounded by $2b^\nu r_i$. For $k$ chosen windows the signed
coordinate crossing bound under the counts is at most

$$
 (2d)^k\exp\left(-c' k\frac{x_p^2}{b^{2\nu}r_i^2 b^p\log b}\right),
$$

where the ratio is independent of $j$. This follows by stopping
each signed sum at $x_p/\sqrt d$ and using
$\cosh y\le e^{y^2/2}$ at each ring. No ring is used by two sums.
The ratio is $b^{(2P-1-2\nu)p-2a-8\nu}/\log b\ge b^{4\nu p}$.
For background bins the variance is at most
$C\lambda b^{(1-2P)p}r_j^2$ and the jump bound is $r_i$.
The exponential crossing estimate of §4.3 gives multiplying bounds
at most $(2d)^k\exp(-c'k b^{4\nu p})$ using the disjoint bins.
For each type take $k=\lceil K 2^{-p}/12\rceil$ failures.
For mixed count/crossing failures use at least half of one type.
Union over subsets of the band costs at most $2^K$ and the
remaining exponential dominates $K(b^{4\nu}/2)^p$ up to a fixed
factor. Sum over $p$ to obtain the claimed probability.

On the remaining pairs the latest complete pulses are unchanged
throughout the cell. The sum of the prefix thresholds is
$O(b^{-a-3\nu})r_j$. Differences of prefixes control every
subinterval. The normalized forecast uses the bounded linear weight
$(T-s)/\tau_j$, so the same holds up to a constant by integration
by parts. The level noises and the second pulse's effect on the
forecast cost at most $C(\log b)(b^{-F}+\zeta)$. Taking the last
successful sign in each pulse and at most $b^\nu$ amplification
after it yields error less than $\theta$ in both tests. This proves
the implication with the stated losses.

## 3. Forward renewal after a seed

For each higher band let $E_K$ be the union of failed cells above.
Its expected Lebesgue measure is at most $b^{-cK}$ and the probability
of failure on the final cell has the same bound. A good parent
band at $K/4$ provides at least $dK/8$ passing pairs. This is
enough for all $j\in[K,2K)$ since $2\kappa dK<dK/8$.

For example, **assume** a way to keep at least $dJ/2$ passing
pairs in $[J,2J)$ throughout $[t_*,1]$ with probability $1-\varepsilon$,
$t_*\ge 2\tau_J$, $t_*\le1/2$. Set
$H_J=[0,t_*)$ on that event and the entire interval otherwise.
For each subsequent band define

$$
 H_K=E_K\ \cup\ \big((H_{K/4}+[0,4\tau_K])\cap[0,1]\big).
$$

Outside $H_K$ the preceding time window of every relevant pulse
is covered by a good parent band. Induction and §2 prove at least
$dK/2$ passing pairs. All early cells omitted in §2 are covered
by the parent exception interval. The accumulated enlargement of any
$E_K$ from its descendants is bounded by
$\sum_{l\ge1}4\tau_{4^l K}\le 8\tau_{4K}<\tau_{3K}$.
Hence its total contribution in expectation to any later bad time
measure is at most $2 b^{-cK}$. A propagated exception reaching
time one must include a failure on the final cell at its original
scale. Including closed cell endpoints changes nothing in these
bounds. Thus the top-band terminal error is at most
$\varepsilon+\sum_{l=1}^m b^{-c4^lJ}$, plus the probability of
wrong-label acceptance at the final time. This last term follows
by the independent offset test in §1.

## 4. Unresolved seed and a specific obstruction

As described with the gates alone, the process starts with **no**
available tests. There is no proof of the seed in §3. At time
$t\asymp\tau_L$ only levels $j\ge L-O(1)$ have had time to
become available. Even taking all pulses ungated through
$t_0\asymp\delta_n^2$ using the separated initial positions
leaves a growing number of scales between $t_0$ and $\tau_J$.

In particular for each $L\ge J+2$ consider a background mark
in $[\tau_L,2\tau_L]$ with $r_L<|w|\le2r_L$. These events
are independent in $L$ for $b>2$, and the Poisson mean is
$\lambda |\mathbb S^{d-1}|(1-2^{-2s})/(2s)$ in every such
interval since $r_L^{-2s}\tau_L=1$. The probability of avoiding
all such events on $N$ startup intervals decays exponentially
in $N$. At the instant of a mark the conservative raw erasure rule
of §2 discards every available level, since all have $j\ge L$
and the mark belongs to their recent windows. Discarding every
trajectory with one such mark is therefore insufficient for a
uniformly small error. This concerns the conservative rule only.
It does not show that actual position information is destroyed.

A genuine extension would require obtaining a seed for vanishing
initial separation, paying for any extra pulses in the common-row
comparison and retaining wrong-offset independence. A possible
test is to distinguish two spatial laws immediately after one broad
mark at each startup epoch using a position statistic independent of
the pre-mark velocity index. The ordinary full correction list again
costs $dP$ per level, which the current construction cannot beat when
$P\le2/3$.
