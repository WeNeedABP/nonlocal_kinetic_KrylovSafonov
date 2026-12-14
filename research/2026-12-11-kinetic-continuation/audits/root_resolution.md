# Resolution audit • 11 December 2026

**Verdict — NO_GAP_FOUND.** The general estimate is refuted. I checked
the [standalone source](../proof/counterexample.tex), Git blob
`3bcc0c4ab59f57c384413d8f1c098ac74f5d81a4`, against the
[exact target](../audit_packet_standalone.md). This is the writing
agent's own mathematical check. Separate AI reviewers examined the
[frozen three-part argument](../audit_packet.md) in
[report 1](referee1.md) and [report 2](referee2.md). Two further
reviewers received the full standalone manuscript and original
target without the previous verdicts. Their reports are
[manuscript audit](manuscript_audit.md) and [stress audit](stress_audit.md).
All four reported no material gap. The latter two specify the SHA-256
of the entire TeX and exact marked target. These are internal written
reviews. There is no claim of formal verification, external peer
review, priority or parameter classification.

## Logical scope and sources

One fixed $d=64,\ 2s=1/10000$ and one fixed pair of ellipticity
constants suffice. The proof chooses the bumps and $P,B$, then a
sufficiently large integer $b$, then $\lambda=b^{-512B}$ and
$\Lambda=\lambda+C(b)$. Only the number $n$ of levels varies.
For example the density estimate per level is obtained by multiplying
the maximum pulse intensity by the maximum noise density and by $d$.
The mixture of signs and integer choices has total weight one. The
sum over the levels that can hit $w$ is bounded by the last term times
$1/(1-b^{-P(d+\sigma)})$, and that last term uses
$r_j^{-1}\le 2b^4/|w|$. This specifies a single finite admissible
$C(b)$ irrespective of lattice offsets and the sender. Increasing it
to cover the separate rate and variation estimates is harmless.

No earlier regularity theorem enters. The stochastic inputs are
independent Poisson measures, their exponential and first moment
formulas, and finite variation change of variables. For a predictable
mark increment the expectation identity follows first for simple
predictable integrands by independent increments, then by approximation
and integrability. The infinite small-jump part is absolutely summable.
Approximations in finite Borel measures and the evolution series are
justified directly in §6. The proof needs no simulation, limit in the
family of solutions, or existence theorem for a rough kinetic operator.

## Fragile step reconstructed

The lattice tests observe the present state only. When $T$ is the
second pulse start, the forecast at time $s$ is $X_h+(T-s)V_h$.
One jump changes this by $(T-s)w_h$. A positive sign makes the target
variable integral before noise. Every subsequent negative sign
multiplies the old distance by at most two. Starting with the last
positive sign eliminates all dependence on earlier errors. Second
pulse main impulses perturb the position phase by at most
$200\log(b)b^{-2P}$ altogether. Small variation amplified by
$4b^{200\log 2}$ still costs less than $b^{-8000}/10$.

Here is why all the external marks really do fall within that budget
or admit correction. Consider the interval from the most recent start
$u$ of an unremoved test to the observation $t$. A pulse on this
same pair belongs to the reset cycle. On another axis of its level
only the noise affects this coordinate. Every finer pulse is paid in
full by $F_j$. Coarser pulses in this interval affect $j$. The short
ones either erase this test or contribute only noise with $j-i\le B$.
Every background mark above $r_{j+1}$ here affects $j$ as well,
and a short one erases the test. All smaller ones are paid by $F_j$.
Conversely, *every* long mark listed as affecting a surviving $j$
has endpoint $e>j$, hence time at least $t-2\tau_{j+1}$. Both
reset pulses end strictly earlier by the age deletion. The long marks
subtracted are therefore actual jumps inside the interval following
both resets. This justifies subtraction in the presence of nonlinear
feedback. It never requires reconstructing a hypothetical path.

