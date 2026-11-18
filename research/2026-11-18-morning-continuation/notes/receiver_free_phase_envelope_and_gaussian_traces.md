# A uniform free-phase reference density and adjustable Gaussian receiving exponents

18 November 2026. GTR29 v1. The construction starts with a coarse-scale envelope for every original bounded-rate stopped path, then applies it to the OTR29 order-statistic experiment. The original color prior and the full physical receiving population are retained. The Gaussian observer has a declared scale-dependent probability of an additional broad displacement. Its derivative and all the true receiving traces are estimated at fine scales.

## 1. An integrable reference in the free phase

Let σ∈(0,2) and take a fixed strip [0,H], H>0, with compact starting phase. The existing càdlàg velocity law has increment-even predictable compensator q_s(w)|w|^(-d-σ)dw ds, 0<q_s<=Q, no continuous martingale and zero symmetric-truncation drift. Its filtration may contain additional history. In the free phase Z_s=(X_s-sV_s,V_s) the mark map is L_s w=(-s w,w). There is a positive probability density R on this 2d-dimensional space such that

    R*R <= C R,                R(y+u) <= exp(C|u|) R(y),
    P(Z_tau in B_D(y)) <= C_D R(y)                                    (1)

uniformly for every fixed D>0 and every stopping time tau<=H. Constants depend on d, σ, Q, H, the starting compact and, as indicated, D. The estimate is also conditional on an initial history in that compact. The density R has a moment of each order 0<beta<min(1,σ). This is an ordinary unit-scale concentration bound. A density for the raw endpoint has not been assumed.

Write Z_s=Z_0+M_s+B_s, where M is the compensated sum of true small free increments L_s w at |w|<=1, and B is the sum of the true exterior free marks. Let ν(dw)=|w|^(-d-σ)dw, a=Q H ν(|w|>1); let η be the distribution of L_s w when s is uniform on [0,H] and w has the normalized exterior measure, independently. For |ξ|<=1 put

    E_ξ(s)=exp(ξ.M_s - int_0^s int_(|w|<=1)
                  [exp(ξ.L_u w)-1-ξ.L_u w] q_u(w)ν(dw)du).

This positive local martingale follows by the exponential jump formula. Its compensator in the exponent is bounded uniformly in ξ. It is a true martingale. Indeed E_ξ^2 <= exp(C) E_(2ξ) because the difference of compensated exponents is the integral of (exp(ξ.L_u w)-1)^2 against qνdu. The deterministic bound holds at every localizing stop, and the nonnegative local martingale E_(2ξ) has mean at most one. Uniform square integrability of stopped E_ξ proves the assertion.

Under the probability tilted by E_ξ(H), a true exterior mark still has its original compensator. The compensated integral of any bounded predictable exterior test, localized at finite count, has zero covariation with E_ξ. Their jumps have disjoint supports and neither martingale has a continuous part. The product rule and Bayes' formula preserve the local martingale property of that integral under the tilt. This proves the compensator assertion without an independent splitting of the physical row.

Under every such tilt and for every nonnegative measurable f,

    E_tilt f(B_tau) <= sum_(n>=0) a^n/n! int f(b) eta^(star n)(db).    (2)

The exterior records before or at tau form one of the chronological subtuples of all exterior records on [0,H], including the empty tuple. Bound f(B_tau) by the sum of the nonnegative f of the sums of every such subtuple. For the expected n-tuple sum apply the exterior compensator bound Q starting with its last mark, then iterate with the resulting deterministic future integrals. The f of the sum is symmetric in the n full time-mark pairs. Its chronological product integral is 1/n! of the integral on the time cube. This proves (2), including for a stopping time selected by the original path.

Partition the possible Z_0+M_tau by translates of a lattice unit cube indexed by j. Take ξ=j/|j| for nonzero j, and zero otherwise. On that cube ξ.M_tau>=|j|-C by the compact initial bound. At the stop, exp(ξ.M_tau)<=exp(C) E_ξ(tau); use conditional expectation of E_ξ(H) to pass to the tilted law. If Z_tau belongs to B_D(y), its exterior sum must belong to B_(D+C)(y-j). Thus the probability is at most the right-hand measure in (2) integrated against

    C sum_j exp(-|j|) 1_(|y-j-b|<=D+C) <= C_D exp(-c|y-b|).

