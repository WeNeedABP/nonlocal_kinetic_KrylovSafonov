# Nested native caps and the moving Shannon entropy of true receivers

18 November 2026. Claim NST29 v2. An auxiliary stopped-law entropy rectangle for the sharp classical family. It preserves both time faces and retains the covariance loss; the target is unresolved.

## 1. One comparison row for an interval of amplitudes

Use the actual classical comparison, deterministic barrier, growing kinetic box, compact original conditional anchors, and one-sided continuous selector of SBR28. Fix the auxiliary rates `0<q_lo<lambda<=Lambda<q_hi<infinity` independently of the failure parameter alpha. Fix `0<r_0<1/4`. In SBR11 choose its single cutoff chi equal to 1 on `(-infinity,r_0]` and 0 on `[1/3,infinity)`. The fields `g_0=W_j+B_j`, `g_1=1-W_j+B_j`, inherited barrier and native row are now independent of every cap `r<=r_0`. The two masks are disjoint because `g_0+g_1>=1`. Retain the true exit and the same continued underlying phase for all r.

For every `0<r<=r_0`, `(r-g_i)_+` is on its own selector plateau whenever positive. SBR13–15, including the already paid one-sided smoothing error and the nonnegative receiving hinge remainder, therefore prove bounded submartingality of the true stopped coordinate for this *one* law. After its box exit its value is zero. These conclusions hold simultaneously on every declared finite family of caps. For the smooth version of WMT28 use the same `psi_zeta` at every r, `zeta=alpha^2`, and

    U_(i,r)=psi_zeta(r-g_i)/r.

This is in [0,1], vanishes on the true box exterior, and has the same positive support as the ordinary hinge. It is nondecreasing in r pathwise, also after the stop. Indeed on the active branch its r-derivative times r squared is `r psi'(r-g_i)-psi(r-g_i)>=0`, using convexity, `psi(0)=0` and `g_i>=0`. WMT3 proves the submartingale property for each smooth cap with its actual compensator. Structural constants may depend on these fixed rates and the strip.

The anchor bound SBR17 gives, conditional on the original color I=i,

    E_i[1-U_(i,r)(0)] <= (C_H alpha+o_j(1)+zeta)/r.     (1)

At the *fixed* cap r_0 one additionally recovers the raw-bit input for this very law. On an unexited branch, with `f_j=clip_[0,1] W_j`,

    |f_j-i| <= min(1,g_i)
             <= (1/r_0) min(r_0,g_i)
             = 1-(r_0-g_i)_+/r_0.

The first inequality uses SBR's global range barrier, including when W_j lies outside [0,1]. At or after an individual true box exit the right side interpreted as one minus the stopped normalized hinge is one, dominating any continuation of f_j in [0,1]. Use the positive-part hinge at r_0 and optional sampling to obtain

    sup_(t<=H) E_i|f_j(t,Z_t)-i| <= [C_H alpha + o_j(1)]/r_0. (2)

The conditional probability of any individual true box exit by H is at most the same bound, but need not converge to zero at fixed alpha from this estimate alone. The actual bounded upper row, compact anchors and the growing box additionally make its exit probability tend to zero with j at fixed alpha by the maximal inequality in §3. The raw same-time classical modulus is inherited inside the approximation box and is independent of the auxiliary row. Thus the hypotheses of KPF28 §§1–3 for the raw classifier hold directly on this particular row. No estimate of the auxiliary generator of the barrier, raw absolute transport, reciprocal density, or unverified old-law fidelity is used.

## 2. True first exits and retained compact mass

Fix odd `k=2q-1` with q>=2 and a fixed `eta in (0,1/4)`. Take k independent complete copies only conditional on the same original I. Let `F_(i,r)` be WMT's smooth multiaffine strict majority of their U_(i,r). This is nondecreasing in r on each realized original conditional path. Let `tau_r` be its true first crossing of deficit eta for the original correct color, including violating initial points; observe the actual receiving phase and retain it in the exit measure. For the law still alive after this crossing the original subprobability is used without renormalization. Conditional independence at time zero, the majority union bound, and the nonnegative supermartingale `1-F_(i,r)` give

    Pr_i(tau_r<=H) <= eta^(-1) binom(k,q)
                 [(C_H alpha+o_j(1)+alpha^2)/r]^q.          (3)

