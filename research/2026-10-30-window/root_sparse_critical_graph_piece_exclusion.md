# Actual stable laws avoid graph pieces with sparse critical oscillation scales

Date: 2026-10-30. Author: /root.
Status: complete auxiliary lemma; independent audit requested.
The sparse critical-scale observation for whole graphs was also identified
by /root/sharp_current. The partial-graph range selection and the distinction
from a concave extension are made explicit here.

This strengthens the usable graph criterion on a PARTIAL graph carrier.
No modulus or definition outside that carrier is required. It supplies
no automatic cover of the arbitrary Borel graph furnished by PSH and
therefore does not resolve the unrestricted Holder target.

## SPG1. Actual law and exact partial-graph criterion

Use the existing actual law of OGE0: any d>=1 and 0<sigma<2,
X_t=X_0+int_0^t V_u du, cadlag V, no continuous velocity martingale,
zero symmetric-truncation drift, and predictable increment-even jump
compensator k_u(w)|w|^(-d-sigma)dw du with fixed positive lower and upper
bounds. Past-dependent rows and arbitrary initial laws are permitted.
Fix deterministic t>0 and unit e. Put p=1+sigma and gamma=1/p.

Let E be a compact subset of R^d and let g:E->R be continuous. Define

    Omega_E(r)=sup{|g(x)-g(y)|: x,y in E, |x-y|<=r},

with the supremum of the empty set defined as zero. Suppose there are
deterministic sequences h_n,R_n decreasing to zero such that

    0<h_n<t,             h_(n+1)<=h_n/4,
    Omega_E(2 h_n R_n)<=R_n/8,
    q_n=h_n R_n^(-sigma)<=q_0,
    sum_n q_n=infinity.                                 (SPG1.1)

Here q_0 is the sufficiently small structural constant in OGE1, decreased
if necessary. Then

    P(X_t in E and e dot V_t=g(X_t))=0.                  (SPG1.2)

In particular, the conclusion holds if

    liminf_(r downarrow 0) Omega_E(r)/r^gamma < infinity. (SPG1.3)

The same conclusion holds for a bounded Borel E and a Borel g whose
oscillation satisfies (SPG1.3): that condition implies uniform continuity
on E, so g extends uniquely to its compact closure. Its oscillation bound
passes to the closure with an arbitrarily small enlargement of radius;
use radius r/2 in the extension if needed. Constants are harmless.

## SPG2. A measurable sign avoiding the local range on E

Condition at the start s_n=t-h_n of the n-th annulus and set

    x_c=X_(s_n)+h_n V_(s_n),
    C_n=E intersect closed_ball(x_c,h_n R_n).

If C_n is nonempty, let a_n and b_n be the minimum and maximum of g on
C_n, and m_n=(a_n+b_n)/2. The diameter of C_n is at most 2h_nR_n, so
b_n-a_n<=R_n/8. Choose a sign epsilon_n in {-1,1} maximizing

    |e dot V_(s_n)+epsilon_n R_n-m_n|.

The maximum is at least R_n. Hence for every x in C_n,

    |e dot V_(s_n)+epsilon_n R_n-g(x)|>=15R_n/16.       (SPG2.1)

If C_n is empty, choose either fixed sign. The map x_c->C_n has compact
values and closed graph, and the bounded continuous g has Borel extremal
value functions, with emptiness treated separately. Thus epsilon_n is
F_(s_n)-measurable. No future location, terminal event or hidden sign is
used to choose the mark. No value of g outside E is used.

## SPG3. Original-law trial, terminal range and conditional future cost

Fix delta=1/100. Use the same small-mark cutoff eta and one-jump event
as LCG2--4 and OGE1: on [t-h_n,t-h_(n+1)], exactly one jump larger than
eta R_n occurs; its time lies within delta*h_n of t-h_n/2; its mark
lies within delta*R_n of epsilon_n R_n e; and the compensated smaller-
mark martingale oscillates by at most delta*R_n before the annulus ends.
Denote this event by A_n. It is measurable at the annulus endpoint and

    P(A_n | F_(s_n))>=c_0 q_n/2.                      (SPG3.1)

The lower desired-count expectation is c_0 q_n; the multiple-large-jump
factorial error is Cq_n^2 eta^(-2sigma); and the small-martingale error
is Cq_n eta^(2-sigma)/delta^2. Choose eta first and q_0 last, exactly as
in OGE. These estimates use the original even compensator, not a tilted
or conditionally noise-free law.

Let B_n be the event that velocity changes by more than delta*R_n
between the annulus endpoint and t. On A_n intersect B_n^c, the direct
free-flight formula gives

    |V_t-V_(s_n)-epsilon_n R_n e|<=3delta R_n,
    |X_t-x_c-epsilon_n(h_nR_n/2)e|<=4delta h_nR_n.

