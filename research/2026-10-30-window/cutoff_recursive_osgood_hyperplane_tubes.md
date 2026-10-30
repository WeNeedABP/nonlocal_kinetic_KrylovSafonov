# Recursive future blocks give exponential decay in the Osgood trial budget

Date: 2026-10-30.
Future-block recurrence: /root/fixed_cutoff.
Variable-intensity exponential barrier: /root.
Formalization and quantitative corollaries: /root/fixed_cutoff.
Status: complete auxiliary candidate; independent audit requested.

This extends CHP's critical power estimate to the complete OGE/QOG
scale class. The tube bound is exp(-c J_epsilon), with J_epsilon the
accumulated available trial intensity. It improves QOG's exp(-c sqrt J)
bound. All statements retain an explicit regularity premise on the
partial moving hyperplane; arbitrary Borel normal choices are untreated.

## RFT1. Actual-law and deterministic scale hypotheses

Use the already constructed actual conservative kinetic law in CHP1:
X'=V, arbitrary retained history, an increment-even stable component
between fixed positive lambda and Lambda, zero symmetric-truncation
drift, no continuous velocity martingale, and optional uncompensated
receiving resets with predictable total rate at most fixed Q<infinity.
No other continuous velocity drift is present. No initial moment,
Markov property, phase density or source semigroup is assumed.

Fix t>=tau>0, B>=1, a compact carrier E, continuous unit normal n:E->R^d
and center c:E->R. Their restricted combined modulus is

    Omega_B(r)=sup_(x,y in E, |x-y|<=r)
                         [B|n(x)-n(y)|+|c(x)-c(y)|].

Assume deterministic scale functions on (0,h_0] satisfy

    R is continuous, positive and nondecreasing,
    R(h)->0 as h->0,
    q(h)=h R(h)^(-sigma),           0<q(h)<=q_0,
    Omega_B(2hR(h))<=R(h)/8,
    integral_0^(h_0) q(h) dh/h=infinity.                (RFT1.1)

Here q_0 is a sufficiently small structural one-jump trial threshold.
Choose h_0<tau inside the admitted modulus range and, for Q>0, require

    Q R(h_0)^sigma <=c_0/4,                          (RFT1.2)

where c_0 q is the original trial's lower probability before the
bounded-reset loss. Decrease c_0 to at most one if necessary. Thus at
every admitted h the trial, with no reset on its annulus, has conditional
success probability at least c_* q(h), for fixed structural c_*>0.
We take c_* q_0<=1/2.

For 0<epsilon<R(h_0)/4 define

    h_epsilon=inf{h:R(h)>=4epsilon},
    J_epsilon=integral_(h_epsilon)^(h_0) q(h) dh/h.      (RFT1.3)

Then structural constants c,C>0 give

    P(X_t in E, |V_t|<=B,
                   |n(X_t).V_t-c(X_t)|<=epsilon)
         <= C exp(-c J_epsilon).                     (RFT1.4)

The proof below gives C=1 on the precise admitted epsilon range after
fixing the structural scale conventions. An enlarged C is convenient
for statements extending across a fixed remaining range of widths.
The modulus, observation age and reset rate enter through the admitted
scale functions and h_0. No monotonicity of q is required.

## RFT2. Uniform future-block probabilities at a variable trial scale

Fix a structural ratio 0<theta<=1/16, to be decreased below. Start a
trial at any admitted h with radius R=R(h), intensity q=q(h), and end
its annulus at remaining horizon theta h. Choose the reference normal
and sign on E exactly as in SHP/CHP. The actual one-jump trial A_h is
measurable at t-theta h and has conditional probability at least c_*q.

At success the terminal tube requires a future velocity excursion
greater than delta R, where delta=1/100, provided R>=4epsilon. Partition
the remaining time into blocks

    I_k=[t-h theta^(k+1),t-h theta^(k+2)],    k>=0,

and use the summable thresholds

    delta R w_k,
    w_k=(1-theta^(1/(2sigma)))theta^(k/(2sigma)).

Let D_k be the event that the oscillation relative to the left endpoint
of I_k exceeds its threshold. If no D_k occurs, the sum of all block
oscillations is at most delta R. There is no jump at the deterministic
terminal time t, by absolute continuity of both compensators in time.
The endpoint is therefore included. This gives

    G_epsilon intersect A_h subset union_(k>=0)D_k.   (RFT2.1)

The original stable maximal estimate and reset counting give

    P(D_k | F_(left endpoint I_k))
        <=K q theta^(1+k/2),                         (RFT2.2)

with one structural K. Indeed the stable contribution is bounded by
C h theta^(k+1)(delta R w_k)^(-sigma), and
Qh/q=Q R(h)^sigma<=c_0/4. The power theta^(k/2) comes from the chosen
summable velocity thresholds, not from any regularity of R at future
scales. In particular (RFT2.2) does not compare R(h theta^l) to R(h).