This treatment retains the dependence between the true small remainder and the exterior records.

Choose the normalized rho(y)=c_L(1+|y|^2)^(-L/2) with L>2d+2 and weights c_n=c_0(1+n)^(-4) normalized to sum to one. Put

    R = rho * sum_(n>=0) c_n eta^(star n).                             (3)

The weights a^n/n! in (2) are at most C c_n and the exponential kernel is at most C rho, proving the ball bound. The bounded logarithmic gradient of rho gives the translation comparison in (1) after convolution. Splitting the rho*rho integral according as |x|>=|y|/2 or |y-x|>=|y|/2 gives rho*rho<=C rho. Splitting the discrete convolution according as j>=n/2 or n-j>=n/2 gives (c*c)_n<=C c_n. Hence R*R<=C R. Finally η has the stated beta moments and the number distribution has finite first moment. Subadditivity of the beta power proves the moment assertion.

## 2. An observer with a rare broad displacement

Use the unchanged OTR29 conditional paths, independent thresholds, caps r=b_* alpha floor(z), and order-statistic removal. Its one-block good status has a uniform positive mass on a fixed compact at every time and declared fine scale. Use a centered positive definite Gaussian G_(s,h) in the free chart, with z=-log(h)/σ. Assume uniformly on the fixed physical strip

    ||Gamma_(s,h)||<=C,        (det Gamma_(s,h))^(-1/2)<=C exp(C_0 z).  (4)

For the fine face require its physical-time marginal velocity and position standard deviations to be respectively O(exp(-z)) and O(exp(-(1+σ)z)). These are conditions on the chosen observer. Cross-block observations are independent; correlations of position and velocity within one block do not change the two Gaussian marginal tails.

Define K_(s,h,epsilon)=G_(s,h)*[(1-epsilon)delta_0+epsilon R] for 0<epsilon<=1. Let p be the one-block observed subdensity of the ordinary conditional phase or either of its good and failed submeasures. The good density of color i is denoted by g_i. Uniformly everywhere,

    p(y) <= C exp(C_0 z) R(y),       g_i(y) >= c epsilon R(y).          (5)

An ordinary phase Z_s plus the core Gaussian N has P(Z_s+N in B_D(y))<=C_D R(y). Integrate (1) using the log-translation bound and the uniform Gaussian exponential moment from (4). For its pointwise density observe that the ellipsoid y+Gamma^(1/2)B_1 belongs to a ball of fixed radius. For every source position at least half of this standardized unit ball points toward that source in the Gaussian inner product. On that half its Gaussian density is at least exp(-1/2) times its density at y. Integration proves p_core(y)<=C(det Gamma)^(-1/2)R(y). Convolving with R and using (1) proves the broad upper bound. The ordinary good submeasure plus the core Gaussian has a uniform positive mass in one fixed compact by its compact mass and (4). The broad term, translation comparison and positive compact mass give the lower bound in (5). These comparisons apply at all possible observation points, including a very far actual receiver.

