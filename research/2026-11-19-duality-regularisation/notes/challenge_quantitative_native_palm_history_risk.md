# A quantitative native classifier on the actual Palm history carrier

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: an explicit logarithmic risk bound for the declared spatial Student/future-Gaussian observer, including coherent terminal square-root features. It upgrades a qualitative band estimate to a rate. It does not supply a positive communication face or make that logarithmic rate summable over all ordinary dyadic bands.

## N1. Exact original-profile inputs and provenance

The complete PST source `research/2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`, blob `3bbea01809952f61915f6758eaa86d7ff5164f93`, and its full independent audit `trace_audit_spatial_flux_and_poisson_trace.md`, blob `815b62516a3082a75eea2fd8444795c26dc5308f`, were read. PST5 already proves the capped receiving-source classifier and its reciprocal-square-root logarithmic rate for a different, stable spatial observation. The argument below reuses that classifier, not a claimed monotonicity between the old and new channels.

The original-drift-preserving ODP source `9edd85a43b8cd33bbb186cfeefc1c6de509875ac` and the zero-birth ZDH source `5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78` were also read completely. Their actual history has the original profile martingale resource in addition to the bounded exponential-feature source. That stronger resource is used here; a generic bounded-submartingale source alone does not imply the result below.

For clarity first state the estimates with an exact original profile martingale. Under one actual original predictable increment-even stable-comparable law, on a fixed bounded horizon H, retain an initial bit I and write

    M_t=W(t,X_t,V_t),       M is a true square-integrable martingale,
    d=E|clip_[0,1] M_H-I|<=C_H alpha,
    ||dist(M_H,[0,1])||_2<=C_H alpha.                    (N1)

The profile is globally continuous and has the same-time sharp spatial modulus

    |clip W(t,x,v)-clip W(t,y,v)|
                      <=exp(C_0 alpha)|x-y|^(alpha/(1+sigma)). (N2)

The original velocity bound and initial anchor support give

    int_0^H P(|V_t|>R)dt<=C_H R^(-sigma),
    int_0^H E|V_t|^beta dt<=C_(H,beta),  0<beta<sigma. (N3)

All constants are structural on the declared horizon. At the actual ODP classical stage, W has a uniformly small residual drift before the true source-box exit. Subtracting that drift gives M and changes N1 and the capped source error by an explicit o_j(1) at each fixed alpha,h and finite amplitude. The original literal exit/overshoot estimates are retained. The prescribed limit is j first; no identity for an unconstructed rough limiting generator is required. The formulas below are consequently stated for the clean N1-N3 resources, with those vanishing fixed-parameter errors understood in the actual-stage application.

## N2. The inherited receiver classifier works for another observation

PST's row-canceling weighted source uses the full original jump density. For R>=1 it has forward intensity at most `C R^(-sigma)`, and its cap at one has total sampled mass at most two. Its actual optional-postvalue argument proves

    int_0^T E[1_G |q_R(t,X_t)-I|]dt<=C alpha R^sigma,
    int_0^T P(G^c)dt<=C R^(-sigma),                    (N4)

where G is the intersection of `|V_t|<=R` with the predictable unsaturated source flag, and

    q_R(t,x)=average_(v in B_R) clip W(t,x,v).

The predictor inherits N2 for every R. The bad velocity and cap flags in N4 are discarded BEFORE dividing by the classification threshold. The original process keeps all jumps; this cap changes source sampling only.

For `0<eta<=1/16`, its near-zero and near-one sets have spatial separation

    rho_eta>=c exp(-C_1 eta/alpha).                    (N5)

Choose the nearer-set Borel classifier D_(R,eta)(t,y) as in PST. It is correct whenever G holds, `|q_R(t,X_t)-I|<=eta`, and the observed y is within rho_eta/3 of X_t. This geometric statement is independent of the law of the new observation noise.

## N3. The actual Palm observer and its finite measure

Let sigma=2a with a in (0,1); a denotes the stable CLOCK index, while alpha remains the native profile exponent. Use the same actual Gaussian-tilt marking and Stein bridges as the preceding current notes. The clock is Poisson with deterministic intensity

    dt nu(dq),  nu(dq)=c_nu q^(-1-a)dq.