One may use the maximal inequality for the deficit in (3). No non-creeping or classification of jump size is needed to count the entire true receipt. The actual stopping rule and all true marks remain in the phase law.

For every predeclared range in which the right side of (3) is at most a fixed small number (say 1/4 for each conditional color at the original fixed priors), all post-removal color submeasures have masses bounded below structurally. By a uniform positive phase moment on [0,H] each has a fixed positive mass on one common compact ball. The same is true of every intermediate submeasure in a deterministic-time finite removal secant, since it contains the post-removal measure and has total mass at most one.

## 3. A full stable Shannon test at true receiving phases

Use the unchanged independent block convolution `K_h^{tensor k}` of FRA/SKR28 with the fixed auxiliary lower amplitude q_lo, `0<h<=1`; in the formulas replacing lambda by this lower bound is solely a choice of smoother for the new SBR law. All constants may depend on the fixed rates and k. Write `S_h=diag(h^(1+1/sigma),h^(1/sigma))` in one block. The autonomous second-family kernel in SKR28 satisfies

    K_(2,h)(y) >= c h^(-Q_d) (1+|S_h^(-1)y|)^(-M),
    Q_d=d(1+2/sigma),       M=2(d+sigma).

This follows immediately from its cited lower profile, since `inf_(a in [0,1]) |x-av|<=|x|` and the profile is bounded below by a constant times `(1+|(x,v)|)^(-M)`. The reflected sign does not affect this bound. The additional first family, when present, has a uniformly positive probability of lying in a fixed compact ball *in the scaled variables* (the stable moment bound in KPF28). Restrict its convolution to that ball to obtain the same bound for K_h. Its matching density ceiling is `C h^(-Q_d)`.

For any one of the full, post-exit-surviving or intermediate secant subpopulations in §2 let P_0,P_1 be its actual output subdensities. The positive compact mass and product estimates imply for each color and every y

    0<=beta_i(t,h,y):=log[(P_0+P_1)/P_i]
       <= C_k [1+|log h|+log(1+|y|)].                       (4)

Indeed on that compact set all block factors in the density lower bound have `1+|S_h^(-1)(y_j-z_j)|<=C h^(-1-1/sigma)(1+|y|)`; the density ceiling from all k blocks cancels the common prefactor h^(-k Q_d). Constants are uniform over the actual retained submeasures, time, h, every finite secant fraction, and the declared cap range.

The original path has a moment of its supremum for each `0<beta<min(1,sigma)`. To check this, split each block's full even jumps at R/4. The probability before H that the maximum velocity displacement exceeds R is at most `C_k q_hi H R^(-sigma)` by the count of large jumps plus the conditional squared maximal inequality for the centered smaller jumps. The bound works at large R as well as small, because all radial annular drifts vanish by evenness. The product velocity and the time integral defining the position therefore have uniformly bounded beta moments of their suprema, since the initial anchors are compact. This proves the claimed physical moment and the growing-box assertion in §1. The K_h observation noise has a uniformly bounded beta moment for h<=1, by stable scaling in each block.

Let A be any subevent of the true first receipt, of probability m; let `Y=Z_tau+N_h` sample its actual receiving phase with that declared stable observation. The floor may depend measurably on time and the fixed analysis horizon; the conditional noise is the prescribed independent observation. From (4) and conditional Jensen on A,

    E_prob[1_A beta_I(tau,h,Y)]
       <= C_k {m[1+log(1/m)] + E_prob[1_A |log h|]}.       (5)

