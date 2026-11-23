# Common-field spatial purity and source-paid velocity resets

Date: 22 November 2026. Author: `/root/original_communication`.
Identifiers: **SPR35** (spatial purity), **RVR35** (random velocity reset).
Status: written auxiliary lemmas; independent review requested. Neither lemma proves same-time spatial communication or the target Hölder estimate.

## 1. Exact inputs and scope

The original target is `docs/research/TARGET.md`, blob
`7cec0ec9965a2ec783f4c80b2af915ee29632f24`.
The native application uses CMF34,
`research/2026-11-20-duality-regularisation/notes/duality_common_bounded_majority_feature_on_original_prefix.md`,
blob `68cdcecfb61b7f7b55162119993a01a4d071a6c3`, and SJE34,
`research/2026-11-20-duality-regularisation/notes/duality_squared_source_energy_finite_jump_comparison_limit.md`,
blob `035e939159c15f5bb1ca0fa87d293f613691659d`.
The proofs below use their explicitly stated original-law energy/source bounds, not generic adjoint-density regularity.

Set `sigma=2s`. The velocity increment measure is
`nu(dw)=|w|^(-d-sigma)dw`. Every original source row satisfies
`lambda <= k(t,x,v,w) <= Lambda`. We work at a fixed classical/finite-annulus stage, preserving true exits, and subsequently take the declared native stage limits. The finite-annulus lower comparison below requires that the omitted inner radius tend to zero first; its error is handled in section 4.

## 2. SPR35: full velocity energy pays spatial-only ambiguity

Let `mu_0,mu_1` be finite nonnegative source measures on
`(xi,t,x,v)`, where `xi` is any collection of passive labels. Assume
`|v|<=R` on both source supports. Let `g(t,x,v)` be ONE bounded Borel state field, independent of `xi`, and let `gamma_0 != gamma_1` be constants.
Define

    eps_i = integral |g(t,x,v)-gamma_i|^2 dmu_i,
    E_i = integral Gamma_k(g)(t,x,v) dmu_i,
    Gamma_k(g) = integral |g(t,x,v+w)-g(t,x,v)|^2 k nu(dw).

Let `m_i` be the pushforward of `mu_i` onto `(t,x)`, erasing velocity and all passive labels. For a fixed receiving velocity ball `B_L`, put

    b(t,x) = |B_L|^(-1) integral_(B_L) g(t,x,u) du,
    a = lambda (R+L)^(-d-sigma).

All receiving values in this expression are the actual values of the same field. In particular, an exit receiver is not assigned zero.
Then

    integral |b-gamma_i|^2 dm_i
       <= 2 eps_i + 2 E_i/(a |B_L|).                    (SP1)

For any common dominating measure `m=m_0+m_1`, write `q_i=dm_i/dm`. The quadratic overlap

    M_X(m_0,m_1) = integral q_0 q_1 dm

therefore satisfies

    |gamma_0-gamma_1|^2 M_X(m_0,m_1)
       <= 2(eps_0+eps_1)+2(E_0+E_1)/(a |B_L|).        (SP2)

The constants depend only on the displayed source/receiver radii, `d,s,lambda`, and the fixed feature gap. No density of `m_i` with respect to spacetime Lebesgue measure is assumed.

### Proof

For every source with `|v|<=R` and receiver `u in B_L`,
`|u-v|<=R+L`, so the full original kernel density is at least `a` (the diagonal has zero receiving Lebesgue measure). Hence

    integral_(B_L) |g(t,x,u)-g(t,x,v)|^2 du
       <= Gamma_k(g)(t,x,v)/a.

The square triangle inequality and Jensen's inequality for the uniform receiver prove (SP1). On each fibre of `m`, minimizing
`q_0|b-gamma_0|^2+q_1|b-gamma_1|^2` over the scalar `b` gives
`q_0 q_1 |gamma_0-gamma_1|^2`, because `q_0+q_1=1`.
Integrating and applying (SP1) proves (SP2).

Equivalently, applying the uniform absolute-velocity replacement channel to both source measures gives `m_i tensor Unif(B_L)`. Their phase overlap is exactly `M_X(m_0,m_1)`, and the same field still distinguishes them with the error in (SP1). This is a receiving-measure statement, not a declaration that those replaced measures are original-source occupations.

### Native consequence

At each fixed compact source stop, CMF34 gives `E_0+E_1=O_R(alpha)` and, by its own-height estimates and the compact complementary-product formula, `eps_0+eps_1=O_R(alpha)`. Thus

    M_X(m_0,m_1) <= C_R alpha + o_stage.               (SP3)

Importantly, (SP3) allows all restart times and prefix ages to be pooled provided the ACTUAL calendar time is retained and the field `g(t,x,v)` is shared. This is stronger than merely averaging separate full-phase prefix ambiguities. It does not allow calendar time itself to be erased: different values `b(t,x)` cannot be replaced by one common `b(x)` without a new estimate.