Its insertion at (t,q) leaves the actual incoming history unchanged. Future clock marks retain their original independence of that incoming past. These are the exact Palm facts used and audited in `challenge_actual_clock_band_fisher_under_segregation.md`, blob `1b70c4423dee1a631c938fa7a1dbc771107a183f`.

Fix h in (0,1/4), r in [h,2h], and a spatial Student kernel K_(ell_h) with

    ell_h=h^(1+1/sigma).

Choose its tail exponent greater than d+beta for one fixed `0<beta<min(1,sigma)`. The width is FIXED throughout this band. At fraction s of the current mark, observe

    Y=X_(t-)+r[V_(t-)+W_(q,s)]+N_student+N_G,

    Cov(N_G)=2c{q(1-s)r^2
                     +int_(0,r](r-u)^2 dS_(t+u)} I,    (N6)

where c>0 is the Gaussian amplitude and both observation noises are independent and unrevealed after conditioning on the actual clock. The actual innovation W has a bounded Gaussian-tilt law at variance comparable to q s. The observation is the same one used by the spatial characteristic current, with its true current remainder and future clock. It is not the old stable spatial channel of PST.

Define the band/current weight

    omega_(r,h)(q,s)=log(1+q s r^2/ell_h^2)/s.           (N7)

Every expected band integral below means `int_h^(2h)dr E sum_(t_j<=T) int_0^1 omega ds`, with the actual conditional-clock observed risk or actual history test inserted. This measure has total mass C T, independent of h. Indeed setting

    r=h z,  q=w h^(1/a)/z^2

turns it into

    c_nu z^sigma dz dt w^(-1-a)dw [log(1+ws)/s]ds,
    1<=z<=2.                                          (N8)

The w,s measure is finite. Inserting `w^(beta/2)` remains integrable because beta<2a=sigma; the small-s integral then has exponent a-beta/2-1>-1. This explicitly includes both current-fraction endpoints and all clock sizes.

## N4. A same-observer displacement moment

Under the expected measure N8,

    integral |Y-X_(t-)|^beta
       <=C [h^beta+(1+c^(beta/2))h^(beta(1+1/sigma))].  (N9)

For the ballistic term use r<=2h and N3; the incoming law is the original one before the Palm insertion. The actual innovation obeys `E|W_(q,s)|^beta<=C(qs)^(beta/2)`, and N8 has the needed w moment. The current remaining Gaussian has the same bound, with `(1-s)^(beta/2)` in place of s's power. The future Gaussian's heat variance is a positive a-stable integral with scale `r^(2+1/a)`, so its beta/2 moment is `C r^(beta(1+1/sigma))`. This follows directly from the stable Laplace exponent and beta/2<a. The Student moment has its declared scale ell_h^beta. Subadditivity for beta<1 proves N9.

The only amplitude dependence in this estimate is the displayed c^(beta/2). There is no positive moment of the whole untruncated clock S_T. The same proof, without current insertion, bounds the physical trace observation's displacement by the same expression under dt.

## N5. Quantitative immutable-tag risk under the current carrier

Let S=log(1/h), choose

    eta=min(1/16,alpha S/K),
    R^sigma comparable to (alpha+1/S)^(-1/2),            (N10)

enlarging R to its fixed initial threshold. Choose the structural K sufficiently large that N5 implies `rho_eta>=c h^(1/2)` in BOTH the unsaturated and saturated regimes of eta. For sufficiently large structural S and sufficiently small alpha this is immediate from `C_1/K<=1/2`; the remaining bounded parameter range is absorbed into the constant.

Apply the classifier of N2 under the Palm measure N8. Its good-set receiving error and its two bad flags depend only on the original incoming history. Since the clock/lag weight in N8 is deterministic after rescaling and has finite total mass, their contributions are exactly the original dt bounds N4 times a fixed constant. Thus

    band integral P(D_(R,eta)(t,Y)!=I)
       <=C[alpha R^sigma/eta+R^(-sigma)]
             +C rho_eta^(-beta) integral |Y-X_(t-)|^beta

       <=C [S^(-1/2)+sqrt(alpha)+h^(beta/2)
                     +(1+c^(beta/2))h^(beta(1/2+1/sigma))]. (N11)

