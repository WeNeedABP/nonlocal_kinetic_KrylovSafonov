# An outward raw-curvature row and a two-coordinate hinge risk

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **OHR28**, version 2.
Status: a newly declared common native row, capped-fold and hinge estimates, and exact two-coordinate faces. The remaining scored bracket debt is explicit; no complete Holder result is claimed.

## 1. Declare the new row rather than transferring the old law

Use the same fixed-j classical field W_j and recovered row k_j^* from CPB:

    T W_j+L_(k_j^*)W_j=g_j, |g_j|<=h_j,
    lambda<=k_j^*<=Lambda,
    L_k W=(1/2)int delta_w^2 W k(w)nu(dw).

Choose a fixed smooth function chi:R->[-1,1] which equals +1 on
`(-infinity,1/3]` and -1 on `[2/3,infinity)`. Let `psi(z)=z/sqrt(1+z^2)` and `r(w)=min(|w|^2,1)`. Choose epsilon_sel(t) POSITIVE AND CONTINUOUS, for example `epsilon_sel(t)=alpha^2/(1+t)^2`; a smaller positive continuous choice is also allowed with its explicit error retained. Define the NEW row

    q_j(t,z,w)=m-(Lambda/2)chi(W_j(t,z))
                 psi(delta_w^2 W_j(t,z)/[epsilon_sel(t)r(w)]),
    m=(Lambda+lambda)/2.                                (OHR1)

This is not the old CPB folded-curvature row. It is increment-even, continuous in the base variables at fixed j, and lies in

    lambda_0=lambda/2 <= q_j <= Lambda+lambda/2=Lambda_0.

The same fixed-j common Hunt-family construction used in CPB therefore applies with these bounds and continuity. The initial original-bit prior is unchanged. The row depends on the common field, not on the bit, on a Gaussian observation, or on a chosen loss. It must be chosen once before varying prospective horizons.

All uses below are on this newly declared actual law. The uniform upper-row maximal estimates and AHB range estimates apply directly to it. In particular, at the true box stop tau_j, with its actual overshoot retained,

    E O_*<=C_H alpha+o_j(1),
    E O_*^2<=C_H alpha^2+o_j(1),
    P(tau_j<=H)<=C_H R_j^(-beta),                         (OHR2)

under the same fixed-alpha true-box conventions as CPB. These estimates require no change of probability measure from the old folded law.

## 2. Exact outward drift on every active tail

Write D=delta_w^2 W_j. At a lower-tail sender W_j<=1/3, chi=+1 and

    (k_j^*-q_j)D
       >=(lambda/2)|D|-(Lambda/2)epsilon_sel(t)r(w).     (OHR3)

Indeed `|k_j^*-m|<=(Lambda-lambda)/2` and `D psi(D/a)>=|D|-a`. At an upper-tail sender W_j>=2/3 the reflected inequality is

    (q_j-k_j^*)D
       >=(lambda/2)|D|-(Lambda/2)epsilon_sel(t)r(w).     (OHR4)

Let

    e_j(t)=h_j+(Lambda/4)epsilon_sel(t)int r(w)nu(dw).

For any fixed `0<delta<1/3`, define the TWO ONE-SIDED hinges

    u_0(W)=(delta-W)_+,
    u_1(W)=(W-1+delta)_+.                               (OHR5)

Their actual convex jump formulas give, on an active tail,

    b u_i:=(T+L_q)u_i(W_j)
         >=(lambda/4) A_W-e_j(t)
                  +the nonnegative convex jump remainder,
    A_W=int |delta_w^2 W_j|nu(dw).                      (OHR6)

At a strict inactive sender u_i=0, its complete arriving generator is nonnegative and its material derivative vanishes. Thus globally before the true box stop

    b u_i>=-e_j(t), i=0,1.                              (OHR7)

The receiving W_j values are arbitrary real values in these inequalities. There is no opposite-side plateau error: OHR3--4 compare the RAW second difference with the original classical row directly. Convex/Tanaka remainders and boundary values at a hinge are retained via the usual fixed-j local approximation.

## 3. A global capped fold and an O(alpha delta) bracket

Set

    H_delta(W)=min(W,delta,1-W)=delta-u_0(W)-u_1(W).

It is concave. On its two active tails its slope is the same outward sign used in OHR3--4; on its middle plateau its material derivative is zero. If R_delta,w is its nonnegative full paired concavity remainder, the actual Tanaka formula gives

    b H_delta
       <=-(lambda/4)1_(W<delta or W>1-delta) A_W
          -(lambda/4)int R_delta,w nu(dw)+e_j(t).        (OHR8)

At plateau senders the first term is absent and the remaining nonpositive jump term is literal. This yields a single nonnegative decreasing compensator on the new law. Initial near-bit fidelity and OHR2 imply

    E int_[0,H wedge tau_j]1_active A_W dt <=C_H alpha+o_j(1),
    E H_delta,+ <=C_H alpha+o_j(1),
    E H_delta^2 <=C_H(alpha delta+alpha^2)+o_j(1),        (OHR9)

when the selector error is O(alpha^2), or with its explicit integral appended otherwise. The first line controls active tails only; no unproved global A_W estimate in the middle is asserted.

For clarity, H_delta<=delta and H_delta>=-O_*, so the second-moment estimate follows from

    H_delta^2<=delta H_delta,+ +O_*^2,
    E H_delta,+<=E H_delta+E O_*.

