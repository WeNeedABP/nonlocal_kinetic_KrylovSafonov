# The reselection trace and the common-law cross-transport debit

Date: 2026-11-08. Author: `/root/reselection_trace`.

Claim status: **WRITTEN AUXILIARY IDENTITIES AND CONDITIONAL CRITERION; audit requested.**
The original target in `../../../docs/research/TARGET.md` remains unresolved.
The new estimates below do not assert that the missing debit is bounded.

## 1. Question and exact source versions

NTR pays the ordinary physical-flight variation of the scalar native field,
but its switch count is only time weighted. Its bound `C alpha/h` cannot be
made small by the permitted mesh-after-field refinement order. This note
separates the continuous center-shock calculation from a finite-mesh,
source-sensitive estimate on two original positive deficits.

The source versions used are:

| Source | Git blob | Use |
|---|---|---|
| `../../2026-11-05-native-overlap/notes/native_overlap_union_profile_energy_ledger.md` | `41c531a50b51b66026e944c381dbc97957c41284` | Same native field and full receiving values; union profile; finite-height color assignment. |
| `../../2026-11-05-native-overlap/notes/native_overlap_transport_and_reselection_ledger.md` | `af51c920e170693817f8f039c5a21ca936f14544` | Paid ordinary-flight variation and unpaid singular reselection trace. |
| `../../2026-11-05-native-overlap/audits/root_audit_transport_and_reselection_ledger.md` | `93c5db87cd4b83042537609f0316392df9ef8f68` | Matching audit of the ordinary-flight estimate and the mesh-rate limitation. |
| `../../2026-11-04-window/core_native_brownian_center_envelope_law.md` | `15ac751466206b6d6582058b09d1e3eaa28de537` | Original selected finite-mesh construction and essential-source passage. |
| `../../2026-11-04-window/root_audit_native_stochastic_envelope.md` | `a2c053e34eef9ea3d125d9ea1804514f7e12084d` | Matching construction audit. |
| `../../2026-11-05-native-overlap/notes/root_native_gaussian_bregman_budget.md` | `4e800bf771666424f65c879bafbe8883890a53a2` | Exact postflight Gaussian Bregman identity. |

The source hashes were read from the materialized repository bytes. There
is no appeal below to an unproved rough Itô formula.

## 2. A smooth two-branch center shock: what the work measure actually is

This section is a local diagnostic with an additional smooth-branch
hypothesis. Suppose two smooth local proximal branches of one profile have
values

    D_i(t,x,c)=U(t,x,v_i)+b|v_i-c|^2,  i=0,1,

where the local minimizers `v_i` are smooth, and the actual envelope is
`D=min(D_0,D_1)` in the region considered. Assume that the branches have
opposite native colors on this region and finite height. Write

    Z=D_1-D_0,   I=1_{Z<0},   V=v_I,
    dX_t=V_t dt,             dC_t=sqrt(2) dB_t.

All objects are stopped inside the smooth branch chart. The envelope
stationarity identity gives

    grad_c D_i=2b(c-v_i),
    grad_c Z=2b(v_0-v_1),
    d[Z]_t=8b^2 |v_1-v_0|^2 dt.                       (CT1)

If the finite-height native separation gives `|v_1-v_0|>=delta>0`,
the scalar gap is nondegenerate in its Brownian direction, even though
the position-dependent drift may be large. In particular the time spent
on `Z=0` is zero in this chart. This follows from the scalar occupation
formula and the positive lower bound in (CT1).

With symmetric semimartingale local time normalized by

    L_t^0(Z)=lim_{epsilon down to 0}
       (1/(2 epsilon)) int_0^t 1_{|Z_s|<epsilon} d[Z]_s,

the minimum has the exact Tanaka identity

    dD=1_{Z>0} dD_0+1_{Z<0} dD_1-(1/2) dL^0(Z).      (CT2)

To reconstruct the identity, use `D=(D_0+D_1-|Z|)/2`, apply the ordinary
Itô formula to smooth convex approximations of `|z|`, and pass through
their nonnegative second-derivative measures. This also fixes the
factor `1/2`; it is not a convention-free unspecified local-time term.

Thus the favorable center work at a two-branch shock pays a local-time
measure. It does not count crossings of the binary selected color. For
example, a one-dimensional Brownian gap crosses zero infinitely often
on its zero set while its local time on a finite interval is finite.
This example illustrates only the trace distinction; it is not asserted
to be an admissible native source field.

For later comparison set `a_i=partial_t D_i+v_i dot grad_x D_i`. On the
two sides of the shock the gap drift is

    beta_0=a_1-a_0+(v_0-v_1) dot grad_x D_1+Delta_c Z,
    beta_1=a_1-a_0+(v_0-v_1) dot grad_x D_0+Delta_c Z.   (CT3)