Fix any A>0 and set epsilon(z)=exp(-Az). At sufficiently fine scales the mistake probability of a true good block under the OTR29 separated-source decoder is at most C exp(-Az). The broad displacement costs at most epsilon. The probability of a core Gaussian standardized deviation exp(cz) is at most C exp[-c' exp(cz)]. Thus for every fixed 0<theta<1,

    int g_i^(1-theta) g_(1-i)^theta <= C exp[-A min(theta,1-theta) z].  (6)

The starting scale here can depend on A. Take the classical approximation in j at fixed alpha, k and each declared finite band family, as in NST29. The new noise in this paragraph is a choice of observation only.

## 3. True full Euler receipts and the moving observation

Write floor(k/2)+1<=t_*<=k for the required number of good coordinates, q=k-t_*+1, l=t_*-floor(k/2), n=max(0,2t_*-k-1). Formula (2) of OTR29 gives the exact surviving densities P_i under the original color priors and the new observer. At each positive-time true q-th receipt there is a unique terminal slot b. The statuses of the other k-1 slots have their original unnormalized conditional product law. In the denominator P_i use the admissible pattern with the same other statuses and b required good. Apply the OTR29 same-posterior proof at any 0<theta<1. The b density ratio is at most C exp[(A+C_0)z] from (5) even at its true receiving point. The full true one-block failure measure has total mass at most one. At least n ordinary coordinates contribute (6). The complete positive-time pairing of the actual receiving population against (P_(1-i)/P_i)^theta is therefore at most

    k C_theta^k exp{-[A min(theta,1-theta)n-theta(A+C_0)]z}.           (7)

The time-zero thinning belongs to the initial subprobability. Estimate (7) covers the entire positive-time true debit at fixed h, with every original mark, overshoot, and continuous receipt. If the covariance in (4) varies with physical time while h is fixed, all bounds are uniform at that time. The receiving measure need not have a time density.

The Brier and Shannon gradients are bounded by a constant times the odds to the one-half power. For 0<p<1 the full Euler derivative of R_p=(P_0+P_1)(u_0 u_1)^p in its original i channel, with x=P_(1-i)/P_i, is

    (x/(1+x)^2)^p(1-p+px) <= 2[x^p+x^(1-p)].                          (8)

Apply (7) at theta=p and theta=1-p. This bounds the moving true receipt for every fixed 0<p<1 and the Brier estimate covers p=1. The separated-source decoder gives a Brier fine face at most binom(t_*,l)(C exp(-Az))^l. Jensen on the total mass at most one bounds the R_p fine face by this Brier face to the p power. The Shannon face follows from OTR29 (5).

There is an additional observation variation when epsilon depends on z. At fixed Gaussian and fixed physical status populations, differentiating (2) of OTR29 in epsilon replaces one status density in one admissible pattern by its broad density minus its core density. Its total variation mass is at most two. In the contemporaneous denominator keep the same statuses in the other k-1 slots and require b good. This remains admissible even if b had failed in the differentiated pattern. At least t_*-1 of the other slots are good and hence at least n are also good in each opposite surviving pattern. Apply (5), (6) and the odds estimate precisely as for (7). The absolute value of the integrated functional's derivative in epsilon is bounded by (7) at its indicated power or powers, enlarging the fixed constants to cover both signed components. The full scale derivative arising from this variation is multiplied by |epsilon'(z)|=A exp(-Az). The fixed positive-floor chain rule follows by polynomial dependence of the finite status products on epsilon, bounded odds from (5) and the all-good pattern in the denominator, and the integrability of both differentiated components. These estimates are uniform at each fixed time. Integrating in a finite physical strip multiplies the last bound by at most its length.

For any prescribed L_*>0 and fixed p∈(0,1], take t_*=ceil(3k/4). One can choose A, then k large, and then a starting fine scale large, so that all these true receiving debits, moving-epsilon terms and fine faces are at most exp(-L_* k z). For 0<p<1 choose A so that A min(p,1-p)n/k exceeds the desired rate with structural slack for all sufficiently large k. Use theta=1/2 for p=1 and Shannon/Brier. Choose A also to cover the p l/k fine-face rate. Next take k large to absorb the one-terminal-coordinate cost theta(A+C_0)/k; take z large to absorb the combinatorial constants and the Gaussian tail transition. This conclusion is for each fixed p>0.

At each frozen epsilon the extra broad displacement is independent of the original path and constant in its free chart. It can be included in the phase source in a Gaussian physical first-variation calculation valid for positive-floor measures of this moment class. Formula (1) supplies its positive moment for localization. The original even row still acts on its true velocity marks. The original field and its stopped deficits remain properties of the underlying unshifted phase. At varying epsilon the additional scale derivative is precisely the term priced above. A physical lower estimate for a proposed Euler functional remains a separate mathematical premise. The coarse and intermediate ages and their full signed time faces are still open for the unrestricted interior Hölder target.

Sources used are OTR29 v1, blob 28004b5d430372115f827be856dee0fe159d54aa, for the exact original status and receipt formulas; NST29 v2, blob a0fbac212c45452d907074e56c23cd70ff49eb03, matching addendum 9b06d00837ef97e6fb7a3ce71d47c8c7761e4c5c, for fixed-law caps, sharp separation and phase moments. The free-phase domination and rare broad Gaussian observer are proved here.