In fact `E[1_A log(1+|Y|)] <= m beta^(-1) log(C_k/m)` by the preceding moments. This is valid for the actual moving observation gradient without constructing any future martingale; it is a direct receiving-bound estimate for the Shannon gradient only. It includes true jumps, continuous receivers, overshoots and time atoms. At a time atom use the exact finite entropy decrement via the integral of the secant gradients, each satisfying (4). Formula (5) concerns the loss measure with actual K_h blur at the receiving time, and does not move the killing to a different time, velocity or posterior.

For constant h down to `exp(-sigma Z)`, (5) costs at most `C_k m(1+Z+log(1/m))`. For an h-independent event and population, integrating (5) in ordinary dh over `(0,1]` costs only `C_k m(1+log(1/m))`, since `int_0^1 |log h|dh=1`. More explicitly, let the same actual receipt A and stopping time tau be independent of a deterministic horizon parameter T integrated against Lebesgue measure. Put h=T-tau and restrict to 0<h<=1. With uniformly retained compact masses, for any 0<=gamma_e<1 the integral in dT of the receipt in (5) weighted by h^(-gamma_e) is at most C_(k,gamma_e) m[1+log(1/m)]. Apply (4) first conditional on the actual receiving path. The integrated kernel factor is bounded by int_0^1 u^(-gamma_e)(1+|log u|)du, and the conditional observation-noise log moment is uniformly finite. Jensen bounds the remaining event-weighted path log moment as before. This is a statement about Lebesgue integration of T after the true receipt, including a possible time atom at tau. No analogous claim for an integrand `dh/h`, a nonintegrable time-edge weight or a general singular horizon/exit-time measure is implicit.

## 4. A scale-dependent killed BRC rectangle with the correct jump sign

For specificity choose `gamma=1/2`, `b=1/10`. Write `h=exp(-sigma z)`. On each finite declared strip `z_0<=z<=Z`, where z_0 is a sufficiently large fixed integer, `Z>=z_0+1`, `alpha Z<=c_f` for a sufficiently small fixed c_f, put

    r(h)=b alpha floor(z).

Use at each h the subprobabilities of the original colors still alive after `tau_(r(h))`, and write E^a(t,h) and B^a(t,h) for their unnormalized Shannon entropy and Brier overlap. Take j to infinity first at fixed alpha on this finite family of bands and floors. In particular the approximation and true growing-box errors can be multiplied by any constants finite at that alpha before its limit.

At any h strictly inside one band the usual stopped forward equation is

    (transport and time) mu_i^a = physical jump adjoint on pre-exit senders
                               - true receiving measure nu_i.

This follows from Dynkin's formula stopped *with* its actual terminal phase, subtracting that terminal mass afterwards. A killed jump still contributes its real receiving point to the unrestricted pre-exit jump generator and to the subtracted receiving measure. At deterministic time atoms the latter is the actual removed submeasure. The compact-mass and moment bounds in §3 justify the same fixed-floor localization as in BRC28, with its cutoff test and a finite additional receiving term. The first-variation estimates of BRC28 §§1–4 use only positive finite color measures and bounded even row labels; they apply to these surviving original-color subprobabilities with the same SBR jump coefficients. The kinetic convolution commutator is linear and carries the inhomogeneous term to `-K_h*nu_i`.

Consequently on this band BRC15 gives, in time-measure form,

    d_t E^a >= partial_h E^a dt - C k B^a dt/h - dD^h,       (6)

where D^h is the full Shannon debit of the actual true exit measure, as in (5). At a band boundary, as h increases its cap decreases, hence the surviving submeasure can only decrease. Shannon entropy is coordinatewise nondecreasing since its gradient is (4). Therefore the jump of E^a as a function of h is nonpositive. Ignoring such jumps on the right side of (6) only strengthens the inequality. Equivalently apply (6) on the finitely many open bands and sum their face terms with the nonpositive jumps in the favorable direction. This justifies the full h derivative distributionally, with one-sided endpoint conventions. No h-dependent loss of mass is charged as a favorable physical motion.

Equations (3) and (5) give, uniformly in t through the actual whole-horizon receipt,

    D^h([0,H]) <= C_k z^(1-q),                          (7)

