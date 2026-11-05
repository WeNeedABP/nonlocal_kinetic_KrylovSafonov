# A global signed coupling cost implies classical interior Holder continuity by direct contact

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: conditional theorem. The required global contracting cost is NOT known for the full target. The new implication does not assume an unproved limiting coupled process or SK1's cutoff-uniform endpoint contraction.

Inputs read: CT `coupling_tail.md`; VCB `velocity_dominant_capture_barrier_20261026.md`; the essential-norm/classical domain in CB7 of `conditional_holder_bridge.md`; the finite-kernel regularization in `approximate_profile_bridge.md`; the original signed marginal conventions in SWT/MBT; and `signed_log_profile_positive_exponent_20261026b.md` (LPE), frozen ee9ca7e54ea8f694def8322f65bc3a2c68b5f50d. The bounded-remainder SCI construction is already available in CB7/SK and is used only for the short-time comparison in DCB6. The equal-time argument itself is an instantaneous classical contact argument.

## DCB1. Exact extra premise and conclusion

Fix d>=1, sigma in (0,2), 0<lambda<=Lambda, and m=1+sigma. Write

    rho(Y,W)=|Y|^(1/m)+|W|.

Assume there are a FIXED cost F and fixed constants a,b,c>0, with 0<beta<min(1,sigma), such that:

1. F is continuous and nonnegative on R^(2d), zero only at (0,0), C1 in Y and C2 in W away from (0,0), with these derivatives locally continuous there; and

       a rho(Y,W)^beta<=F(Y,W)<=b rho(Y,W)^beta.

2. At every nonzero (Y,W) and for EVERY pair of measurable increment-even kernels K_i(w) between lambda|w|^(-d-sigma) and Lambda|w|^(-d-sigma), an instantaneous joint Levy measure Pi with exactly these nonzero coordinate marginals is available, allowing null coordinates, for which

       W dot grad_Y F(Y,W)
       +integral [F(Y,W+w1-w0)-F(Y,W)
             -grad_W F dot (w1 1_(|w1|<=1)-w0 1_(|w0|<=1))]dPi
                         <=-c rho(Y,W)^(beta-sigma).        (DCB1)

All terms have their original coordinate compensation. No central symmetry of Pi is required. No Borel selection or actual process for this instantaneous Pi is required by DCB2--5, since one such measure is used at a single contact. The growth and local smoothness assumptions make the compensated integral absolutely defined, by its stable marginal bounds.

Then every bounded classical solution of the exact target equation has, on the target interior,

    ||f||_(C^gamma)<=C (||f||_(L infinity(D))+||h||_(L infinity(Q))),
    gamma=beta/(1+sigma)>0.                              (DCB2)

C depends on d,sigma,lambda,Lambda and the FIXED cost constants, not on derivatives of f or regularity of K. Thus a cost chosen solely from the structural tuple would supply the required structural estimate. This is an all-dimensional conditional implication; LPE currently supplies a conversion mechanism only for scalar profile candidates and does not furnish the premise in any missing dimension.

The sign is deliberate. In a backward comparison put Y=X0-X1 and W=V1-V0. Since X_i'=-V_i, one has Y'=W. This agrees with the +W grad_Y convention of the numerical logarithmic profile. An equivalent convention keeps W=V0-V1 and reflects the cost in W. The marginals in (DCB1) are kept in their physical coordinate order.

## DCB2. A bounded velocity cutoff repairs essential-norm contact values

Normalize by M+H, where M=||f||_(L infinity(D)) and H=||h||_(L infinity(Q)); the zero case is trivial. Denote the normalized solution by u, so its two essential norms are at most one. Interior continuity gives |u|<=1 at every classical equation point. Clip its exterior velocity values to [-1,1]. As in CB7, this changes only a joint Lebesgue-null set and preserves the equation almost everywhere: for almost every (t,x), the changed receiving velocities form a null set. On the separated tail used below the integral is ordinary and absolutely convergent.

Choose chi in C_c^infinity(B_(7/8)), 0<=chi<=1, with chi=1 on B_(3/4), and set

    G(t,x,v)=chi(v)u(t,x,v).

Inside the cutoff support u is classical. Extending by zero gives a globally bounded, compactly velocity-supported function, C1 in t,x and C2 in v on every compact time-space region inside the original domain. At all source velocities |v|<=11/16, chi is identically one in a fixed neighborhood. Therefore

    |L_K G-L_K u|<=C_(d,sigma,Lambda),              (DCB3)

because only receiving increments |w|>=1/16 can change the value, and |u|<=1. There is NO generic product-commutator estimate in a cutoff transition region; all contacts below lie strictly in the region where chi=1.

Let M^- and M^+ be the original even-kernel extremal operators applied to G. The equation and (DCB3) imply almost everywhere in the comparison core

    M^-G-H0<=T G<=M^+G+H0,                         (DCB4)

