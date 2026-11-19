# An exact posterior-current/source selector dual

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **PSD32**, version 1.
Status: exact frozen-prior convex dual and source-certificate interface.
Independent audit requested. No native-history lower bound, feedback-law
existence theorem, or unrestricted Holder conclusion is asserted.

## 1. The actual prior and the complete physical coefficient objective

Fix an actual joint distribution of phase Z and a live F in [0,1].
The live field may have history dependence. Put mu=Law(Z) and
fbar(z)=E[F|Z=z], a Borel version, so that mu^F=fbar mu. No immutable
tag is made available to the new row. Let K be one fixed, positive,
symmetric probability observer and set

    P=K*mu, Q=K*mu^F, u=Q/P,
    G=K*u, H=K*(u^2), R=E F^2-int P u^2.                       (PSD1)

The backprojections G,H are functions of the same physical state z.
For the actual physical vertical mark w define

    c(z,w)=delta_w^2 H(z)-2 fbar(z) delta_w^2 G(z).              (PSD2)

This is even in w. When the coefficient row q is common to all
histories at the same state, the complete coefficient contribution to
the Brier production, with the live label held at its sending value,
is exactly

    J(q)=(1/2)int q(z,w)c(z,w) mu(dz)nu(dw).                    (PSD3)

To see this, hold the current optimum u fixed when differentiating
R. A phase jump from z to z+(0,w), while holding the sending F fixed,
changes its supporting squared loss by

    H(z+(0,w))-H(z)-2F[G(z+(0,w))-G(z)].

Conditional expectation given Z and pairing w,-w gives (PSD3).
The derivative of the optimum itself vanishes by the first variation
of squared error. Equivalently, (PSD3) is exactly D_q+C_cov in NBC5
with no observer baseline subtracted. It includes every output and
the same original mark; it is not a coefficient-only square bound.

The genuine change of F at the jump and its physical finite-variation
part are STILL the complete NBC7 term. In particular (PSD3) must not
be called the entire physical current when F is a live native field.
For a state field F, the alternative full-receiver first variation is

    beta(z)=F(z)^2-2F(z)G(z)+H(z).

Its full q-jump action is (1/2)int q delta_w^2 beta, while the prescribed
time/material tangent contributes 2(F-G)TF. If TF=g-L_(k_original)F,
the original k_original remains in this tangent. The replacement
TF=-L_q F is not legitimate. This distinction is the one tested by
the old OBC28 diagnostics below.

We assume int(|a|+|c|)dmu dnu<infinity in Sections 2--4. This is an
explicit frozen integrability premise, automatic, for example, with
a fixed smooth bounded U, a smooth observer whose second derivatives
are in L1, and a compactly supported prior. Full tails of subcritical
U are allowed if this displayed integral is finite. On finite
symmetric annuli the identities need no such passage. An application
to an actual rough limit must establish its literal full-tail limit.

## 2. Source excess and an exact continuous knapsack problem

Let U be the nonnegative source/control potential whose full paired
curvature is

    a(z,w)=delta_w^2 U(z).

Write the permitted auxiliary interval as

    q_lo=lambda/2, q_hi=Lambda+lambda/2,
    m=(Lambda+lambda)/2, r=Lambda/2.

The source-minimizing row is

    q_*(z,w)=m-r sign(a(z,w)), sign(0)=0.                       (PSD4)

For ANY common even q in this interval, its exact additional source
relative to q_* is

    E(q)=(1/2)int (q-q_*)a dmu dnu >=0.                        (PSD5)

This is the only source quantity constrained here. Any original
curvature reserves, material source, clock, stopping faces and exits
in the source theorem must remain outside this definition.

For delta>=0 let

    V(delta)=sup {J(q): q_lo<=q<=q_hi, E(q)<=delta}.              (PSD6)

All integrals in the following formula are over the actual measure
mu(dz)nu(dw). Then

    V(delta)=J(q_*)+(r/2)int_(a=0)|c|
       +inf_(gamma>=0){gamma delta
          +r int_(a!=0)[sign(a)c-gamma |a|]_+}.                 (PSD7)

