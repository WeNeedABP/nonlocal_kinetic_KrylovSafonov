# Logarithmic clock weights permit a genuine current-feature freezing estimate

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: actual marked-history estimate with all clock sizes retained, plus a counterexample to an unweighted clock transfer. The estimate repairs a particular carrier mismatch between a physical-time source window and the logarithmically weighted current-bridge history term. It does not pay that history term itself or prove a positive communication face.

## L1. The exact mismatch and the correct weight

The dt estimate C17 in `duality_characteristic_square_root_features_and_once_paid_current.md`, blob `56f9d01231e3a51fda00c6efa620b396ecaf9e06`, does not by itself hold with a du in place of dt. On a noise interval, the legal current-time comparison is the conditional expectation of the actual POST-current native feature, not the feature evaluated at an unrelated interpolation point. That distinction is retained below.

The actual history-current estimate uses the weight

    omega_(kappa)(q,s)=log(1+kappa q s)/s,
    F(x)=int_0^1 log(1+xs) ds/s.                         (L1)

Thus a full current mark has weight F(kappa q), which grows like log^2(q), not like q. This follows from Q7-Q8 of `challenge_polynomial_observer_remaining_risk_current.md`, blob `7553bcb849a8ea7e2692c7c854558ac8c62280f9`, and C11-C12 of the coherent-feature note. The fixed Student observer is essential to that stated deterministic weight. A future-clock-dependent Gaussian leverage is not substituted for kappa here.

## L2. Why a raw clock-mass transfer is false

Let S be the actual positive stable clock of index alpha=sigma/2 in (0,1), with Poisson intensity `dt nu(dq)`, `nu(dq)=c_nu q^(-1-alpha)dq`. Let T_* be its first mark with q in [1,2]. For epsilon>0 and 0<delta<1, set

    g_epsilon(t)=delta min(1,((t-T_*)/epsilon)_+),
    A_epsilon=g_epsilon.

This is a bounded adapted increasing continuous feature, so both g and sqrt(g) are submartingales with c=0. Its entire compensator mass is at most delta. For r>=epsilon,

    E int_(0,T] [A_epsilon(t+r)-A_epsilon(t)] dS_t
          >=delta P(T_*<=T-r).                          (L2)

The term at T_* alone proves L2. Choosing epsilon=r/4 shows that no uniform o(1) factor in r follows from the total expected source mass, even for continuous absolutely continuous compensators. If the trigger is instead the first q>1 mark, its q-weight has infinite mean, and the left side can be infinite while E A<=delta.

This is a counterexample to the GENERIC transfer inference, not an example satisfying the native classical profile conditions. It explains why a proof must retain the actual logarithmic weight L1 or add further hypotheses. No such raw dS estimate is used below.

## L3. Original source assumptions and higher moments

Work under one probability law carrying the ACTUAL original marked histories and their same-law stable clock. At a fixed native stage, let g_i, i=0,1, satisfy

    0<=g_i<=1,
    dg_i=-c g_i dt+dA_i+dM_i,
    E[sqrt(g_i(t+r))|F_t]>=exp(-cr/2)sqrt(g_i(t)),       (L3)

where A_i is continuous increasing with A_i(0)=0 and M_i a true localizable martingale. The conditional inequality also holds at bounded stopping times in the honest past filtration. The native source compensator is absolutely continuous in physical time, which is more than the continuity used here. As in the coherent-feature note, one common true source-box stop may freeze both features at their literal post-exit values.

The filtration in L3 includes each clock mark q when that actual mark is completed, but does NOT reveal future clock marks. The Gaussian-mixture mark is attached conditionally on the actual original current mark, independently of future physical randomness. Thus enlarging the current mark by q preserves the original future law and L3. This honest marked-past condition is needed when the stopping time below is a current clock mark. Conditioning on the COMPLETE clock will be used only for conditional projection, and will be averaged out before L3 is applied.

Let H be the terminal physical horizon, A=A_0+A_1, and

    delta_A=E A(H),  C_0=2+2cH.

Boundedness and optional conditioning in L3 give, at every bounded stopping time v,

    E[A(H)-A(v)|F_v]<=C_0.                              (L4)

Consequently, for every p>1,

    E A(H)^p<=C_(p,C_0) delta_A.                        (L5)

For integer p this follows by iterated conditioning in the identity

    A(H)^p=p int_0^H [A(H)-A(t)]^(p-1)dA(t),

giving the more precise bound `p! C_0^(p-1) E A(H)`. For noninteger p, interpolation with an integer moment gives the stated bound, since the first moment is also delta_A. For the native absolutely continuous A, conditional expectation inside the dA integral is simply conditional expectation inside its predictable dt density. One may localize first; the bounds are independent of that localization.

