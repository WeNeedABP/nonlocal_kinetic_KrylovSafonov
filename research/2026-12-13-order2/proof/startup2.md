# Longer spatial periods and frequent velocity corrections

13 December 2026. A sufficient region of failure for the repository's exact problem.
Use [Q] = research/2026-12-13-order-transition/proof/order_transition.tex
(blob 7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b), especially §§3, 6, 7.
The capped gambling and energy bounds adapt the note
research/2026-12-13-order-transition/notes/periodic_resets.md
(blob f7d8490f95f6dac9855a2070d7436ba6f85fa1aa).

## Claim

The conclusion of [Q] Theorem 1 holds for every compact interval
$I\subset(0,5/6)$. In particular the examples defeat every exponent at
each tuple in that range with sufficiently large fixed $d$ and
$\Lambda/\lambda$, both thresholds uniform on $I$.

Apply [Q] on compact subintervals through $s=2/3$. It remains to cover
$P=1/\sigma=1/(2s)\in[P_-,3/4]$ for any $P_->3/5$. Combine the two
conclusions by taking the maximum of their dimension and ratio thresholds.

The new feature is a spatial lattice coarser by a factor $K$ than the
one naturally matched to the time between impulses. Each long block
starts with full-size pulses forecasting to a single future time. Then,
during the much longer regular part, the path aims at one fixed affine
trajectory, correcting small deviations often enough that velocity and
position errors are both small in natural units. A successful argument
needs high probability of no large correction in this block and pays for
the occasional recovery even in the martingale estimates for finer levels.

## Parameters and construction

Take $\nu>0$ small, $\nu<10^{-3}$, with $98\nu<5P_- -3$, and put
$$
 a=2P-1-30\nu,\qquad \gamma=a-8\nu,\qquad \delta=a+2\nu.
$$
Then $\gamma>0$, $2a+\gamma=6P-3-98\nu>P$, and
$2\delta+1-\gamma-2P=-18\nu$.
Choose $\eta>0$ sufficiently small that
$(1-12\eta)(2a+\gamma)>(1+4\eta)P$ and $\eta<1/100$.
Choose $d$ so large that $d\nu\eta>100$. Take $L=100$,
$B>1000(L+10)/\eta$ an integer,
$F>100(B+L+10)$, $\lambda=b^{-100d(B+10)}$,
and take the integer $b$ sufficiently large and then fixed.
The choices use the strict uniform margins in the compact $P$ range.
Constants $C$ may depend on all preceding fixed data, uniformly over
$P$ and independently of $b,n$. Write $C(b)$ if dependence on $b$ is allowed.

Use $K=2^{\lceil\log_2 b^\gamma\rceil}$,
$J=\lceil b^\nu\rceil$, $H=(1+J)K$, $\epsilon=b^{-\nu}$,
$\theta=b^{-a}$, $\xi=b^{-\delta}$, $\zeta=b^{-L}$.
For levels $1\le j\le n$ write $\tau_j=b^{-j}$, $r_j=b^{-Pj}$,
$\ell_j=r_j\tau_j$, $\rho_j=b^{-F}r_j$. The spatial modulus is
$K\ell_j$. Use the same scales for integer indices $j\ge0$ as needed.

Use the independent compensated background of [Q] with marks $|w|\le1$.
For each level and axis (a pair) use an independent uniform phase in
$[0,H\tau_j)$ for the blocks of length $H\tau_j$, shared by the labels.
Use independent uniform $A,D\in[0,1)$ per label and pair, independent of
all phases. The trajectory for each label uses only its own offsets.
Write $x,v$ for the coordinate under consideration, and $e$ for its axis.
Suppress the level subscript on $\tau,r,\ell,\rho$ in the construction.

Let a block start at $T-K\tau$, with recovery until $T$ and regular part
$[T,T+JK\tau)$. At every designated pulse, use an independent Poisson
clock of mean $100\log b$ over the interval of duration $\zeta\tau$.
Take at most $m=\lceil20\log b\rceil$ proposals, up to and including the
first positive sign. Use fresh fair signs, phases and offset variables
kept fixed, adding fresh smooth centered even noise $\omega$ in the ball
of radius $\rho$ to each actual jump. Specifically at the $k$-th executed
ring (counted from 0), with real requested velocity displacement $z$ and
cap $C_k$, the mark is
$$
       S [z]_{C_k} e+\omega,\qquad
       [z]_c=\max(-c,\min(c,z)).