## 3. RVR35: one independent random-time velocity reset

Let `R_i=alpha F_i>=0` be a fixed native height field. Along an original stopped process on `[a,b]`, write `delta=b-a>0`, assume its full source is bounded above by `A alpha`, and let the initial own-height expectation be at most `epsilon`. Stop at the genuine source-box exit and retain the true exit value. We use the live subprobability at subsequent times and do not revive an exited path.

Let `G_i=exp(-R_i/2)`. The SJE concave-chain argument gives

    E integral_a^(b wedge exit) Gamma_k(G_i) dt
       <= epsilon + A alpha delta,                    (VR1)

and stopped Dynkin gives

    E[1_(t<exit) R_i(t,Z_t)] <= epsilon+A alpha delta. (VR2)

Choose a time `tau` independently and uniformly on `[a,b]`. If the path is still live at `tau`, replace its velocity by an independent `U~Unif(B_L)`, leaving its position and ACTUAL calendar time unchanged. No reset is made on a path that has already exited. Suppose the original live velocities have `|V|<=R`, and the reset receivers lie in a compact region on which

    0 <= R_i(t,x,u) <= M,     u in B_L,                (VR3)

for a fixed finite `M`. This is a genuine additional local input; in the native application the literal complementary-height/barrier formulas provide it after fixing the source compact and taking the classical stage large enough.

Let `eta=epsilon+A alpha delta`. The reset live measure has own-height expectation at most

    C_M [ eta/2 + sqrt(eta/(a |B_L| delta)) ],
    a=lambda(R+L)^(-d-sigma),                          (VR4)

where `C_M = M/(1-exp(-M/2))` for `M>0`, with limiting value `2` at `M=0`. The harmless first term can be replaced by `C_M eta`; no sharp constant is asserted.

### Proof

For `0<=r<=M`,
`r <= C_M(1-exp(-r/2))`. At every live source,

    average_U [1-G_i(t,x,U)]
       <= 1-G_i(t,x,V)
          + [average_U |G_i(t,x,U)-G_i(t,x,V)|^2]^(1/2).

Integrate over the live source and the independent uniform time. The first term is at most `eta/2` by (VR2) and `1-exp(-r/2)<=r/2`. The kernel lower bound and Cauchy--Schwarz bound the second by
`sqrt(eta/(a |B_L| delta))`, because live mass is at most one. Finally apply (VR3) to the reset receiver. This proves (VR4).

The reset is an actual, explicitly defined auxiliary operation. Its new receiving height has been paid directly; it is not imported from another path law through an unproved likelihood or drift identity. All subsequent evolution again uses the original kernel, so the same stopped Dynkin and concave-chain estimates restart from the paid receiving height.

### Fixed finite iteration

For a fixed number `N` of such reset windows, with their widths bounded below by a fixed positive number and all source/receiving compacts fixed, iteration gives

    epsilon_(n+1) <= C (epsilon_n+alpha)^(1/2),
    epsilon_N <= C_N alpha^(2^(-N))                    (VR5)

when `epsilon_0=O(alpha)` and `0<alpha<=1`. Constants may depend on the fixed windows, radii, `N`, and native structural data, but not on alpha or the classical stage. True exit mass remains a separately displayed loss. Classical approximation errors are chosen below the relevant displayed costs before the native small-alpha limit.

This iteration transfers vanishing own feature to genuine finite chains of random-time absolute-velocity resets without an exponential Girsanov likelihood. It does NOT yield a uniform estimate as `N` tends to infinity, nor a structural `O(1)` bound for the unscaled height `F_i` after the first reset. The powers in (VR5) cannot be hidden.

## 4. Inner-annulus order and true receiving tails

At a fixed finite-annulus stage, the lower comparison omits receivers satisfying `|u-v|<epsilon_inner`. For bounded `g`, that omitted piece contributes at most
`4 ||g||_infinity^2 |B_(epsilon_inner)|` per unit source mass to the unnormalized receiver-square integral. Divide by `|B_L|` in (SP1)/(VR4). Hence the full receiving-ball comparison follows by taking the classical/annulus stage first, or by making this explicit error smaller than the desired native cost. Outer annulus truncation must encompass all source-to-reset marks, namely `R+L`. Original energy/source estimates retain their complete exterior compensation and true exits as in SJE/CMF; this note does not delete those terms.

## 5. Remaining obligation and next test

SPR removes the velocity and restart-label observation mismatch: on the common actual source carrier, same-calendar-time spatial ambiguity is small. The remaining task is a lower bound for that exact spatial ambiguity, or a temporal rigidity estimate that legitimately compares it with a time-erased spatial floor.

RVR supplies source-paid absolute-velocity reset paths, but the original small-jump dynamics continues between resets. Merely coupling those paths close to piecewise ballistic reference paths still does not justify evaluating a changing native field at the reference phase. A new full same-time communication or controlled temporal/transport estimate is required. No target conclusion follows from (SP3) or (VR5) alone.
