# Independent audit: finitely switching invariant weights

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen statement, provenance, and verdict

The complete reviewed source is `finite_variation_weight_holder_20261025c.md`,
Git blob `6b35a6fe27717eab3b207ae26f526c7f721b1929`, verified from the local
bytes. It remained frozen during this review. The principal dependencies
are TRW, blob `eef89528ca675a7d2a7226c72537d9788b028de4`, and the new
measure-source positive-envelope lemma MPG, blob
`7e5cd13368f1e5ef8a5d48fdc22084c57fe5305e`.
Both have separate complete audits by this reviewer. The BSC/BAH
dependencies and corrected barrier are unchanged from those recorded
in the TRW audit.

This review independently reconstructed the regularized endpoint traces,
concatenation, energy and comparison budgets, Hilbert-measure compactness,
limiting source equation, and scaling. No source repair was requested,
and no source or shared checkpoint was edited.

**Verdict: NO_GAP_FOUND for the stated finite-partition proper subclass.**
The constants can depend on the total displayed variation budget and
need not depend on the number of switches, their minimum separation,
or the largest individual derivative bound. This is not a theorem for
arbitrary singular-continuous BV weights and does not supply invariant
weights for the unrestricted target class.

## 1. Per-interval construction and strong unweighted traces

On every open partition interval, the hypotheses are exactly those
of TRW: q is bounded above and below, qL is the bounded coercive
velocity form, and in free-flow coordinates Q(t) is a positive
Lipschitz multiplication operator on H=L2. For fixed velocity cutoff
and positive x viscosity, the transformed solution belongs to L2(V),
where V=H_y^1 intersect L_y^2 H_(0,v)^s, and (Qu)' belongs to L2(V').
The bound on this derivative may depend on the individual interval;
only existence, not the final estimate, uses that bound.

The rough-mass chain and its positive-part version were reconstructed
in the TRW audit without requiring Q to map V to V. They give an
absolutely continuous representative of E(t)=<Q(t)u(t),u(t)>.
The equation and the uniform H norm give weak H continuity of w=Qu
up to each endpoint; continuity of Q and Q^(-1) on H transfers this
to u.

For clarity, the energy representative really agrees with the norm of
the endpoint weak trace. For a fixed endpoint t and s in an adjacent
interval, w(s)-w(t)=integral_t^s w' in V'. Averaging its pairing with
u(s) over an interval of length h bounds the averaged error by

    ||w'||_(L2(window;V')) ||u||_(L2(window;V)),

which tends to zero. The other averaged pairing converges weakly in H
to <w(t),u(t)>, while the averaged energy tends to its continuous
representative at t. Thus they are equal. Weak convergence and convergence
of the Q-weighted norms then give strong H convergence to the trace.
This supplies a legitimate terminal unweighted L2 datum for the next
interval.

The construction therefore can, and does, concatenate F_epsilon
continuously as an unweighted L2 function. Q may jump; F_epsilon does
not. Initial or terminal times lying inside a partition interval may
be inserted into the partition without increasing its variation budget.
At an actual jump endpoint, use the indicated one-sided q trace.

## 2. Global energy depends on the summed budget

On an interval the exact weighted identity is

    (1/2)E' + E_q(F,F)+epsilon integral q|grad_x F|²
       =integral qH0F +(1/2)integral B_j F².

Young's inequality and q>=1 give a Gronwall coefficient C+b_j,
where the C term integrates only over the total physical time.
At a switch, unweighted continuity gives

    E(t_j+)-E(t_j-)
       =integral [q(t_j+)-q(t_j-)] F(t_j)²
       <=J_j||F(t_j)||_2²<=J_j E(t_j-).

Thus the multiplication factor is 1+J_j, bounded by exp(J_j).
The product of all interval and switch factors is bounded by
exp(C|I|+C sum b_j|I_j|+C sum J_j), independently of their count.

The same integrated identity bounds the sum of the nonnegative velocity
and viscous dissipations. The sum of jump costs is at most
(sum J_j) sup E, and the continuous B cost is at most
(sum b_j|I_j|) sup E. These factors are absorbed in C exp(CM).
Together with the inhomogeneous L2 part controlled on a time interval
of length at most one, this proves FVW2.3 with constants independent
of the number and lengths of intervals.

Positivity follows from the negative-part energy on each interval.
Strong unweighted matching preserves positivity at switches. No
multiplication of a singular weak defect by q enters this argument.

## 3. Viscous comparison uses the same budget

For W=G-F_epsilon, on each interval the regularized operator applied to
W has the additional forcing -epsilon div_x(q grad_x G). Pairing with
W_+ and Young's inequality costs at most
C epsilon integral |grad_x G|², after half the viscous energy is
absorbed. The positive-part mass chain supplies the B_j term with
the same Gronwall coefficient as above.

At a switch, both G and F_epsilon are continuous in unweighted L2, so
W is continuous there. Its weighted positive-part energy increases by
at most the factor 1+J_j. Summing the forcing across intervals and
using the global integrating factor therefore gives exactly FVW3.1.
There is no separate error for each switch.