The original equation determines each own-characteristic term `a_i` by
the envelope differentiation rule. A uniform contact estimate also
requires that branch to be a genuine minimum for the envelope to which
the estimate is applied; no such estimate is asserted for an arbitrary
inactive local minimum of U. In either case the equation does not
automatically control the spatial terms displayed in (CT3). Dropping
those terms would freeze the physical-position feedback which the
actual scheme retains. Section 3 uses separate GLOBAL minima, where
the contact inequalities are valid.

Neither (CT1) nor (CT2) is passed here through a nonsmooth native limit.
The finite-mesh result below avoids this issue entirely.

## 3. Two original envelopes on one prescribed common flight law

Return to the original complementary positive deficits, on one fixed
classical member of the native sequence:

    h_0=W/alpha+KQ,       h_1=(1-W)/alpha+KQ,
    h_i>=1,              h_0+h_1=1/alpha+2KQ,
    (T+L_k)h_i<=a(t)+epsilon,                          (CT4)

with the same original row `lambda<=k<=Lambda`, the original full
receiving values, and `sigma=2s` in `(0,2)`. The MTP/NUP logarithmic
barrier can be used. Take a continuous deterministic source cap on the
fixed horizon, as supplied by that explicit barrier; its integral is
the quantity used below. All source and receiving compacts are chosen
in the original native order.

Define their separate global proximal envelopes at the same state:

    D_i(t,x,c)=inf_v [h_i(t,x,v)+b|v-c|^2],
    v_i in argmin_v [h_i(t,x,v)+b|v-c|^2],
    S=D_0+D_1.                                         (CT5)

These envelopes are not identified with the finite-index NUP envelope.
On a bounded-height opposite-color tie of NUP, however, NUP7--8 give
bounded competitors for both envelopes in (CT5), at a loss `O(alpha)`.
This is the only comparison needed to make (CT5) relevant to reselection.

At each mesh state choose both actual minimizers `v_{i,k}` before the
next randomness. Let the common physical flight have an arbitrary
predictable bounded velocity `V_k`; the interesting choices include
either minimizer or their convex combinations. After the flight, use
the SAME fresh Gaussian center increment for both envelopes. This
defines a new common-state construction with its own ledger. No budget
from either original separate law is transferred to it.

For a fixed receiving radius `R`, put

    P_{i,R}=int_{|q|<=R} (delta_q^2 h_i(t,x,v_i))_+ nu(dq),
    B_k=sum_{i=0}^1 (V_k-v_{i,k}) dot grad_x h_i(t_k,X_k,v_{i,k}).
                                                               (CT6)

Here `B_k` is signed. Keeping its sum before taking the positive part
preserves possible cancellations between the two colors.

At each active winner, global positivity and minimizing comparison give

    delta_q^2 h_i>=-2 min(b|q|^2,D_i).

The exact same finite-radius essential-source passage as in NSE therefore
yields, with `q_*=1-sigma/2`,

    T h_i+(lambda/2)P_{i,R}
       <=a+epsilon+C b^(sigma/2)D_i^(q_*).             (CT7)

This uses a continuous finite receiving radius before the classical
index. The unknown positive Borel far tail is discarded in the favorable
direction, and the negative tail is bounded by the displayed contact
comparison. An exceptional measurable row value is never evaluated.

Taylor-expand the old minimizer competitor along the ACTUAL common
flight `V_k`. Its derivative is

    (partial_t+V_k dot grad_x)h_i
       =T h_i+(V_k-v_{i,k}) dot grad_x h_i.

Consequently the postflight envelope values satisfy

    D_i^+ +(lambda/2)h_k P_{i,R}
      <=D_{i,k}+h_k[a+epsilon+C b^(sigma/2)D_{i,k}^(q_*)
                    +(V_k-v_{i,k}) dot grad_x h_i]+r_{i,k}.       (CT8)

At a fixed classical field and localization, the summed remainders
tend to zero as the mesh tends to zero. No lower mesh bound in alpha is
used. Choose each postflight winner `u_i` before the fresh center
increment `xi_k~N(0,2h_k I)`. The individual convex center potentials
give exact nonnegative Bregman gaps `R_{i,k}` and

    D_{i,k+1}=D_i^+-2b(u_i-C_k) dot xi_k
                           +b|xi_k|^2-2b R_{i,k}.      (CT9)

Include the full last increment if it causes the prescribed exit, then
freeze. The alive-step indicator is predictable. Summing (CT8)--(CT9)
and taking conditional expectations proves

    E S_stop +(lambda/2)E sum_alive h_k(P_{0,R}+P_{1,R})
                +2b E sum_alive (R_{0,k}+R_{1,k})
      <=S_initial
        +E sum_alive h_k[2a+2epsilon+4bd
               +C b^(sigma/2)(D_0^(q_*)+D_1^(q_*))+B_k]
        +o_mesh(1).                                    (CT10)

Every term in (CT10) belongs to this one common-state construction.
The new term `B_k` is exactly what is lost by pretending that both
profiles move on their own winning characteristics at the same time.

