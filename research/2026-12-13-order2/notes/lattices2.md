# Limit of affine tracking and unweighted correction lists

13 December 2026. Auxiliary obstruction, self-checked. This does **not**
prove a positive PDE theorem above the order cut. It isolates two
separate constraints on the longer-period construction. The argument is
new for the tracking constraint. The list constraint adapts the scalar
covering calculation in the [earlier obstruction](../../2026-12-13-characterization/notes/allorders.md).
Here and below relative links are for a dated research notes directory.

## Model and conclusion

Put $\sigma=2s\in(1,2)$, $P=1/\sigma$, $h=2P-1$,
$\tau_j=b^{-j}$, $r_j=b^{-Pj}$ and $\ell_j=\tau_jr_j$.
Use $K,J$ positive integers, $J\to\infty$,
$H=(1+J)K=o(b)$ and $J=o(b^{1-P})$. A block at level $j$
has length $L_j=H\tau_j$, with recovery time $K\tau_j$
followed by regular time $JK\tau_j$. Let $T_j$ denote the start
of its regular part. Shift the whole periodic grid arbitrarily on each
level and each coordinate. The velocity modulus is $r_j$, the
position modulus $K\ell_j$, and the lines in the block, on one axis, are

$$
  \bar v=r_j(D_j+m),\qquad
  \bar x(t)=K\ell_j(A_j+l)+(t-T_j)\bar v,\qquad m,l\in\mathbb Z .
$$

The offsets $A_j,D_j$ need not be independent. They are the same
in successive blocks of a level. A raw hit means

$$
       |V_t-\bar v|\le u r_j,\qquad
       |X_t-\bar x(t)|\le z K\ell_j                                     \tag{1}
$$

for some line, where $u,z\in(0,1/8)$ are possibly unequal.
We show the following two facts.

* If $b^P u z\to\infty$, one fake broad mark suffices to pass
  the unweighted list test at most times for **every** state and
  **both** labels. This holds for arbitrary offsets and any fixed
  positive fraction of permitted pair losses.
* Suppose instead $Ju+z=o(1)$. On a parent regular interval where
  velocity stays within one parent step of a single line, raw tracking
  of that line and raw child hits at almost all times, with probability
  bounded below, require
  $u\gtrsim b^{-h}/J^2$ and $z\gtrsim b^{-2h}/J^3$.
  This assumes a nonresonant child velocity offset as specified below.
  It allows arbitrary feedback with symmetric jumps.

In particular, when $J=b^{o(1)}$, $P<3/5$ and $Ju+z=o(1)$,
these two requirements conflict. Indeed $P-3h=3-5P>0$.
This limits this family of strategies for $s>5/6$. It does not
exclude the borderline, resonant offsets, switching between several
lines during a block, a different time schedule, or a decoder using
likelihoods. For larger $J$ the same conflict holds if
$b^{P-3h}/J^5\to\infty$.

## List ambiguity

At level $j$ let $q=(t-T_j)/(K\tau_j)$. Its fractional part modulo
one is unaffected by block number, since $H/K=1+J$ is integral.
For $t$ uniform on $[0,1]$ it differs from uniform in total variation
by at most $K\tau_j$, even for arbitrary deterministic shifts.
Define $N=\lfloor u b^P/128\rfloor$. Except for a set of slopes of
circle measure $O(1/(Nz))$, the first $N$ multiples of $q$ are
$z/8$ dense on the circle.

