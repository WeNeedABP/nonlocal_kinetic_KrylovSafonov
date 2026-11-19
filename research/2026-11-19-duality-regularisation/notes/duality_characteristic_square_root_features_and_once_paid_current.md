# Characteristic square-root features: homogeneous Brier current and a once-paid source window

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: actual-history auxiliary ledger and source-window theorem. The native two-feature fine face is retained, while the across-history Stein current and the positive communication face remain unpaid. No unrestricted target theorem is claimed.

## 1. Exact inputs and one original history

The complete ZDH32 source was read at blob `5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, and ODP32 at `9edd85a43b8cd33bbb186cfeefc1c6de509875ac`. They give one actual original-drift-preserving law and bounded nonnegative features `g_i=exp(-kappa F_i)`, i=0,1, with original full receivers. The feature testing parameter may be changed from theta to theta/2 on the SAME law because its original W drift was preserved; no curvature gain from a differently optimized row is imported.

WIC, `f42941a059ff41fe78c6843cff2ccc7011efd449`, and EWB, `816b4fbec12fe4f69799c8a035574a5f46948465`, were read completely. They supply the actual endpoint-conditioned stationary Stein semigroup and its exact flux. The arbitrary-observer squared-feature bounds used below are W3–W10 of `challenge_quadratic_weighted_stein_currents.md`, `3ae3d26ac5e716c49ea0f886889981985a5e7a92`, independently audited at `4ea7308dd8118dad53bef43d0829173db7f479f2`.

First work at a fixed classical native stage. Let the physical horizon be H=T+R. Use the true source-box stop if required, freezing each feature at its literal post-exit value. This preserves its bounds and costs only the recorded exit probability when comparing to the live native feature. Do not set the feature to zero at an exit. All statements below apply to the stopped features on the globally continued original law; the usual j-first limit removes that separate exit debit.

For each i write the actual semimartingale decomposition

    dg_i=-c g_i dt+dA_i+dM_i,       A_i increasing,             (C1)

where c>=0 is the genuine deterministic ZDH multiplicative source. Also require the SAME-law conditional lower drift

    E[sqrt(g_i(t+s))|physical F_t]
                       >=exp(-c s/2)sqrt(g_i(t)).             (C2)

ZDH at theta and theta/2 gives both statements. After a true stop the frozen feature still satisfies them, by adding `c g_i dt` to A_i. The full reverse jump capacity is a lower bound on dA_i before that stop. Put

    K_A=E sum_i A_i(H),       0<=g_i<=1.

The near-unit total feature mass gives

    K_A<=delta_birth+delta_sep+c H(1+delta_sep),              (C3)

where `g_0+g_1<=1+delta_sep` and the initial sum is at least `1-delta_birth`. In the ordered native limit, c=A_native theta and delta_birth,delta_sep have the explicit vanishing classical/exponential errors. No conditional-clock source assertion is used in C1–C3.

## 2. A genuine source-window Hellinger estimate

For deterministic `0<=t<=t+s<=H`, put `B_i=sqrt(g_i)`. Then

    E(B_i(t+s)-B_i(t))²
       <=E[A_i(t+s)-A_i(t)]+c s.                            (C4)

Indeed expand the square as

    E g_i(t+s)-E g_i(t)
                 -2 E[B_i(t)(B_i(t+s)-B_i(t))].

C1 bounds the first difference by `E Delta A_i`. C2 bounds the second contribution above by `2(1-exp(-cs/2))E g_i(t)<=cs`. This proof does not estimate the square of an unbounded compensator and does not reinterpret reverse entropy as forward entropy.

Integrating the time window gives, for `0<s<=R`,

    sum_i int_0^T E(B_i(t+s)-B_i(t))²dt
                           <=s K_A+2c s T.                  (C5)

Each positive compensator increment is counted by at most s starting times. This elementary chronological counting is the source of the useful small-lag factor.

## 3. Terminal targets are constant on the kinetic characteristic

Attach the existing same-law common clock and actual Stein bridges on [0,H], retaining the original physical law. Condition on the complete clock only to define the operational filtration and bridge semigroups; average back over that clock for every source or variance bound.

Write t=t(u), `a=1-b`, `b=t'(u)`, and U(t) for the completed clock time. For EACH deterministic terminal target tau in [0,H], define the genuine conditional martingale

    H_i^tau(u)=E[B_i(tau)|operational past at u,
                                    complete clock], u<=U(tau). (C6)

Canonical standard-Borel disintegration gives a jointly measurable version of the bounded parameter family. All energy assertions may equivalently first be made for parameter-simple terminal fields and extended in L2. The initial immutable colour and actual strict histories remain in the conditioning.

