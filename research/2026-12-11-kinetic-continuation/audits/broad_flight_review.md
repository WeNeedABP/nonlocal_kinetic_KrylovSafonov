# Independent review of BFO39, version 1

**Verdict — NO_GAP_FOUND for the restricted classical theorem.** At each
fixed tuple in the stated small-order sector the proof gives existence
of a positive Euclidean exponent and a finite uniform bound. It neither
identifies a quantitative exponent nor settles all orders. This review
is a written reconstruction.

## Scope and versions

I checked both of the following sources in full, in
`research/2026-12-11-kinetic-continuation/notes/`.

- `broad_flight_original_holder.md`, Git blob
  `c7537e36a06818053277ed0b7b95f4f158860832`, 15,847 bytes, SHA-256
  `44bee97a2038e6a19151859bd526a1387efd825c97e4f401e7c2fd0724a36873`.
- `kinetic_occupation_compactness.md`, Git blob
  `468ce0fb22a01da028b84de90ea0b6638959d55a`. I reconstructed its
  weighted energy, frequency averaging, absorption and compactness in
  a separate review of that blob.

I compared the result to the marked original target and checked the
same-time argument in STF `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`,
the common-velocity inequality in SPR35
`38964f4d982e8d9c0745faa7ac9ad0a7fbc78ec3`, and the scope statements of
ASH29 `4cb588b3b00b872aac4c22cea02941683ebfabaa` and its review
`80966dfc690c4407777ee4ef92d834b16dd43209` for context. Those historical
theorems are unnecessary for the implication proved here.

The classical interpretation used here and in STF gives continuous
transport derivative and individual compact interior first derivative
bounds. The latter give uniform integrability at small marks for each
individual input because $\sigma<1$. No common derivative bound over
the sequence is used. No smoothness or even continuity is required for
the original multiplier. The argument does not justify treating an
arbitrary a.e. solution as classical.

## 1. The occupation argument

**Normalization and process.** One can normalize the physical unit-time
law by multiplying both $X,V$ by $k=(\sigma/\lambda)^{1/\sigma}$.
The new increment rate has multiplier $k^\sigma q(t,x/k,v/k,w/k)$,
with background $\sigma$ and the same contrast. This preserves time,
boundedness of the starting set and spatial overlap after change of
variables. At each stage the excess over the background is supported
on a finite annulus. Dominate it there by a deterministic finite-rate
proposal and accept using a fresh uniform mark at the left state.
Successive construction is measurable and the jump measure has the
required predictable compensator. Neither the proposal rates nor the
annular radii need to stay uniform over stages.

**The first selected jump.** On the eligible pre-state set, the
background density on $B_{D/h}$ in absolute postvelocity $u$ is at
least $\sigma h^{d+\sigma}(D+R)^{-d-\sigma}$ for $h\le1$ away
from the null diagonal. Hence the desired subdensity
$c h^\sigma 1_{B_{D/h}}(u)/|B_{D/h}|$ is dominated for a fixed $c>0$.
The pre-state condition holds with probability at least $1/2$ by
the maximal inequality and integrated flight. The probability of any
previous selection is at most $ch^\sigma$. The compensator of the first
selected atom therefore has time marginal between
$ch^\sigma ds/4$ and $ch^\sigma ds$ for sufficiently small $h$.
Given the accepted prehistory and time its $u$ is uniform. Exactly
one record at most is counted.

To justify restarting, one may insert the selected atom in the marked
background Poisson measure, using the Poisson sum identity first over
finite annuli. For each such annulus the identity follows by conditioning
on its Poisson count and integrating one of the independent points.
The rest of the driving noises remain present. The first-selection
indicator before insertion and the eligibility depend only on the past.
The future is then run with unmodified independent increments from
the new state. Exhaust the mark space by annuli for nonnegative
functionals. This avoids any continuity assumption on the acceptance
rule when small jumps are present.

**Retaining a submeasure.** Write $r=h^{1/\sigma}$. For every launch
the conditional probability of failing the velocity bound is at most
$C(2h)(Br)^{-\sigma}=2CB^{-\sigma}$. Choose $B$ large at the fixed
tuple. The retained event refers to the future. The argument only uses
domination of the retained joint occupation by the unrestricted one
and this conditional probability bound. It never applies KOC39 to a
process conditioned on the retained event. Since the observation time
has density $1/h$ in its window, the normalization by $ch^\sigma$
gives exactly the occupation domination by a factor $ch^{1+\sigma}$
in the stated direction.

