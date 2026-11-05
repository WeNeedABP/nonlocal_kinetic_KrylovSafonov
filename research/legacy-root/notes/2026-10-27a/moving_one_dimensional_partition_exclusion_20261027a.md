# No nontrivial conserved label can be a translated one-dimensional Borel partition

Date: 2026-10-27. Author: `/root/physical_winners`.
Status: complete proper-class candidate; independent reconstruction requested.
This is an exclusion theorem for a specific subclass of LSP's possible
limiting partitions. It allows an arbitrary Borel partition in its scalar
argument, arbitrary predictable admissible kinetic coefficients, and a
deterministic translating coordinate of bounded variation. It does not
cover a general measurable chi(t,x).

## TPE1. Statement

Let (X,V,I) be as in FGR on a nonempty interval [0,T], in any dimension d,
with both initial label probabilities positive. Fix a unit vector e, a
deterministic real-valued BV function a on [0,T], and a Borel function
b:R->{0,1}. Then it is impossible that

    I=b(e dot X_t-a(t)) for dt tensor P-almost every (t,omega). (TPE1.1)

In particular, when d=1 a nontrivial exact spatial label cannot be a fixed
Borel function of X, or any translation of such a function by a deterministic
BV moving origin. No regularity of b, Markov property, full phase density,
or uniform-integrability assertion for the receiving laws is used.

The assertion concerns an exact conserved label with both masses positive.
It gives no quantitative alpha-small defect estimate for a general moving
partition. Its proof deliberately uses exact zero error before changing
measure and before applying a pathwise chain rule.

## TPE2. A scalar pathwise crossing lemma

Write a=a_ac+a_s, where the distributional derivative of a_s is singular
with respect to Lebesgue time; this includes its jumps. Let

    M=|D a_s|([0,T])<infinity.

If x:[s,t]->R is absolutely continuous and y=x-a is given its BV
representative, suppose b(y(r))=i for Lebesgue-almost every r in (s,t).
If y(s)<l<u<y(t), then

    Leb({z in [l,u]: b(z) != i})<=|D a_s|([s,t])<=M.      (TPE2.1)

To prove this, let A_i={b!=i} and take its Lipschitz primitive

    H_i(y)=integral_0^y 1_(A_i)(z)dz.

The one-dimensional BV chain rule decomposes H_i(y(t))-H_i(y(s)) into
its absolutely continuous part and a singular/jump part. On the absolutely
continuous part the derivative is

    1_(A_i)(y(r)) [x'(r)-a_ac'(r)]

almost everywhere, and hence vanishes. This formula is valid even though
H_i is only Lipschitz: the one-dimensional BV area formula implies that the absolutely
continuous derivative of y vanishes almost everywhere on the inverse image
of the Lebesgue-null set where H_i is not differentiable. Thus any
representative of H_i' gives the same absolutely continuous chain rule. The singular and jump parts are bounded
in absolute value by Lip(H_i)|D a_s|=|D a_s|. Consequently

    H_i(y(t))-H_i(y(s))<=|D a_s|([s,t]).

The left side is the Lebesgue measure of A_i between y(s) and y(t), and
contains its measure in [l,u]. This proves (TPE2.1). If a is absolutely
continuous, the right side is exactly zero; the scalar path need not be
monotone. A continuous differentiable kinetic path may cross back and forth
arbitrarily often without affecting this conclusion.

One may alternatively prove the same statement by first taking finite
piecewise linear approximations to the primitive and then using the
variation bound for the singular part. The BV formulation makes explicit
why a deterministic singular translation costs only its finite singular
variation, whereas arbitrary time dependence is not paid by this argument.

## TPE3. Both labels have positive-probability paths crossing one long interval

Apply FGR with any fixed finite Gaussian reset rate q>0. The new law Q is
equivalent to P, preserves both initial label probabilities, and therefore
preserves (TPE1.1). Its original jump component still has predictable even
bounds lambda,Lambda. The genuine reset component has constant rate q and
independent Gaussian receiving velocities.

Choose a compact initial phase box which has positive mass under EACH
label. Such a box exists by increasing exhaustion. Before the first reset,
the no-reset sublaw is the original P law times its deterministic exponential
survival factor. The original stable upper bound and cadlag compact
containment imply that there is an early time interval [0,t_0], with
0<t_0<T/4, and a fixed phase box, on which each label has positive total
pre-first-reset occupation mass. One can see this directly by restricting
to the compact initial box and to a uniformly small initial velocity
excursion; the even stable maximal estimate bounds its failure probability.

Choose delta>0 with t_0+delta<T and e^(-q delta)>3/4. At a first reset in
that early interval, restrict its pre-reset spatial point to the fixed box
and its new velocity to a small Gaussian box whose e component lies in
[L,2L]. This event has positive intensity for every fixed finite L.