For delta>0 the infimum has a finite minimizing gamma, unless the
zero multiplier already gives the unconstrained maximum, in which
case gamma=0 is allowed. At delta=0 the infimum may occur only as
gamma tends to infinity; the supremum is still attained by q_*
off {a=0}, with the risk-optimal row on {a=0}.

### Direct proof, including ties

On {a!=0}, write

    q=q_*+2r sign(a)theta, 0<=theta<=1.

Then E=r int |a|theta and
J(q)-J(q_*)=r int sign(a)c theta. Channels with sign(a)c<=0 need
not be purchased, since they do not help the objective and consume
nonnegative source budget. On {a=0}, q=m+r sign(c) is free and has
the contribution displayed in (PSD7).

For every gamma>=0 the elementary pointwise inequality

    sign(a)c theta
       <=gamma |a|theta+[sign(a)c-gamma|a|]_+

proves the upper bound in (PSD7). For the reverse bound, use the
finite cost measure r|a|dmu dnu on {a!=0} and sort the nonnegative
benefit/cost ratio [sign(a)c]_+/|a|. Choose theta=1 above a threshold,
theta=0 below it, and one constant theta in [0,1] on the threshold
level to use the remaining permitted budget. This is valid also for
an atom in the ratio distribution: relaxed coefficient values fill
the atom exactly. If the useful total cost is at most delta, buy all
positive-benefit channels and use gamma=0. Otherwise the decreasing
right/left tails of the finite cost measure give the threshold and
tie fraction; it has positive gamma when delta>0. Equality then holds
in the displayed inequality after integration. This proves (PSD7)
without a finite number of marks or an unproved strong-duality theorem.

Equivalently an optimal row has the simple form

    q_gamma=m+r sign(c-gamma a),                                (PSD8)

with a common tie mixture on c=gamma a selected as above. This is
one Borel even row in the original state and physical mark. It never
chooses a different row for two hidden tags occupying the same state.
Null sets of a or c cause no problem because both objective and cost
are defined on the actual sending measure.

There is also a finite-measure compactness proof of attainment:
weight mu nu by |a|+|c|+min(1,|w|^2), which is finite for a probability
prior and sigma<2. Weak-star compactness of the coefficient interval
and continuity of the two weighted linear integrals give an optimizer.
The explicit threshold proof above additionally identifies it.

## 3. Pointwise source certificates versus an averaged cost

Formula (PSD7) uses one averaged budget. It does NOT imply a pointwise
source estimate on every state, which is what UGL32 usually supplies.
For a deterministic nonnegative budget s(z), apply exactly the same
one-dimensional threshold argument at EACH z, with nu as the mark
measure. Subject to

    e_q(z):=(1/2)int(q-q_*)a(z,w)nu(dw)<=s(z),                  (PSD9)

the optimal row is (PSD8) with a state-dependent multiplier gamma(z)
and tie fraction. The tail integrals of the Borel ratio are Borel in
z; choosing the threshold as an infimum over rational levels, with
the corresponding measurable tie fraction, gives a Borel selector.
The resulting global value is the integral of the pointwise values.

Suppose the original source proof gives literally

    TU+L_(q_*)U <= A-R-c_U A_U-c_h A_original                  (PSD10)

with its same contacts and receiving tails. Then the new row has the
exact source bound

    TU+L_q U <= A-R-c_U A_U-c_h A_original+e_q.                (PSD11)

Thus (PSD9) modifies the declared source by +s. If one allows
s(z)=eta c_U A_U(z)+s_0(t), with 0<=eta<1, the original reserve
becomes (1-eta)c_U A_U and the deterministic source debit is s_0.
No reserve is silently removed. This is a purely algebraic interface;
all hypotheses needed to construct the modified actual law still have
to be checked with this row.

The averaged alternative (PSD5) could suffice for one declared actual
law, but then both its cost and its posterior depend on that law.
Existence of a law satisfying a feedback rule built from its OWN
posterior is a separate problem. Freezing another law's posterior and
transferring its source or risk budget is not justified by this note.
Likewise, a different auxiliary age gives a different c. One physical
row used on a rectangle must optimize its declared age-integrated c,
or prove the needed simultaneous constraints; it cannot be optimized
independently at every auxiliary age while retaining one unchanged law.