**Uniform density control.** At a fixed launch record before drawing
the postvelocity, a regular grid of side $r$ gives piece probabilities
$p_j\le C(hr)^d$, $\sum p_j=1$. On each piece the coordinates
$$
  \tau=(t-s)/h,\quad y=(x-x_0-h\tau u_j)/(hr),\quad
  z=(v-u_j)/r
$$
obey $dy/d\tau=z$ and preserve the normalized rate because
$hr^{-\sigma}=1$. The starting $z$ lies in a fixed ball. Both $z$
and $y$ stay bounded on retained paths up to time two. Apply KOC39
on $[1,2]$ after a fixed kinetic dilation to the unrestricted future
with a smooth nonnegative velocity cutoff at least one on that ball.
The retained density in $(\tau,x)$ thus has squared norm at most
$C(hr)^{-d}$ on the tube of radius $C hr$. At each fixed $\tau\ge1$
the tube centers form a grid of spacing at least $hr$, giving bounded
overlap. Consequently the squared norm of the mixture is at most
$$
 C(hr)^{-d}\sum_j p_j^2\le C(hr)^{-d}\max_j p_j\le C.
$$
This bound is uniform in the prehistory, launch time, stage and $h$.
Averaging over prehistories and weighting by the normalized time
rate retains the bound by Jensen. Densities are available jointly
almost everywhere, for instance by taking the Radon–Nikodym derivative
of the joint measure in $(s,\tau,x)$ and disintegrating. The map to
$(t,\tau,x)=(s+h\tau,\tau,x)$ has determinant one. Cauchy–Schwarz
in $\tau\in[1,2]$ gives the required uniform $L^2(dt\,dx)$ norm.
No trace of an $L^2$ function at a fixed time is used.

**Measurable sets and order of limits.** The ideal flight endpoint is
uniform on $B_{\tau D}(x_0)$, which covers $B_{M+1}$ and has volume
at most $|B_{2D}|$. Its actual position differs on retained paths by
at most $2Bhr$. For each $u$ use the conditional probability lower
bound before averaging the nonnegative ideal test. Transferring the
lower time rate to the trimmed interval is valid for all small $h$
because $s=t-h\tau$ then lies in the permitted launch interval.
This proves (2). Given a positive-measure Borel set, first trim and
choose a fixed nonnegative continuous approximation with both the
$L^1$ and $L^2$ errors sufficiently small relative to its measure.
The $L^2$ bound just proved is independent of $h$. Only now choose
a small $h$ to control the modulus term. The resulting positive lower
bound on original mass is uniform in the sequence for this one set.
It may depend badly on the set. A zero set of any strong $L^1$ limit
would contradict this bound after restriction to a bounded box and
trimming. Take simultaneous subsequences for the two sequences of
laws. The minimum is continuous in $L^1$ of the pair, and two a.e.
positive limits have strictly positive overlap on a finite box.

## 2. From failure of the target to the stopped processes

**Essential bounds and time regularity.** The essential bound controls
the continuous solution everywhere in the interior. For a fixed mark
cutoff inside the local velocity buffer, Fubini gives the absolute
outer-tail bound for a.e. $(t,x)$ and every buffered sender there.
At a.e. sender the source is also bounded. Use evenness to take the
inner extremal bounds over all admissible rows. They are continuous
by domination with a local first derivative times
$|w|^{1-d-\sigma}$ near zero. Thus the inequality for transport
extends everywhere in the buffered region without evaluating the
source or an exterior representative at a special point.

Suppose the equal-time estimate holds at one $0<\alpha<\sigma$.
In the translated characteristic frame the penalty grows with powers
$q>\alpha$ and $q/p>\alpha/p$ in the two scaled variables. Winners
are uniformly interior at scale $(r^p,r)$ and deviate from the center
value by $O(r^\alpha)$. At a winner the transport of the penalty is
$O(r\,r^{\alpha-p})=O(r^{\alpha-\sigma})$. Its velocity integral
has the same order by a change of scale, using $q<\sigma$ at infinity
and $\sigma<1$ at zero. Compare only on a fixed inner mark ball and
carry the absolute outer bound. At a maximum the spatial derivatives
match those of the penalty and the inner velocity increments are
bounded above by the penalty increments. The maximum in time has
upper derivative bounded by $C(r^{\alpha-\sigma}+1)$, and the
minimum has the opposite inequality. Integration over $l=r^\sigma$
gives the characteristic estimate. Uniform buffers for short flights
follow from the difference between the target and slice patches.
The equal-time comparison of the residual spatial displacement
$O(|\Delta x|+|\Delta t|)$ and the velocity displacement now gives
Euclidean exponent $\alpha/p$. Larger separations use boundedness.
Thus failure of every positive exponent forces the stated sequence.

