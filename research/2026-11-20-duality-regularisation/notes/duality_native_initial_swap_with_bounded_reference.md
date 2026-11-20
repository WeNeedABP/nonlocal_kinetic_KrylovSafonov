# A native initial swap followed by a bounded original-reference history

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **NSW34**.
Status: proved finite-operation/native-box construction establishing
the SWAP premise of SCV in its stated observed/source sense. It
strengthens the common-level calibration; it does not close the
original Hölder target.

Complete inputs: literal ZBU32
**13364903477669cc33c67f721b252a011b191c57**; DMC34
**cfc4389ba53194cf308f75f9b524cd23f92099f4**; DCC34
**813ea29d621ab081a8ae44ffb27cabaed1ffaf48**; FPO34
**2c3836d0ad624be0b9ef620e2a00d2d6e000b9a0** and audit
**522cdea8c23422f3c3f1c6f45b1a37c2a0f9daf5**; SCV34
**7354e44549f539a580a7642c342a5f7930dd857a**; the bounded-row
original law/moment construction used in ODP/ZBU. The bounded
reference-only swap and the calendar-time copy were independently
reconstructed by `/root/native_challenge`.

## 1. Fix the honest reference and the order of parameters

Use equal initial cohort masses, original anchors z_0,z_1, a
fixed horizon T, and the native fields F_i,j=h_i,j+P. Choose
fixed exponents

    2alpha<beta_P<beta_1<min(1,sigma),

where P has coercive growth beta_P. Work first at FIXED alpha
and a FIXED positive observation resolution e. At that fixed
classical stage choose a finite-annulus original reference row
kbar_j, equal to k_j on its annulus and to ell outside it, with

    ell<=kbar_j<=Lambda,
    sup_source |(L_kbar_j-L_kj)F_i,j|<=eta_j,
    eta_j->0.                                      (N1)

An expectation for a specified reference or cohort path below
is conditional on that cohort and has total mass one. The
population sums use p_0=p_1=1/2 explicitly; nu_i^j includes p_i.

The full receiving envelopes are integrable on each compact
classical source box, so this annular choice is legitimate.
It has the direct constant-baseline finite-interlacing Markov
realization. Continue by a bounded constant row after its true
native-box exit when a conservative reference path is useful.
This continuation is not used to assert the source equation
outside that box.

Let Y^i be this reference from z_i, at the ORIGINAL physical
calendar time, and let nu_i^j be its true live marginal. The
reference is one common bounded row, and all its maximal
beta_1 moments on [0,T] are bounded independently of j.

The limit order in the construction is:

1. fix alpha,e and a desired operation tolerance;
2. choose a finite depth, finite intended velocity range,
   short flight time, bump tolerance and timeouts;
3. take j sufficiently large for all intended sources/nodes
   to lie in the genuine source box;
4. choose the finite operation upper rate sufficiently large;
5. remove that tolerance, still at fixed alpha/e, before
   advancing alpha.

All source/output errors can be made smaller than any prescribed
number at those fixed native parameters. No j-dependent unknown
derivative modulus is needed.

## 2. Two useful native bounds for the reference

Stopped Dynkin, N1, ZBU's zero own entrance, and the absolute
original source bound give

    E F_i,j(s wedge exit,Y^i_(s wedge exit))<=C s+o_j(1).
                                                               (N2)

The conservative reference has the same estimate up to a
vanishing exit-tail error. Indeed F_i,j has uniform growth at
most C_alpha(1+|z|^beta_P), while the reference has a uniform
maximal beta_1 moment. Since beta_1>beta_P and M_j<=C R_j^alpha,
the complete true exit-height contribution tends to zero at
fixed alpha as j tends to infinity. No overshoot is clipped.

The exact complementary identity is

    F_0,j+F_1,j
       =alpha^(-1)+(G_0+G_1+2E_j)/alpha+2P.        (N3)

Under a bounded original reference its correction has bounded
absolute expectation, uniformly for small alpha, after j-first
errors. For the anchor barriers use

    |(B_alpha(z)-1)/alpha|
       <=C[1+log(1+|z|)](1+|z|)^alpha,

