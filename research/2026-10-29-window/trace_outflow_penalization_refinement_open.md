# A smooth penalization route for the raw Cauchy outflow interface

Date: 2026-10-30. Author: `/root/receiver_trace`.
Status: OPEN refinement of CEO. The algebraic commutator bound and
the pathwise suppression mechanism below are identified; the full
classical-approximation and limiting argument has NOT been independently
audited or promoted to a theorem.

Sources: CRH `6625bcf793e63f5a8983f6f703e3dc962cf0ff08` and CEO
`631a80812f4f0f5da586f434f0db6c456a262f91`, with the exact paths in
their source headings. This note leaves CRH's compact-original-time
scope unchanged.

## OPR1. A global velocity cutoff has only a logarithmic commutator

Keep sigma=1 and the positive reciprocal live cone. Let chi(r) be
smooth, compactly supported strictly inside that cone, and equal to
one on a smaller observation cone. Put G=chi u, initially on y<1.
At bases where chi is nonzero, the original transformed equation
gives

    T G-L_a G = chi B u+chi r h
                -u L_a chi-int Delta_z chi Delta_z u a nu,
    T=partial_s+r partial_y.                           (OPR1.1)

The last cross term has the same logarithmic bound as CRH3. For
small marks, `|Delta chi|<=C|z|` and
`|Delta u|<=min(2A,H|z|^gamma)` on the larger positive cone. Its
Cauchy integral is bounded by

    C int_0^delta min(A,H z^gamma) dz/z
       <=C_gamma A[1+log(1+H/A)].

The remaining marks cost C A; L_a chi is bounded by the centered
C2 test estimate. Away from the support of chi, only bounded
receiving imports remain, since sufficiently small marks see chi=0.
Thus the ACTUAL residual

    F=T G-L_a G

is globally bounded in velocity by C times
`A+||h||infinity+A log(1+H/A)` on the selected time-position slab.
For nested cutoff cones the constants have finite polynomial losses
in their margins, which the same logarithmic iteration could absorb.

## OPR2. Penalize all nonpositive velocities rather than pass an exit map

Choose smooth bounded eta>=0, equal to zero on the observation cone,
and at least one on r<=0. It can also be positive outside a somewhat
larger positive cone. Extend F and G boundedly to y>=1. For N>0,
consider the full-space target Feynman--Kac field E_N with initial
data G at the earlier new time and equation

    T E_N=L_a E_N+F+N eta(G-E_N).                      (OPR2.1)

Its probabilistic expression has the weight
`exp(-N int eta(R))`. It satisfies the supremum bound

    ||E_N||infinity<=||G||infinity+T||F||infinity,

uniformly in N: the weighted N eta G term integrates to at most
||G||infinity. On the inner cone eta=0, so the LOCAL equation source
is just F, also uniformly in N. A large penalty source is therefore
not being inserted into the cylinder where SCH would be applied.

Under the backward target dynamics dY=-R du, any continuous Y path
that reaches y=1 from a starting point y<1 must spend a positive
Lebesgue time at R<0. Indeed its positive net Y displacement requires
`int (-R)_+ du>0`, and a cadlag velocity is bounded on each finite
path interval. Hence at that hit

    int eta(R)du>0,
    exp(-N int eta(R)du)->0.

Weighted Dynkin for the original classical G up to that spatial
boundary, or the new initial time, suggests an exact comparison:
the difference E_N-G below y=1 is a boundary remainder bounded by
a fixed constant times the preceding weight. Dominated convergence
would therefore give E_N->G pointwise below y=1. This comparison
uses no continuity theorem for a velocity-exit functional. It can
be expressed directly by splitting the Feynman--Kac payoff at the
spatial stopping time; no unproved strong Markov identity is needed
if the remaining payoff is bounded conditionally by the same uniform
supremum estimate.

## OPR3. The bounded data have additional phase continuity

An arbitrary bounded source cannot be passed through weak path-law
convergence merely using BCS's spatial L2 occupation. That estimate
does not provide full-phase occupation AC. The present candidate
has a more specific possible route.

Define F by the ACTUAL classical residual in OPR1, not by an arbitrary
a.e. representative of h. For each fixed new time s, each finite
target head acts continuously in the phase variables (y,r). The
omitted-head generator tails on the fixed classical G are uniformly
bounded by its local C2 velocity norm times `sum M_j^(-1)`. Thus
L_a G is continuous in phase for each s, as is T G. Consequently F
is a bounded Caratheodory function: measurable in s and continuous
in phase. For almost every s, a phase-continuity argument promotes
an a.e. source bound to every phase point in the relevant compact
set. G itself is continuous there.

If the retained classical data extend continuously to original t=1,
clipping the new spatial coordinate y to the compact original-time
interval gives bounded extensions of F and G that remain continuous
in phase. This is a feature of these particular data, not a general
bounded-data approximation theorem. One should verify exactly which
endpoint regularity is part of the repository's classical convention.

Such Caratheodory data can be approximated in
`L1(new time; C(compact phase))` by smooth data, retaining their
supremum bounds up to a fixed constant. With finite smooth target
heads, these approximations could be used in the full-space
penalized equation. For each fixed N the additive kinetic stable
semigroup plus the bounded finite-annulus perturbation and bounded
smooth killing potential provides a direct route to classical
fields. The Fourier support and total-variation class are preserved.

The unfilled work is to write this construction completely, prove
its convergence to E_N under the exact target law using the stated
Caratheodory topology and stable compactness, and then justify the
N-to-infinity comparison with G uniformly enough for the nested
Holder iteration. Full-phase AC must not be silently substituted
for that argument. Until those steps and their source norms are
checked, this is a promising precise continuation, not a final-time
extension of CRH or a resolution of the unrestricted problem.
