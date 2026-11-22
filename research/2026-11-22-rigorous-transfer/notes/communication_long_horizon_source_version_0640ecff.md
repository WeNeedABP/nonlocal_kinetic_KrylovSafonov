# Global native heights with a decaying calendar source

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **LHB35**.
Status: proved auxiliary alternative to the short-horizon ZBU barriers. Its own unscaled entrance heights are bounded, rather than exactly zero. No phase communication theorem is claimed.

## 1. Exact horizon and source ancestry

The following complete sources were read for this continuation:

* STF, `../../legacy-root/notes/2026-10-27a/same_time_sharp_failure_profiles_20261027a.md`, **13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43**, gives the ancient profile and unit same-time modulus.
* STE, `../../legacy-root/notes/2026-10-27a/sharp_temporal_extension_of_same_time_profiles_20261027a.md`, **a1de247bcedcfc1a67087f94cacc7252ab3a76b2**, gives the global spacetime coefficient 1+C_STE alpha.
* MRP, `../../legacy-root/notes/2026-10-27a/sharp_profile_relaxed_martingale_realization_20261027a.md`, **24bf43568433987c8b6f000bae1ca60d227d8b25**, and CPB v2, `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`, **9c264371414cff9e6206dfe9c9abb6c36147c00d**, permit every prescribed finite reversed-time strip and its strict future buffer.
* MAP29, `../../2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`, **e9f02d2a93d73c5b5c2eb4af031deccbac603d63**, gives exact zero births on horizons at most one. Its uniform deterministic comparison uses predicted mark maps ((t-s)w,w) with |t-s|<=1. Merely observing that its own physical barrier drift is uniform does not extend that particular nonnegativity constant to arbitrary horizons.
* AHB, `../../2026-10-30-window/current_ancient_horizon_curvature_budget.md`, **1f03dfed40ed048469ae409ca9921d6bc36be82c**, already proves the all-horizon order alpha[1+log(2+T)](2+T)^(alpha/sigma), including one original/sign-control law on all finite horizons. The logarithmic horizon order below is not claimed as new.

The additional interface here is a complete nonnegative HEIGHT with a pointwise decaying source, followed by the direct conservative capped common-law construction DCC35, **5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6**.

Use the reflected convention Y=partial_t+v.grad_x on t>=0. Fix normalized anchors U(0,z_i)=i, d_0(z_0,z_1)=1. A common translation and Galilean transformation place these anchors in a fixed compact phase set. Write p_kin=1+sigma and restrict alpha to a fixed sufficiently small ceiling below sigma and the inherited moment ceilings.

## 2. A smooth radius with the correct pointwise source scale

For anchor i define

    V_i=v-v_i,  X_i=x-x_i-t v_i,
    rho_i(t,x,v)=[(1+t)^(8/sigma)+|V_i|^8
                              +|X_i|^(8/p_kin)]^(1/8).         (L1)

This is C1 in t,x and C2 in v. The position power is greater than two because sigma<2. The reflected STE spacetime gauge from (t,x,v) to the anchor is bounded by C_g rho_i, with one fixed C_g>=1. Indeed its central spatial displacement is X_i-t V_i/2, and

    (t|V_i|)^(1/p_kin)
      <=C[t^(1/sigma)+|V_i|]
      <=C rho_i.                                              (L2)

Set

    B_i=(1+C_STE alpha)(C_g rho_i)^alpha,
    G_i=B_i-1,
    a_alpha(t)=(1+t)^(alpha/sigma-1).                           (L3)

Then G_i>=0 everywhere. There is a structural constant C, independent of the horizon and alpha in its prescribed range, such that

    |Y G_i|+int |delta_w^2 G_i|nu(dw)
                       <=C alpha a_alpha(t),
    nu(dw)=|w|^(-d-sigma)dw.                                   (L4)

For transport, differentiating L1 along Y gives the two terms

    C alpha rho_i^(alpha-8)(1+t)^(8/sigma-1),
    C alpha rho_i^(alpha-8)|X_i|^(8/p_kin-1)|V_i|.

The first is bounded by C alpha a_alpha(t), since rho_i>=(1+t)^(1/sigma). The second is bounded by C alpha rho_i^(alpha-sigma), using |X_i|<=rho_i^p_kin and |V_i|<=rho_i, and hence by the same quantity.

For the absolute paired collision, put r=rho_i(t,x,v)>=1. On |w|<=c r, the velocity Hessian is bounded by C alpha r^(alpha-2), with a fixed small c ensuring that the radius along the increment stays comparable to r. Its integral is C alpha r^(alpha-sigma). On c r<|w|, scale w=r z. The power difference admits the uniform estimate

    |B_i(v+w)-B_i(v)|
       <=C alpha r^alpha[1+log(2+|z|)](1+|z|)^alpha,            (L5)

and the corresponding negative increment has the same bound. To verify L5, write each radius ratio as a number in [0,C(1+|z|)] and use |s^alpha-1|<=C alpha(1+|log s|)(1+s)^alpha when s stays away from zero; when the receiving radius is much smaller than r, the difference can instead be bounded by C alpha r^alpha log(r/r_receiver), whose scaled stable integral over the possible cancellation region is finite. Equivalently, split that region into dyadic receiving-radius shells; their d-dimensional volumes decay geometrically while the logarithm grows linearly. The fixed positive (1+t) and X_i terms prevent an actual zero radius. These shell constants are uniform in their ratio to r. This gives the stated absolute paired integral. The outer integral converges uniformly for alpha below a fixed ceiling strictly less than sigma. Since alpha-sigma<0, r^(alpha-sigma)<=a_alpha(t).