I recomputed the losses including the baseline bin $i=0$ overcount.
For short pulse interference the union for a source pair is nested
and its maximum has tail at most $160(\log b)b^{-a}$. Length $a$ for
a background mark has mean count at most $C\lambda b^{2-a}$ per
bin. Long pulse contributions have mean count at most
$C(\log b)b^{2P-a}$ even at peak intensity. The exponential moment
for their combined length uses $2P-0.01 B<0$ and yields failure
exponent $0.99\cdot1.1=1.089$ up to an arbitrarily small loss.
The total normalized weight of a *single* pulse in the variation
bound is $O(b^{-996})$, with mean total weight for all marks
$O(n(\log b)b^{-995})$. Applying the exponential formula to this
sum handles correlations between levels. The young, sign, short
pulse, short background, long and variation failure exponents
before small losses are $1.6,2,1.6,2,1.089,200/64$. Thus $1.05$
is available for the union, uniformly in the observation time.

Endpoint and rounding losses together cost at most $3dN$ since
$\sum_j H_j\le2N$, with $N\le 1.1n/B$. For each remaining level
the sum of the spatial rounding errors is at most
$0.005\theta H_j$. More than $50n$ pairs survive. Sorted starting
indices and ordered compositions take exponential-in-$n$ many
possibilities. The net exponent for $d+1$ parameters per mark is
at most $65(1.1P+8008\cdot1.1/B)n<72Pn$. For a fixed list and
subset of $50n$ pairs the false label must pass $100n$ independent
uniform offset tests conditional on the true design variables,
phases and path inputs. Even after searching the lists and subsets,
the key exponent comparison is $730000<800000$. This conditional
argument takes place before the good design is selected. Tonelli
applies to the sum of risks for both starts and the terminal risks.
The final $b^{-1.02n}$ bound beats the $C(b)b^n$ rate. No simultaneous
all-times event is asserted.

## One classical equation and the actual norm

The early displacement estimate uses zero initial velocities and
$t_0/\delta_n=\delta_n$. Stopping pays the early error only once.
Use the two original stopped occupation measures to choose a smooth
extra multiplier in the permitted interval, with a common terminal
payoff. The integrated omission at the origin is bounded by
$C(b)r_n^{2d-d-\sigma}$, vanishing for the fixed tuple. Approximation
in the finite annular product measure may be carried out even if its
phase component is singular. Reflection preserves the bound and
the error since the mark measure and target are even.

The shear $y=x-sv$ keeps the full background a translation evolution.
Its generator maps one additional bounded uniformly continuous
spatial derivative to the required norm by the integrable first
increment at zero and bounded difference on the tail. This justifies
the lower endpoint derivative in the Volterra series, including the
minus sign on both terms. Boundedness of the perturbation in each
spatial norm needs only the smooth finite-annulus coefficients at
this stage. Finite-rate thinning and the jump formula give the
payoff bound first. The stopped comparison on the two original laws
then costs at most the already estimated rate discrepancy plus
$\lambda|\mathbb S^{d-1}|/\sigma<1/8$ per start. Large jumps have
finite count and bounded payoff increments. Their first moment is
never invoked.

The substitution $f(t,x,v)=U(1-t,-x,v)$ gives the required transport
sign and leaves $w$ unchanged. Set $K(t,x,v,v)=0$ on the unused
diagonal. Absolute convergence at every sender implies the stipulated
principal value. The background supplies the whole receiving tail.
The top derivative is one-sided, or the same construction extends
to slightly earlier backward times if desired. For large $n$ the two
values differ by more than $1/2$ on the top face, hence by at least
$1/2$ at a common time in $(1/2,1)$ by continuity. Their Euclidean
distance is $\delta_n$, and the right-hand data norms sum to at most
one. The same sequence defeats every positive exponent.

**Issues.** No repair required. The diagonal convention above is
immaterial to all inequalities and integrals. Neither the positive
small-order result nor any pending comparison on the earlier
variational route is a premise of the counterexample.