## 4. What the old frozen selector examples do and do not exclude

FSC28 and NGC31 fix the folded sign selector. In NGC31 the complete
backprojected source losses B_i produce a row essentially minimizing
their curvature, while the folded native field on the source slices
is alpha^2(C+M B_i). Its full folded curvature is O(alpha^2), but its
selected coefficient contrast and negative risk current stay O(1).

Switching that frozen row to the constant midpoint costs at most

    E(m)=(r/2)int |delta_w^2 U|dmu dnu,                        (PSD12)

which is O(alpha^2) for the raw fold in NGC31. The constant-row
coefficient action is

    J(m)=m int P(y)[u(y+(0,w))-u(y)]^2dy nu(dw)>=0.              (PSD13)

Consequently those examples do not refute the possibility of a
source-admissible alternative row with a declared O(alpha) raw
source allowance. This observation changes the selector; it does not
transfer the old row's future native budget to the new row.

The exact dual also prevents claiming free positivity in general.
If a=epsilon c on the actual source/mark measure, then off c=0 every
useful change away from q_* has benefit/cost ratio 1/epsilon.
Until the risk-optimal channels are exhausted,

    V(delta)=J(q_*)+delta/epsilon.                              (PSD14)

Thus an adverse fixed-row current can require a source debit of its
actual size times epsilon. The native problem must use the real
relation of delta, epsilon, phase geometry and time evolution. It
does not follow from source/current linearity alone.

OBC28 already tested a different full-backprojected optimizer for a
squared-hinge min-risk, keeping the original PDE tangent. It gives
finite-mark negative currents for EVERY auxiliary q. LPC28 extends
a different post-averaging reservoir risk to all marks, again for
every q, but at a fixed positive source deficit rather than the
vanishing native endpoint. Neither can simply be relabeled as a
Brier statement, and neither permits deleting the native material
tangent in the present application.

## 5. Exact remaining test

The concrete question is whether the native source potential, actual
live F, and actual time evolution force a useful lower bound on the
RIGHT SIDE OF (PSD7), or its per-state version, after integrating the
complete WNC32/NBC32 rectangle. Its native source, entrance, terminal,
fine and true exit faces must stay in that inequality. A positive
answer would use a genuinely posterior-dependent source-admissible
row; a fixed-selector snapshot is insufficient to exclude it.

Before constructing a feedback law, derive such a quantitative dual
bound for a finite classical stage and a finite set of auxiliary ages,
using one common row and the actual original live field. If that
fails, identify whether the obstruction is compatible with the full
native source history rather than only with a frozen pair (a,c).

## Exact sources read for this calculation

- NBC32, `native_brier_current_and_source_absorption.md`,
  `7715d914075df2823ed03ce922c273fa4f9610ba`: exact live correction.
- UGL32, `native_subcritical_growth_compatible_source_law.md`,
  `5c721217102b734b832735f360707121a55f0c78`: original source/reserves.
- QSD, `../../2026-11-15-continuation/notes/spatial_native_quadratic_sector_cancellation_and_uncolored_adjoint_gate.md`,
  `b2a3a73f191efa766fc21411a36ad74e2e478f8c`: native square cancellation
  on a fixed original law; its remaining occupation defect is not a
  source-constrained selector theorem.
- FSC28, `../../2026-11-09-signed-current/notes/full_signed_current_fixed_oblique_student_obstruction.md`,
  `1d7fca5502087a1408d5a8aff9be88f4c0a78e99`.
- NGC31, `../../2026-11-18-late-continuation/notes/native_full_output_selector_snapshot_obstruction.md`,
  `3dcf64a90d5c76ea2d2901f02f65e3953930d6be`.
- OBC28, `../../2026-11-17-evening-continuation/notes/receiving_optimized_backprojection_finite_population_tests.md`,
  `4ac49a73e5f7ca7e0181b43c849fdb0b28baa7ed`.
- LPC28, `../../2026-11-17-evening-continuation/notes/product_localized_reservoir_risk_near_cancellation_current.md`,
  `e3cf473ee802d3c3d3de5123484a0230967e74b8`.

The fixed research deadline remains 2026-11-19 13:15:45 UTC.