For completeness, comparing $N+1$ multiples in $N$ equal intervals
gives integers $1\le m\le N$, $l$ with $|mq-l|\le1/N$.
Reduce $l/m=l'/m'$ to lowest terms. The first $m'$ multiples are
within $1/N$ of the $1/m'$ grid in some order. If $m'\ge16/z$ this
suffices, since $Nz\to\infty$. Otherwise $q$ is within $1/(Nm')$
of a fraction of denominator $m'<16/z$. Summing lengths gives
the asserted exceptional measure. The same density holds for
any $N$ consecutive integer multiples.

Consider the list rule as in the longer-period argument. At time
$t$, after a proposed correction of size $w$ and age $\alpha$, the
hit (1) is tested on $(x-\alpha w,v-w)$. For now take $\alpha=0$.
We use one background mark of bin zero affecting levels 1 through $n$,
with last level $n$, length $n+1$, enough for any total allowed
length $(1+\eta)n$ and any fixed short threshold once $n$ is large.
If zero age is disallowed take a sufficiently small positive age instead.

Fix a state $(x,v)$ and a label. Choose $p=v-w$ in a cube centered
at $v-e_1/2$ of side $c_d u$, with $0<c_d\le 1/16$ sufficiently
small to force $3/8<|w|<5/8$. In each coordinate construct nested
intervals for $p$ of lengths $u r_j/16$ at stages $j=1,\ldots,n$.
At any stage $j\ge2$, dividing the preceding interval by $r_j$ and
trimming its ends by $u/16$ leaves room for $N$ consecutive translates
$D_j+m$. On a good slope choose one for which

$$
 \left\|\frac{x}{K\ell_j}-q(D_j+m)-A_j\right\|_{\mathbb R/\mathbb Z}
                   \le z/8.
$$

Use the interval centered at this translated lattice point after
rescaling. The velocity test has error at most $u/32$ in its units.
The position calculation used the chosen nearest **lattice** velocity,
so the velocity interval causes no extra error. Skip the first level
and every bad slope, refining to any subinterval of the prescribed
length. The first refinement is possible for large $b$ at fixed $d$.
Alternatively start with the same side $u/16$ in every dimension
whenever $u\sqrt d\le1$. If dimension grows, first skip enough
levels for $r_j<16c_d$ before starting the argument. This costs
a fixed number of levels at each fixed $b,d$ as $n\to\infty$.

Rounding $w$ within $u r_n/(1000H)$ leaves all these nearest
lattice points unchanged. Taking age and its rounding error each
at most $z K\ell_n/1000$ preserves the spatial tests. The usual
common tolerance $u=\theta$, $z=\theta/K$ gives precisely these
mesh accuracies. The chosen size remains in bin zero for large $b$.
The age can be on the permitted mesh by starting with an arbitrarily
small strictly positive age of the indicated size. The left end of
the block and the pulse slot eligibility of any pair are independent
of the correction. For a decoder that drops the final affected level,
also skip that one.

For a time-uniform observation, the expected fraction of bad slopes
over all pairs is at most $C/(Nz)+O(K/b)$. The fraction lost to initial
incomplete blocks or recovery is at most $O(H/b+1/J)$ in expectation.
Dropping the first regular cell and a fraction $o(1)$ of every other
cell costs $O(1/(JK))+o(1)$ more. The initial finite skips cost
$o_n(1)$ at fixed $b,d$. Markov's inequality proves that, outside
a set of times of measure tending to zero as $b$ grows after $n$
in these estimates, either label can fit **every** state. Each label
can use its own correction. In the construction where the output
on simultaneous acceptance is zero, the integrated classification
error on label one is then bounded away from zero. This argument
does not apply to weighted selection between accepted labels.

## A tracking cost for arbitrary symmetric feedback

Let $V$ be the scalar component of a pure-jump martingale with
predictable increment-even density supported on the unit ball and
bounded by $\Lambda|w|^{-d-\sigma}$. Let $\dot X=V$ on this axis.
Allow all constants of this process to depend on $b$ and the dimension.
The grid shifts and offsets are deterministic or drawn before the
process starts, in which case assume the martingale properties for
the enlarged filtration. Fix an entire level-$j$ block with regular
part in $[0,1]$, and fix this coordinate. Let $E$ be the event that

1. the child offset satisfies
   $\|(J+1)D_{j+1}\|_{\mathbb R/\mathbb Z}\ge 1/4$,
2. on the entire regular part there is a single parent line with
   $|V_t-\bar v|\le r_j$ everywhere, and that same line passes (1)
   except on a subset of relative time measure at most $1/100$,
3. at all but a fraction $1/100$ of that regular time the corresponding
   child test (1) passes with some line in its then current **regular**
   block at level $j+1$.

Using another fixed small loss in place of $1/100$ only changes
constants. We need only this one parent interval. If $\Pr(E)\ge p_0>0$
uniformly for all large $b$, and $Ju+z\to0$, then
$$
                    u\ge c(p_0)b^{-h} J^{-2},\qquad
                    z\ge c(p_0)b^{-2h}J^{-3}.                       \tag{2}
$$
This is a conditional obstruction for the raw trajectory, with no
subtraction of large marks. It uses no global estimate for the chance
of the event in this or any other construction.

### The child blocks force oscillations

Rescale time by $L_j$, starting at the beginning of the regular part.
Thus the interval has length $J/(1+J)$ and child blocks have length
$1/b$. Group consecutive complete child blocks into disjoint triples,
discarding partial and unmatched blocks. There are at least $b/4$
triples for large $b$. On $E$ at least $b/5$ triples have a child
hit in each of the second and third blocks, since an entire empty
block costs $1/b$ in rescaled time.

In each such triple the oscillation of $V/r_j$ on the last two
blocks is at least
$$
                         g=\frac{b^{-P}}{100(1+J)}.
$$
Otherwise the velocity indices of the two hits must agree, because
$2u+1/(100(1+J))<1$. Denote the common child lattice velocity
by $v'$. Over the interval between the two hits,
$|V-v'|\le r_{j+1}(u+1/(100(1+J)))$. By integrating, the change
in $X-tv'$ divided by $K\ell_{j+1}$ is at most
$2(1+J)u+2/100$. But the two spatial tests imply that this change,
modulo integers, is within $2z$ of $-(1+J)D_{j+1}$ because consecutive
child forecast times differ by $H\tau_{j+1}$. For large $b$ this is
impossible by condition 1.

### A martingale bound for excursions from a narrow strip

We use a bounded scalar martingale $M$ in the rescaled time interval.
For any candidate parent velocity $\bar v$ with
$|V_{\rm start}-\bar v|\le r_j$, start $M$ at
$(V_{\rm start}-\bar v)/r_j$. Include only the subsequent component
jumps of magnitude at most $2r_j$, divided by $r_j$. Stop on first
exit from $[-1,1]$. This is a martingale bounded by 3 in absolute
value. The deleted large component jumps have zero compensator by
evenness, and are of finite rate. One can stop instead on first
exit from $[-3/2,3/2]$ to avoid any boundary issue, obtaining a
bound of 4. On the tracking event for this candidate there is no
deleted jump and no exit with this latter convention. Consequently
$M=(V-\bar v)/r_j$ throughout that event. The possible velocities
are at most three, enumerable at the start. For missing choices set
$M=0$. Sum estimates over these three martingales, so no future
choice of a line enters a stopping rule.

Fix $g\le w\le1$. In each first block of a triple take a deterministic
test time $a$, and let $F$ be the event that $|M_a|\le w$ and the
last two blocks of the triple have oscillation at least $g$.
Then
$$
                            \sum_{\rm triples} \Pr(F)\le C w/g^2 .
$$
Indeed use the convex function $f(x)=x^2$ on $[-2w,2w]$ continued
affinely outside. On $|M_a|\le w$ a move of at least $g/3$ from
$M_a$ has tangent remainder at least $g^2/9$, even with overshoot.
Stop at the first move exceeding $g/3$ or the end of this triple.
Such a crossing occurs on $F$, by the triangle inequality. Right
continuity gives at least $g/3$ at the crossing. Optional sampling
kills the linear tangent term. By convexity the expected increase
from $a$ to the triple end dominates the stopped increase, and the
increments of the expectation telescope with nonnegative gaps.
The full increase is at most $16w$ by boundedness of $M$.

Integrate in $a$ and sum over candidate martingales. Thus on $E$
the expected time spent with the tracked velocity error at most $w$
in first blocks of successful triples is at most $Cw/(b g^2)$,
where expectation includes the event indicator. Set
$w=c_0(p_0)b g^2$ with $c_0$ small. Then $g\le w\le1$ for large $b$
since $J=o(b^{1-P})$ and $P>1/2$. The union of those first blocks
on $E$ has length at least $1/5$. Even after removing the parent
test failures, the expected rescaled time on $E$ with
$|M|>w$ for the tracked candidate **and** a parent hit on that
same line exceeds $p_0/10$. Hence $u\ge w$.

### A strip crossing bound for the position

Write $Y=(X-\bar x)/(r_j L_j)$ for the tracked line. On this event
$Y'=M$ almost everywhere in rescaled time, and any parent hit on the
line satisfies $|Y|\le z/(1+J)$. For a bounded martingale as above,
the expected number of excursions starting by reaching $w$ from
below $w/2$ is at most $C/w$, including one possible initial
excursion. This follows from the elementary upcrossing argument.
Buy on first falling below $w/2$ and sell on next exceeding $w$,
then repeat. On every completed trade the gain is at least $w/2$,
the unfinished loss is bounded by 8, and any finite number of
stopped trades has expectation zero. Pass to the limit. Using
successive strict crossings and first entrance times also covers
càdlàg paths with jumps and time intervals at the boundary values.

During each part from exceeding $w$ until dropping below $w/2$,
$Y$ is increasing with derivative at least $w/2$. The time there
with $|Y|\le z/(1+J)$ is at most $4z/((1+J)w)$ independently of
the intercept of the chosen line. The negative excursions follow
by applying the same argument to $-M$. Summing over candidates
bounds the expected time just shown to exceed $p_0/10$ by
$Cz/((1+J)w^2)$. This proves (2).

## Scope of the obstruction

The statement is conditional on event $E$ with fixed positive
probability. In particular the offset condition is natural for
independent uniform velocity offsets, since it alone has probability
$1/2$. If tracking and child hits as in conditions 2 and 3 have
joint probability tending to one, the condition on $E$ then follows.
No such conclusion for general rules or arbitrary offsets is asserted.
The argument uses the affine trajectories on consecutive child blocks
and the subset of times with uncorrected hits. A design allowing
frequent wholesale changes of parent line during its regular stretch,
or implementing exact resonance at all child restarts, would require
a further argument. A genuinely different decoder need not search for
a single correction that merely satisfies the raw tests.

