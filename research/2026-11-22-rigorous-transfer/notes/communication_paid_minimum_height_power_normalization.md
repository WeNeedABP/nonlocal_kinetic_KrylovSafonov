# A paid minimum-height normalization preserves the actual posteriors

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **MNN35**.
Status: proved normalization and source bookkeeping. Localization of the normalized Euler source remains unproved.

## 1. Prior-art reconciliation and fixed actual setting

The global-minimum envelope and its full defect measure are already established in GMT, `../../2026-11-05-native-overlap/notes/native_overlap_global_minimum_time_budget.md`, exact **a06780d2e1010f836d7fdf24fc3ac23a3c4d737e**, which was read completely. GMT credits NED for its original receiving inequality and MTP **b44b21627a56a54f3dcba9c6a8ce1b21124ad63b** for the decaying source. Neither the minimum derivative nor its variation budget is claimed as new.

The additional interface here is a time-dependent COLORWISE normalization of the actual FPC weights. It leaves both Gaussian posteriors and all spatial score differences unchanged, and it records the exact extra root-source measure. It is useful because an arbitrary positive time-only addition to a height can otherwise make an absolute-headroom good set empty without changing the communication geometry.

Fix one classical DCC capped pair and its ONE conservative original-calendar law on [0,T]. The complete fields satisfy

    0<=f_i<=H,  max(f_0,f_1)=H,
    A_q f_i+delta J_i<=C(t),
    J_i=(1/2)int |delta_w^2 f_i|nu(dw),
    0<a<=q<=b,  q(w)=q(-w),  C(t)>=0.                         (M1)

They equal H outside one fixed compact phase set. C is integrable and may be the constant source of DCC or the decaying source of LHB/MTP. All finite-stage classical derivatives are bounded. Write

    A_T=int_0^T C(t)dt,
    m_i(t)=min_z f_i(t,z),
    m_i(0)<=B,  B+A_T=:B_T<H.                                 (M2)

No original receiving tail is changed.

## 2. The already established minimum budget in this capped setting

The minima are attained in a fixed compact whenever they are below H. The minimum-envelope functions are Lipschitz at this fixed classical stage. At almost every time, every minimizing phase satisfies

    partial_t f_i=m_i',  grad_x f_i=0,  delta_w^2 f_i>=0.

Consequently M1 gives

    m_i'+(a+delta)J_i(t,z_min)<=C(t),
    m_i'<=C(t).                                               (M3)

