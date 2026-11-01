# Independent audit of the two-fixed-focus ladder construction

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_packet_two_focal_compiler.md`, blob
`5d551fd5d638db09a8ce5379c3e6b9a495229cf4`.
Outcome: **PASS.** The lower bound is an actual compatible full-series
Sobolev-loss diagnostic, not a failure of spatial L2 or Holder regularity.

The two-write algebra is exact. Applying (-A,sA), free motion from s
to u, and (+A,-(u+1)A) restores the incoming spatial frequency and
changes the velocity frequency by precisely its free-motion increment
minus A. The outer pair likewise has total spatial write -N and
covariant-frequency write -N t_k, so its final velocity is N(t-t_k).
Neither identity uses a small-separation approximation.

All four types of physical mark bands are disjoint. Within one
geometric level the two listed subbands are separated; between levels
4A and A the former upper endpoint 1/(32A) is below 1/(20A).
The largest inner level is at most N^(1/p)/100, placing every inner
mark above 5N^(-1/p), while the first outer band is below
.6N^(-1/p). The second outer band is of size N^(-1) and is separate
for large N. The time cells for each outer band are disjoint as well.
Thus one coefficient has variation at most epsilon at every time
and mark, regardless of the number of subset histories selected.

The first outer flight has duration comparable to N^(-sigma/p) and
incoming velocity frequency comparable to N^(1/p). After its write,
the exact intermediate velocity is N(t+s t_k)+(t-s)delta. On the
buffered interval this is comparable to N, so a duration N^(-sigma)
and mark band N^(-1) pay the second stage uniformly. Both cosine
arguments remain bounded away from zero and from multiples of 2pi.

For a descending inner level A, its remaining positive sum lies in
[A,4A/3]. During the paired intermediate flight the velocity is that
sum plus sA plus the bounded common residual, hence stays comparable
to A. The displayed two subbands therefore have uniformly positive
cosine factors. Each flight costs only a structural damping factor,
and each time-times-mark-rate factor is constant. The sum of all
durations is a geometric series bounded independently of subset size.
The final free payoff is one fixed positive factor, not a factor
repeated for each level.

Every selected interaction consequently contributes c epsilon,
with two interactions per virtual subtraction and two for the outer
read. Negative cosine coefficients make every Fourier word positive.
Distinct base-four subset sums give disjoint terminal bins across
all cardinalities, and the outer time-cell count supplies the stated
N^(-1/p) factor. Summing their squared lower bounds yields
N^(-1/p)[1+(c epsilon)^4]^J with J=log_4(N)/p+O(1).
The resulting exponent loss and its restriction to high Sobolev
norms follow exactly as stated.

This audit also confirms the scope distinction: every individual
finite-N coefficient has bounded spatial Fourier support and hence
falls under the positive reset smoothing theorem with N-dependent
constants. The construction only excludes preserving the entire
fixed-order Sobolev range uniformly over the two-focus class.
