# The carrier baseline does not bound the raw feasibility multiplier

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **WMS38**.
Status: exact finite-row obstruction and same-prior baseline comparison;
independent audit requested. The finite-row example is compatible
with WCM's algebraic bounds, but is not asserted to realize its
Gaussian insertion influences or a complete native temporal history.

## 1. Existing obstruction and the scope of this calculation

This is not a new general discovery that source selection prevents
an unselected constant-row cancellation. The complete JZF35 source
aa833b1396099952e5c8ad9373f68eaccf208bbf and its audit
5d31c5c0733693ff78ba95a809db60776cc17268 were read, as were NDS35
2e3a9cd61bf3179d56a406677a836794d479fead and its audit
4b2e053eb204f8c18892537e9561976feac9e2cc. Their instantaneous,
non-native scope is retained. MTC37's exact raw-shadow debit is
72ed19561763ce80ec94f08ae2715f0d2d899b37; the headroom resource
and its signed-price limitation are KHG37
81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8 and KPC37
04c65fd1da832c500f6ba10e79693a0df949782f. Those sources were
checked in full. The complete source ledger is PTO37 v2,
9d9658fc62b7ef59c2feadd6a1236d3d38b14f60.

The exact native source definitions were rechecked in VSL37,
potential_powered_cap_source_law_and_chain_birth.md,
2e9f66627ea66e4c359768e9340fdaa44491b746. They are
v_i=u_i^alpha for a fixed integer alpha>=2, full
J_(v_i)=int |delta_w^2 v_i|nu_sigma(dw)/2, and the ORIGINAL
unweighted power chain birth

    B_i=int [D_alpha(u_i^+,u_i)+D_alpha(u_i^-,u_i)]nu_sigma(dw)/2.

The WCM interface is
transfer_weighted_carrier_moreau_exact_current_and_law.md,
907571e07a7901c9c772233e6f7481659d82c686; the full-row amplitude
payment is WCF38,
transfer_weighted_carrier_cross_constant_floor_absorption.md,
6f939d17c228490c3e347746d5bc92c228eb9db5.

The precise additional point here is that replacing WCM's raw
Q_car test by the raw gap test does not remove the large multiplier
through a baseline sign change. Their difference is a paid native
curvature test, and their completed multipliers have an exact
shift relation. No actual law from one objective is reused for
the other objective.

## 2. When the constant-floor row is actually feasible

At an active native source write v=v_i>0 and use a fixed controlled
annulus E with dm=nu_sigma/2. The original source constraint is

    A_q v>=-F+delta_v J_v+rho_v B,
    q=a_floor+r 1_E, 0<=r<=Q, r even.

Put

    d(w)=delta_w^2(1-v)=-delta_w^2 v,
    c_z=F+Yv+a_floor L_1v-delta_v J_v-rho_v B.       (M1)

Then the exact annular constraint is int_E r d dm<=c_z. The
full background, full J and full B stay in M1. The constant-floor
comparator r=0 is feasible if and only if c_z>=0. The original
strict reference implies a nonempty feasible set and quantitative
slack at that reference; it does not imply c_z>=0.

For WCM let

    Psi_Q=sum_j v_j^2 Phi_j, 1<=Phi_j<=C_k,
    A_Q=delta_w^2 Psi_Q,
    V_Q(c_z)=max_feasible int_E r A_Q dm.

Finite-annulus duality gives the actual raw multiplier lambda>=0:

    V_Q(c_z)=min_(lambda>=0)
                 [lambda c_z+Q int_E(A_Q-lambda d)_+dm]. (M2)

For a box row rhat, without assuming feasibility, the exact completed
comparison is the MTC identity

    pi c_z+V_Q(c_z)
      >=int rhat(A_Q+pi d)dm
                 +(pi+lambda)(c_z-int rhat d dm).    (M3)

Here pi=2v Phi_i is WCM's native Q material price. Its boundedness
pays the pi-weighted native action through PTO. It does not pay
the lambda-weighted constraint defect. The same distinction applies
to a genuinely new optimizer for the gap objective below.

