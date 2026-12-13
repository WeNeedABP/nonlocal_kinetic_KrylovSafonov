# Author's verification of the order extension

**Version.** [Theorem 1 and Lemma 2](../proof/order_transition.tex),
Git blob `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b`.
[Exact target and review packet](../audit_packet.md), Git blob
`bdda749bc5b40d61276e056448b3602765f9dc9a`. The latter reproduces
the marked portion from the full launch blob
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`.

**Scope and provenance.** I wrote and checked the standalone argument
as the parent Codex agent. I checked the two pulses, simultaneous window
estimates, deterministic induction, long-mark corrections, entropy,
uniformity in the order, fixed-stage classical realization and
projection to general dimensions. This is a written self-review, with
separate reports linked below. No formal proof checking, expert peer
review or priority investigation is claimed.

## Reconstruction of the new step

Write $P=1/(2s)$ and $H=\min(P,2P-1)$. The strict uniform margin
$\min_I(H-P/2)>0$ follows by compactness and $P_->2/3$. This lets
us first choose $g,\nu,M,\eta,d_0$, then all the other design
parameters, then a single integer $b$, and only then consider $n$
arbitrarily large. For $q_m<1$ the relation
$q_{m+1}\le P-1/2+q_m/2-50\nu$ follows by $H\le 2P-1$, with
even more slack at $m=0$. For $q_m\ge1$ the right hand target
in (2) is $P$ and $H\le P$. Thus the iteration is finite and all
concentration constants may depend on its depth.

A coarser window has order $b$ child periods. Paying a full step per
period gives normalized standard deviation of order $b^{1/2-P}$.
For the improvement there are exactly three cases to account for.

1. In the next finer level, a child period is exceptional if it
   straddles the boundary, lacks its predecessor in the window, or
   either period is hit by coarser pulses or a large background mark.
   In the enlarged block only $O(\log b)$ such periods per axis
   are possible. At most $B+M+1$ nearby coarser levels enter this
   count. Earlier pulses and relevant background marks are covered
   by the long overlap count. With $O(\log b)$ rings each and mark
   size $O(b^\nu r_i)$, this costs $O(b^{2\nu}(\log b)^2)$ in
   normalized sum of squares.
2. In a nonexceptional child period, all partial sums of the
   external perturbations over it and its predecessor are bounded
   by $C b^{-q_m}r_i$. This includes arbitrarily short intervals and
   the level noises. Multiplication by the forecast time weight costs
   a constant in lattice units by integration by parts. The preceding
   two resets remove arbitrary incoming errors. Shifting one period
   adds the previous velocity residue to the forecast, because the
   two offsets are $A+kD'$ and $D'$. There is no added unknown
   fraction. Each chance of amplification uses at most its own
   longest minus run. Consequently a product of four independent
   sign factors, one per pulse in the two periods, bounds all the
   amplifications. The $b^\nu$ factor for translating forecast back
   to velocity is used only once. Squaring and truncating by the
   full-step bound gives the summand in (8) times at most
   $C b^{2\nu}(\log b)^5$, apart from the harmless noises.
   The sum in (8) is for all periods with a predecessor inside the
   window. It controls any path-dependent subset by positivity.
3. Levels at least two steps finer need no such savings. In parent
   units their summed effect is $O(b^{-(2P-1)+4\nu})$, by (9)–(10)
   with $p\ge2$. This dominates no step of the stated iteration.

Adding cases 1 and 2 gives (11), since the exceptional cost is
covered even when $q_m\ge1$. The two possible fluctuation exponents
are now $P-1/2+\min(q_m,1)/2-6\nu$ and $2P-1-4\nu$.
Both strictly exceed $q_{m+1}$. The argument on a retained $W_j$
never assumes that any other $W_i$ was retained.

## Simultaneous probability estimates

I checked the distinction between conditioning the clock counts and
conditioning the marks. Given the design, the background and all clock
times, the state before the next pulse ring depends only on the earlier
pulse outcomes. The next signed coordinate is symmetric, including
the bump. Its exponential with linear term $u x$ and penalty $u^2 x^2/2$
has conditional expectation at most one by the hyperbolic cosine
bound. For a fixed pair of offsets $h,p$, different $j$ use distinct
emitting levels $j+h+p$. The product for the selected stopped sums
is therefore a supermartingale even in overlapping time intervals.
On all the selected crossings with squares at most $v$ the exponent is
at least $k b^{2\nu p}/(2d)$. One must use deterministic thresholds and
include the square bounds in that event. Conditioning on the final
squares, on retained levels, or on future successes would not justify
this argument. Failures of the raw count bound can use a different
subset, because either those failures or the crossings account for
at least half the total failures.

The independence for (8) is on each parity of periods, before deciding
which periods are exceptional. The sign and count controls involve
only an interval of $B+M+1$ consecutive levels, so a residue class
gives independent tests. For the small background the bound on
$x_p/r_i$ uses $P-q_M\ge100\nu$, and $x_p^2/v_p$ has positive
growth exponent $2P-1-2\nu$ in $p$, with its prefactor paid by
$\lambda$. For a fixed $p$ different $j$ use disjoint bins.
The ceiling in the subset count causes no loss even for large $p$,
since fewer than $\lceil x\rceil$ failures means fewer than $x$
for $x>0$. The resulting geometric budgets sum to the stated losses.

## Recovering the observations

Short pulse lengths are charged by their maximum per source on its
own axis, using the average over its phase. The long-length estimate
instead uses the conditional peak clock rate. The lengths in that
estimate depend only on the drivers, never on the rounded state.
The background bins have the extra $M+1$ levels of protection.
Losing the last level of each long mark guarantees that at an affected
surviving level the mark is subsequent to both pulses. The actual
linear displacements can be subtracted. All later dependent fine
marks remain covered by the increment estimates on the original path.

The rounded list cost is at most $(1+2\eta)dPn$ in base $b$.
The bound follows by summing the exponents $(d+1)(P(e-i)+a+5)$
and counting sorted indices and ordered lengths. The total over
levels of the rounding weights is bounded by twice the number of
long marks. All losses combined leave at least $(1-12\eta)dn$
pairs for large $n$. For the wrong label the phase fixes $k$ and
the two torus offsets are still jointly uniform after the shear.
Independence is only needed over pairs for this wrong label.
The gap between $2a(1-12\eta)$ and $(1+2\eta)P$ exceeds $2\eta P$,
enough to sum over subsets and still pay for the rate $C(b)b^n$.
Selection by the sum of the two integrated risks and terminal risks
gives one deterministic design. No simultaneous-in-time good event
is needed.

## Passage to the original PDE

The early stopping cost is $O(C(b)t_0^2/\delta_n^2)=o(1)$,
paid once. After that cutoff the row error in the original stopped
occupation measures is bounded by twice the rate times the integrated
wrong-label probability. At fixed stage the excision of the small
ball costs $O(C(b)r_n^{d-\sigma})$. On the remaining finite measure
one can approximate the single decoder-selected row jointly under
both laws, preserving bounds and evenness, and choose one terminal
payoff approximating the terminal decoder. This does not assume the
smoothed paths have the original occupations.

I checked the backward equation using the flight change of variables.
The direction $(-sw,w)$ gives a quadratic remainder at the origin
after compensation, while the integral outside the unit ball uses
bounded values. The constant background acts by translations and the
annular perturbation is bounded at every spatial derivative order for
fixed stage. Two extra spatial derivatives allow differentiation of
the convergent integral series. For the stopped formula one can
truncate only the small background and retain all realized extra
jumps in the test path. No regularity of the auxiliary rounding rule
is needed. The full large-jump rate $c_\lambda<1/8$ is charged on
each auxiliary law, not deleted from the final kernel. The sign of
transport after reversing time and reflecting space is correct.
The resulting gap exceeds one half at the top and thus at common
interior times by continuity.

Integrating in the passive variables on the centered difference
introduces $c_{d,\sigma}$, canceled by dividing the multiplier by
that constant. Under the simultaneous dilation the new multiplier
is $\alpha^{-\sigma}$ times the old one at the dilated arguments.
Both operations preserve the ratio, and the gap is now at separation
$\delta_n/\alpha$. The proof only requires convergence for each
chosen tuple. The base dimension and ratio are fixed on the interval.

## Version history and verdict

* The [first TeX](../versions/first/proof/order_transition.tex) and
  [first packet](../versions/first/audit_packet.md) were each read
  by three separate AI reviewers. See [the probabilistic review](order_stress.md),
  [the referee report](order_referee.md) and [the phase review](phase_review.md).
  All three returned NO_GAP_FOUND.
* The [second TeX](../versions/second/proof/order_transition.tex) and
  [second packet](../versions/second/audit_packet.md) incorporated the
  full scheduled pulse convention in §4.1, the half-count reduction
  for mixed failures in §4.2, the block restriction on charges in
  §5.1, a page break and the interval example. I checked the diff.
  The [whole-proof review of this revision](order_final.md) found
  no gap. It raised a minor issue with interpreting the seminorm
  above first order.
* The current proof changes just two phrases in that revision.
  The Hölder seminorm divergence and the example use the requested
  $0<\alpha<1$. This removes the ambiguity about derivative-based
  higher-order spaces. I checked the diff and the entire argument
  including the original target. Any common modulus still contradicts
  the displayed pair of values with $\delta_n\downarrow0$.
  A [fresh review of the current version](order_release.md) returned
  NO_GAP_FOUND. The reviewer used the target in the packet. I checked
  the full launch file's Git identity and compared the marked excerpt
  to the prior checkpoint, TARGET.md and the three packets. Including
  the markers and final LF, the common SHA-256 of the excerpt is
  `7d7f139f5f4f69acb958d449f55d5f381259a66e15db5175ce656025c55afa69`.

**Verdict — NO_GAP_FOUND.** This covers Theorem 1 and its example,
including the failure of every common modulus under its hypotheses.
The upper limit $3/4$ is a constraint on this argument. The distinct
question of how many boundary points occur for a fixed tuple also
uses the earlier restricted results discussed in the
[order-set note](../notes/order_set.md).