$$
All states at a ring are pre-states and its sign and noise have yet to be
revealed. Ignore the initial partial block of each pair. A block beginning
in $[0,1]$ is run until its end or time one. Generate the clocks and signs
also past the truncation when needed for independent upper bounds.

### Recovery packet

Schedule forecast pulses at $T-q\tau$ for $q=K,K/2,\ldots,1$, with
$C_k=2r$ for all rings. At ring time $s$ let $X_*$ be a nearest point of
$K\ell(A+\mathbb Z)$ to $x+(T-s)v$, breaking ties deterministically,
and request
$$
                 z=(X_*-x-(T-s)v)/(T-s).
$$
Record the chosen point at the successful sign in the last such pulse.
At $T$ put a velocity pulse with $C_k=2r$ aiming at a nearest point
$V_*\in r(D+\mathbb Z)$ to $v$, so $z=V_*-v$. Record this point at
the successful sign. If either final point is missing, use $K\ell A$
or $rD$ respectively. These conventions define a target at all
subsequent regular pulses independent of any future sign.

### Regular packets

For $u=T+l\tau$ with $1\le l<JK$ put one pulse starting at $u$ with forecast time
$T'=u+\tau$. Define $\Xi(s)=X_*+(s-T)V_*$ throughout the
regular stretch. Request
$$
       z=\frac{\Xi(T')-x-(T'-s)v}{T'-s},\qquad
       C_k=r\min(1,2^k\theta).
$$
The target is unwrapped, with no need to recover its integer index
from the state.

### Rates and energy

The history-dependent predictable extra density is even. Each level has
at most $d$ active clocks at a time and at every ring the pre-jitter
displacement has length at most $2r_j$. The bump density is bounded by
$C\rho_j^{-d}$. Thus the rate, density and velocity maximal bounds of
[Q] (3) hold with $M_n=C(b)b^n$. Indeed, sum only over
$r_j\ge |w|/3$ in the geometric bound on densities, and use the
martingale square estimate with $\sum_j b^j r_j^2<\infty$ for the
velocity maximal bound. In addition the density is at most
$C(b)r_n^{-d-\sigma}$, and the marks lie in the unit ball.

Condition on phases. For each pair and block, the whole recovery packet
has total squared jump size at most $C(\log b)^2 r_j^2$ deterministically.
For every regular pulse there are independent upper bounds
$r_j^2 Y$ for its total squared jump size, with
$$
                    Y\le C\log b,\qquad \mathbb EY\le C\theta.
$$
Extend each pulse's sign array to length $m$ using independent signs.
Put $Y$ equal to twice the sum of the squares of the normalized caps
through the first plus or the end of that array, plus $2m b^{-2F}$.
The upper bound is pathwise and depends only on that pulse's array.
The expectation estimate follows from
$\sum_{k\ge0}2^{-k}\min(1,4^k z^2)\le C z$ for $z>0$.

## Simultaneous exceptional events

Fix $t\in[t_0,1]$, $t_0=b^{-\eta n}$, and a label. All probabilities
average over its trajectory, all phases and offsets. For each level use
$W_j=[(t-2H\tau_j)_+,t]$. A test needs a complete left end of the current
block, so omit $j$ with $H\tau_j>t$. This omits at most
$(\eta n+C)d$ pairs.

Outside probability at most $b^{-3n}$, at most $\eta dn$ more pairs
have any of the following defects.

* The current time is in recovery, in the first cell $[T,T+\tau_j)$ of
  the regular stretch, or within $3\epsilon\tau_j$ of the start of the
  latest regular cell.
* In the current block some designated recovery or regular pulse fails to
  reach a positive sign within its full clock and sign budget, or some
  regular pulse has its initial negative run length
  larger than $(a-3\nu)\log_2 b$, or a refining recovery pulse
  with $q<K$ has initial negative run length over $3\nu\log_2 b$.

Use full arrays and clocks for this count. The first cost is
$O(1/J+\epsilon)$. For each pulse failure costs at most
$2^{-m}+\Pr(\operatorname{Pois}(100\log b)<m)\le b^{-10}$.
The run cost is at most $C b^{-a+3\nu}$ per regular pulse.
The extra recovery flag costs $C(\log b)b^{-3\nu}$ per pair.
There are at most $C H$ clocks per block, with $H\le C b^{a-7\nu}$,
so a pair has defect probability at most $Cb^{-\nu}$. The flags are
independent over pairs. The base-$b$ exponential moment at $\nu/2$ of
their sum is bounded by $\exp(o_b(1)n)$, proving the cost by Markov's
inequality. On remaining pairs all required pulses up to the latest
regular cell end their active intervals strictly before
$t-2H\tau_{j+1}$, since $2H/b<\epsilon$.

### Short and long intervals

For a level $i$ proposal time $s\le t$ count the affected levels $j>i$
with $s\in W_j$. For background marks in bin $i$,
$r_{i+1}<|w|\le r_i$, $0\le i\le n$, count $j\ge i$ with $j\ge1$
and $s\in W_j$. Empty sets cost zero. For nonempty intervals with
last level $e$, assign length $p=e-i$ for proposals and $p=e-i+1$
for the background. Count all potential proposals, including ignored
ones. Lengths through $B$ are short, longer ones are long. These are
counts of times and bins, without using the path.

Short proposal intervals erase the source axis on the affected levels.
Except on probability $b^{-3n}$ this loses at most $\eta dn$ pairs.
Indeed, intervals from a given source pair are nested. By averaging
the clock rates over the uniform phase, the probability of any
proposal of length at least $p$ from that pair is at most
$C(\log b) H b^{-p}$, since its age cannot exceed $2H\tau_{i+p}$.
The phase-averaged rate is at most $C(\log b)b^i$ from the clock
count per block, bounding even by the unrestricted periodic extension
over the whole line. The maximal short lengths are independent over
source pairs. Their individual base-$b$ moments at $1/4$ are at most
$1+C(\log b)b^{-3/4}H=1+o_b(1)$ because $\gamma+\nu<1/2$.

For the background, erase all axes on all short intervals.
Bin $i$ has rate at most $C\lambda b^{i+1}$, and length $p$ implies
age at most $2H\tau_{i+p-1}$. The mean count per bin of length $p$
is at most $C\lambda H b^{2-p}$. The sum of short lengths has
base-$b$ moment at $3d$ bounded by
$$
 \exp\left(C(n+1)\lambda H\sum_{p=1}^B b^{2-p+3dp}\right)
          =\exp(o_b(1)(n+1)).
$$
This follows from the Poisson exponential formula on disjoint age and
size regions. The same $\eta dn$ loss and exceptional probability
therefore suffice.

For long intervals, include both types. Conditional on phases the
proposal peak rate per level is at most $C(\log b)b^{i+L}$.
The sum $D_L$ of all long lengths has base-$b$ exponential moment
at $1-\eta/4$ bounded by
$$
 \exp\left(C(n+1)H(\log b)
                 \sum_{p>B} b^{L+2-\eta p/4}\right)
                   =\exp(o_b(1)(n+1)).
$$
Use the clock Poisson counts on the disjoint age intervals, without
discarding any proposal within active pulse slots. Thus
$D_L\le(1+\eta)n$ outside probability $b^{-(1+\eta/2)n}$ for
large $b,n$. For each actual long mark erase its last level $e$.
At each surviving affected level $j<e$ the mark is subsequent to
all completed pulses relevant to every surviving pair, since its
age is at most $2H\tau_{j+1}$. Thus its full contribution to velocity
and position can be subtracted at the end, with no need to undo a reset.

### Small disturbances

Let $M^{(j)}$ be the martingale consisting of actual pulses from
levels $i>j$ and compensated background marks $|w|\le r_{j+1}$.
Partition $W_j$ into cells of length $\tau_j$ counting backwards
from $t$, allowing a shortened last cell. Outside probability $b^{-3n}$
there are at most $\eta n$ levels for which in some cell the increment
of a coordinate of $M^{(j)}$ from its left endpoint ever exceeds
$\xi r_j$ in absolute value.

To prove this, condition on all phases and offsets. Pick $k=\lceil\eta n\rceil$
distinct levels with one cell, axis and exit sign for each. Form $M$
as the sum of the corresponding signed coordinate increments stopped
at first exit from $(-\xi r_j,\xi r_j)$ or cell end, each normalized
by $\xi r_j$. On the specified simultaneous exits $M_1\ge k$.
All inclusion by size for the background is even, and the level,
axis and stop weights are predictable at rings. Conditional on the
fixed design the realized jumps are symmetric before revealing the
fresh mark. Consequently for every $u>0$
$$
                     \mathbb E e^{uM_1-u^2[M]_1/2}\le1,
$$
where $[M]_1=\sum(\Delta M)^2$. Indeed
$e^{-x^2/2}\cosh x\le1$ implies that the compensated drift of this
exponential is nonpositive, since the linear compensation integrates
to zero on symmetric annuli. The small-jump remainder after
compensation is $O((\Delta M)^2)$ locally, so the jump formula with
localization gives a nonnegative supermartingale bound by Fatou.

For a single jump the sum of the absolute weights over the eligible
levels is at most a uniform constant times the largest weight, by
geometric growth. Thus $[M]_1$ is bounded above by the following
sum of independent nonnegative contributions. For each emitting
pair at level $i$, and each regular pulse or whole recovery packet
$\pi$, include
$$
              C\, Y_\pi \xi^{-2}
            \sum_{\substack{j\ {\rm selected}\\j<i,\ \pi\cap C_j\ne\varnothing}}
                       (r_i/r_j)^2 ,
$$
where $C_j$ is the chosen time cell, and $Y_\pi=C(\log b)^2$ for
recovery or the independent upper bound for regular pulses.
Take the packet time interval including all its pulses. For each
background mark $(s,w)$ include
$$
              C\,\xi^{-2}
            \sum_{\substack{j\ {\rm selected}\\s\in C_j,\ |w|\le r_{j+1}}}
                       |w|^2/r_j^2 .
$$
The latter is a Poisson integral independent of all sign arrays.
Any individual packet or mark contributes at most
$C(\log b)^2 b^{2\delta-2P}=o(1)$ as a negative power up to logarithms.

For fixed $j$ and $i=j+p$ there are at most $C(1+b^p/H)$ recovery
packets and $C b^p$ regular pulses meeting $C_j$, uniformly over
phases. Thus the expected pulse contribution for that $j$ is at most
$$
 C(\log b)^2 b^{2\delta}
     \sum_{p\ge1} b^{-2Pp}\big(1+b^p/H+\theta b^p\big)
 \le C(\log b)^2 b^{2\delta+1-\gamma-2P}.
$$
The expected background contribution is at most
$C\lambda b^{2\delta+1-2P}$ by the second moment integral.
Both are small as fixed powers of $b$. Hence for $u=C_0\log b$
with any fixed $C_0$,
$\mathbb E e^{u^2[M]_1/2}\le\exp(o_b(1)k)$ by independence,
the Poisson formula and $e^x-1\le2x$ on small positive arguments.
Cauchy–Schwarz on the two exponential bounds gives
$\Pr(M_1\ge k)\le b^{-C_0 k/2}\exp(o_b(1)k)$.
The choices number at most $2^n(6dH)^k$, absorbed by $C_0>100/\eta$.
This proves the small disturbance claim.

On retained levels, every subinterval of length at most $\tau_j$ in
$W_j$ has coordinate increment at most $4\xi r_j$, using differences
of prefixes in at most two cells. Longer subintervals of length at most
$q\tau_j$, $q\ge1$, have corresponding bound $C q\xi r_j$.
These estimates also hold between realized ring times and with
one-sided limits.

## Deterministic recovery and tracking

Consider any remaining pair in its current block through time $t$.
Subtract the effects of the actual long marks affecting its level
on that segment. They are all after its latest complete pulse, so this
does not change the pulse computations under consideration.
After also omitting this pair's own principal impulses, the remaining
coordinate velocity increments on subintervals of length at most
$q\tau$, $q\ge1$, are bounded by $C q\xi r$. Indeed short coarser
pulses have a different axis and their levels $i$ satisfy $j-i\le B$.
Their noises together with all same-level noises have total absolute
value on the segment at most $C H(\log b)^2 b^{-F+PB} r=o(\xi r)$
by counting blocks and pulses, and larger background marks were
erased or subtracted. All other terms are covered by the small disturbance
estimate. Integration against a linear time weight of absolute value at
most $q\tau$ and slope at most one therefore costs at most $C q^2\xi\ell$
by integration by parts. The same assertions hold on random subintervals.
Only the actual realized trajectory and jumps are being used.

### The recovery forecast

During the pulse at $T-q\tau$ the remaining time is at least
$(q-\zeta)\tau$. For $q=K$ every nearest correction is at most
$K r/(2(K-\zeta))<2r$. In any subsequent pulse, the previous one
at $T-2q\tau$ ended after a successful sign. Its forecast was within
$2q\tau\rho$ of the lattice, since the preceding cap was nonbinding.
Until a ring in the present pulse the forecast changes due to outside
impulses by at most $C q^2\xi\ell$. Thus, before the first ring, the
requested displacement has size at most $C q\xi r$.

By the extra recovery flag, the initial negative run is at most
$3\nu\log_2 b$. After any negative sign the distance of the
forecast to the lattice at most doubles apart from noise. By the
geometric sum of all intervening disturbances the cap is nonbinding
at every ring of this pulse since
$C b^{3\nu}q\xi\le C b^{3\nu}K\xi=o(1)$.
The successful sign then leaves an error at most $q\tau\rho$.
Induction through $q=1$ gives
$|x(T)-X_*|\le C\xi\ell$.
The velocity pulse at $T$ uses nearest corrections of size at most
$r/2$, so after it $|v-V_*|\le C\xi r$. During that pulse the
position changes relative to the line $\Xi$ by at most
$C m\zeta\ell$, since at the successful sign the pre-state was within
$r/2$ of $V_*$ and the entire pulse has at most $m$ principal
displacements bounded by $2r$. Hence at $T+\tau$ the normalized
position and velocity errors relative to $\Xi,V_*$ are both $O(\xi)$.

### One pulse in each regular cell

At a regular cell start $u$ write
$E=|x(u)-\Xi(u)|/\ell$, $G=|v(u)-V_*|/r$.
Suppose $E\le C_1\xi$ and $G\le C_2\xi$.
The forecast to $u+\tau$ is then within $(C_1+C_2)\xi\ell$ of target.
At the $k$-th ring, after $k$ negative signs, its error is at most
$C(C_1+C_2+1)2^k\xi\ell$ as long as previous caps did not bind.
Indeed its change outside each principal impulse is $O(\xi\ell)$
and every negative sign doubles the error. The requested velocity
is bounded by $C(C_1+C_2+1)2^k\xi r$ since at least $(1-\zeta)\tau$
remains. This is below $C_k$ for sufficiently large $b$, using
$2^k\le b^{a-3\nu}$ and $\xi/\theta=b^{-2\nu}$.
Thus at the first successful sign the forecast is on target up to
$\tau\rho$, and at the next cell start
$E_{\rm next}\le C_3\xi$ with $C_3$ independent of $C_1,C_2$.

For velocity, until the successful sign the displacement of the
position from the line grows by at most
$\zeta\ell(C_2\xi+m+C\xi)$ over that pulse. Thus at the successful
sign time $s$, up to the noise,
$$
       v(s)-V_*=-\frac{x(s)-\Xi(s)}{u+\tau-s}.
$$
Its magnitude is at most $(2C_1+C_4)\xi r$ including noise, for
large $b$ after fixing $C_1,C_2$. It remains bounded by
$(2C_1+C_5)\xi r$ until the next cell, including subsequent
disturbances. First take $C_1$ larger than the initial position and
$C_3$ bounds and then $C_2$ larger than the initial velocity and
$2C_1+C_5$ bounds. This closes the induction. At a time following
the last completed pulse the same calculation gives
$|v-V_*|\le C\xi r$, $|x-\Xi(t)|\le C\xi\ell$.

Restoring the long marks, the actual pair therefore satisfies for
some $V_*\in r(D+\mathbb Z)$
$$
   |v-\sum w_h-V_*|\le C\xi r,\qquad
   \operatorname{dist}\left(
   x-\sum(t-s)w_h-(t-T)V_*, K\ell(A+\mathbb Z)
   \right)\le C\xi\ell .
$$
These are coordinate statements for the tested axis $h$. The sum
includes exactly the long marks affecting $j$.

## Finite decoder and transfer

Keep the lists of [Q] §6 with our new affected lengths. Each entry
gives type, initial index $i$, length $p>B$, hence last index $e$,
and mesh velocity and age. Use total length at most $(1+\eta)n$.
For each mark, $|w|\le3r_i$ and age at most $2H\tau_e$. Take mesh
errors $\theta r_e/(1000H)$ for velocity and
$\theta\tau_e r_e/(1000r_i)$ for age. The number of possibilities
per mark is at most
$$
                    b^{(d+1)(P(e-i)+a+5)}
$$
by Cartesian grids and $H\le b$ for large $b$. The number $N$ of
entries is at most $(1+\eta)n/B$. Sorting indices, listing a multiset
of start indices, then ordered lengths via compositions and type
flags costs $2^{O(n)}$ possibilities including the choice of $N$.
The sum of the mesh exponents is at most
$(d+1)(1+\eta)(P+(a+5)/B)n$ since $e-i\le p$.
The total number of lists is therefore at most $b^{(1+2\eta)dPn}$
for large $b,n$. The meshes are independent of all offsets.

For rounding, discard levels with
$\sum_{e\ge j}r_e/r_j>1$ summing over the actual long marks.
At most $2N$ levels are lost because $\sum_{j\le e}r_e/r_j\le2$.
Together with the last indices this costs at most $\eta dn$ pairs.
The contribution of one entry in the position estimate changes by at
most $(2+4)\theta\tau_e r_e/1000$ and the velocity change is at most
$\theta r_e/1000$. Thus on retained levels both normalized errors
remain below $\theta$, since $\xi=o(\theta)$.

Test each label for a list and at least $\lceil(1-12\eta)dn\rceil$
distinct eligible pairs, namely those with complete left ends and
currently in a regular cell after its pulse slot. Require the two
preceding inequalities with rounded corrections and $\theta$ in
place of $C\xi$, using the nearest lattice point $V_*$ to the corrected
velocity. If unique, return the accepted label, choosing zero otherwise.
For the true list all surviving pairs pass, including the nearest
velocity choice because $\theta<1/2$. The cutoff loses at most
$(\eta n+C)d$ pairs. The block defects, short proposals, short
background, small disturbances and final indices with rounding each
lose at most $\eta dn$ pairs. The total fits the threshold, outside
probability $O(b^{-(1+\eta/2)n})$ for sufficiently large $b,n$.

For the other label, condition on phases and the true design and path.
For each fixed list and each eligible pair the probability of passing
the velocity test is $2\theta$ by the independent velocity offset.
The nearest index is then fixed. Conditional also on that offset,
the position acceptance probability is $2\theta/K$ by the independent
position offset. These events are independent over pairs. The total
wrong acceptance probability is at most
$$
           b^{(1+2\eta)dPn}2^{dn}
           (4\theta^2/K)^{\lceil(1-12\eta)dn\rceil}\le b^{-2n}.
$$
Only the arithmetic margin $(1-12\eta)(2a+\gamma)>(1+4\eta)P$
and $\eta dP>10$ were used here. The Borel decoder therefore has
joint error averaged over design and drivers at most $b^{-(1+\eta/4)n}$
at every deterministic $t\in[t_0,1]$. Integrating and choosing one
design per stage gives the risk bound of [Q] Lemma 2 for both labels,
also at the terminal time, since $M_n=C(b)b^n$.

To use [Q] §7, choose the starts, early stopping times and time cutoff
exactly as there, namely initial velocities zero and position separation
$b^{-\eta n/2}$. The sole change is that extra rows are predictable
and may depend on history. If $p_{c,s}(w)$ denotes this predictable
density, project the positive measure
$$
             \mathbb E_c[
          {\bf1}_{s<T_c}\delta_{Z_{s-}}(dz)p_{c,s}(w)]\,ds\,dw
$$
onto the stopped phase occupation measure $\mu_c(ds,dz)$ times
Lebesgue measure in $w$, by taking its Radon–Nikodym density there.
Call it $\bar p_c(s,z,w)$. It inherits evenness, support, the
pointwise bounds $C(b)|w|^{-d-\sigma}$ and $C(b)r_n^{-d-\sigma}$
and integrated rate bound $M_n$, by domination and integration.
Use Borel versions, symmetrize, clip, then set rows violating the
integrated bound to zero. This preserves the density almost everywhere.
For every bounded phase test its expected stopped generator integral
from the extra jumps is unchanged by projection. Indeed its
increment is a bounded Borel function of pre-state, time and mark,
and the stopped integrals are absolutely integrable at each stage.

The common multiplier selection of [Q] §7 now uses the two projected
densities. Its integrated error against each stopped law is bounded by
twice $M_n$ times the integrated decoder error on $[t_0,1]$, as before.
The comparison of expectations uses only the just-proved identity.
All further steps of [Q] §7 apply without changing the parameters,
including the small-mark rate truncation $C(b)r_n^{d-\sigma}=o(1)$,
smooth annular approximation, full stable background beyond the unit
ball at cost $\lambda|\mathbb S^{d-1}|/\sigma<1/8$, and time reversal.
The conclusion is a sequence of bounded classical solutions with
zero source and values separated by at least $1/2$ at interior points
whose distance tends to zero. The lift in dimension and absolute scaling
are those of [Q] §7.4.

## Scope

The above construction spends at most order $\theta$ in expected squared
normalized velocity per regular cell and can keep a fixed affine target
reliably over $H\ll1/\theta$ cells. The finer-level cost and independent
offset decoding therefore reach $3(2P-1)>P$, equivalent to $P>3/5$.
This is a sufficient range for failure at large dimension and contrast.
It does not decide $s=5/6$, the optimal dimension or contrast, or
connectedness.