which has a uniformly bounded expectation by the beta_1 moment.
The P expectation is bounded because beta_P<beta_1. The cutoff
term is bounded by C_alpha R_j^(alpha-beta_1)+o_j(1), and the
constant approximation correction tends to zero at fixed alpha.
Thus along the OPPOSITE reference,

    E F_i,j(s,Y^(1-i)_s)=alpha^(-1)+O(1)+o_j(1),
    int_0^T E F_i,j(s,Y^(1-i)_s)ds
                                      =T/alpha+O(1)+o_j(1). (N4)

The upper and lower bounds both follow from N2,N3. These are
bounded-reference expectations, not assumptions about arbitrary
high-rate optimized continuations.

For completeness, a temporal native modulus can also be derived
from this same original bounded row. Relative to free flight,
the velocity alpha moment is O(h^(alpha/sigma)); the position
noise satisfies

    E|int_0^h(V_s-v)ds|^(alpha/(1+sigma))
       <=h^(alpha/(1+sigma)) E sup|V_s-v|^(alpha/(1+sigma))
       <=C_alpha h^(alpha/sigma).

Dynkin for W_j, its same-time sharp modulus, and true exit tails
then yield |U(t+h,Theta_h z)-U(t,z)|<=C_alpha h^(alpha/sigma)
after j-first errors. The construction below does not require
this optional temporal estimate: its reference is copied at the
same calendar time throughout.

## 3. The finite initial transplant

For cohort i, run the two finite fair trees and short flight of
FPO toward the opposite anchor z_(1-i). Stop the operation at
its completion or its deterministic timeout, and record its
finite success/failure flag. The operation is independent of a
private reference Y^(1-i) until this completion time sigma.

All intended increments are in a finite annulus. If a requested
increment is below the fixed bump tolerance, omit that step
instead of introducing marks arbitrarily close to zero. At the
fixed tolerance this changes the terminal error by a controlled
amount. The finite number of accepted tree jumps is bounded by
the chosen depths, independently of their upper rate.

The native same-time modulus controls terminal values uniformly
in j. The fields have uniform subcritical growth
C_alpha(1+|z|^beta_P), so rare balancing branches have expected
cost bounded by C_alpha epsilon^(1-beta_P) times the fixed
intended velocity scale. The main flight occupation costs

    O_alpha(delta^(1-2alpha))+O(delta^(1-beta_P)),

which tends to zero as its duration delta tends to zero.
The fixed-depth tree occupations vanish as their finite rates
increase. Stable baseline excursions are retained and removed
by the higher beta_1 moment.

Consequently the operation can be chosen so that sigma tends to
zero, the successful terminal phase tends to z_(1-i), and both
the probability and the weighted subcritical moment of all
failed branches tend to zero, uniformly for sufficiently large j.
This is precisely the place where alpha is fixed before the
finite operation and the source box is enlarged afterward.

## 4. Copy the opposite reference at its original calendar time

At completion sigma, the private reference has already evolved
from its opposite anchor to Y^(1-i)_sigma. Its bounded-row
maximal moment makes that phase close to free flight from the
anchor when sigma is small. On the successful bounded event,

    Delta Z_sigma=Z_sigma-Y^(1-i)_sigma

is therefore small. From that time forward, use EXACTLY the
future velocity increments of Y^(1-i), and the corresponding
kinetic position increments. Then pathwise

    V_s-Y^(1-i)_(s,v)=Delta V_sigma,
    X_s-Y^(1-i)_(s,x)=Delta X_sigma+(s-sigma)Delta V_sigma.
                                                               (N5)

There is no shift in the time argument of the original row.
The new predictable row is kbar_j(s,Y^(1-i)_s,w), evaluated on
the privately retained reference history. It is even and lies
in [ell,Lambda], even though the actual physical source is the
shifted phase. The future increments are not revealed early:
the reference is adapted and only its current history is used.