For the original K-component alone, the stable maximal inequality,
conditionally on the complete reset history up to that time, gives

    Q(sup_(0<=r<=delta) |M_K(s+r)-M_K(s)|>L/4 | F_s)
                                              <=C Lambda delta L^(-sigma).

Here M_K denotes its symmetric-truncation velocity motion. The estimate
uses the upper bound, a split at jump size comparable to L, and the
small-jump maximal inequality. It remains valid when future coefficients
depend on all reset events. The probability of a further reset during delta
is 1-e^(-q delta). A union bound, with L sufficiently large, therefore gives
strictly positive conditional probability of BOTH no further reset and an
original velocity excursion below L/4. No unjustified independence between
that excursion and the future reset clock is needed.

On this event the projected velocity remains at least 3L/4 throughout the
interval. The projected spatial path grows by at least (3L/4)delta. The
initial projected position and the deterministic a(t) are bounded. Hence,
by enlarging L, BOTH label populations have positive-probability sample
paths whose scalar coordinate y=e dot X-a starts below and ends above a
single fixed interval J=[l,u] of length

    |J|>2M.

For example choose J to the right of every allowed initial projected
coordinate, with length 2M+1, and then take L large enough to cross its far
endpoint despite the bounded oscillation of a. All parameters are finite.
The reset Gaussian probability may be very small; positivity is sufficient
for this exact exclusion argument.

The maximal estimate concerns the K-component plus transport only on the
no-further-reset event. Its pathwise martingale decomposition under Q has
exactly the original K compensator, so this separation does not suppress
any unrecorded small jumps or large overshoots.

## TPE4. The two pathwise conclusions contradict each other

Outside one Q-null event, (TPE1.1) holds for almost every physical time.
Each of the two positive-probability crossing events therefore contains
paths on which the scalar lemma applies. Using one such path for I=0 and
one for I=1 gives, for the SAME deterministic interval J,

    Leb(J intersect {b=1})<=M,
    Leb(J intersect {b=0})<=M.

Their sum is |J|<=2M, contradicting its construction. This proves TPE1.

The argument is qualitative and does not need to couple the two crossing
paths or make them cross at the same clock. Their common fixed scalar
partition is what lets their separate pathwise statements be compared.
For a general chi(t,x), the two curves may meet a different slice of the
partition at every clock, and this comparison is unavailable. Thus the
exact remaining LSP obstruction must have genuinely time-dependent spatial
structure beyond a fixed scalar Borel partition in a BV translating frame.


## TPE5. A BV rotating affine frame is excluded as well

The fixed direction e in TPE1 may be replaced by any deterministic BV map
`e:[0,T]->S^(d-1)`. Thus an exact nontrivial label cannot have the form

    I=b(e(t) dot X_t-a(t))                            (TPE5.1)

with b Borel and both e,a deterministic BV. Here is the additional argument,
with the dependence on large steering velocities retained.

Choose an interior time and a short interval [s_0,s_0+2delta] on which the
TOTAL variation of e is less than eta, with eta>0 a sufficiently small fixed
number, say 1/100. Such an interval exists for any finite BV measure, by
choosing an interior non-atom and then shrinking. Fix a unit vector e_0
within eta of every e(t) on this interval. Restrict the original law at s_0
to a compact phase box carrying positive mass of each label. As in TPE3,
a first Gaussian reset in the early part of this interval has positive
probability of occurring at a pre-reset position |X|<=B, for one fixed B.
Use a Gaussian receiving box centered at L e_0 with radius L/8; its
probability is positive for every finite L.

On the positive-probability event of no further reset for delta and of an
original velocity excursion below L/8, the velocity is within L/4 of L e_0.
In particular over that interval

    sup |X|<=B+(5/4)L delta,
    e(t_end) dot [X(t_end)-X(t_start)]
                                  >=(3/4-eta)L delta.

The deterministic a is bounded. Taking L large, both labels can therefore
start below and finish above the SAME scalar interval J of length
`(1/4)L delta`; choose its left endpoint just to the right of all possible
starting values, and then enlarge L so the lower endpoint estimate reaches
its far endpoint. The constants B, delta, and the bound on a were fixed
before this enlargement.

Now y=e(t) dot X_t-a(t) is BV. Its singular derivative satisfies

    |D_s y|<=sup|X| |D_s e|+|D_s a|.

The proof of TPE2, applied to this y, gives for each label a wrong-color
Lebesgue bound on J of at most

    [B+(5/4)L delta] eta+M,
    M=|D_s a|([0,T]).

The two opposite bounds would imply

    (1/4)L delta<=2B eta+(5/2)L delta eta+2M.

For eta=1/100 the coefficient of L delta on the right is strictly smaller
than 1/4. A final sufficiently large finite L contradicts this inequality.
All actual jumps and the full stable residual remain present throughout;
the large reset event is only used through its positive probability.

This extension still concerns a fixed scalar Borel partition viewed in a
BV affine frame. It is not a regularity assumption justified for the
general LSP partition, and it does not exclude arbitrary time-dependent
spatial winner sets.