## 3. A finite-row obstruction compatible with the carrier bounds

Normalize one symmetric annular packet to dm(E)=1. For
0<epsilon<=1/4 let

    Q=2, d=-epsilon, c_z=-epsilon, A_Q=-1.           (M4)

Every feasible row has int_E r dm>=1. Thus every raw optimum
has mean exactly one and V_Q=-1. The scalar dual is

    -lambda epsilon+2(-1+lambda epsilon)_+,

whose unique minimizer is

    lambda_Q=1/epsilon.                              (M5)

The constant-floor competitor has defect epsilon, and its true
raw dual debit is exactly lambda_Q epsilon=1. A strict interior
reference r_ref=3/2 has box headroom at least 1/2 and source slack
epsilon/2. In particular it has a fixed multiple of the full packet
curvature J_v=epsilon as slack. A positive scalar slack of order
epsilon squared can also be included. None of these facts bounds
lambda_Q independently of epsilon.

This example is compatible with WCM's matched algebraic raw shape,
not merely an arbitrary bounded A. At the sender set

    v=1-epsilon/2, Phi=2;

at each of the two packet receivers set

    v^+=v^-=1,
    Phi^+=Phi^-=2v^2-1/2.

For the indicated epsilon range every displayed Phi lies in [1,2].
There is only one active native color on these receivers. Directly,

    delta^2 v=epsilon,
    delta^2(v^2 Phi)=2(2v^2-1/2)-4v^2=-1.           (M6)

The paired native energy is epsilon squared/2, and the native
material prices are bounded by four. The sending gray defect
1-v^2 is O(epsilon). Thus bounds on Phi, material price, native
source curvature or energy do not make the raw multiplier debit
in M5 small.

One can encode M1 at the tested source by the finite-row time jet

    Yv=-F+delta_v epsilon+rho_v B
                                  -(a_floor+1)epsilon. (M7)

It yields c_z=-epsilon exactly; the displayed reference then has
the source slack epsilon/2. If u=v^(1/alpha), the literal paired
chain birth on this near-one packet is
2D_alpha(1,u)=O(epsilon squared), not a freely renamed source.
This observation concerns the local finite-row coefficients only.
It does not construct globally smooth full stable profiles, verify
the stronger original u reference on them, or provide the native
fixed-horizon entrance/history. Any true compactification also has
its actual far-tail chain birth, which need not be O(epsilon squared).

The receiver Phi values in M6 have not been proved to be the
simultaneous WCM Gaussian insertion test of some prior. Therefore
M4-M7 refute an inference based only on WCM's displayed bounds
and source-row algebra; they are not a counterexample to a theorem
using more of WCM's exact Gaussian structure. The separate
Gaussian source-profile coding investigation must retain that
distinction and the original native-history requirements.

## 4. Exact effect of subtracting the carrier mass

Let a(z)=sum_j v_j(z)^2 and consider the new raw GAP objective

    Z_car=Q_car-int a dmu,
    Psi_Z=Psi_Q-a,
    A_Z=A_Q-delta_w^2 a.                             (M8)

WCM supplies a separate actual-law construction for this bounded
test. Choosing it changes the raw optimization problem; its
own law cannot be identified with the Q_car law.

At a source with active color i and v=v_i, define the nonnegative
paired native energy coefficient

    E_v(w)=sum_j [(v_j^+-v_j)^2+(v_j^--v_j)^2].

The other native sending value is zero, even if its true receiver
is positive. The exact square identity gives

    delta_w^2 a=-2v d+E_v,
    A_Z=A_Q+2v d-E_v.                               (M9)

The material prices satisfy

    pi_Z=2v(Phi_i-1)=pi_Q-2v>=0.

Consequently the completed coefficient is exactly

    A_Z+pi_Z d=A_Q+pi_Q d-E_v.                      (M10)

The bounded baseline material shift has canceled the corresponding
bounded raw shift. It has not canceled a raw multiplier.