No inverse probability of a current mark, output set, or rare color appears. The predictable cap flag is evaluated BEFORE the inserted current mark, exactly as required for the unchanged Palm incoming law.

Conditional Bayes risk is bounded by the error of this deterministic classifier. Therefore N11 bounds the expected logarithmically weighted band risk of the immutable bit under the EXACT conditional-clock observer N6. It also bounds the unweighted physical-time risk at r=h or 2h, by the last sentence of N4 and the original dt version of N4.

The all-S form uses the SATURATED threshold in N10; it does not import monotonicity between different r forecasts or between this observer and PST's stable spatial channel. The leading reciprocal-square-root logarithmic rate is inherited from the same capped receiver/velocity-tail balance.

## N6. Direct coherent-feature upper risk, without a constant theta loss

Use the actual ZDH features

    g_i=exp[-(theta/alpha)F_i],
    F_i=i+(1-2i)W+G_i+E,
    F_i>=0, G_i>=-c_0 alpha, E>=0,
    g_0+g_1<=1+exp[-theta s_alpha/alpha].              (N12)

For sufficiently small alpha, at EVERY actual state and for either immutable bit I,

    g_(1-I)<=4|W-I|+exp[-theta/(2alpha)].              (N13)

Indeed on |W-I|<=1/4 the wrong feature's height is at least `3/4-c_0 alpha>=1/2`. On its complement use g_(1-I)<=1<=4|W-I|. This retains the genuine original raw profile rather than replacing it by a posterior.

At the current fraction let

    H_i^r=E[sqrt(g_i(t+r))|current operational past,complete clock],
    n_i=(actual current law weighted by (H_i^r)^2) observed by N6,
    E_c=int n_0 n_1/(n_0+n_1).

For the same deterministic classifier D, positivity, conditional Jensen and the homogeneous risk's decision formula give

    E_c<=sum_i int n_i 1_(D!=i)
       <=E[(g_0(t+r)+g_1(t+r))1_(D!=I)+g_(1-I)(t+r)]. (N14)

The additional observation noise is independent of future physical randomness conditional on the operational past and complete clock, so the Jensen step is legitimate in that declared disintegration. The right side is then averaged over the actual clock. No source inequality conditional on the complete clock is used.

The first term in N14 is bounded by twice the classifier error N11. The second can be paid by an actual DELAYED original-profile clock, as follows. This avoids an O(theta) own-feature deficit: a correct classifier pays only the WRONG feature, not the amount by which the own feature is below one.

## N7. The delayed original-profile postvalue identity

For fixed r,h let

    kappa=r^2/ell_h^2,
    A_(r,h)=sum_(t_j<=T) F(kappa q_j),
    F(x)=int_0^1 log(1+xs)ds/s.

Its Poisson mean and variance obey

    m_(r,h)=E A_(r,h)<=C T/h,
    v_(r,h)=Var A_(r,h)<=C T/h.                        (N15)

Both integrals are finite, because F(x)=O(x) near zero and O(log^2 x) at infinity. The delayed source places the SAME weight at t_j+r. It is adapted in the honest original marked-past filtration: the current q mark is already known at that later time. Its total mass through H=T+2h is exactly A_(r,h).

The original profile martingale and the optional postvalue identity therefore give

    E sum_(t_j<=T) F(kappa q_j)|M_(t_j+r)-I|
                       <=E[|M_H-I| A_(r,h)].             (N16)

To verify N16, first select finitely many actual marks. At each delayed stopping time use the F_(t_j+r)-measurable sign of M_(t_j+r)-I and conditional expectation of M_H. Sum, take absolute values, and then pass by the L2 bounds. The underlying law and its coherent martingales are never replaced by a truncated process.