In the observation rectangle set

    tau=t(u)+r,     D=partial_u-b partial_r.

Then D tau=0. Thus C6 is one coherent martingale along each characteristic, not a freshly resampled endpoint feature at each bridge. At a physical fine trace r=0 it has endpoint `B_i(t)`, so its SQUARE is exactly the original native feature g_i(t). The local interpolation does not start from an unrelated `E[g_post|pre]` source at every atom.

At a current bridge, conditional on its actual incoming history j, C6 has the inherited Stein semigroup form `h_(i,j,s)=P_(-log s)b_(i,j)` after dilation. The endpoint function b_(i,j) is the conditional expectation of the SAME terminal B_i(tau), retaining the actual endpoint and declared future data. No terminal reweighting is omitted. Any additional martingale revelation at a completed endpoint contributes its nonnegative quadratic variation as a birth of the squared population; it is included in the total bracket below.

## 4. Correct-carrier homogeneous two-feature identity on one bridge

Let the current mark have clock size q and fraction s, with actual centered increment W and density p_(j,s), covariance per fraction `C_(j,s)=Q_j tau_j`, `Q_j` comparable to q. Observe through a fixed linear map L and a fixed Student kernel, with Gaussian covariance

    S(s)=S_*+c_obs q(1-s)LL^T,       c_obs>0.

The Student kernel is passive throughout this fraction interval. Let superscript O denote the actual observation pushforward, including the incoming phase shift and the mixture of histories. Define

    n_i=(p h_i²)^O,
    D_i=(W p h_i²)^O,
    J_i=(p h_i C grad h_i)^O,
    B_i^obs=(p |grad h_i|_C²)^O.                            (C7)

The exact squared-martingale equation is

    partial_s n_i=-(1/(2s))div(L D_i)-div(L J_i)
             -(c_obs q/2)D²:(LL^T n_i)+B_i^obs.             (C8)

For verification, the usual weighted forward equation has flux `2p h_i C grad h_i` and source `p|grad h_i|_C²`. Expanding its second-order term with `div(C p)=-W p/s` leaves the coefficient ONE on J_i in C8. It is not the one-half coefficient for the linear population p h_i.

Use the HOMOGENEOUS two-feature Brier risk

    n=n_0+n_1, beta=n_1/n,
    E=int n beta(1-beta),
    F_L=int n |L^T grad beta|²,
    K_D=D_1-beta(D_0+D_1),
    K_J=J_1-beta(J_0+J_1).

Its exact derivative is

    E'=-(1/s)int K_D.L^T grad beta
           -2 int K_J.L^T grad beta-c_obs q F_L+B,
    B=int[beta² B_0^obs+(1-beta)² B_1^obs]>=0.              (C9)

The derivatives of the homogeneous risk with respect to n_0,n_1 are beta² and (1-beta)². Hence the positive population birth has the displayed positive sign and is bounded by its total mass. The anti-heat Fisher has the negative sign in the risk identity. An UPPER Fisher budget retains +B on its right; a LOWER current inequality can instead spend some positive B. These orientations are not interchangeable.

Small total feature mass does not cause a wrong-carrier loss. Conditional Cauchy-Schwarz gives

    int |J_i|²/n_i<=int p|C grad h_i|²,
    int |K_J|²/n<=sum_i int |J_i|²/n_i.                    (C10)

Thus the J cost after division by q is paid by the unweighted square-root Dirichlet energy. The actual positive birth integrates to the SAME variance, not to a forward-entropy functional.

For the dilation current, decompose each D_i into the old component posterior mean of W and its within-component covariance with h_i². The W4/W8 estimate pays the within component term over the whole fraction interval with its OWN carrier. For a fixed Student width ell, the pointwise old posterior bound gives the across-history estimate

    int |K_D^history|²/n
       <=C q s log(1+q s kappa) E_2(s),
    kappa=||L||²/ell²,
    E_2=int n[beta(1-beta)]²<=E/4.                         (C11)

No assumption of Gaussian posteriors after mixing histories is used. Young's inequality in C9, the full-fraction covariance bound and C10 consequently give

    (c_obs q/4)int_0^1 F_L ds
       <=E(0)-E(1)
          +(C/c_obs)int_0^1 log(1+q s kappa)E_2(s)ds/s
          +C_(c_obs) sum_i int Var_j(b_(i,j))dpi(j).       (C12)

The numerical constant absorbs the three Young allocations, the positive source B and the structural spectral-gap constant. Both actual entropy endpoints remain. Positive padding followed by the nonnegative energy bounds justifies zero feature masses. The across-history term in C11 is NOT paid by the final variance term in C12.