## RFT3. Finite conditional recurrence on any fixed logarithmic lattice

Choose an initial scale h_start<=h_0 and put h_j=h_start theta^j,
R_j=R(h_j), q_j=q(h_j). Retain j=0,...,N-1 until R_j>=4epsilon;
N is the first index with R_N<4epsilon. Continuity and R(0+)=0 make N
finite. The statement applies when N>=1; a lattice with no retained
trial gives only the trivial bound.

For every l>j, suppose a deterministic U_l bounds the terminal tube
probability of every admissible actual continuation after remaining
horizon h_l, conditionally on every retained past. Under the history
at t-h_j, let

    a_j=P(A_j | F_(t-h_j)),       a_j>=c_* q_j.

The complement A_j^c is measurable at t-h_(j+1), and each
A_j intersect D_k is measurable at t-h_(j+k+2). Apply the appropriate
conditional tube bound at those endpoints. Then apply (RFT2.2) at the
left endpoint of D_k, where A_j is already measurable. The result is

    P(G_epsilon | F_(t-h_j))
       <=(1-a_j)U_(j+1)
          +a_j sum_(k>=0) K q_j theta^(1+k/2) U_(j+k+2).
                                                            (RFT3.1)

This is CHP's conditional recurrence with a variable q_j. Every
factorization is a tower property and a uniform conditional estimate.
The future block need not be independent of the trial or the terminal
event, and the original law need not be Markov. The series is a
nonnegative union bound and converges under the bounds used below.

## RFT4. Exponential barrier in the accumulated intensity

Put a_*=c_*/8 and choose theta>0 structurally small enough that

    theta<=1/16,
    sqrt(theta)exp(a_*q_0)<=1/2,
    2K q_0 theta exp(2a_*q_0)<=1/2.                   (RFT4.1)

These are fixed choices, independent of epsilon, the modulus and j.
Define

    U_j=exp[-a_* sum_(l=j)^(N-1)q_l],     j<N,
    U_j=1,                              j>=N.      (RFT4.2)

The exact first ratio and a useful upper bound for every further ratio
are

    U_(j+1)/U_j=exp(a_*q_j),
    U_(j+k+2)/U_j<=exp[a_*q_0(k+2)].                (RFT4.3)

The latter still holds after crossing N, since only fewer positive
terms remain in the actual sum. Consequently the normalized future
error in (RFT3.1) is at most

    S_j:=K q_j theta exp(2a_*q_0)
                     /[1-sqrt(theta)exp(a_*q_0)]
        <=1/2.                                    (RFT4.4)

Assume the tube bounds U_l have been proved for all l>j. The right
side of (RFT3.1), divided by U_j, is at most

    (1-a_j)exp(a_*q_j)+a_j S_j.

This is decreasing in a_j because S_j<=1/2<exp(a_*q_j). Its maximum
over a_j>=c_*q_j is therefore attained at c_*q_j. Since
a_*q_j<=1/16, the elementary inequality exp(z)<=1+2z gives

    (1-c_*q_j)exp(a_*q_j)+c_*q_j S_j
      <=1+2a_*q_j-c_*q_j+c_*q_j/2
      <=1-c_*q_j/4
      <=1.                                       (RFT4.5)

The base case j>=N is the trivial probability bound. Finite backward
induction thus proves

    P(G_epsilon | F_(t-h_start))
           <=exp[-a_* sum_(j=0)^(N-1)q_j].          (RFT4.6)

No limiting event-martingale estimate is used. The geometric fields
remain the same deterministic terminal fields throughout; arbitrary
past-conditioned initial data are part of the induction's universal
scope.

## RFT5. A fixed shifted lattice captures the full integral budget

Fix u=log(1/theta), with theta already chosen in (RFT4.1). For offsets
b in [0,u), use h_start=h_0 exp(-b), and retain exactly those j with
h_start theta^j>=h_epsilon. Monotonicity of R makes these precisely
the admissible radii, up to an immaterial threshold endpoint.

The exact shifted-lattice identity from QOG2 is

    integral_0^u sum_(j>=0,b+ju<=log(h_0/h_epsilon))
                   q(h_0 exp(-b-ju)) db = J_epsilon. (RFT5.1)

Select one deterministic offset whose sum is at least J_epsilon/u.
The selected sum is positive and therefore has a nonempty finite list
of retained trials. The selection uses only the deterministic scale
function and epsilon. Apply (RFT4.6) on that lattice and integrate its
conditional initial-history bound. This proves

    P(G_epsilon)<=exp[-(a_*/u)J_epsilon],             (RFT5.2)

which is (RFT1.4). The stride stays fixed: there is no square-root loss
from optimizing it against an unrefined future-error bound. No monotone
Riemann-sum comparison for q is inserted.

