# Unscaled native height moments through scheduled velocity resets

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **HMR35**.
Status: auxiliary source-paid reset lemma, written proof; independent review requested. The same-calendar-time spatial communication lower bound remains open.

## 1. Provenance and what this note adds

CPR already proves the concave-power absorption identity for a continuous finite-rate reset law:
`research/legacy-root/notes/2026-10-26b/concave_power_reset_energy_20261026b.md`,
blob `fab83c089f16c6950eca247eed7decfdac9ec80f`.
Its exact scalar maximization, controlled dissipation and Renyi cost were read completely. Those principles are NOT new here. CLR,
`research/legacy-root/notes/2026-10-25c/capped_reset_linear_energy_20261025c.md`,
blob `904587d099a0406943af82a1ac6e2aa88ba6ee34`, already uses original full receiving energy to bound projected high/low overlap. SPR35 is the current CMF common-field application with actual calendar time retained, not a new abstract overlap principle.

The useful formulation here is different from simply transferring a bounded exponential feature: it retains a fixed fractional moment of the UNSCALED native height after each independently scheduled absolute-velocity reset. This preserves a genuine finite-height resource, with explicit dependence on the reset count and schedule. The independently reviewed first version, blob `dc3a22677d4495be7d55bca1f4755b219f33e928`, is preserved at `../versions/communication_hmr35_dc3a2267.md`; this revision makes the live-moment, reset-exit and iteration constants literal. It is a direct source calculation, not a theorem that arbitrary changed kernels retain the original source.

Native inputs are NMP34 (original structural own-height expectation), CMF34/SJE34 (same original fields and true exits), and the literal original bound

    F_i >= 0,       (Y+L_k)F_i <= A

inside the actual source-valid box. Here `A` is independent of the native parameter alpha and the classical stage, after the stated approximation errors are included. The coefficient has `k>=lambda` against `nu(dw)=|w|^(-d-sigma)dw`. The height and receiving values are the original fields, with no reset to zero at an exit.

## 2. Scalar inequality retaining the same power

Fix `0<p<1`. For `a,b>0`, define

    D_p(a,b)=a^p+p a^(p-1)(b-a)-b^p >= 0.

Set

    U_p=(2/p)^(1/(1-p)),
    C_p=max(U_p^p,2/p).

Then

    b^p <= C_p [a^p+D_p(a,b)].                         (HM1)

Indeed divide by `a^p` and write `u=b/a`. For `u<=U_p`, `u^p<=U_p^p`. For `u>=U_p`, `u^p<=pu/2`, so
`1-p+pu-u^p >= pu/2` and `u^p<=u<=2D_p(1,u)/p`.
This gives (HM1), including every receiving value; no bounded receiving-height assumption is needed for the p-moment itself.

## 3. Original source pays the concave height deficit