Let U=u_0+u_1=delta-H_delta. Since the two hinges have disjoint supports, `u_0^2+u_1^2=U^2`. Ito's formula for their squares, with the actual receiving values at the box exit, gives

    E int (Gamma_q(u_0)+Gamma_q(u_1))dt
       <=E[U_H^2-U_0^2]+2 E int e_j(t)U_tdt
       <=C_H(alpha delta+alpha^2)+o_j(1).                (OHR10)

Here `Gamma_q(u)=int(Delta_w u)^2 q nu(dw)`. The first inequality uses only u_i>=0 and OHR7. The second follows by expanding `U^2=delta^2-2delta H_delta+H_delta^2`, using OHR2 and OHR9. Thus the same two fixed coordinates dominate every active choice between them without an output-dependent bracket.

Before an optional own-gray stop whose threshold is below 1/3, every alive original color lies on the corresponding outward-sign region. Then OHR3--4 also give the original CPB-type absolute |TW|+|L_q W| and clipped-bracket bounds on that stopped occupation. The box-only assertions above do not require such a stop or import those full-population bounds.

## 4. A two-coordinate fine face needs no raw range localization

For an actual alive population stopped only at the TRUE box exit, put

    Q_i(t,y)=int [u_i(W_j)/delta]^2 g_Gamma(y-z)dmu_t^alive(z),
    B_2(t,y)=min(Q_0,Q_1).                              (OHR11)

For immutable bits the two Q_i are exactly the two original colored Gaussian densities. Initial actual near-bit fidelity and the raw second-moment bound therefore give the usual positive coarse face, with error `O(alpha/delta+alpha^2/delta^2)` before a sublinear outer power.

The decisive elementary fact is:

    If a set of REAL label values has diameter <1-2delta,
    either every value is >=delta or every value is <=1-delta. (OHR12)

Otherwise it contains a value below delta and another above 1-delta, contradicting the diameter bound. Thus one of the two one-sided hinges vanishes on ALL good values. No absolute range bound, expanded decision interval, or phase localization is needed for this statement; it applies equally to a set entirely outside [0,1].

At a fine Gaussian face the exact same-time sharp modulus bounds the diameter of true-box latent labels with standard Gaussian noise at most M by `(1+C alpha)(C R_f M)^alpha+2e_j`. Choose, for example, `delta=alpha log L`, `R_f=L^(-K_f)` with K_f>2, and `M^2=B_0 log L`. After the fixed-alpha classical limit this is less than 1-2delta for small alpha.

At each output choose the coordinate supplied by OHR12. Only its BAD Gaussian-noise population contributes. Since `u_i<=delta+O_*` for every actual label, independence of the added observation Gaussian and OHR2 imply

    int B_2^fine dy
       <=C_H exp(-c M^2)[1+alpha^2/delta^2]+o_j(1).     (OHR13)

True-box receivers have already been removed, with their true quadratic loss debit bounded by `C(delta+M_j)^2 R_j^(-beta)/delta^2=o_j(1)` at fixed alpha. No receiver is moved to a boundary. The initial and all actual priors remain the original ones on the newly declared common row.

For fixed probability rho and any 0<p<1, the PKC functional

    E_epsilon=int rho^(1-p)[B_2+epsilon rho]^p

therefore has fine upper bound `C exp(-cpM^2)+epsilon^p+o_j(1)`, by Holder. Its frozen current is exactly PKC, with the actual row bounds lambda_0,Lambda_0. The raw squared losses are unbounded, but their actual first-variation coefficient remains bounded under deterministic output padding and the true weighted moments above are retained.

## 5. What SGS pays and the remaining clock interface

Apply SGS28 to f=u_i(W_j), with squared loss f^2/delta^2 (the zero-length interval version follows from the same scalar minimization). Its actual drift is b u_i, whose unfavorable part is bounded by OHR7. At an optimized output the index i is either 0 or 1. Its actual square increment is bounded by the sum of the two fixed coordinate square increments, so the score-weighted Gaussian integration is legal before invoking OHR10.

This gives a complete compensated live current with a fixed structural covariance coefficient, an O(p) Euler clock for the outer sublinear risk, and the explicit bracket debt

    C p epsilon^(p-1) [alpha/delta+alpha^2/delta^2]       (OHR14)

after absolute source integration, plus the much smaller selector/classical drift error. For delta=alpha log L the first term is inverse-logarithmic before the padding factor. It is NOT paid by this note. At p=1 the padding is unnecessary, but the finite structural clock may exceed one. A clock-compatible negative-bracket potential or a stronger jointly signed estimate is still needed. Thus the two-coordinate simplification does not itself close HGC's remaining current premise.

## Provenance and next action

The new-law construction uses CPB's fixed-j classical recovery and common continuous-even-row realization, but OHR1 is explicitly different from its old row. AHB and stable maximal bounds are invoked on the new actual upper-bounded-row law. All outward, capped-fold, two-coordinate and fine-diameter calculations are given above. PKC28 v2 is `1a2f08e4b985937f2b112bac7dd6f3323ccc9841`; SGS28 v1 is `fa1231816ea54067088e3007fc58c480fcb75fef`.

The next precise test is a corrected current using the same two actual hinge coordinates, their favorable drifts and OHR10, while keeping the covariance clock and every true box receiver. A new native row alone does not justify discarding that debt.

Version 2 makes the positive continuous selector-smoothing choice explicit; no estimate changes. Exact v1 is preserved at `../versions/product_outward_raw_row_and_two_hinge_risk_v1.md`, blob `485e7abbe4f85748536657f48cff857d905ee5ba`.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
