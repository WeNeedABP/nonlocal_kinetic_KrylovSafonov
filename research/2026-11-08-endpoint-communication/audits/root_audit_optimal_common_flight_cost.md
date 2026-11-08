# Independent audit of optimized common-flight cost

Date: 2026-11-08. Reviewer: /root.

Reviewed source: notes/reselection_optimal_common_flight_cost.md, frozen Git blob b61e534c8fc9aa1c0be075c0771adaaf31e218bf. Input CT source: 8008a64afec14f15b4aaca2f4324bf5ba65f4d0c, independently reviewed in root_audit_reselection_cross_transport.md.

**Verdict: NO_GAP_FOUND in the quantitative auxiliary necessary condition, the exact kinetic commutator and the smooth stopped local-time calculation.** No native uniform pressure bound or rough endpoint theorem is proved.

## Exact minimization and its allowed law

Writing Delta v=v_1-v_0 and p_i=grad_x h_i at the two genuine winners gives B(v_0)=-Delta v·p_1 and B(v_1)=Delta v·p_0. The mismatch is affine on their velocity segment, so its minimum is attained by one endpoint chosen predictably. Its positive part equals the minimum of the two positive endpoint parts. No additional convexified-law budget is used.

At smooth envelope points, Delta v=-grad_c Z/(2b). The identity min(A,B)=(A+B-|A-B|)/2 gives exactly OC6, including its favorable absolute term. A midpoint computation would miss that term. The resulting P is a necessary positive cost only when both displayed directional spatial derivatives have the opposing signs in OC5.

## The lifetime argument closes its own premise

Fix H=8(S_0+1), common source/center margins and the resulting velocity bound V_*. A uniform positive cap C_H for all the non-mismatch terms exists on this region, including the small classical-source remainder. The selector gradients on the fixed classical velocity compact are finite, so K_alpha is finite at each field even if its supremum is not attained.

Choose c_0 using only the fixed data, then take T_alpha=c_0/(1+K_alpha). This is a duration chosen at that fixed field, before its mesh is refined. It does not require a lower bound on the mesh in terms of alpha. The actual optimized ledger gives

    E S_stop <= S_0+(C_H+K_alpha)T_alpha <= 2S_0+1 < H/4.

The last full Gaussian increment is included, and the terminal height is nonnegative even at a center exit. Hence the height-exit probability is at most 1/4. Brownian maximal control gives center-exit probability at most 1/4; the bounded physical velocity prevents the remaining spatial exit on this duration. Vanishing fixed-field flight errors are harmless. This yields E tau>=T_alpha/2.

Complementary receiving values supply CT11 with one radius fixed from H and the center neighborhood. In CT12 the time integral of the upper mismatch is at most K_alpha T_alpha, and the other terms are bounded by a fixed constant times T_alpha. Thus the right side is uniformly bounded by C_*. Combining with the lifetime bound gives

    1+K_alpha >= lambda c_r c_0/(4 C_* alpha).

The stated lower bound therefore follows. It is a supremum necessary condition on a neighborhood of a simultaneous bounded pair, not a bound on a specific realized trajectory or on an arbitrary native lower-contact pair with different centers or positions. It does not independently guarantee a bounded pair exists. Its use at a union tie retains the separately cited NUP comparison.

## Commutator and the off-contact obstruction

For fixed velocities v-r,v,v+r, direct expansion gives delta_r^2(Th)=T_v(delta_r^2 h)+r·grad_x[h(v+r)-h(v-r)]. Therefore the midpoint mismatch in OC14 is exactly T_v(delta_r^2 h)-delta_r^2(Th). The test h=A+phi-a v gives the displayed 2r^2 a_x.

Replacing Th by the original source minus its collision operator introduces receiving-source rows at v-r and v+r. Increment evenness of each row does not identify those rows or permit their commutation with the second difference. The note explicitly retains this obligation. An estimate on the original active contact alone does not pay it.

## Smooth scalar shock trace

For g=v_0+(v_1-v_0)1_(Z<0), differentiating the indicator as a distribution gives singular derivatives -Delta v Z_x delta(Z) and -Delta v Z_c delta(Z). Substituting Delta v=-Z_c/(2b) gives OC15. In particular the center measure is nonnegative, while the spatial measure is signed.

Along the stopped smooth chart, d[Z]=2 Z_c^2 dt and |Z_c| has a positive lower bound. Dividing the regularized spatial trace by that bracket density gives the continuous weight Z_x/(4b Z_c). The occupation formula then gives its integral against symmetric local time. Since the tie graph has s_x=-Z_x/Z_c, the final factor in OC16 is -1/(4b). Continuous bounded weights can be passed by time-step approximation of the local-time measures on the stopped chart. The local nondegeneracy also removes any ordinary-time mass on the tie; no unspecified delta evaluation on a singular limiting path is used.

The minimum-envelope trace pays only L^0/2. This leaves the spatial tie slope as an additional weight requiring control or signed cancellation. The candidate does not claim that this ambient distributional derivative is already the derivative of a rough endpoint fan. That separate identification would require a new proof.

## Remaining research step

Use the paired original source at the off-contact receiving velocities to bound the positive optimal pressure or the signed weighted local-time contribution over a fixed native block. The forthcoming affine-velocity-tilt calculation is a proper-class test of this mechanism; it cannot be silently applied when the velocity curvature also depends arbitrarily on position.