The spatial derivative of this particular compact classical G is finite.
Its size may depend on G. Sending epsilon to zero for fixed G removes
the entire comparison error, after which the bound on the limiting
comparison solution involves only the uniform energy data. No
unproved estimate of grad_x G by the target norms is required.

The classical convex approximations of G supply the weighted inequality
on each interval, just as in TRW. At a switch the unweighted function
has no jump, and the separately tracked change of its weighted energy
is the correct additional term.

## 4. The exact time measure and a concrete compactness argument

At the regularized level, g_epsilon=qF_epsilon has, in addition to its
ordinary equation on the open intervals, the distributional atoms

    [q(t_j+)-q(t_j-)]F_epsilon(t_j)delta_(t_j).

This follows directly from the strong unweighted trace equality. The
continuous source B_j F_epsilon and these atoms form the finite
L2_(x,v)-valued measure mu_epsilon displayed in FVW4. Its variation is
bounded by M sup_t||F_epsilon(t)||_2, giving FVW4.1.

An elementary compactness realization makes the measure limit especially
transparent. For the fixed finite partition define the positive scalar
measure

    nu_q=sum_j b_j 1_(I_j)dt+sum_j J_j delta_(t_j),
    mass(nu_q)<=M.

Every mu_epsilon has a Hilbert-valued density h_epsilon with respect to
nu_q, of norm at most sup_t||F_epsilon(t)||_2 almost everywhere. Where
a coefficient is zero the corresponding measure term is zero. On the
finite measure space nu_q, these densities are bounded in the reflexive
space L2(nu_q;L2_(x,v)); a weak subsequential limit preserves the
pointwise norm bound because that convex constraint is weakly closed.
The measure mu=h nu_q consequently has variation at most the same
constant times M. This also gives the stated weak-* convergence
against continuous Hilbert-valued time tests. The case M=0 is immediate.

This argument requires no new strong convergence of F_epsilon at the
switching times. In particular it does not identify an atomic coefficient
with the value of an arbitrarily chosen representative of the limiting
F. The bounded time measure is all MPG needs.

Weak compactness of F in the physical energy spaces passes qLF through
the bounded sector form. Multiplication by q is bounded on L2, so
g=qF follows from weak convergence. The x viscosity tends to zero
distributionally with a sqrt(epsilon) factor from its energy bound.
Thus the limiting equality is exactly

    T(qF)=(qLF+qH0)dt+mu,

where the ordinary source is L2_(t,x)H_v^(-s), and mu has the claimed
Hilbert variation bound. Positivity and G<=F pass through weak closedness
of the positive cone and the vanishing positive-part comparison error.

For a compact smooth phase test, the scalar time derivative of its
pairing with g is a finite signed measure: the ordinary source and
bounded-velocity transport term are integrable in time, and mu has
finite variation. Such pairings have one-sided endpoint limits.
Their uniform L2 norm bound and a countable dense-set argument supply
weak L2 endpoint traces of g with the energy bound. This is the correct
BV-in-time version of TRW's endpoint argument; a uniform W1,2 estimate
across atoms is not needed or asserted. No global vF in L2 is used.

## 5. The MPG input and uniformity in the partition

The limiting pair f=F, g=qF satisfies 0<=F<=qF, the required velocity
H^s energy for F, an L-infinity_t L2 bound for g, the exact transport
equation with its L2 H^(-s) and finite Hilbert-time-measure sources,
and weak L2 endpoint traces. Its entire MPG norm is bounded by
C_M sqrt(A), including the factor M in the variation norm. The
homogeneous MPG conclusion therefore gives FVW5.1.

MPG is applied once on the whole comparison interval. It is not applied
separately and summed over the partition. Its constants on intervals of
length at most one do not blow up as lengths decrease. Consequently no
dependence on the minimum partition spacing or the number of intervals
is reintroduced at the integrability stage.

The same local truncation source C delta^(-2)1_(G>0) and numerical
De Giorgi iteration as in audited BAH now apply. The corrected outgoing
barrier and the later propagation/oscillation argument require no time
derivative of q. Their analytic comparison input has already been
supplied before the viscosity limit.

## 6. Scaling and exact scope

Under a kinetic scale r, Tq transforms to r^sigma B, while the original
time differential is r^sigma times the rescaled differential. Thus the
continuous integrated budget over a rescaled interval equals the
corresponding original integrated budget. The global phase-space change
of variables preserves each jump L-infinity norm. Restriction or
refinement of the time interval cannot increase the total budget.
The finite deterministic partition remains finite after these operations.

This verifies closure under the compact-cylinder rescalings used in the
target-shaped estimate, with constants depending only on
d,s,lambda,Lambda,kappa,M. The largest b_j may matter for constructing
each individual variational solution, but it does not occur in any
final quantitative estimate. The examples with finitely switched
transported weights satisfy exactly this mechanism when their stated
fiberwise invariance holds.

The proof retains the global invariant-weight hypothesis. It does not
create such a weight for an arbitrary target kernel, transfer the
solution-energy estimate to arbitrary forward laws, or justify an
infinite/singular-continuous switching limit of weights. Those claims
remain outside the audited theorem.
