# A geometric time-gap condition for affine-phase Holder regularity

Version PGC1, 2026-10-24. **Complete elementary extension and dependent
Holder corollary; separate whole review requested.** Root supplied the
recursive packing calculation, the counterexample worker reconstructed
it, and the author writes and checks it here. The geometry is not a
statement about the unrestricted kinetic kernel class.

The analytic dependency is APP1–APP6 in
`affine_phase_packed_switching.md`, frozen
`991651868e1c741cffb755a1ccae77ded86bd9ab`. Its complete separate
review is the preserved APP portion of
`affine_phase_packed_switching_audit.md`, originally frozen
`4eaccb2e59ddda0e3585458a35cbceb96500c9e9`; the same report now has a
separately attributed Cantor-example addendum, with whole-file hash
`f7cd9ddc14a6aa4514219c79f4bc63b4f38f6b9a`. That analytic theorem
and its explicit classical domain are retained unchanged.

## PGC1 — Exact gap property and its equivalence to some packing bound

Let {I_j} be countably many pairwise disjoint open subintervals of
(0,1). Fix one 0<kappa<1. The uniform phase-gap property is

\[
 \text{for EVERY interval }J\subset(0,1),\ |J|>0,
 \text{ there exists }j\text{ with }
 |J\cap I_j|\ge\kappa|J|.
 \tag{PGC1.1}
\]

The large fragment is a single interval, not a union of phase pieces.
The index j may depend on J, but kappa is fixed for the entire
partition. Endpoint conventions for J have no effect on any statement.

This property implies that the union of I_j has full Lebesgue measure
and that, for every theta satisfying

\[
 \frac{\log2}{\log2-\log(1-\kappa)}<\theta<1,
 \tag{PGC1.2}
\]

the following every-window packing inequality holds:

\[
 \sum_j|J\cap I_j|^\theta
 \le A_{\kappa,\theta}|J|^\theta,
 \quad
 A_{\kappa,\theta}=
 \frac1{1-2^{1-\theta}(1-\kappa)^\theta}.
 \tag{PGC1.3}
\]

Conversely, if the intervals cover (0,1) up to a null set and satisfy
the every-window packing bound with some 0<theta<1 and finite A,
then PGC1.1 holds with

\[
 \kappa=A^{-1/(1-\theta)}.
 \tag{PGC1.4}
\]

When this last value equals one, the assertion is understood literally;
it also implies the property for any smaller positive kappa. Thus,
among full-measure interval partitions, the existence of some packing
parameters is equivalent to the existence of a uniform positive
phase-gap fraction.

## PGC2 — Recursive proof, including all original fragments

Fix a test interval J. Select one fragment I_j intersect J having
length at least kappa|J|, and remove the ENTIRE intersection I_j cap J.
The two remaining child intervals, with lengths L1,L2, satisfy

\[
 L_1+L_2\le(1-\kappa)|J|,
 \qquad \max(L_1,L_2)\le(1-\kappa)|J|.
\]

Ignore zero-length children and repeat this procedure separately in
each remaining interval. The hypothesis applies in each child. Choosing
the first admissible index in an enumeration gives a definite countable
tree, though no measurable choice in J is required for this geometric
inequality.

By concavity of x^theta,

\[
 L_1^\theta+L_2^\theta
 \le2^{1-\theta}(L_1+L_2)^\theta
 \le q|J|^\theta,
 \qquad q=2^{1-\theta}(1-\kappa)^\theta<1.
 \tag{PGC2.1}
\]

Consequently the sum of the theta powers of all remaining node lengths
at depth n is at most q^n|J|^theta. The removed fragment at each node
has length at most that node's length.

Every positive original fragment I_j cap J is selected after FINITELY
many generations. Until selection it lies wholly inside one child
at every generation: removing another disjoint original interval
cannot split this fragment. But every depth-n child has length at
most (1-kappa)^n|J|. A fixed positive fragment cannot remain inside
such a child for all n. This verifies that the tree accounts for
ALL positive original terms in the packing sum, not just a chosen
subcollection. Each is selected only once, since its entire intersection
is removed.

Summing the removed theta powers over generations gives

\[
 \sum_j|I_j\cap J|^\theta
 \le\sum_{n\ge0}q^n|J|^\theta
 =(1-q)^{-1}|J|^\theta.
\]

Also the total remaining LENGTH at depth n is at most
`(1-kappa)^n|J|`. The points not removed belong to these remaining
intervals together with countably many tree endpoints, so they have
zero Lebesgue measure. Applying this to an increasing exhaustion of
(0,1) proves the asserted full-measure coverage. This part does not
assume coverage in advance.

For the converse, put L=|J| and M=sup_j|J cap I_j|. Full-measure
coverage gives sum_j|J cap I_j|=L. The supremum M is positive and
attained: only finitely many disjoint fragments can have length at
least M/2, and a maximizing sequence eventually lies in this finite
set. Since theta-1<0,

\[
 \sum_j|J\cap I_j|^\theta
 \ge M^{\theta-1}\sum_j|J\cap I_j|
 =M^{\theta-1}L.
\]

Comparison with A L^theta gives
`M>=A^(-1/(1-theta))L`, exactly PGC1.4. This uses the full-measure
condition; packing by itself, for a non-covering interval family,
would not imply the gap property.

## PGC3 — All-dimensional Holder consequence with one geometric parameter

Fix d>=1, s in (0,1), 0<lambda<=Lambda and 0<kappa<1. Retain all
target hypotheses and the explicit APP classical domain: local C1
in time and position and C2 in velocity with compact-continuous
derivatives, bounded measurable exterior velocity values, and the
essential norms used there. Assume that on each I_j the increment
coefficient has the form

\[
 k(t,x,v,w)=A_j(a_jt+b_j\cdot x,v,w),
 \quad a_j^2+|b_j|^2=1,
 \quad \lambda\le A_j\le\Lambda,
 \quad A_j(y,v,w)=A_j(y,v,-w),
 \tag{PGC3.1}
\]

with arbitrary admissible Borel profiles and independent choices of
phase vector on the different intervals. Suppose the intervals satisfy
PGC1.1. At times outside their union allow any original measurable
admissible coefficient. That complement is null by PGC2.

Choose explicitly

\[
 \theta_\kappa=\frac12\left(
 1+\frac{\log2}{\log2-\log(1-\kappa)}\right),
 \qquad A_\kappa=A_{\kappa,\theta_\kappa}.
\]

PGC2 verifies every hypothesis of APP with constants depending only
on kappa. Therefore there exist alpha in (0,1) and finite C, depending
only on d,s,lambda,Lambda,kappa, such that

\[
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C\bigl(\|f\|_{L^\infty(D)}+
                         \|h\|_{L^\infty(Q)}\bigr).
 \tag{PGC3.2}
\]

No invariance of f or h is imposed. Countably many switches and an
uncountable null accumulation set are allowed. Positive affine time
changes and time reversal preserve the gap fraction kappa, in agreement
with APP's kinetic scaling interface. The proof uses APP's finite
coarsenings, actual finite processes and deterministic test corrections;
it makes no new infinite-process assertion.

The gap condition is a substantial additional geometric hypothesis.
For N equal pieces in one window its best possible kappa is at most
1/N. The result therefore gives no constants uniform over arbitrary
rapid switching and no conclusion for the unrestricted target.