For comparison to the PRE-current feature, assume in addition the native reverse-capacity domination

    E[Q(H)-Q(v)|F_v]<=E[A(H)-A(v)|F_v],
    Q(t)=sum_(t_j<=t) sum_i
                   (sqrt(g_i(t_j))-sqrt(g_i(t_j-)))^2.  (L6)

This is supplied by ZDH: the predictable compensator of each squared root jump is bounded by the reverse entropy capacity in dA_i. The scalar inequality is

    (sqrt(b)-sqrt(a))^2<=b-a-a log(b/a), a,b>=0,

with lower semicontinuous endpoint conventions. It follows by writing b/a=z^2 and using z-1-log z>=0. No forward entropy is substituted.

Here Q has jumps at most 2 and E Q(H)<=delta_A. Equations L4 and L6 imply

    E Q(H)^p<=C_(p,C_0) delta_A,  p>1.                 (L7)

A direct proof avoids any unproved optional/predictable moment equivalence. Choose a level L>2+2C_0, and stop when Q first exceeds successive multiples of L. The overshoot is at most 2. Conditional on one such stop, the chance of gaining the next L-2 units is at most C_0/(L-2)<1/2 by L4-L6. The first crossing has probability at most delta_A/L. Integrating this geometric tail, with Markov's first-moment bound below L, proves L7. These bounds do not require any independence between the source, the features and the clock.

## L4. A maximal Poisson-window lemma

Fix `0<h<=min(1,T)` and let

    kappa_h=C_* h^(-1/alpha),
    w_h(q)=F(kappa_h q),
    Z_h=max_(0<=v<=T+2h)
               sum_(t_j in [(v-2h)_+,v)) w_h(q_j),
    L_h=1+log(2+T/h).                                  (L8)

Changing endpoint conventions in the supremum is immaterial. For every p>=1,

    ||Z_h||_Lp<=C_p L_h^2,
    E sum_(t_j<=T)w_h(q_j)<=C T/h.                     (L9)

Constants depend on alpha,c_nu,C_* and p, not on the feature or source. These are estimates for the actual Poisson clock marginal; the source may be arbitrarily correlated with it.

Here is a proof retaining all mark sizes. The elementary bounds

    F(x)<=C x for x<=1,
    F(x)<=C[1+log^2 x] for x>=1

show that `int F(q)nu(dq)<infinity`. In a time interval of length h, rescaling q by kappa_h makes its Poisson intensity a fixed multiple of `du q^(-1-alpha)dq`. Thus its total w_h weight has a law whose constants are independent of h.

For rescaled q<=1, the sum of F(q) has a finite exponential moment at any fixed sufficiently small positive parameter, since `exp(tF(q))-1=O(q)` near zero. For q>1, their number N is Poisson with bounded mean, and conditional log q has an exponential tail with rate alpha. Write Z_big for the sum of those log q values. Then

    sum_(q>1) F(q)<=C[N+Z_big^2],

and Z_big has an exponential moment at every fixed parameter below alpha. Hence the total weight Y in one h block satisfies

    P(Y>x)<=C exp(-c sqrt(x)).                          (L10)

Every rolling interval of length 2h is contained in at most three consecutive h blocks. There are at most C(2+T/h) relevant blocks. The union bound in L10 and integration of its tail give the first assertion of L9, with the squared logarithm shown there. The second is the Poisson compensation identity and

    int F(kappa_h q)nu(dq)=C_alpha kappa_h^alpha=C/h.

No positive moment of the total stable clock S_T is needed. Its infinite mean is therefore harmless for L9, in contrast to L2.

## L5. Source windows under the actual logarithmic clock carrier

For `h<=r<=2h`, positivity and Stieltjes Fubini give the exact bound

    sum_(t_j<=T) w_h(q_j)[A(t_j+r)-A(t_j)]
                         <=int_0^(T+2h) Z_h dA
                         <=Z_h A(T+2h).                (L11)

At a physical current mark t_j, use its POST-mark value in the source window. L3 gives the optional-time version of C4:

    E[sum_i |sqrt(g_i(t_j+r))-sqrt(g_i(t_j))|^2 |F_(t_j)]
       <=E[A(t_j+r)-A(t_j)|F_(t_j)]+2cr.               (L12)

The weight w_h(q_j) is measurable in this honest post-mark past. Apply L12 first to finite selections of actual marks, sum and average, then use monotone convergence. It follows from L5, L9 and Holder that, for every p>1,

    E sum_(t_j<=T) w_h(q_j)
          sum_i |sqrt(g_i(t_j+r))-sqrt(g_i(t_j))|^2
       <=C_p delta_A^(1/p) L_h^2+C cT.                 (L13)

Here A and delta_A are taken through T+2h, and the constants may depend on a fixed upper bound for c(T+2h). Indeed the source part is bounded by `||A||_Lp ||Z_h||_Lp'`; the second part is `2cr E sum w_h<=C cT`.