## 4. Complementary receivers force a divergent debit on common finite time

Stop on a fixed source-center compact and before `S>H`. Then the two
winners lie in one fixed ball `B_{V_*}`. Choose a common absolute
receiving ball `B_r`, with positive volume, and choose
`R>r+V_*` before the native index.

For every receiver `u in B_r`, positivity of the reflected receiver
and the active-source bound imply

    h_i(t,x,u)
       <=(delta_{u-v_i}^2 h_i(t,x,v_i))_+ +2D_i.

The lower stable weight on the fixed receiving ball consequently gives

    int_{B_r} h_i(t,x,u)du
       <=R^(d+sigma)P_{i,R}+2|B_r|D_i.

Now use the LITERAL complementary relation in (CT4) at the SAME
receiver `u`. With `c_r=|B_r|R^(-d-sigma)>0`,

    P_{0,R}+P_{1,R} >= c_r/alpha-2c_r S.                (CT11)

Let `tau` denote the total alive duration up to a fixed horizon `T`,
including the same vanishing flight overshoots as NSE. Discarding the
nonnegative terms in (CT10) and using (CT11) gives

    (lambda c_r/(2alpha)) E tau
      <=S_initial+2 int_0^T a_+(t)dt
        +T[2epsilon+4bd+2C b^(sigma/2)H^(q_*)+lambda c_r H]
        +E sum_alive h_k B_k +o_mesh(1).               (CT12)

In particular, after the admitted fixed-field mesh limit,

    E int_alive (B(t))_+ dt
       >= (lambda c_r/(2alpha)) E tau-C_(H,T,compact,b). (CT13)

At a fixed classical field, retain the joint marked occupation of
`(V,v_0,v_1)` when refining the mesh. All gradients in (CT6) are then
continuous and bounded on the fixed compact, so this passage uses
that joint occupation, not products of independent weak limits. In a
subsequent native limit with bounded positive work mass, the notation
in (CT13) may instead mean its retained positive work measure. There
is no claim that an unrelated rough gradient times a weak occupation
is defined.

This is a mesh-free necessary cost. If one proves both

    liminf_{alpha down to 0} E tau > 0,
    sup_alpha E int_alive (B(t))_+dt < infinity,         (CT14)

for this SAME common-state continuation from a bounded pair of
envelopes, (CT12) is a contradiction. Neither premise in (CT14) has
been proved for the unrestricted native construction here. In
particular a bounded initial pair does not itself give a uniform
positive future lifetime when the cross-transport term is uncontrolled.

The criterion uses every dimension. It retains the original full
receiving values and the correct limit order, and does not divide a
time-weighted switch count by the mesh.

## 5. The signed mixed product is explicit when the envelopes are smooth

At differentiability points of both envelopes, write

    Z=D_1-D_0,       S=D_0+D_1,
    Delta v=v_1-v_0=-(1/(2b))grad_c Z,
    v_bar=(v_0+v_1)/2.

The envelope identities identify `grad_x D_i` with the original
`grad_x h_i` at the chosen smooth branch. If `V=v_bar`, then the exact
cross-transport sum is

    B=-(1/2)Delta v dot grad_x Z
      =(1/(4b))grad_c Z dot grad_x Z.                   (CT15)

For a genuine selector of the minimum of THESE TWO envelopes,
`V=v_0` on `Z>0` and `V=v_1` on `Z<0`, it is instead

    B=(1/(4b)) grad_c Z dot
                          [grad_x Z+sign(Z)grad_x S].  (CT16)

These products have no sign from monotonicity in the center. In
particular the second term in (CT16) must not be silently omitted when
replacing this minimum selector by an average. This is a direct
two-envelope version of the signed transport issue, with the underlying
common law and all its source terms specified.

The minimum selector in (CT16) is not automatically the finite-index
NUP selector. Their envelopes differ by `O(alpha)` on bounded sublevels,
but this does not identify their gradients or selectors. To apply
(CT10) to the literal NUP law, set V to its actual physical velocity
and retain the unmodified formula (CT6). No extra selector identity is
needed for (CT10)--(CT13).

## 6. Next test and limits of this advance

The source-sensitive next question is whether the positive part of
(CT6), or its signed sum in (CT10), can be paid on a common-state
continuation through an actual opposite-color reselection. The smooth
shock calculation (CT3) shows exactly where this same quantity enters
the local gap drift. A center Bregman bound by itself does not pay it.

A separate note, `reselection_instantaneous_cross_transport_calibration.md`,
tests a tempting pointwise estimate of this debit by instantaneous
receiving curvature, source, and center work. Its examples have a
shrinking future strip; they do not satisfy the full fixed-horizon
native failure package and do not refute the target.

What is established here is the exact local trace identity and the
finite-mesh common-law inequality (CT10)--(CT13). What remains open is
the uniform source-sensitive cross-transport payment, together with
a compatible positive future lifetime, for the actual native fields.