The constants deliberately leave a margin: a delta*h time displacement,
a delta*R mark error, and at most two delta*R martingale/future errors
are all paid. In particular |X_t-x_c|<h_nR_n. If X_t belongs to E, then
X_t belongs to C_n and (SPG2.1) makes graph membership impossible. If
C_n was empty, X_t in E is already impossible. Thus, with

    G={X_t in E and e dot V_t=g(X_t)},

we have G intersect A_n subset B_n. The actual conditional stable maximal
bound gives

    P(B_n | F_(t-h_(n+1)))
       <=C delta^(-sigma) h_(n+1)R_n^(-sigma)<=1/2,    (SPG3.2)

after choosing q_0 structurally small. No future-error summation is used.

## SPG4. Conditional terminal martingale and infinitely many trials

Define M_n=P(G|F_(t-h_(n+1))). Since A_n belongs to this sigma field,
SPG3 gives M_n<=1/2 on A_n. The jump compensator has no deterministic-time
atom. Thus V_t=V_(t-) almost surely; X is continuous, so the Borel terminal
event G is F_(t-)-measurable. Conditional expectation convergence yields
M_n->1_G almost surely.

On the other hand, adapted iteration of (SPG3.1) gives

    P(intersection_(n=N)^M A_n^c)
       <=product_(n=N)^M(1-c_0 q_n/2).

The product tends to zero because sum q_n diverges. Hence almost surely
A_n occurs infinitely often, with no independence assumption. On G this
contradicts M_n->1. This proves (SPG1.2).

## SPG5. Sparse critical scales need no control between them

Under (SPG1.3), choose r_j decreasing to zero and finite H with
Omega_E(r_j)<=H*r_j^gamma. Choose a fixed A large enough that

    A>=8H,
    1/(4A^p)<=q_0.

Set

    R_j=A*r_j^gamma,
    h_j=r_j/(4R_j),
    q_j=h_j R_j^(-sigma)=1/(4A^p)>0.

Then h_j and R_j tend to zero, and
Omega_E(2h_jR_j)<=Omega_E(r_j)<=R_j/8. Passing to a subsequence makes
h_(j+1)<=h_j/4. The positive constant q_j has divergent sum, proving
SPG1.3 without imposing any behavior of Omega_E between those scales.

For the bounded nonclosed-set formulation, uniform continuity follows
immediately because H*r_j^gamma tends to zero. If x,y lie in the closure
and |x-y|<=r_j/2, approximate them by E-points at distance at most r_j;
the extension oscillation is at most H*r_j^gamma, which is the same
critical estimate at r_j/2 with constant 2^gamma H. This pays the closure
interface explicitly.

## SPG6. Local, countable-cover and occupation consequences

A countable union of such graph pieces has zero terminal mass. Local
pieces can be restricted to bounded sets and closed as in SPG5. Therefore
a countable sparse-critical cover of the scalar PSH graph at almost every
deterministic time would exclude that graph's occupation mass.

For a Borel spacetime graph carrier, suppose its fixed-time slice has
such a countable cover for almost every t, with its sequences and constants
allowed to depend on t and the piece. Apply the fixed-time theorem first.
The original Borel graph indicator is measurable, so Fubini gives zero
occupation. No jointly measurable selection of the covers or good scales
is required for this final implication.

This is a conditional graph-cover criterion. Neither ordinary Lusin
continuity, finite weighted normal-current divergences, nor source
measure equivalence has yet been shown to supply this sparse cover for
the actual PSH singular graph.

## SPG7. Distinction from the concave Osgood criterion

OGE already proved the original-law rare-annulus and conditional-future
mechanism. SPG uses that mechanism with a local range on a PARTIAL graph,
rather than extending g to every candidate endpoint. A concave modulus
on E can be extended by its subadditive metric, so OGE handles such pieces
as well. Sparse good scales on E need not admit a concave extension with
divergent Osgood integral: behavior across the gaps in E can force a much
larger extension modulus.

The NHC/NDO free countermodel illustrates why this distinction matters.
Its no-Osgood-piece result for sigma<1 does not refute SPG's sparse-scale
cover. A separate Diophantine separation calculation supplies favorable
sparse scales on positive cylinders of that free graph. The exact
calculation and its authorship are recorded separately; it is not an
actual stable counterexample. No conclusion about an arbitrary Borel
actual-law graph is claimed here.

## Frozen sources

- OGE, scalar_critical_graph_osgood_extension.md,
  6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1, full proof read.
- Independent OGE audit, current_audit_osgood_velocity_graph.md,
  9418b1e6cfd55106b20b0cc8e5d2b7a7cb353981.
- LCG, root_logarithmic_critical_velocity_graph.md,
  ef0ab7fe44e1480d99df5cca0a0c91fdf15813b6.
- NHC, current_normal_currents_no_lusin_holder_countermodel.md,
  7427327a8e386a33328ecb2d633ce537feba06f2.
- NDO, current_normal_current_osgood_subunit_obstruction.md,
  f790cc6cea8309f3a4dcb90f297b79513361982d.
