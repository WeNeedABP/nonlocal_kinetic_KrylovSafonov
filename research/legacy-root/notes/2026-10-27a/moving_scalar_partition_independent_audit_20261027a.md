# Independent audit of the BV affine-frame scalar-partition exclusion

Date: 2026-10-27. Reviewer: `/root/fresh_noise`.
Verdict: **NO_GAP_FOUND** for the frozen source's stated proper class.

Frozen source:

- `moving_one_dimensional_partition_exclusion_20261027a.md`, blob
  `d3d0315eb644ee7bea8308243ba6dc2f21f5422a` (TPE).

The complete proof and `finite_gaussian_reset_equivalence_20261027a.md`
(FGR) were read and reconstructed. The reviewer shares the LSP/TCR research
context but did not supply the scalar primitive proof or the reset-crossing
construction. TPE1--4 were first audited at blob
`f1efb23f762153e0d01c77994f70e582b7d821a6`. The reviewer then suggested the
BV rotating-frame extension; its completed TPE5 proof is separately checked
below. The argument does not cover a general measurable moving partition
chi(t,x), and no stronger conclusion is certified here.

## TPA1. Exact scalar BV crossing argument

For A_i={b!=i}, its primitive H_i(y)=integral_0^y 1_(A_i) is monotone
and 1-Lipschitz. If y=x-a, with x absolutely continuous and a deterministic
BV function, then the singular part of Dy is exactly -Da_s. Composition
with a Lipschitz scalar function has variation measure bounded by |Dy|.

The absolutely continuous derivative of H_i(y) is zero almost everywhere
under the assumption b(y(r))=i for almost every r. The source's chain-rule
sentence can be read precisely as follows: for scalar BV y the area formula
implies y'_ac=0 almost everywhere on the inverse image of the Lebesgue-null
set where H_i lacks a derivative. Off that set the ordinary a.e. chain
formula gives H_i'(y)y'_ac, which vanishes because H_i'(y)=1_(A_i)(y)=0
at the stipulated good times. Thus every remaining part of D(H_i(y)) is
singular and bounded by |Da_s|.

This also supplies a direct rigorous BV justification when a has a Cantor
part or jumps; treating y itself as absolutely continuous would be too
narrow. With the usual BV representative and endpoint atoms included,

    H_i(y(t))-H_i(y(s)) <= |Da_s|([s,t]).

If y(s)<l<u<y(t), the left side contains the entire Lebesgue measure of
A_i in [l,u]. No monotonicity of y and no special value of b at the two
endpoints are needed. This proves the scalar crossing lemma.

## TPA2. Equivalent Gaussian reset construction

For completeness, the load-bearing part of FGR was rechecked. With
a_t(w)=q gamma(V_(t-)+w)/K_t(w), the compensator integral of a is exactly q.
Its jump sum is finite almost surely by compensation. Expanding the
nonnegative product of (1+a) into ordered-jump sums gives expectation
sum_n(qt)^n/n!=exp(qt); hence the compensated product is a true positive
martingale. It preserves the initial tagged law and yields an equivalent
probability law with jump compensator K+q gamma(v+w).

Independent marking gives a genuine reset measure with deterministic
receiving compensator q gamma(v')dv'dt. The complementary component retains
the original predictable even K. Thus the physical path under the changed
law is the original stable-comparable component plus actual finite resets.
The exact zero-error label identity survives by equivalence, without a
bounded-likelihood estimate or any weak-limit passage.

The no-reset sublaw is exp(-qt) times the original path law. This follows
by multiplying the likelihood product by the conditional probability of
marking none of the jumps as resets. It justifies the use of the original
compact-containment estimate before the first reset.

## TPA3. Both labels cross the same deterministic interval

Increasing phase boxes eventually have positive initial mass under each
label. The stable upper bound and a small initial time interval then give
positive pre-first-reset occupation in a single compact phase box for
each label. The independent reset receiving density is strictly positive
on every prescribed finite velocity box, even when its center is large.

After selecting reset velocities with e component in [L,2L], the original
K-component has a conditional maximal-displacement bound
C Lambda delta L^(-sigma). This is valid for predictable coefficients,
including those depending on all previous resets. The probability of a
further reset is 1-exp(-qdelta). A union bound, with delta small and then
L large, pays both bad events and leaves positive probability. Independence
between the two events is neither needed nor assumed.

On the resulting event the e component of V is at least 3L/4 throughout
the crossing interval. The pre-reset spatial point lies in a fixed compact,
and a is a fixed bounded BV function. Increasing L therefore forces the
coordinate y=e.X-a to start below and finish above one fixed interval J of
length greater than 2|Da_s|([0,T]). Exactly the same interval works for both
labels; the two paths need not cross it at the same clock.

The exact label property holds outside one null set of paths, for almost
every time. Each positive-probability crossing event consequently contains
a path to which the scalar BV lemma applies. The low-label path bounds
Leb(J intersect {b=1}) by |Da_s|, while the high-label path bounds the
complement by the same number. Adding these estimates contradicts the
chosen length of J.

## TPA4. The added BV rotating-frame extension

For deterministic unit-vector BV e(t), choose a short interior interval on
which its total variation is below eta=1/100, as is possible around a point
that is not an atom of the finite variation measure. Shrinking the interval
also pays the no-further-reset probability. One unit vector e_0 is within eta
of all e(t) there. Positive compact phase mass for both labels at the chosen
initial time follows from conservativity; one may additionally condition on
no earlier reset, whose sublaw is a positive deterministic multiple of the
original law. Thus the use of the original law at that time is legitimate.

The reset box of radius L/8 centered at L e_0 and the original-component
excursion bound L/8 yield |V-Le_0|<=L/4 over the crossing interval. Therefore
sup|X|<=B+(5/4)Ldelta, while projection of the net displacement onto the
final e(t) is at least (3/4-eta)Ldelta. Initial projected positions and the
translation a(t) have bounds independent of L. Hence the same interval J,
starting just beyond all initial scalar values and of length Ldelta/4,
is crossed by positive-probability paths of both labels for all large L.

The BV product rule, using continuity of X, gives

    |D_s(e.X-a)| <= sup|X| |D_s e|+|D_s a|.

Thus the wrong-color measure in J is bounded for each of the two paths by
[B+(5/4)Ldelta]eta+M. Summation would imply

    (1/4)Ldelta <= 2B eta+(5/2)Ldelta eta+2M.

Since (5/2)eta=1/40<1/4, a sufficiently large finite L contradicts it.
Both the steering effect and the singular rotating-frame cost scale with
L, and the source retains their coefficients correctly. There is no hidden
assumption that the frame's singular cost is independent of the large reset.

## TPA5. Scope

The result excludes arbitrary Borel scalar partitions in a deterministic
BV rotating and translating affine frame, in any dimension. It includes
fixed spatial partitions in dimension one. This is a genuine
proper-class exclusion of possible LSP limiting labels: no Lebesgue density,
Markov uniqueness, regularity of b, or limiting-law trace transfer enters.

For a general chi(t,x), the two paths can encounter different scalar
partitions at their respective clocks, and the common-primitive comparison
is unavailable. That is the explicit remaining limitation, rather than
an omitted endpoint or a hypothetical full-density claim.