Write `chi=|clip M_H-I|`, `d=E chi`, and `D=dist(M_H,[0,1])`. Since I is a bit, `|M_H-I|=chi+D`. No independence between chi and the clock is needed: covariance Cauchy-Schwarz and N1 imply

    E chi A<=d m+sqrt(d v),
    E D A<=||D||_2 sqrt(m^2+v).

Combining with N15 yields

    E sum F(kappa q_j)|M_(t_j+r)-I|
                  <=C_H[alpha T/h+sqrt(alpha T/h)].      (N17)

Consequently N13 gives, after integrating r over [h,2h],

    band integral g_(1-I)(t_j+r)
       <=C_H[alpha T+sqrt(alpha T h)
                           +T exp(-theta/(2alpha))].     (N18)

This estimate uses the original martingale and its bounded terminal clipping/overshoot, not merely a total source bound for g. It is thus consistent with the raw-clock counterexample in `challenge_logarithmic_clock_weighted_feature_freezing.md`, blob `7550048d9589a9076fed0208ce08f53d25b799b0`.

At a fixed classical stage with a small W drift, the delayed identity has its literal drift error. For each fixed alpha,h and finite amplitude it tends to zero in j by the ODP drift equality and true-exit estimates. This is the same j-first order as the original classifier. A frozen source-box feature is compared to the correspondingly stopped original martingale; the current-time exited flag in the classifier is paid separately by its true exit probability under the predictable Palm prior.

## N8. Final quantitative bound and amplitude dependence

Let the coherent-feature history risk be

    R_h(c)=int_h^(2h)dr E sum_(t_j<=T) int_0^1
                           omega_(r,h)(q_j,s) E_c(j,s,r)ds.

Equations N11, N14 and N18 prove, after the declared classical limit,

    R_h(c)<=C_H [S^(-1/2)+sqrt(alpha)+exp(-theta/(2alpha))
                   +h^(beta/2)
                   +(1+c^(beta/2))h^(beta(1/2+1/sigma))]. (N19)

The smaller alpha and sqrt(alpha h) terms have been absorbed into sqrt(alpha). The leading constant is uniform in the positive Gaussian amplitude c; its growing dependence is displayed separately. It is also uniform in theta except for the explicitly written wrong-feature exponential and the pre-existing fixed-stage construction/limiting order. The structural row bounds, original-profile fidelity and classifier estimates do not depend on which posterior selected that drift-preserving row.

The same physical-trace feature risk at r=h or 2h has the corresponding bound under dt. There one can use the original profile at t+r directly: its expectation is O(alpha), and no delayed Poisson clock is needed. No physical source estimate is transferred to a du carrier in this argument.

Since E_2<=E_c/4, N19 bounds the exact surviving across-history term C11-C12 in the coherent-feature ledger, with its displayed factor C/c_obs. It can be used simultaneously at any FINITE declared list of Gaussian amplitudes. For example, if the largest amplitude is c_max, choosing h sufficiently small that `c_max^(beta/2) h^(beta(1/2+1/sigma))` is small retains the leading logarithmic rate. This is a finite-list statement, not an interchange of an infinite amplitude sum with a native limit.

The source-only freezing theorem remains useful for other bounded perspectives and source laws. For this upper native Brier risk, N14-N18 use the stronger original-profile resource and avoid paying its square-root-in-h replacement error altogether.

## N9. What the rate does and does not resolve

The qualitative current-band risk convergence underlying `1b70c4423dee1a631c938fa7a1dbc771107a183f` now has the explicit ordered bound

    limsup_(alpha->0) R_h(c)
                 <=C_H[(log(1/h))^(-1/2)
                         +(1+c^(beta/2))h^(beta/2)],

with the sharper amplitude exponent retained in N19. All native/classical limits and true exits precede any shrinking h or growing amplitude list.

This is still a logarithmic rate. Multiplying it by h^(-gamma), gamma>0, is not paid; summing it over all ordinary dyadic h bands also diverges. The improved source-only error of 755004 is summable and tolerates a limited extra power, but the classifier term N19 does not acquire that power. A positive communication face, a valid amplitude-integrated cancellation, or another signed use of the history term remains necessary. The unrestricted target is not resolved by N19 alone.