Put `H_i=1+F_i`. Along an original process stopped at its true source-box exit, the complete concave chain is

    (Y+L_k)H_i^p
       = p H_i^(p-1)(Y+L_k)F_i
           - integral D_p(H_i,H_i') k nu
       <= p A - D_i,

where `D_i` denotes the complete nonnegative Bregman integral. We used `H_i>=1` and the upper source bound. If `A<0`, replace it by its positive part for these estimates.

If the initial p-moment is `m=E H_i(start)^p`, then for a horizon of length at most `T`,

    E H_i(t wedge exit,Z_(t wedge exit))^p <= m+p A T,
    E integral_before_exit D_i dt <= m+p A T.          (HM2)

The second estimate drops the nonnegative true exit/terminal value, not an artificial zero. At each classical stage it follows from stopped Dynkin and localization. The native subcritical height growth makes the full receiving power integrable; alternatively retain the finite annulus/cap first and pass the nonnegative deficit by Fatou in the established native order. No uniform derivative estimate is required.

## 4. One independent scheduled reset preserves an unscaled p-moment

Let a reset time be independent and uniform on a fixed interval `J` of length `delta>0` inside the source-valid horizon. Until that time use the original stopped law. Reset only paths still alive; preserve their position and calendar time and replace their velocity by an independent `Unif(B_L)` sample. Do not revive exited paths. A reset receiver outside the source-valid box causes an immediate true exit with its actual receiving value frozen; that receiver contributes to the displayed receiving moment but is not subsequently evolved as a live source. Assume the live source velocities satisfy `|v|<=R`.

Write

    c = lambda (R+L)^(-d-sigma) |B_L| > 0.

The original full receiving kernel dominates `c Unif(B_L)` at every such source. Thus, using (HM1),

    average_(u in B_L) H_i(t,x,u)^p
       <= C_p [H_i(t,x,v)^p + D_i(t,x,v)/c].

Integrating over the original live source and the independent reset time, then using (HM2), gives the exact reset resource

    E[1_live H_i(after reset)^p]
       <= C_p (1+1/(c delta))(m+p A T).              (HM3)

This is a structural UNSCALED native-height bound for fixed `R,L,delta,T,p`. In particular

    P(live and F_i(after reset)>M)
       <= C_p (1+1/(c delta))(m+pAT)/(1+M)^p.         (HM4)

The reset receivers may have arbitrarily large actual height; (HM3) prices them instead of conditioning them away. The following original evolution again satisfies (HM2), now started from this paid receiving moment.

## 5. Fixed finite iteration and actual count dependence

Let there be `N` disjoint chronologically ordered reset windows. Sample each reset time independently within its prescribed window; the process evolves with the original row between the actual reset times. A prescribed window may be skipped when the process has already exited. Assume the original source remains valid at every live stage and use the same source/receiver compact bounds.

Let `m_n` denote the live p-moment immediately after the n-th reset; frozen exit values remain in each stopped Dynkin ledger and are dropped only as nonnegative terms when bounding a later live moment. If each window width is at least `delta_*`, then repeated application of (HM2)--(HM3) yields

    m_N <= C_(p,c,delta_*,T,N) (m_0+1).               (HM5)

No exponent is halved at successive resets. For N equal-width reset windows partitioning a total interval of length T, put

    B_N=C_p (1+N/(cT)) >= 2.

Using the conservative per-step bound `m_n<=B_N(m_(n-1)+pAT)`, the geometric sum gives the literal bound

    m_N <= B_N^N (m_0+2pAT+1).                       (HM6)

A final original segment of duration at most T gives the separate literal bound `m_final <= B_N^N(m_0+2pAT+1)+pAT`. If the windows have gaps, replace N/T by the reciprocal of their actual minimum width. This estimate does not assert uniformity in `N`.

NMP supplies `E F_i(start)<=C`, hence `m_0<=1+C` for every fixed `p in (0,1)`. Therefore every fixed finite reset chain has a structural unscaled p-moment. On native compacts, `alpha F_i<=M_*` uniformly after the classical stage, so

    E[1_live alpha F_i] <= M_*^(1-p) alpha^p m_N.     (HM7)

The same estimate bounds the loss of the bounded feature `exp(-alpha F_i/2)`. This is stronger than repeatedly applying the square-root reset estimate in RVR35, while its count dependence remains real.

For a count depending on alpha, (HM6) permits at most the explicitly affordable range. With fixed compact geometry, a sufficiently small multiple of `log(1/alpha)/log log(1/alpha)` gives `alpha^p m_N ->0`. This is a statement about the displayed bound, not an infinite-reset limit or a uniform source theorem.

## 6. Approximation order

The full-ball domination in (HM3) uses every mark between a source velocity and a receiving velocity. At a finite annulus omitting `|u-v|<epsilon_inner`, apply (HM1) on the retained set and retain the actual omitted receiver integral. At each FIXED alpha and classical field, continuity on the fixed compact implies that this omitted integral tends to zero as the inner radius decreases. Choose it below the desired native error before sending alpha to zero. Unlike the bounded-feature version, an alpha-uniform bound for the omitted raw p-height integral must not be inferred before this ordered passage.

The outer annulus must include `|w|<=R+L`; all other original receiving terms in (HM2) remain in the complete source approximation. Actual exit values are always kept. The reset path is an auxiliary piecewise original law with explicit operations; it is not mislabeled as the untouched original law.

## 7. Why this does not yet close communication

A finite unscaled p-height moment yields a genuine finite-height tail and can be combined with the native low-height separation after a fixed height threshold is selected. But the resource in (HM3) depends on the actual source/receiving geometry and schedule. Making a deterministic comparison path more accurate may change those parameters; the height threshold and the spatial accuracy cannot then be chosen independently.

The archived HTF theorem,
`research/legacy-root/notes/2026-10-26b/high_rate_refresh_terminal_focus_20261026b.md`, blob `0ed57b27403af63455be08a163328490898c2213`, defeats coefficient-uniform terminal TV convergence to a fixed Gaussian reference even at arbitrarily large refresh rates. FR, `research/legacy-root/notes/undated/refreshment_probe.md`, blob `283f37324fe8ff153fc76205b10e3a82882d86cb`, already identifies the distinction between weak spatial convergence and the common component needed for label mixing.

Neither obstruction rules out a same-coefficient common component or time-integrated native communication. The next task is precisely a lower bound for the actual-calendar-time spatial overlap of the source-paid reset laws, retaining the original dynamics between resets. A weak Brownian limit, terminal Lebesgue minorization, or unpaid replacement of native field values along nearby paths is insufficient.