## 5. Exact target domain and once-only bracket payment

Fix `0<r0<R` and the actual operational rectangle

    0<=u<=U(T),        r0<=r<=R.

The map `(u,r)->(u,tau=t(u)+r)` has Jacobian one after conditioning on the clock. For fixed tau, the relevant physical bridge times lie in

    [max(0,tau-R), min(T,tau-r0)].                         (C13)

They are a SUBSET of the martingale history between physical `s_tau=max(0,tau-R)` and tau. The sum of their conditional endpoint variances, including any additional squared-martingale birth, is at most

    E|B_i(tau)-E[B_i(tau)|F_(U(s_tau)),clock]|²
                     <=E|B_i(tau)-B_i(s_tau)|².            (C14)

The first inequality is martingale bracket monotonicity under the conditional-clock law. The second is conditional L2 projection, averaged over clocks. It does not assert that the original source compensator is unchanged after revealing the full clock.

Use C4 and integrate tau from r0 to T+R. Each increment of the ORIGINAL positive A_i is counted for at most R terminal targets. Hence the total variance/source debit in C12 over the rectangle is bounded by

    C_(c_obs) R[K_A+2c(T+R)].                             (C15)

This is O(R theta(T+R)) in the ordered native limit, plus the explicit small initial/separation/exit terms. On a band [h,2h], choose R=2h: the correction is O(h theta T) on fixed horizons. A proof that only bounded every target by its whole-horizon variance would lose this small-lag factor; the window estimate C4 is essential.

No dr/r has been inserted. Such a weight would require its own logarithmic accounting. Different Student widths on adjacent bands also require their actual observer comparison; C15 is not permission to discard those boundary changes.

For the projected observation L=r I and the actual future covariance Hc, C8–C12 fit the characteristic D exactly. The resulting UPPER Fisher rectangle has boundary expression

    int_(r0)^R [E(0,r)-E(U(T),r)]dr
       +int_0^T [E(U(t),R)-E(U(t),r0)]dt,                 (C16)

plus the surviving across-history current and the paid debit C15. This follows from integrating -D E. The physical face uses b du=dt; the Fisher still uses a du. No positive lower communication face is proved here.

## 6. A quantitative fine-frame transfer without a constant per-lag loss

At a physical time t and lag r, let `H_i=H_i^(t+r)(U(t))`. Conditional Jensen, with the complete clock retained, gives

    E|H_i-B_i(t)|²<=E|B_i(t+r)-B_i(t)|².

Since both square roots lie in [0,1], `|H_i²-g_i(t)|<=2|H_i-B_i(t)|`. Therefore C5 yields

    sum_i int_0^T E|H_i^(t+r)(U(t))²-g_i(t)|dt
               <=C sqrt{T r[K_A+2cT]}.                    (C17)

This is a sqrt(r) error at fixed native parameters, not an O(theta T) error repeated at every lag. It is integrable against dr/r near zero. The estimate is made after clock averaging and requires no conditional-clock source inequality.

Observation by the SAME channel contracts L1. The homogeneous Brier functional has both partial derivatives in [0,1], so its two-feature risks differ by at most the sum of the observed L1 mass differences. Thus C17 transfers any proved native fine-face bound for the declared observation to these coherent square-root populations. It does not by itself prove the native spatial-only fine-face bound, replace a full-phase metric by a spatial metric, or erase a changing Student-width cost.

The literal r-to-zero endpoint also follows directly from boundedness and the cadlag physical feature paths at dt-almost every time. At physical clock atoms the completed endpoint convention is retained, but those times have zero dt measure. A true source-box exit contributes its stated bounded mass error before the j-first limit.

## 7. Coarse birth and exact remaining obligations

If I is the original anchor bit and ZDH own-birth fidelity gives `E F_I(tau)<=2delta_j+a_j tau`, then

    E sum_i (sqrt(g_i(tau))-1_(I=i))²
                  <=2kappa delta_j+c tau+delta_sep.        (C18)

Indeed the left integrand is `g_0+g_1+1-2sqrt(g_I)<=2(1-sqrt(g_I))+delta_sep<=kappa F_I+delta_sep`. This also controls the initial conditional target weights by Jensen, without an inverse rare-population factor. The coarse observation still needs its declared good-clock/kernel comparison; C18 supplies only the actual feature approximation used in it.

The coherent target family, the correct homogeneous carrier, the positive squared-martingale source, and the whole actual bracket now fit together. What remains is the across-history term C11 with its true clock/observation parameters, the corresponding positive spatial communication or coercivity face, and any observer-amplitude/width boundary comparison used to join bands. The reverse-capacity and source information has not been converted into terminal forward entropy. The exact target remains open.