A first-crossing argument gives m_i(t)<=B+A_T<H throughout the strip, so no endpoint minimum at the exterior plateau intervenes. Since m_i>=0,

    int_0^T (m_i')_+dt<=A_T,
    int_0^T (m_i')_-dt<=A_T+m_i(0),
    Var m_i<=2A_T+m_i(0).                                    (M4)

These are the classical form of GMT's full minimum-defect budget. If a later limiting argument is used, the negative variation may include singular parts and must be retained as a measure. This note requires only the actual fixed classical stage.

## 3. Normalized fields, exact posterior invariance, and root factor

Put

    u_i=1-f_i/H,
    b_i(t)=1-m_i(t)/H,
    uhat_i=u_i/b_i=(H-f_i)/(H-m_i),
    b_*:=1-B_T/H>0.                                          (M5)

Then 0<=uhat_i<=1, its global maximum is one, its active set equals that of u_i, and uhat_0 uhat_1=0. For 0<p<=1/2, k>=1 and fixed c=kp>=1, define w_i=u_i^k and what_i=uhat_i^k. At any common positive linear observation K,

    ahat_i=K(what_i mu)=b_i^(-k) a_i,
    Rhat=P^(1-2p)ahat_0^p ahat_1^p
         =(b_0b_1)^(-c)R,
    Ehat=(b_0b_1)^(-c)E.                                     (M6)

In particular the actual source posterior

    Q_i(y,dz)=K(y,z)w_i(z)mu(dz)/a_i(y)

is EXACTLY unchanged. The source-to-output conditional law defined by the actual backprojected Euler test is also unchanged: its numerator and denominator acquire the same time-only constant. All spatial scores grad log a_i, grad log R, and their differences are unchanged. The Fisher and every unnormalized Euler-weighted source/output moment are multiplied by the same scalar as E. Moments normalized by E, and all conditional probabilities, are unchanged.

Let F=E^(1/c), Fhat=Ehat^(1/c). If c remains fixed, even when p varies and k=c/p,

    Fhat=F/(b_0b_1),
    dFhat=(b_0b_1)^(-1)dF
                  +Fhat sum_i dm_i/(H-m_i).                  (M7)

The adverse new term uses ONLY the negative variation of m_i. Its full measure is bounded by

    M^(1/c) sum_i (dm_i)_-/(H-m_i),
    total <= M^(1/c)[2A_T+m_0(0)+m_1(0)]/(H-B_T),             (M8)

where M is the constant base mass and Fhat<=M^(1/c). A positive minimum derivative is favorable. If c varies, its additional derivative is not covered by M7 and must be retained; no such variation is used here.

## 4. Direct scalar source calculation with the true time dependence

The normalized numerator is uhat_i, not a height with a frozen new plateau. At almost every time, its exact original generator is

    A_q uhat_i
      =[-A_q f_i+m_i' uhat_i]/(H-m_i)
      >=[-C(t)+m_i' uhat_i+delta J_i]/(H-m_i).                (M9)

Thus the adverse part for its k-th power consists of

    k C(t)/(H-m_i) uhat_i^(k-1)
       +k(m_i')_-/(H-m_i) uhat_i^k,                           (M10)

with the actual convex receiving birth and paired curvature still retained. At an inactive source uhat_i=0 and its jump birth is nonnegative.

The same conditional Holder interpolation as FPC bounds the first term, after the actual Euler test, by

    c C(t)[1/(H-m_0)+1/(H-m_1)]
                                      M^(1/c) Ehat^(1-1/c).   (M11)

The second term is exactly a relative loss at most

    c Ehat sum_i (m_i')_-/(H-m_i).                             (M12)

After taking the root, M11 costs at most 2C(t)M^(1/c)/(H-B_T), and M12 is precisely M8. The total scalar root debit is therefore at most

    M^(1/c)[4A_T+m_0(0)+m_1(0)]/(H-B_T).                     (M13)

Every normalization term has been included. Actual receiving ratios are unchanged: uhat_i'/uhat_i=u_i'/u_i at an active source. Their true upper bound sharpens to 1/uhat_i because the old global maximum of u_i is b_i. The source prefactors and normalization-time derivative must be those in M9--12; changing only the good-set threshold while omitting these terms would be invalid.

## 5. Fine geometry and the exact remaining localization question

At each time the active sets are unchanged. If the original native capped heights satisfy their logarithmic opposite-pair estimate, subtracting m_0+m_1 changes only its bounded additive constant on this finite strip. More directly, M6 transfers any old fine-face bound to the new entropy with its explicit factor (b_0b_1)^(-c)<=b_*^(-2c). The power of the observation width is unchanged. The root entrance is improved because each own normalized height has decreased.

The new logarithmic headroom is

    hhat_i=(k-1)log(1/uhat_i)
           =h_i+(k-1)log b_i.                               (M14)

It removes a time-only height offset, and can be used in the true-cap SCW/JNR/FHR algebra after applying M9--12. It does not imply that the entire actual Euler measure lies where hhat_i is small. At a shrinking Gaussian width, localization in output space can compete with the concentration of uhat_i^k near its global maximum. No estimate of that competition, no bound for TCF's bad-headroom square, and no complete current inequality is supplied here.

The original DCC law and full global fields remain fixed throughout. This is a paid algebraic normalization, not a new dynamics, a source representative change, or a refitted conditional prior.
