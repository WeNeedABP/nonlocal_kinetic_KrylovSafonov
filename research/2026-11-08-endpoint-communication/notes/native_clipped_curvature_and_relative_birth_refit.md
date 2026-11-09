# Native clipped curvature pays the relative birth refit

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`; proof reconstructed
by `/root` before freezing. Abbreviation: CBRF.
Status: **auxiliary same-physical-time receiving identity; independent
audit requested.** No individual baseline is multiplied by an infinite
source clock, and no ordinary posterior is evaluated on a receiving
null set.

Frozen inputs: FPR `7c1ff7b4ed5a69584c75f81e158f04698308def3`; FSA
`673f720a5ed36f6f03816bd46e9f9504ac385afc`; USC
`b8de7278c1b68c9e941566a057b08c3393d7d9bd`; UBG
`e9554427202a5e77a289860b99f52c0c53e6714d`.

Use the prescribed near-bit tagged mixture under the actual common
physical law in USC (or FSA). Let its even row be at least a nu,
where a>0 is a fixed structural constant, and write

    U_t=U(t,Z_t)=U_0+M_t+B_t,
    F(t,z)=clip_[0,1] U(t,z),
    D=D_alpha(T_*)+e(T_*).                             (CBRF1)

The direct native estimates pay E TV(B), the terminal raw overshoot,
the full raw absolute second-difference clock, and E[M^F]_T by C D.
The same estimates hold uniformly on strict prefixes of an infinite
source-clock terminal construction.

## 1. Full absolute curvature survives clipping

Put p_0(u)=u^-=max(-u,0) and p_1(u)=(u-1)^+. Thus

    F=U+p_0(U)-p_1(U).                                 (CBRF2)

The convex Tanaka formula for p_j(U) has the canonical form

    p_j(U_t)=p_j(U_0)+martingale
                    +int_0^t p_j'(U_(s-))dB_s+C_j(t),
                       C_j increasing.                (CBRF3)

Use bounded subderivatives at the corners. C_j includes the continuous
local-time part and the predictable convex jump remainder. The native
square-integrability permits localization and expectation passage.
Since |p_j'|<=1 and the initial positive part is nonnegative,

    E C_j(T)<=E p_j(U_T)+E TV(B;[0,T])<=C D.            (CBRF4)

Write R_j(u,v)=p_j(v)-p_j(u)-p_j'(u)(v-u)>=0 and
R_(j,pair)(t,z,w)=R_j(U(t,z),U(t,z+w))+R_j(U(t,z),U(t,z-w)).
The actual even lower row gives

    dC_j >=(a/2)int R_(j,pair) nu(dw)dt.                (CBRF5)

No continuous local-time term was discarded in CBRF4--5. Pointwise,

    delta_w^2 F
       =[1+p_0'(U)-p_1'(U)]delta_w^2 U
                              +R_(0,pair)-R_(1,pair).

The coefficient in brackets lies in [0,1] with consistent corner
subderivatives. Therefore

    |delta_w^2 F|<=|delta_w^2 U|+R_(0,pair)+R_(1,pair),
    E int_0^T int |delta_w^2 F(t,Z_t)|nu(dw)dt<=C D.    (CBRF6)

This is full absolute clipped curvature on the ACTUAL law, not a
signed cancellation or an unproved receiving-future estimate.

## 2. The even-source squared-loss action is absolutely paid

Let h(t,w)=f(t)g_t(w) be a genuine deterministic source as in USC or
FSA, with h even and 0<=h<=c_h nu for a fixed c_h. Let G_t denote
the true same-time velocity convolution by g_t. Use the ordinary
tagged incoming measures mu_t^i and mu_t=sum_i mu_t^i. Define the
source action on the common native field by

    A_h(t)=sum_(i=0,1) int mu_t^i(dz)int h(t,w)dw
                  [(i-F(t,z+w))^2-(i-F(t,z))^2].       (CBRF7)

Here z+w means a velocity increment with x unchanged. On strict
prefixes the source rate is integrable and all displayed losses are
bounded. Algebra and even pairing give, with b_t=dmu_t^1/dmu_t,

    A_h(t)=int mu_t(dz)int h(t,w)[Delta_w F(t,z)]^2dw
        +int mu_t(dz)[F(t,z)-b_t(z)]
                                int h(t,w)delta_w^2 F(t,z)dw.
                                                               (CBRF8)

Since |F-b_t|<=1, the absolute value is bounded by the source jump
energy plus c_h times the full absolute clipped curvature. The source
jump energy is dominated by (c_h/a) times the actual full clipped
jump energy; this is included in E[M^F]_T. Hence

    int_0^T |A_h(t)|dt<=C D.                           (CBRF9)

This uses the full actual bracket and the even second difference.
It does not estimate the linear jump increment by its absolute
first difference, and it does not incur int f times the old fidelity.
The estimate holds at the terminal L by nonnegative domination.

## 3. Exact ordinary-prior refit decomposition

Let beta_t=d(mu_t^1 G_t)/d(mu_t G_t) be the genuine NEW birth
posterior. Define its common-field refit and the incoming refit by

    Q_in(t)=int mu_t(dz)[b_t(z)-F(t,z)]^2,
    Q_birth(t)=int (mu_t G_t)(dz')[beta_t(z')-F(t,z')]^2.
                                                               (CBRF10)

Both are nonnegative and use scores only on their own measures.
The projection identity Err_mu(F)=r(mu)+Q_in, and its birth version,
give the exact equation

    A_h(t)=f(t)[D_(G_t)(mu_t)+Q_birth(t)-Q_in(t)].       (CBRF11)

At f=0 all weighted terms are zero. UBG pays the ordinary birth gap
int f D_G(mu) by the physical risk increase, hence by C D. Combining
CBRF9 and CBRF11 proves

    int_0^T f(t)|Q_birth(t)-Q_in(t)|dt<=C D,            (CBRF12)

including T=L even with an infinite total source clock. For a
bounded deterministic weight w(t), the corresponding absolute
weighted integral is at most C||w||_infinity D; in particular a
fixed regularized pressure denominator at least eta costs C D/eta.

For several deterministic channels, apply the same identities to
each and sum. CBRF9 remains paid when the SUM of their densities
is bounded by c_h nu, and UBG16 pays the sum of their birth gaps.
Thus the sum of their absolute relative-refit costs is paid as well.

## 4. Exact scope of the gain

CBRF12 controls the CHANGE in the native common-field refit between
the ordinary incoming population and its true same-time birth. It
does not separately control int f Q_in or int f Q_birth. A shared
small baseline can still encounter an infinite source clock.

Nor does CBRF evaluate the ordinary incoming posterior b_t at a
receiving point. The additional receiving refit between beta_t and
such an ordinary-posterior trace is still unproved. The statement
concerns the original physical common field and the same actual law;
it does not transfer this estimate through a kinetic copy, a different
physical time, or an unobserved carrier population. Spatial communication
and the copied-row covariance remain separate obligations.