For the finite-row family in Section 3,

    E_v=epsilon squared/2,
    A_Z=-1-2epsilon+epsilon squared/2,
    lambda_Z=1/epsilon+2-epsilon/2.                  (M11)

Thus the raw GAP multiplier also diverges. More specifically,

    lambda_Z=lambda_Q+2v+E_v/epsilon,
    lambda_Z+pi_Z=lambda_Q+pi_Q+E_v/epsilon.          (M12)

The completed multiplier retains the same unbounded scale. The
nonnegative material price of the gap is useful for its own source
estimate, but it does not supply a bounded feasible-repair price.

For general coefficients M9 need not preserve a pointwise optimizer,
and one must not assert lambda_Z=lambda_Q+2v exactly. Its last
nonnegative E_v term remains, and the restricted dual domain
lambda>=0 matters. M11-M12 are exact for the stated example only.

## 5. Q and gap raw programs differ by a paid native action

There is a broader quantitative same-prior statement. At a fixed
source, with the SAME feasible set, put

    R_a=Q int_E |delta_w^2 a|dm.

Every feasible row r satisfies

    |int r A_Q dm-int r A_Z dm|<=R_a,
    |V_Q(c_z)-V_Z(c_z)|<=R_a.                        (M13)

If r_Z is a raw gap maximizer, its Q raw value gap is at most
2R_a; conversely a Q raw maximizer has gap raw value gap at most
2R_a. This follows by applying the first bound to the row and to
the two maxima. It does not compare different prior laws.

Pointwise in the mark,

    |delta_w^2 a|
                 <=2sum_j |delta_w^2 v_j|+E_v(w).

Because E is symmetric and dm=nu_sigma/2,

    int_E E_v dm=sum_j int_E |Delta_w v_j|^2nu_sigma(dw).

Hence on either objective's OWN source-feasible actual law,

    R_a<=Q[2sum_j J_(v_j)
                     +a_floor^(-1)sum_j Gamma_q(v_j)]. (M14)

PTO's pooled full-curvature ledger and GEL's original square ledger
give, with the actual entrance defect and scalar forcing retained,

    int_dt int R_a dmu_t<=C(G0+D), D=M int F.        (M15)

The constant depends only on the fixed row/source constants and Q;
there is no p, k, observation-age, or native-stage loss in M15.
The full J/chain-birth conditions remain the ones used to establish
that actual native ledger. They are not inferred from the finite-row
toy in Section 3.

Thus a raw gap law is a paid approximate Q raw maximizer at its own
priors, and a Q raw law is a paid approximate gap raw maximizer at
its own priors. Their exact feedbacks and evolving marginals can
still differ. Baseline subtraction cannot be treated as a new
order-one resource that removes the missing feasibility debit.

## 6. Natural-p observer accounting and the surviving gate

Nothing in WCM/WCF forces an enhanced p k observer scale. At the
natural covariance scale eta=p, the BRH constant-floor reserve
p^beta kappa^(sigma-2)V pays a sufficiently small structural
literal copy, and its own mass error
p^(1+beta)kappa^sigma U is Cp U/(T-t). WCF adds only the actual
history cost Ck(G0+D), not a gray age clock or a Z/k term.

If the remaining selected rough-row term admitted an independently
proved lower bound -C p kappa^sigma M plus paid native action, then
the existing logarithmic-age program would allow k=p^(-a),
H=p^(-b) with a<b<1-beta; a sufficiently large fixed k would also
avoid WCF's structural lower threshold. This is a CONDITIONAL
accounting observation, not the missing selected-current proof.

The remaining exact obstacle is M3 on sources with c_z<0. Constant
floor feasibility is not automatic there. Bounded insertion prices
and subtracting the native carrier baseline do not pay its raw
shadow defect. A complete proof needs either a genuinely feasible
comparison, a new native-profile/history estimate on the multiplier
times its actual deficit, or another construction whose current
and original source feasibility can both be verified.