**Normalization and buffers.** The caps $t_n<1$ make each enlarged
patch lie in a compact interior part of the original domain. The
weight is bounded below on the offending patch. For $A_n\le2$,
near maximality gives $R_n^{\alpha_n}\ge(1-o(1))S_n/2$ and
$$
 A_n^{-2}R_n^{-\sigma}\le
 (1-o(1))^{-2}S_n^{-2} R_n^{2\alpha_n-\sigma}\longrightarrow0.
$$
The backward time and central flight cost at most $O(b_nR_n^{-\sigma})$.
Velocity displacement on the stated box is at most
$c b_n^{1/\sigma}\le c b_n$, and its additional spatial displacement
at most $c r_n^\sigma b_n^{1/\sigma}$. This proves the weight lower
bound. The precise coefficient $2^{\alpha_n/\sigma}/(1-o(1))$
in (4) tends to one at the fixed tuple.

One can also avoid using any prior finiteness of a spatial seminorm
by choosing $0<\delta_n$ at most the offending distance, replacing
$\rho$ by $\rho+\delta_n$ in the quotient, and setting $r_n$ to the
chosen pair's distance plus $\delta_n$. The offending quotient loses
at most $2^{\alpha_n}$. The rescaled bound then uses
$(1+\rho)^{\alpha_n}$, sufficient for the same terminal moment
argument. This alternative is unnecessary with the stated classical
interpretation.

**Backward sign and row realization.** Differentiating in the new
variables yields the original transport times $-r_n^\sigma/A_n$.
The generator in rescaled velocity contributes $+r_n^\sigma/A_n$
times the original collision term. The original and substituted
tails at $|w|>cR_n/4$ cost $O(A_n^{-1}R_n^{-\sigma})$, and the
source costs $r_n^\sigma/A_n$. Both vanish by (3). The inner
receivers lie inside the unchanged half box. After extending the
extremal inequalities by continuity, remove the innermost marks
with an error tending to zero for this individual input. On the
remaining annulus the lower and upper extremizers are measurable
even rows obtained by the sign of the paired second difference.
A measurable scalar interpolation realizes the nearest allowable
value to the desired generator, accounting for the fixed background
outside. If the interval collapses either row works. No equality of
the selected row and the original kernel is needed. The proof
compares the original tails before the substitution and charges
both tails. The auxiliary process always evaluates the chosen
cutoff at its actual exit state.

## 3. Contradiction and dependence of constants

For either process, an exit by time one requires a velocity excursion
of size comparable to $R_n$, by integrated flight and bounded starts.
The maximal bound gives probability $O(R_n^{-\sigma})$. On either
exit the squared stopped difference costs at most $16/A_n^2$, so
its expected contribution tends to zero. On joint nonexit (4)
applies. The full terminal distances have a uniform moment of order
$3\sigma/4$ from the same maximal inequality. For instance with
$W=1+\rho$ the bound
$\mathbb E W^{2\alpha_n}\le(\mathbb E W^{3\sigma/4})^{8\alpha_n/(3\sigma)}$
tends to one. The two independent stopped values have mean difference
$1+o(1)$. Their variances sum to the variance of the difference
and therefore vanish separately.

The bounded drift error then makes each terminal stopped martingale
small in $L^2$. Its isometry includes all jump increments up to and
including the stopping jump. The integrand uses the predictable
left state. Square integrability follows at each stage from the
cutoff bounds and local first derivatives. The martingale bound at
each earlier time follows by contraction of conditional expectation,
giving (6). At senders $|V|\le R$ before exit use the common clipped
field and compare to its average over $B_1$. Jensen and the lower
kernel bound give at most twice the sender squared error plus
$2(1+R)^{d+\sigma}/(\lambda|B_1|)$ times the energy density.
Before and after jump states agree at Lebesgue-a.e. time. The omitted
part of each full occupation costs the exit probability plus
$C R^{-\sigma}$ since the averaged field lies in $[0,1]$.
Take $n\to\infty$ at fixed $R$ before sending $R$ to infinity.
The sum of errors controls half the minimum-overlap integral, which
contradicts Section 1.

The dimensional order threshold is needed through KOC39. All further
constants may depend on the fixed tuple, and none require a fixed
annular rate, uniform classical derivative norm, particular law
selection for the original measurable row, or kernel regularity.
When the KOC39 absorption fails this proof has no replacement for
the compactness and tube density bounds.