## RFT6. Concave Osgood and explicit logarithmic rates

Every fixed concave increasing modulus omega with omega(0)=0 and

    integral_0 dr/[omega(r)]^(1+sigma)=infinity

supplies the scale functions of RFT1 via OGE3--6 and QOG4, applied to
omega(2r). The clipped natural radius is continuous and nondecreasing;
concavity preserves the geometric inequality when it is enlarged, and
the complete OGE integral argument proves divergence of J. A Lipschitz
modulus uses the separate critical scale construction. No arbitrary
modulus is silently replaced by a concave majorant.

For the exact critical power Omega_B(r)<=H r^(1/p), p=1+sigma,
choose R(h)=A h^(1/sigma), q=A^(-sigma). Then J_epsilon is a positive
constant times log(R(h_0)/(4epsilon)), and (RFT5.2) is a positive power
of epsilon. CHP gives a slightly more explicit direct barrier and the
same proper geometric conclusion.

More generally, if

    Omega_B(r)<=H r^(1/p)[log(e/r)]^beta,
    0<=beta<=1/p,

QOG5's checked scales have q(h)=A^(-sigma)[log(e/h)]^(-beta p).
Its exact threshold calculation gives the following improvements:

    P(G_epsilon)<=C exp[-c(log(1/epsilon))^(1-beta p)],
                                           0<=beta<1/p,        (RFT6.1)

    P(G_epsilon)<=C [log(1/epsilon)]^(-c),
                                           beta=1/p.          (RFT6.2)

The admitted widths are sufficiently small; larger fixed widths are
paid by enlarging C. Constants may depend on the fixed modulus data.

For any fixed integer m>=1, assume instead

    Omega_B(r)<=H [r product_(k=1)^m log_k(1/r)]^(1/p)

at small r. QOG6 gives J_epsilon comparable to
log_(m+1)(1/epsilon), up to fixed lower-scale terms. Therefore

    P(G_epsilon)<=C [log_m(1/epsilon)]^(-c).          (RFT6.3)

For m=1 this agrees with (RFT6.2). There is no uniformity in an unbounded
number of iterated logarithms. These rates are not claimed optimal.

## RFT7. Conditional covariance, stopped currents and unchanged debt

Under the complete-stopped-current and uniform conditional geometric
selection hypotheses of CHP6/QCG6, a uniform tube modulus F gives

    mu{det C_v<z}<=F(z^(1/(4d)))+T z^(1/(2d)).

PWI then applies its determinant split to the complete stopped
occupation, retaining the true endpoint divergence, before restricting
the observation strip. Splitting at z=|A_set|^(1/2) transfers the same
explicit logarithmic type in (RFT6.1)--(RFT6.3) to a projected
uniform-integrability modulus. Positive powers are smaller than the
displayed logarithmic terms. At the pure critical power, optimize the
Chebyshev split as in CHP6 to obtain a positive power of |A_set|.

These are additional-hypothesis geometric criteria. PSH supplies only
measurable normal/center choices, and neither the actual stable bounds,
the bounded positive-age source representation, nor the normal-current
structure has here been shown to supply the required modulus. The
unrestricted Holder problem remains unresolved. Fixed finite receiving
rates are admitted; an unbounded-rate or cutoff-uniform passage is not
claimed.

## Frozen inputs and priority

- CHP, cutoff_critical_hyperplane_power_tubes.md,
  d885a1eb4c01ea6e3e50e361d8bba15be051d3f6: the new future-block
  recurrence and finite critical power barrier.
- QOG, root_quantitative_osgood_hyperplane_tubes.md,
  d43e0ac87aa2b01ff3529dcd2cf30e3a50b2ce1d; independent audit
  5fe002388a088dbe087e6d0c66fb97e31179dfe8: exact scale functions,
  shifted-lattice identity and logarithmic threshold calculations.
- OGE, scalar_critical_graph_osgood_extension.md,
  6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1: complete concave Osgood
  scale construction and divergence identity.
- SHP, cutoff_sparse_hyperplane_exclusion_all_dimensions.md,
  11169960ee326f45097f1dff5d8167f3aad8ee2a: actual original-law
  trial, partial reference, varying-normal and finite-reset interfaces.
- PWI, projected_weighted_compensated_integrability_20261027a.md,
  1d762b3b0f152ea96e8d4ef8a0125599f144223c: its explicitly sourced
  compensated-integrability theorem and exact complete stopped-current
  scope remain inherited inputs to the conditional projected corollary.

QCG/QOG established the first-success quantitative bounds. RFT adds a
conditional payment for the genuine continuation after each damaging
future block and the variable-intensity exponential barrier. Earlier
supercritical and little-critical geometric theorems retain their
priority and are not relabeled as unrestricted results.