with a fixed H0<=1+C_(d,sigma,Lambda). These inequalities hold everywhere there: T G is continuous, and both extremal operators are continuous by local uniform quadratic second differences, boundedness at large increments, and dominated convergence. This continuity is why the cutoff was performed BEFORE evaluating a contact.

At each point, (DCB4) permits an even kernel K_* in the original class such that

    T G=L_(K_*)G+h_*,   |h_*|<=H0.                (DCB5)

For example take the minimizing/maximizing coefficient determined by the sign of G(v+w)+G(v-w)-2G(v), and interpolate so its operator value is the projection of T G onto [M^-G,M^+G]. If the interval collapses, take either endpoint. All functions in this construction are measurable. This is a pointwise selection for the smooth cutoff test, not a claim that the original measurable source representative has its essential bound at every point.

## DCB3. A finite localized positive contact

We prove an equal-time bound on the slightly larger set

    t>3/8,  |x|,|v|<5/8.

Fix a tested time t_* and two tested phase points there. Let tau=1/16. Choose fixed nonnegative smooth bounded functions psi_x,psi_v which vanish on B_(5/8) and are at least four outside B_(11/16). Put psi(x,v)=psi_x(x)+psi_v(v), and B_t=4/tau.

For a constant A to be fixed structurally, maximize over t in [t_*-tau,t_*], x_i in the closed ball B_(7/8), and all v_i in R^d the expression

    Q=G(t,x0,v0)-G(t,x1,v1)
        -A F(x0-x1,v1-v0)-psi(x0,v0)-psi(x1,v1)
        -B_t(t_*-t).                               (DCB6)

If the tested difference exceeds A F at the tested pair, Q has positive supremum. Any positive maximum has BOTH positions and BOTH velocities strictly inside B_(11/16): otherwise a penalty at least four exceeds the possible G difference two. It is not at the initial time, where the time penalty is four. Positive maxima are therefore attained in a compact region. The global velocity range causes no attainment problem because Q is negative whenever either velocity is outside the fixed contact core.

At a positive maximum, (Y,W)=(x0-x1,v1-v0) is nonzero, since at the diagonal the G difference is zero. The cost is thus differentiable at the source. Moreover

    A F(Y,W)<2,
    rho(Y,W)<[2/(aA)]^(1/beta).                    (DCB7)

Spatial and velocity differentiation give

    grad_x G0=A grad_Y F+grad_x psi0,
    grad_x G1=A grad_Y F-grad_x psi1,
    grad_v G0=-A grad_W F+grad_v psi0,
    grad_v G1=-A grad_W F-grad_v psi1.              (DCB8)

The common-time maximum, including a possible right-end maximum at t_*, gives

    partial_t G0-partial_t G1>=-B_t.               (DCB9)

## DCB4. The original signed joint inequality at the contact

Choose the two kernels K_i supplied by (DCB5) at the contact points. By the global cost premise choose their joint measure Pi satisfying (DCB1). The maximum in (DCB6) is global in BOTH velocities, so for every joint jump, including exterior receivers,

    G0(v0+w0)-G1(v1+w1)-(G0-G1)
       <=A[F(Y,W+w1-w0)-F(Y,W)]
          +psi0(v0+w0)-psi0(v0)+psi1(v1+w1)-psi1(v1).

Subtract the original coordinate linear compensators. The velocity identities in (DCB8) match those compensators EXACTLY. Integration against Pi gives

    L_(K0)G0-L_(K1)G1
       <=A J_Pi F+L_(K0)psi0+L_(K1)psi1.          (DCB10)

All integrals are absolutely defined at this off-diagonal source: local Taylor cancellation uses the source derivatives, while F's tail growth is below sigma. A receiving jump can land at the kinetic origin; its value F(0,0)=0 is retained, and smoothness of F at that RECEIVING point is unnecessary. Exact marginals, not symmetry of Pi, identify the two localization terms with the original one-coordinate operators.

On the other hand, (DCB8)--(DCB9) and v0-v1=-W give

    T G0-T G1
       >=-A W dot grad_Y F
          +v0 dot grad_x psi0+v1 dot grad_x psi1-B_t.

Using (DCB5) and (DCB10) therefore yields

    0<=A[W dot grad_Y F+J_Pi F]
          +B_t+2H0+L_(K0)psi0+L_(K1)psi1
                       -v0 dot grad_x psi0-v1 dot grad_x psi1
      <=-A c rho^(beta-sigma)+C0.                 (DCB11)

C0 is structural: source velocities lie in the fixed contact core; psi has fixed bounded derivatives; and each jump-localization term is bounded by the stable upper bound and the fixed second-difference/tail norms of psi_v. No derivative of u, selected kernel, or coupling policy enters C0.

Since beta<sigma, (DCB7) implies

    A c rho^(beta-sigma)
       >=c(a/2)^((sigma-beta)/beta) A^(sigma/beta).

Choose A large enough that this exceeds C0. Then (DCB11) is impossible. Consequently the tested upper gap is at most A F. Reversing the ordered pair and using the upper comparison F<=b rho^beta gives

    |u(t,x,v)-u(t,y,w)|
           <=C[|x-y|^(beta/m)+|v-w|^beta]          (DCB12)