Likewise the current-jump debit is bounded using L7 and the fact that every single mark weight is at most Z_h:

    E sum_(t_j<=T) w_h(q_j)
             sum_i |sqrt(g_i(t_j))-sqrt(g_i(t_j-))|^2
                   <=C_p delta_A^(1/p) L_h^2.           (L14)

Large current marks and small current marks are BOTH retained in L13-L14. No true killing, artificial reseed, or rare-cohort normalization is used.

## L6. The legal bridge comparison and its band gain

Write B_i=sqrt(g_i). At current mark (t_j,q_j), fraction s, use the SAME complete-clock conditional Stein history as in C6 of the coherent-feature note. Define

    H_(i,j,s)^r=E[B_i(t_j+r)|current operational past,complete clock],
    H_(i,j,s)^0=E[B_i(t_j)|current operational past,complete clock].

The second expression is the legal current-target reference. It is not B_i evaluated at a new phase point. The actual pre-current B_i(t_j-) is already measurable in the incoming history.

Conditional Jensen FIRST under this complete-clock disintegration, followed by averaging over the actual clock and bridge, gives

    E|H^r-H^0|^2<=E|B_i(t_j+r)-B_i(t_j)|^2,
    E|H^0-B_i(t_j-)|^2<=E|B_i(t_j)-B_i(t_j-)|^2.        (L15)

Only AFTER that averaging are the honest optional source estimate L12 and the reverse-capacity estimate L6 used. No source inequality is asserted conditionally on the entire future clock. The multiplication by w_h(q_j) is legitimate because it depends on this completed current mark only. The same proof holds with the fraction-dependent nonnegative weights below before their s integration.

On the band choose the fixed Student width `ell_h=h^(1+1/sigma)`. For every r in [h,2h],

    omega_(r,h)(q,s)=log(1+q s r^2/ell_h^2)/s
                         <=omega_(kappa_h)(q,s)

with a fixed sufficiently large C_* in L8. Its full s integral is bounded by w_h(q). Equations L13-L15 therefore imply

    E sum_(t_j<=T) int_0^1 omega_(r,h)(q_j,s)
                   sum_i |H_(i,j,s)^r-B_i(t_j-)|^2 ds
       <=C_p delta_A^(1/p) L_h^2+C cT.                 (L16)

The exact current-target-only version follows by omitting L14 and replacing B_i(t_j-) by H^0. Thus the pre-current strengthening explicitly pays the real current jump rather than hiding its endpoint mismatch.

Since H and B lie in [0,1], `|H^2-B^2|<=2|H-B|`. Cauchy-Schwarz in the complete marked/fraction measure, L9 and L16 now give the genuine band estimate

    int_h^(2h) dr E sum_(t_j<=T) int_0^1
         omega_(r,h)(q_j,s)
             sum_i |(H_(i,j,s)^r)^2-g_i(t_j-)| ds
       <=C_p sqrt(T h)
                [delta_A^(1/(2p)) L_h+sqrt(cT)].        (L17)

This is a sqrt(h) times logarithm gain, uniform in the native/classical stage whenever its genuine source bounds are uniform. For example p=2 gives delta_A^(1/4). The same estimate compares the two squared coherent/current-target populations without the pre-current jump term.

Every observation channel applied to the SAME conditional current state contracts this L1 difference. The homogeneous two-feature Brier risk is coordinatewise 1-Lipschitz. The analogous homogeneous E_2 risk also has bounded first derivatives. Consequently L17 bounds their differences under the actual current history weight, with the same band gain. This is the precise carrier transfer that a dt-only estimate could not supply.

Finite mark selections are used only to justify sums; the original underlying law and the coherent conditional expectations are never replaced by truncated processes. All full-mark limits are nonnegative estimates or L1 contractions.

## L7. Consequences and remaining limits

The errors in L17 are summable over dyadic h on a bounded lag interval, since `sum sqrt(h)(1+log(1/h))<infinity`. This statement does not erase observer-width derivatives when separate physical rectangles are joined. It says that this particular feature replacement has a paid full-mark error under each declared band's correct observer.

The pre-current feature in L17 belongs to the original Palm incoming law, and its position is unchanged during the inserted current bridge. This is useful for importing an independently proved native risk estimate under that exact observation. Such a native spatial risk estimate is NOT itself proved here. In particular, a full-phase product separation cannot be called a spatial-only separation without paying its velocity receivers or weights.

The source need not be independent of the stable clock. The two ingredients making the result work are its bounded-submartingale conditional potential, which gives higher moments, and the logarithmic rather than linear growth of the actual bridge weight. Without either replacement, L2 shows why a generic raw clock argument fails.

The across-history current, a positive spatial communication face, and the unrestricted Hölder target remain open.