On a failed operation use any declared bounded continuation.
Its small probability and subcritical moment remain in all
ledgers. Per-cohort history Markovization preserves the actual
live marginals, full source and true exits, so the entire history
belongs to the admissible finite-control union.

It would be WRONG to cancel L_kbar_j-L_kj at the shifted source.
No such cancellation is used. The source is paid by the full
stopped occupation identity in Section 6.

## 5. True exits and convergence of the observed swapped pair

At a fixed operation tolerance the early controlled portion has
only finitely many bounded intended jumps. The later copied row
has the original bounded upper constant. Thus the entire new
history has a uniform maximal beta_1 moment, independent of j
and of the fast operation rate. Its constant may depend on that
fixed finite tolerance/depth.

The same true native-box exit calculation as in N2 now applies:
exit probability and complete frozen exit-height contribution
tend to zero at fixed alpha/tolerance as j grows. This includes
the unbounded original receiving velocity at the exit. A small
Galilean phase offset cannot create an unpriced boundary event;
all histories are stopped at their own genuine native box exit.

On the successful bounded event, N5 and the SAME-TIME native
modulus show that the F_i,j occupations differ from those of
the opposite reference by a quantity tending to zero as the
operation tolerance is removed. The normalized raw contribution
is at most C alpha^(-1) d_0(Delta Z)^alpha; alpha is fixed here.
The barriers and P have bounded first derivatives. Bad events
are paid using the uniform subcritical growth and beta_1 moment.
Cutoff/exit tails are first removed in j.

For the common positive observation K_t at fixed resolution e,
translation continuity in L1 gives convergence of the entire
observed population pair to the swapped reference pair
(K_t nu_1^j,K_t nu_0^j), integrated in physical time. The prefix
of vanishing duration contributes at most its length, and failed
branches contribute their actual small mass. Quadratic overlap
is 1-Lipschitz in the two observed masses, so every mixed objective
has the same limit. No continuity of the rough k_j in its source
or any raw total-variation continuity of its transition law is
assumed.

## 6. The complete source has the claimed scale

For the new tagged physical history, stopped Dynkin gives exactly

    C_swap,j
       =sum_i p_i E int_0^T F_i,j(s wedge exit,Z_(s wedge exit))ds
          -T sum_i p_i F_i,j(0,z_i)
          -sum_i p_i E int_live (T-s)A_i,j(s,Z_s)ds. (N6)

The initial own height tends to zero. The last term is bounded
in absolute value by C T^2, irrespective of the shifted reference
coefficient, because it is the ORIGINAL source A_i,j at each
actual live source. Sections 3--5 and N4 identify the first term.
Therefore, in the declared order,

    C_swap=T/alpha+O(1),
    C_ref=o(1),       T_live=T+o(1).                (N7)

If the bounded rough original-source occupations do not converge
uniquely, extract their numerical subsequence. The statement is
the displayed uniform O(1) source correction; no false identification
of a rough-source product is required.

The native fine classifier for the bounded original reference
also gives J_ref=O(alpha)+o(1) for SCV/SHM's declared fine
observation scale. Together with the observed convergence in
Section 5, N7 proves SCV's S8 premise in exactly the form used
in its mixture identity and value bounds.

## 7. Consequence and remaining obligation

An actual fraction theta of these source-priced swapped histories
can be mixed with the original reference histories. Its source is
affine and its observed quadratic risk has SCV's exact formula

    J_theta=theta(1-theta)T_live+(1-2theta)^2 J_ref.

Thus the positive common-level calibration is available through
honest finite native histories, not merely an assigned two-state
posterior. Where SCV's declared matching upper bound and dual
hypotheses apply, its sharp value parabola and positive common
time level follow.

This establishes a calibration, not cheap communication: the
swap costs T/alpha+O(1). It does not make the actual original
kinetic source law transfer a cohort at an O(1) height price.
That distinction is exactly why the construction does not resolve
the original theorem. A source-matched improvement must still
change the genuine Bellman-defect/exit occupation identified in
SCV, rather than erase the nonzero common time level.