throughout t>3/8, |x|,|y|,|v|,|w|<5/8. Here G=u because chi=1 in that region. The normalization can now be restored. This proves the equal-time estimate directly, with no near-diagonal process limit.

## DCB5. Why neither localization nor the singular diagonal is hidden

The test's spatial domain is a fixed closed ball inside B1; a positive contact is strictly inside it. Since jumps move only velocity, every post-jump comparison uses the SAME two admitted positions. Thus no unspecified spatial extension or exterior spatial value enters (DCB10).

The velocity cutoff is never differentiated through a transition contact. Every contact is in |v|<11/16, where chi=1 on the larger B3/4. Its operator defect is the separated receiving tail (DCB3), bounded by the solution norm. This avoids the potentially unbounded f_v term in a generic nonlocal product commutator.

The positive contact excludes (Y,W)=0 before differentiating the cost. No uniform bound for derivatives of F near zero is needed. If one chooses to realize the contact through SCI finite proposals, its difference scale is fixed and positive first; the microscopic cutoff can then be chosen small enough for that individual contact. Such a realization is not required for the algebraic contact inequality itself.

## DCB6. Short-time comparison gives the Euclidean time exponent

For completeness, use the established SCI construction to obtain time continuity from (DCB12), without invoking a raw rough-kernel evolution. Work at a target point |x|,|v|<1/2 and times t2>t1>1/2, with h=t2-t1 sufficiently small. Use the measurable even selected field K_* from (DCB5), extended admissibly outside the comparison core. Replace it by lambda|w|^(-d-sigma) for |w|<=eta. For each fixed eta this is the explicit additive stable baseline plus bounded finite-proposal SCI law of CB7/SK.

For the fixed classical G, uniformly on the compact comparison cylinder,

    |(L_(K_*^eta)-L_(K_*))G|
                  <=C ||D_v^2G||_(local infinity) eta^(2-sigma)
                  =:e_eta ->0.                   (DCB13)

The derivative bound may depend on this individual solution; eta is sent to zero before the final estimate. The bound |T G-L_(K_*^eta)G|<=H0+e_eta is POINTWISE by construction. Multiply by an additional fixed spatial cutoff equal to one on B3/4 if a globally defined test is desired; it changes neither source nor stopped endpoint values below.

Run the backward SCI law from (t2,x,v), and stop at tau=h or first velocity exit from B5/8. For h small enough, while alive its spatial displacement is at most (5/8)h, so it stays in B5/8. Thus the equation region and the larger equal-time region in (DCB12) contain every alive endpoint. The original stable maximal estimate gives uniformly in eta

    P(tau<h)<=C h,
    E sup_(r<=h)|V_r-v|^beta<=C h^(beta/sigma).    (DCB14)

For the moment bound one may continue the process under its admissible global extension: integrate min(1,C h R^(-sigma)) against beta R^(beta-1)dR. This uses beta<sigma. On the nonexit event, |X_h-x|<=C h.

Stopped Dynkin comparison with its ACTUAL exit receiver gives

    G(t2,x,v)=E G(t2-tau,X_tau,V_tau)
              +E integral_0^tau (T-L_(K_*^eta))G(t2-r,X_r,V_r)dr.

The exit event costs at most 2P(tau<h), since G is globally bounded. On the nonexit event use (DCB12) at time t1 and (DCB14). Hence

    |u(t2,x,v)-u(t1,x,v)|
       <=C[h^(beta/m)+h^(beta/sigma)+h]+e_eta h.

Let eta decrease to zero for this fixed solution and h. Since m>sigma and beta/m<1, the right side is at most C h^(beta/m). Larger h are handled by boundedness, after changing C. Combining this time bound with (DCB12) proves (DCB2), including the essential source convention and the complete bounded velocity strip.

## DCB7. What this closes and what it does not

This is a conditional classical-to-Holder implication from one GLOBAL original-marginal cost inequality. It closes the local comparison and diagonal-limit obligations for such a cost without assuming a global rough coupled process. It neither supplies the cost nor certifies a sampled logarithmic policy.

LPE plus the existing CT tail can provide the power cost only after a strictly negative compact logarithmic generator has been proved for EVERY allowed kernel pair over the entire interval up to CT's valid tail cutoff, with all cell, shape, arithmetic and interpolation errors enclosed. In dimensions beyond the scalar angular search an appropriate multidimensional cost is an additional missing obligation. No unconditional resolution of the target follows from this note.

Provenance: the parent requested a precise signed-control exponent and actual comparison interface. The author proposed the direct contact argument; `/root` emphasized the separated-tail velocity cutoff and explicit backward sign convention before this writeup. The child independently developed a complementary stopped-probability bridge, recorded separately in `global_signed_cost_classical_bridge_20261026b.md`. The present proof is direct and does not import that child's diagonal-limit argument.