Thus L4 holds for every source, every true receiver, and every even row with a fixed upper bound. No derivative of a coefficient occurs.

## 3. Complete nonnegative heights on every future strip

Define the continuous native heights

    F_i=[i+(1-2i)U+G_(1-i)]/alpha.                             (L6)

STE applied to the opposite anchor proves F_i>=0 globally. More explicitly, U<=B_0 and 1-U<=B_1. Moreover

    F_0+F_1=[1+G_0+G_1]/alpha>=1/alpha.                       (L7)

At the own anchor, U=i and rho_(1-i)(0,z_i)=2^(1/8), so

    0<=F_i(0,z_i)
      =[(1+C_STE alpha)C_g^alpha 2^(alpha/8)-1]/alpha
      <=H_birth,                                               (L8)

where H_birth is structural. This is a bounded unscaled birth, not the exact zero birth of MAP/ZBU.

For classical implementation on any prescribed [0,T], use CPB's actual W_j and the same nonnegative receiving correction E_j as ZBU6. Put

    F_(i,j)=[i+(1-2i)W_j+G_(1-i)+E_j]/alpha.                  (L9)

Inside the growing approximation box, E_j>=delta_j pays the uniform approximation. Outside it the complete cutoff correction dominates the bounded W_j, while G_i>=0. Thus every receiving value remains nonnegative. On the original source box, with the SAME original row k_j for both fields,

    (Y+L_(k_j))F_(i,j)<=C a_alpha(t)+epsilon_j,
    epsilon_j=[h_j+C_cut M_j R_j^(-sigma)]/alpha ->0             (L10)

at each fixed alpha,T. Both literal E_j corrections cancel the two approximation errors in the opposite-pair modulus. The heights retain the exact same-time native pair bound

    F_(0,j)(t,z_0)+F_(1,j)(t,z_1)
                         >=[1-d_0(z_0,z_1)^alpha]/alpha        (L11)

whenever both points lie in the approximation box. The globally nonnegative G terms were merely discarded in L11.

## 4. Direct common capped law with this actual calendar source

Use GCP's unchanged smooth concave cap with input threshold K=1/(16alpha) and plateau H=c_phi K. Add its common exterior barrier b_R, then cap both complete heights. L7 makes the active sets disjoint. For any fixed alpha,T and requested epsilon>0, choose the collar and original classical stage so that the exterior source and L10 errors are at most epsilon/2. Then apply DCC's finite-annular common minimizing selector, with its full constant stable background, choosing its remaining pointwise error at most epsilon/2.

The resulting two bounded global classical fields f_i and ONE conservative original-calendar law have structural row bounds and satisfy

    A_q f_i+delta J_i<=C a_alpha(t)+epsilon,
    J_i=(1/2)int |delta_w^2 f_i|nu(dw),                         (L12)

with structural delta>0. At inactive global maxima the source has the favorable sign, exactly as in DCC. All complete stable receiving tails are retained. The selected row and the classical stage may depend on alpha,T,epsilon; no uniform small-mark cutoff is asserted.

At a central own entrance f_i=F_(i,j) for large j. Stopped Dynkin and then the conservative full-horizon passage give

    E_i f_i(t,Z_t)+delta E_i int_0^t J_i(s,Z_s)ds
      <=H_birth+o_j(1)+C L_alpha(t)+epsilon t,
    L_alpha(t)=int_0^t a_alpha(s)ds
       =(sigma/alpha)[(1+t)^(alpha/sigma)-1].                  (L13)

The same two-field source holds on the pooled base, so the PGC gray potential retains the same calendar source. The usual common saturated classifier consequently has own-cohort error at most

    C alpha[1+L_alpha(t)+epsilon t].                           (L14)

For fixed t, L_alpha(t)->log(1+t). More generally, if alpha log(1+T_alpha)<=C_* and epsilon T_alpha<=1, then

    L_alpha(T_alpha)<=C_(C_*,sigma) log(1+T_alpha).              (L15)

One first selects the desired finite T_alpha, then the cap collar, approximation, and annular selector. Ancient availability makes this order legal. Thus the actual direct conservative capped law has logarithmic unscaled height and action budgets even on a growing chosen horizon. No consistency of those selected laws across different horizons is claimed.

## 5. What long time does not prove

A long fixed horizon is available; it is not an authorization to replace an actual marginal by a wide reference Gaussian. Forecast velocity infima still give only one-sided nonkinetic source inequalities. A time-integrated low forecast cohort does not automatically give a terminal trace or a same-calendar common spatial component. In particular, the shrinking late layer remains measured with its actual time-change Jacobian.

This note gives the pointwise decaying source and a direct common-law height implementation. Its logarithmic horizon order agrees with AHB. It does not remove the logarithmic normalization debit under dilation, nor prove a new communication, current, or unrestricted Holder theorem.