for `z>=z_0` after the stated fixed-alpha classical errors. The log z term is dominated by z. Initial removals may instead be incorporated once in the initial subprobability; they must not then be charged again as a physical time atom. Across the h rectangle the physical source cost is bounded by

    int_(exp(-sigma Z))^(exp(-sigma z0)) D^h([0,H]) dh
        <= C_k exp(-sigma z_0) z_0^(1-q).                (8)

These bounds count every marked and continuous receipt. B^a is no larger than the full original Brier on this same law because `P_0 P_1/(P_0+P_1)` is coordinatewise increasing. Thus KPF's original-bit width estimates are still available by (2).

At each `z>=z_0`, the surviving correct majority is strictly positive. Both colors cannot have positive retained mass from good source/noise pairs at the same observed point when every block's physical kinetic displacement is at most `exp(-gamma z)`. Indeed their two majority supports intersect in a block; there the two true, unexited raw W values differ by more than `1-2r(h)`. The classical sharp same-time modulus bounds their difference by `(1+C alpha)(C exp(-gamma z))^alpha+2e_j`, which is strictly less than `1-2b alpha floor(z)` for large structural z_0 and small c_f because `gamma>2b`. The finitely many fixed-alpha errors are paid before passing to alpha. At an individual box exit its endpoint feature is zero, so the intersecting block is unexited for both colors. A measurable decoder can use the closer of the two separated supports, or take closures with a slightly smaller separation margin.

The genuine blockwise stable noise exceeds that good radius with probability at most `C_k exp[-beta(1-gamma)z]`, using its kinetic beta moment at scale `R=exp(-z)`. The restriction to surviving sources leaves the independent observation law unchanged. Classification error bounds Brier risk. Binary entropy at fixed total mass at most one is bounded by `C e log(e_const/e)` for total classification error e. Hence for a structural c>0

    B^a(t,h) <= C_k exp(-c z),
    E^a(t,h) <= C_k (1+z) exp(-c z).                    (9)

This is an honest-support estimate for the genuinely thinned experiment, with its actual first-exit debit (7). No exponential fine bound is claimed for the unthinned original populations.

## 5. Remaining obligation

For `h_0=exp(-sigma Z)<h_1=exp(-sigma z_0)`, integrating (6) gives the BRC rectangle with the two true time faces, the covariant loss `C k int B^a dt dh/h`, and the additional source (8). Equation (9) bounds the fine part of the h-weighted Brier integral exponentially, and (8) prices the full moving Shannon debit. To close the target one must still show that the combined covariance loss and signed time-face difference leave a positive coarse-to-fine gap. The honest exponent c and the constant Ck in (6) have no proved favorable comparison. Sending z_0 large changes the actual coarse entropy as well; no absolute coarse lower bound uniform in z_0 is asserted. Multiplication of (7) by a nonintegrable inverse-time weight would require a different estimate. These statements cover fixed auxiliary ellipticity rates only.

Source versions used at load-bearing steps:
- SBR28 v1 `9cebeda3f0951d201b2f6ed53ee7a56c8be97306`, audit `84a55a28180ad3febf1032cba2d0e2d95837fa20`.
- WMT28 v1 `d53fb1fad0f5fce5ca4c6171c3bc80e47e921df7`, audit `bb996fc12a2693d11c46e8b5879490d685a61e4a`.
- SKR28 v2 `d6d1362764f835a282ded962c6af64925e17fe31`, audit `56258fd69c709bc7d1b853f78785479807c8a7a4`, for its specifically matched auxiliary kernel.
- KPF28 v1 `ce168742b3c4957b4f800b1abd6619c019708412`, audit `0795c9b3383021289d75097845959613c78fe5ef`, for the product formulation, sharp modulus and stable-noise estimates.
- BRC28 v1 `ea7e5c9007b96aa5216c747a94e20e286222abe1`, audit `91800df81c7a70cc0e01a22c98bc671728cacfcf`, for the pointwise-in-time paired entropy current and linear kinetic commutator.
