# Two possible recovery times

Use [A](recovery.tex), including the separated windows in that proof.
No change to the original equation, classical solutions, or data
conventions is made.

**Theorem.** The conclusion of A holds for every compact interval
$$
                   I\subset(0,8/(5+\sqrt{89})).
$$
In particular the order range includes $s=11/20$ in every dimension.
The bound of [U](uniform.md) on $\log R_c(1,s)$ extends to any
closed upper endpoint below this new cut, by increasing the constant
depending on that endpoint.

In A the target time lies on an aligned grid. During recovery only
two candidates for that time need be tested. We also use a martingale
estimate on the entire recovery period and count the cause of a
repeated restart.

## Parameters

By A only a compact $P$ range in $((5+\sqrt{89})/16,0.95]$
remains to consider. Write $h=2-2P$ here (not a cell index).
For small $\nu>0$ take
$$
\begin{aligned}
 \ell&=1-h-6\nu, &\gamma&=h+10\nu, &\chi&=\nu/2,\\
 a&=1-h-4\nu, &q&=1-h-7\nu/2,\\
 T&=2a+\gamma=2P+2\nu, &T_1&=a-\gamma/2.
\end{aligned}
$$
In particular $a-\chi>\ell>\gamma$, $a<q$,
$2q+1-2P-\ell=-\nu$, and $a-\gamma-\chi>0$.
Keep $M,L,A_0$ as in A, and choose $0<z<1/(100M)$
sufficiently small. With $k=(1+z)/T$ require
$$
 k(T-T_1)<\min\{\ell-\gamma,\ a-\gamma-\chi,\
        2(a-2\gamma-\chi),\ 1-\gamma\}.
$$
At $\nu=z=0$ the right side is $1-2h$, since $0<h<1/5$.
The left side is $(1+h/2)/(2-h)$. Strict inequality follows
from $2-11h+4h^2>0$ on $h<(11-\sqrt{89})/8$.
Thus the margins hold uniformly by compactness. Also keep
$k(3T/4-P-0.04)>0.20$, $kT_1>0.3$ and impose $k(2P+\nu)<1$
by fixing $\nu$ first and then $z$. Replace $0.001$ in the
long background price of A §6 by $\nu$, choosing $B$ large
as there. All remaining parameters follow A with these changes.
In particular $H\asymp b^\ell$.

## Recovery-length control

In addition to the one-cell conclusions of A §3 require cumulative
small disturbances on every subinterval of at most $2K$ cells
of the observed block to be bounded by
$C\sqrt K b^{-q}r_j$. The same exceptional estimate applies
to failure of either control on more than $\eta n$ levels.

Indeed use prefixes starting at any cell start and lasting
one cell or up to $3K$ cells, stopped also at block end and
observation. Subtract prefixes for general subintervals.
At each selected level choose either kind of prefix,
normalizing the longer by $\sqrt K$ additionally. The signed
stopped sum of A still has the exponential inequality.
Weights eligible at a jump grow by at least $b^P/\sqrt K$
from one selected level to the next. The sum-of-squares
comparison is therefore still valid. For the longer choice
sum the cell bounds for up to $3K$ cells, dividing by $K$
in the quadratic estimate. This increases by at most three
both the bound on the combined coefficient of a given finer
block at this selected level and the bound on the sum of
coefficients. The same reasoning applies to the background.
The block log moment in A still holds since
$H b^{-a+\chi}=o(1)$ and $a-\gamma-\chi>0$. The coefficient
sum is now $O(b^{-\nu})$ and the maximum is $O(b^{2q-2P})$.
The extra factor two per selected level in the union bound
is harmless. As in A this controls realized small disturbances,
also at random subinterval endpoints.

Use the original tracking argument of A, including the
one-cell bound for the caps. From the latest successful
dyadic forecast to the current observation in recovery there
are no more own jumps. The remaining small disturbances
modify the forecast by at most $C K^{3/2} b^{-q}\ell_j$,
by integration by parts with the new bound and time weight
at most $2K\tau_j$. This also covers the own jitter at success.
Corrections introduce $o(\theta)(1+2K)\ell_j$ as in A,
where $\theta=b^{-a}$. Replace the recovery tolerance by
$K^{3/2}\theta\ell_j$.

The decoder tries just those future boundaries among the
next $2K$ in $u+K\tau_j\mathbb Z$, with $u$ the block start.
This includes the actual target whenever still recovering,
since the duration in cells is less than $2K$. Conditional on
the other label's velocity offset, a fixed correction list
and the true data, the probability of its spatial test passing
is at most $4K^{1/2}\theta\le 6b^{-T_1}$. The regular test
is unchanged. The absolute constant in the false score
estimate can increase.

## Counting restarts

Use $8K$ in place of $4K$ in the definition of $E_i$ in
A §5. This changes only the constant in (5). Keep all the
same erasures and coarse charges, with the new $T_1$.
Replace the two extra charges of A §6 by $T-T_1$ on each
of the following two events:

1. The cell index in the block is below $6K$.
2. In the current and preceding $6K$ cells of the current
   block there is a long run in a line array or there are
   long runs in refinement arrays at **two distinct cells**.
   Use the respective thresholds of A §2 with the new parameters.
   Include unused arrays.

To see sufficiency suppose a surviving level is recovering
and has no coarse downgrade charge. The recovery began less
than $2K$ cells ago. If triggered by a coarser first ring,
that ring precedes its start by at most one cell, giving a
coarse charge by the classification in A §5. If triggered
by initialization or a line run it is covered by one of the
two new events. Otherwise the recovery was triggered by
a refinement run. Its refinement belonged to an earlier
recovery that started strictly earlier and within $2K$ cells
of that refinement. Its start is less than $4K$ cells back.
If that start was caused by a coarser first ring, the same
classification applies, as the age is below $8K\tau_j$.
The other possible causes are initialization, a line run
or another refinement run in a distinct cell. Each gives
one of the two new events. This reasoning also covers
a restart using the same aligned target time.

Use one independent refinement array per cell, since at
most one refinement is scheduled there. Before conditioning
on separation the first event, independent of the age pairs,
has probability $O(b^{\gamma-\ell})$. Conditional on grids
and potential times the second event has probability at most
$$
 C K b^{-a+\chi}+C K^2 b^{-2(a-\gamma-\chi)}
$$
by independence at distinct cells. It still uses disjoint
arrays across levels. Thus the cost of both extra events
in the moment bound is $1+o_b(1)$ per level, by the strict
margins. Full flags have the same extremely small probability
as in A and can still be charged together with the second event.

In A §7 the length-one endpoint discount and other nonfull
short discounts still use $zM<kT_1$, and the $E_i$ cost
is below $1-\gamma$ after multiplication by $k$. The long
pulse estimate retains its $0.20$ gain coefficient and
$k(2T+a+6)<7$ in the present range. The full interval
saving $z-z'$ is unchanged. This proves the same risk
bound and A §8 gives the conclusion since $\sigma<2$.
The quantitative bound on any shorter interval follows by
U up to $10/19$ and compactness of the remaining order range.
