# ZBU32: an exact-anchor union law with zero limiting birth cost

Date: 2026-11-19 UTC. Author: `/root/native_law`.
Status: auxiliary source-law refinement; independent audit requested.

MAP29's already established separate opposite-anchor barriers remove the fixed birth height in NUI32. Applied to UGL32, they give a common center row whose normalized source ledger through a short horizon T is at most C T, with zero limiting entrance cost. The positive material source C is retained. This does not yet beat a communication lower bound for a unit spatial contact.

## 1. Exact recovered inputs

The complete source and matching audit of MAP29 were read:

- `research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`, blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`;
- its audit `audit_entropy_marginal_anchor_barriers_asynchronous_path_ranges.md`, blob `a58028c2d0efe333b45b133ed3beffce84c4996d`.

Use the exact sharp native field U, with the common reflection putting physical transport in the form T=partial_t+v.grad_x, and exact anchors

    U(0,z_i)=i,   i=0,1,     d_0(z_0,z_1)=1,
    d_0((x,v),(y,w))=(|v-w|^8+|x-y|^(8/(1+sigma)))^(1/8).

The SAME-TIME modulus has coefficient one: |U(t,z)-U(t,z')|<=d_0(z,z')^alpha. This eighth-power gauge is a metric: apply the snowflake triangle inequality in position, then the l^8 Minkowski inequality. It is bounded above by |v-w|+|x-y|^(1/(1+sigma)). Keep alpha below all inherited STF/MRP and moment ceilings.

MAP29 constructs a smooth cost

    B_alpha(z)=exp(alpha ell(d_0(z,0))),

where ell majorizes log, is zero for radius<=1/4, equals log for radius>=1/2, has a fixed lower bound -c_0, and ell(1)=0. In particular

    B_alpha>=exp(-c_0 alpha),
    B_alpha(z_1-z_0)=1.                                  (ZBU1)

Its global Euclidean first derivatives, full stable absolute second-difference integral, and centered kinetic material derivative are bounded by C alpha. These bounds are uniform for all original rows in the fixed ellipticity interval and all senders, including unbounded receivers. Its growth exponent is alpha, strictly below a fixed stable moment exponent.

Put zbar_i(t)=(x_i+t v_i,v_i). The actual original martingales from the exact anchors imply MAP29's deterministic inequalities at every phase point and 0<=t<=1:

    U(t,z)<=B_alpha(z-zbar_0(t))+C alpha t,
    1-U(t,z)<=B_alpha(z-zbar_1(t))+C alpha t.           (ZBU2)

This is a global future-time statement, not a birth-time sharp-modulus extrapolation. Its proof uses the original opposite law with its true full receivers and future-predicted free-flight coordinates. We use precisely that proved conclusion.

Define

    G_i(t,z)=B_alpha(z-zbar_(1-i)(t))-1+C_* alpha t,
    R_i(t,z)=i+(1-2i)U(t,z)+G_i(t,z).                 (ZBU3)

Choose C_* structurally as in MAP29. Then R_i>=0 globally on the strip and R_i(0,z_i)=0. Also, at every original sender and under any upper-bounded even row k,

    |T G_i|+int |delta_w^2 G_i|nu(dw)<=C alpha,
    G_i>=exp(-c_0 alpha)-1,
    |G_i(t,z)-G_i(t,z')|<=C alpha |z-z'|.              (ZBU4)

The individual G_i need not be nonnegative. The original fields R_i are nonnegative, which is the premise UGL requires.

## 2. Legal classical inputs with every receiving value preserved

Use the same CPB v2 classical approximation as NUI32: at a fixed alpha, W_j approximates U within delta_j->0 throughout |x|,|v|<=2R_j, R_j->infinity. Globally |W_j|<=M_j<=C(1+R_j)^alpha, with M_j>=1, and on |x|,|v|<R_j there is a common original even row k_j in [lambda,Lambda] with

    |T W_j+L_kj W_j|<=h_j,       h_j->0.              (ZBU5)

The classical comparison is the pointwise one used in NUI; no a.e.-to-path substitution is introduced. Choose a fixed smooth cutoff chi, zero on the unit ball and one outside twice that ball, and put

    E_j(z)=delta_j+2M_j[chi(v/R_j)+chi(x/R_j)],
    h_i,j(t,z)=[i+(1-2i)W_j(t,z)+G_i(t,z)+E_j(z)]/alpha.
                                                               (ZBU6)

For sufficiently small fixed alpha, these fields are globally nonnegative. Inside the 2R_j box use (ZBU2) and the delta_j correction. Outside that box, at least one cutoff is one, so 2M_j dominates the possible -M_j raw field and the lower bound -c_0 alpha for G_i. Increase the fixed lower bound on M_j if necessary. This is a deterministic correction at the current phase, not a path-dependent future envelope.

Every h_i,j is C1 in time and position and C2 in velocity, with growth bounded by a small power p<beta<min(1,sigma). A convenient common choice is p=2alpha, alpha<=beta/8. The finite-stage constant may depend on j and alpha, as UGL permits. The complete original receivers are those in (ZBU6), even outside the approximation box.

On the original source box, the spatial cutoff has zero material derivative and the velocity cutoff has full stable generator bounded by C M_j R_j^(-sigma). Therefore both fields use the SAME original k_j and satisfy

    (T+L_kj)h_i,j<=A_j,
    A_j=C_0+(h_j+C_cut M_j R_j^(-sigma))/alpha.         (ZBU7)

Here C_0 is independent of alpha, j, T<=1/2, and the envelope metric. The positive C_0 is paid as an actual source. Unlike DFB's decreasing-time correction, no source-free drift is claimed.

## 3. Actual common union law, entrance, and honest exits

Apply UGL32, blob `5c721217102b734b832735f360707121a55f0c78`, to (ZBU6), with its compatible quadratic metric

    Q_t(x,c;y,v)=|x-y-(t-T_*)(c-v)|^2/(2delta)+b|c-v|^2,
    U_i,j=inf_(y,v)(h_i,j+Q_t),    U_j=min(U_0,j,U_1,j).

Fix delta<=1, b>=1 and a fixed focus T_*. Use a strict future buffer inside [0,1]. On a growing center box |x|,|c|<3R_j/4, the zero-penalty competitor has size at most C_alpha(1+R_j^(2alpha)). Every true contact thus lies at Euclidean distance at most C_alpha R_j^alpha from its center, by coercivity of Q. For all sufficiently large j this is less than R_j/8. Consequently EVERY true contact over the construction's cutoff support is inside the original source-valid box. This is the same all-contact argument as NUI32 and applies to both new fields.

UGL constructs the full actual q_U law before taking its honest exit tau_j from |x|,|c|<R_j/2. Its common row lies in [lambda/2,Lambda+lambda/2] and keeps the immutable entrance bit out of the selector. Let the entrance be the exact tagged two-atom distribution (z_I,I), with either fixed positive mixing weights. At its own anchor,

    0<=h_I,j(0,z_I)<=2delta_j/alpha,
    E U_j(0,Z_0)<=2delta_j/alpha.                      (ZBU8)

There is no fixed positive normalized entrance height. The smoothing in MAP was chosen to have exact value one at the unit opposite-anchor displacement.

With the ordinary UGL selector and any fixed epsilon in (0,1], set

    B_j(T)=2delta_j/alpha+(A_j+C_epsilon)T,
    C_epsilon=(Lambda epsilon/4)int min(|w|^2,1)nu(dw).

For every bounded actual stop theta<=T wedge tau_j, UGL gives

    E U_j(theta,Z_theta)
      +(lambda/8)E int_0^theta (A_hJ,j+A_Uj)dt
       <=B_j(T),
    E sum_(0<s<=T wedge tau_j) G_(Delta C_s)
       <=C_gap B_j(T),
    C_gap=4(Lambda+lambda/2)/lambda.                   (ZBU9)

The source inequality also holds with the sharper right side 2delta_j/alpha+(A_j+C_epsilon)E theta. In particular, fixing alpha first,

    limsup_(j->infinity) B_j(T)<=C_1 T,
                         0<T<=1/2,                  (ZBU10)

with C_1 independent of alpha, T, and the metric. The variant selector of FSR32 with min(|w|^kappa,1), sigma<kappa<2, is equally admissible; replace C_epsilon by its finite explicit integral and retain that dependence.

The upper-row maximal estimate gives P(tau_j<=T)<=C R_j^(-beta). The literal exit height tends to zero in mean at fixed alpha. Indeed U_j<=min_i h_i,j, the cutoff contribution is bounded by C_alpha M_j, and the remaining growth is at most C_alpha(1+|Z_tau|^(2alpha)). On the exit event the path supremum is at least R_j/2. Its beta moment yields an upper bound C_alpha[R_j^(alpha-beta)+R_j^(2alpha-beta)+R_j^(-beta)], which vanishes. No exit overshoot is replaced by a bounded surrogate. A constant-row continuation after the actual exit does not alter this ledger.

Finally, at the selected true contact,

    A_Wj<=alpha A_hJ,j+C alpha+C M_j R_j^(-sigma).

Using (ZBU5), (ZBU9), and the actual time duration gives

    E int_0^(T wedge tau_j) A_Wj(t,Y_t,V_t)dt
       <=C alpha T+o_j(1),
    E int_0^(T wedge tau_j) |T W_j(t,Y_t,V_t)|dt
       <=C alpha T+o_j(1).                            (ZBU11)

These remain costs at the true original contacts. They are not automatically costs of the raw field evaluated at the center law.

## 4. Fixed-metric color retention with the new separate barriers

The unequal barriers require a small correction to NUI32's gap algebra. The old common-barrier cancellation should not be applied without it.

For any low original field value h_i,j<=H, (ZBU1), (ZBU3), and E_j>=0 imply

    i+(1-2i)W_j<=alpha H+1-exp(-c_0 alpha)
                         <=alpha(H+c_0).             (ZBU12)

Also the sum of the two fields at the SAME original phase satisfies

    h_0,j+h_1,j
       >=[2exp(-c_0 alpha)-1]/alpha.                  (ZBU13)

Let S=sup_(0<=t<=1)|t-T_*|. Choose delta,b once, before alpha or j varies, so that

    D_H=2sqrt(H/b)
       +[2sqrt(2delta H)+2S sqrt(H/b)]^(1/(1+sigma))
       <=exp(-L)<=1.                                 (ZBU14)

This bounds the same-time kinetic distance between ANY two original candidates of penalty at most H at one center, including a literal shifted prejump candidate at a postjump center. Their Euclidean distance is at most C exp(-L). A live center lies in |x|,|c|<R_j/2, and Q<=H bounds all candidate offsets by a fixed C(H,delta,b,S). Thus all of these comparison points, including the literal shifted prejump candidate, lie inside the R_j box for sufficiently large j. The nonconstant cutoff terms vanish there; the constant delta_j cancels in differences. All points are also in the 2R_j approximation box. Thus, for either fixed i,

    |h_i,j(z)-h_i,j(z')|
       <=[exp(-alpha L)+2delta_j]/alpha+C_B exp(-L).
                                                               (ZBU15)

The first term uses the UNIT sharp modulus of U. The second uses the global O(alpha) first derivative of G_i. It is independent of alpha and of the location of these candidates.

Define

    gamma_(alpha,j)
      =[2exp(-c_0 alpha)-1-exp(-alpha L)-2delta_j]/alpha
        -2H-C_B exp(-L).

Then

    lim_(alpha->0) lim_(j->infinity) gamma_(alpha,j)
       =L-2H-2c_0-C_B exp(-L)=:gamma_*.              (ZBU16)

Choose L so gamma_*>0. More strongly than uniqueness among active minimizers, at most ONE separate envelope U_i,j can be <=H at a center. Indeed, if both were <=H, their separate minimizing contacts have field value and penalty at most H. Comparing h_i across those contacts using (ZBU13) and (ZBU15) would give 0>=gamma_(alpha,j), a contradiction once alpha is small and then j is large. In particular, wherever U_j<=H, the low active color is unique.

For a low-to-low jump changing that active color, let (z,Q_pre) be its prejump contact and (z',Q_post) its postjump opposite-color contact. The literal original shifted receiver z+w and z' satisfy (ZBU14). The complete gap is

    G_w=h_i,j(z+w)+Q_pre-h_(1-i),j(z')-Q_post.

By (ZBU13) and (ZBU15),

    G_w >= [2exp(-c_0 alpha)-1-exp(-alpha L)-2delta_j]/alpha
           -2 U_j(post)+Q_pre+Q_post-C_B exp(-L)
         >=gamma_(alpha,j).                           (ZBU17)

This uses the full actual receiving gap, without discarding the pre- or post-contact penalties. Every low-to-low flip therefore costs at least gamma_(alpha,j) in the existing positive gap sum.

At the exact two-atom entrance, the candidate of its own tag has height o_j(1). Low-color uniqueness forces the initial active color to equal that tag once 2delta_j/alpha<H. No separate constant initial-mismatch mass is needed. The nonnegative source supermartingale maximal inequality and (ZBU9) consequently give

    P(high height or a live active-color flip before T wedge tau_j)
       <=B_j(T)/H+C_gap B_j(T)/gamma_(alpha,j).        (ZBU18)

A possible continuous change of active color would force a low tie or crossing the high-height set, by continuity of the two envelopes; it is included. Add only P(tau_j<=T) for a full-horizon retained-tag assertion. In the prescribed limit order,

    limsup_(alpha->0) limsup_j P(retention failure)
       <=C_1 T [1/H+2C_gap/gamma_*].                 (ZBU19)

This is a fixed-metric, short-horizon constant-accuracy statement. The retained bit is the unique low active color. At a fixed metric the raw profile value at the center still need not approximate that bit: exp(-alpha L) tends to one.

## 5. What changed, and the exact remaining comparison

NUI32's DFB-based construction paid an O(1) normalized birth height. ZBU32 instead uses MAP29's previously proved exact-anchor slacks and pays a genuine O(T) normalized accumulated source. It therefore removes an avoidable entrance obstruction for short horizons. It does not turn the source budget into o(1) as alpha tends to zero at a fixed positive T.

To use (ZBU19), an actual common receiving component at the same horizon and chosen metric must have mass larger than its right side. For an initially unit spatial contact, short-time communication can require a velocity excursion of size T^(-1); a generic positive common mass may decay faster than T. Making L large also sharpens the metric and can worsen the available density, occupation, or path-law comparison constants. Neither dependence is removed by this note.

The next executable action is to test a source-sensitive communication estimate for this exact zero-birth union family with the displayed O(T) error and the actual spatial anchor gap retained. Replacing that comparison by qualitative irreducibility, or letting the metric sharpen after asserting a uniform entropy constant, would leave the original obligation unresolved.

Provenance: the zero-birth opposite-anchor barriers and their O(alpha T) own-law budgets are MAP29's results. The present contribution is their full classical UGL union-law instantiation, original-contact source ledger, honest exits, and the corrected unequal-barrier fixed-metric gap calculation. UGL32 and NUI32 remain frozen at their audited versions.
