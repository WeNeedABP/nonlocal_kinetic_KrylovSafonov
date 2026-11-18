# Which true receivers can destroy a binary power risk?

18 November 2026. Claim RER29 v1. The theorem below is for the full, unchanged terminal experiment, with hard first receivers retained. It identifies the term that a quantitative native overlap estimate must pay. A new two-rate example checks its sharpness within the specified jump-budget class.

## 1. Exact marked Euler receipt

Let I be the unchanged original bit with positive fixed probabilities. Observe the two terminal conditional populations through the declared common channel. Write P_i(y) for their densities including the priors, assume they are positive (as for the positive-floor channels) and put

    P=P_0+P_1,    u_i=P_i/P,   e=(u_0 u_1)^p,
    R(P_0,P_1)=P e,     E=int R,     0<p<=1/2.

For an event A on the same full path/output probability space let

    a_i(y)=Pr(A | I=i,Y=y),     m=u_0 a_0+u_1 a_1.

In particular A may be an actual jump at a first-passage time. It may involve all blocks, their original conditionally common bit, or an independent initial threshold. At each output let s be a less likely color and c the other, using a deterministic convention at ties. Define the full terminal Euler gradient `beta_i=partial_(P_i)R`.

The following identity uses exactly the actual event fractions at the receiving output:

    E_prob[beta_I(Y) 1_A]
        = int R m + p int R (1-2u_s)(a_s-a_c).           (1)

Indeed `P_i beta_i/R=(1-2p)u_i+p`, and the sum of those weights times a_i equals `m+p(1-2u_s)(a_s-a_c)`. In particular

    E_prob[beta_I(Y) 1_A] <=4^(-p) Pr(A)+p E.           (2)

Both appearances of E on the right and in the Euler mass refer to the original priors including all paths. If X is the true future terminal-Euler martingale, the left side equals `E_prob[X_tau 1_A]` for `A in F_tau`. A smaller genuine submartingale test can be used with the usual inequality in the corresponding direction. A PKC continuation requiring a deterministic discount retains that discount. No moving optimizer is identified with this martingale.

For the large-relative marked first passage in WMT28 §3 at threshold a, one thus has

    E_prob[X_tau 1_large] <=4^(-p) (3 r_j epsilon_F/(2a)) + p E,     (3)
    r_j=4 q_lo/(lambda-q_lo).

Initial failures keep their separate mass. If a is randomized independently and included in the filtration initially, (1)–(3) apply to the single mixed terminal experiment whenever its full Euler population is common to the thresholds (as in PTH28). If using separate threshold-dependent terminal populations, apply the formulas branch by branch and average the actual E. First jumps, later trajectories, and their observations never become a sender test. The coefficient p multiplying E in (2) is sharp when the ordinary event probability is negligible relative to E, as §3 shows.

## 2. Finite removal at the same output

Let `Q_i=P_i(1-a_i)` be the truly retained output subdensities. Define

    D_A(y)=(1-a_c) [1-((1-a_s)/(1-a_c))^p]_+,

with value zero when `a_c=1`. This is nonzero only if the rare color is removed more frequently at that output. For complete deletion of the rare color and survival of the dominant color the bracket equals one. The exact comparison is

    0 <= [E - int R(Q_0,Q_1)] - int R D_A
       <= 2 int R m
       <= 2 4^(-p) Pr(A).                              (4)

To prove the pointwise version, if `a_s<=a_c`, monotonicity and homogeneity give `R(Q)>= (1-a_c)R(P)`. Here `a_c<=2m` and D_A=0. This also covers both completely removed. If `a_s>a_c`, put `t=(a_s-a_c)/(1-a_c)`. Then

    R(Q)/R(P) = (1-a_c)(1-u_s t)^(1-2p)(1-t)^p.

Subtracting D_A from the relative loss gives exactly

    a_c+(1-a_c)(1-t)^p [1-(1-u_s t)^(1-2p)].

This belongs to [0,m], since `1-(1-x)^(1-2p)<=x`. For p=1/2 the exponent-zero factor is one, by continuity. This proves (4) at every output. The statement is also valid when a color vanishes by the corresponding limit; positive-floor source hypotheses already avoid this issue.

For a large marked first passage, the last term in (4) is bounded by `3 4^(-p) r_j epsilon_F/a` on WMT28's population. The extra quantity is precisely an original-law posterior survival-ratio term. If the two conditional event fractions agree at each output it vanishes and the exact loss is `int R m`. A sufficient weaker quantitative premise for its smallness is

    int R(1-a_c) min{1, p [log((1-a_c)/(1-a_s))]_+} << E,

with the usual extended positive-log convention. This is an explicit, additional history-estimation problem. The exact receipt also describes finite reweighting by any measurable `0<=A<=1` by introducing an independent uniform coin to realize its thinning.

## 3. Small marked hazard does not pay the survival-ratio term

Fix an odd k=2q-1 with q>=1, fixed 0<p<=1/2, fixed 0<delta<1/4 and any fixed Q>1. Let `0<epsilon<1/8` and `0<rho<1/2`. Use three states R,C,F, with C,F absorbing. From R use two paired mark classes of reference masses

    b=delta epsilon,      1-b,

sending either orientation to F and C respectively. The original comparison coefficient is one. The auxiliary mark rates are `rho b` toward F and `Q(1-b)` toward C. This same law is used for both original colors. At an absorbing state each mark leaves it fixed. It is a finite jump model, with even orientation in each class. It is not a spatial stable translation kernel.

With raw field `W(R)=b, W(C)=0, W(F)=1`, the original reference generator of W vanishes identically. Put `u_0=(delta-W)_+/delta`, `u_1=(delta-(1-W))_+/delta`. At R these are `(1-epsilon,0)`, at C they are `(1,0)`, and at F they are `(0,1)`. The downward mark is selected at the low rate rho on positive paired curvature of W at R, while the upward one has the high rate Q on its negative paired curvature. There is no continuous transport. Directly,

    b_aux u_0(R)=Q(1-b)epsilon-rho b(1-epsilon)>0,
    b_aux u_1(R)=rho b>0.

At R the rate times the size of *all* downward jumps of u_0 is `rho b(1-epsilon)`. Since `b<=epsilon/4`, `Q>=1`, `rho<1/2` and `epsilon<1/8`, this is at most `2rho delta b_aux u_0(R)`. There are no downward jumps for u_1. Thus the wide-row adverse-mark/compensator ratio in this model tends to zero with rho. Monotone multiaffine majority preserves that same ratio for all dropping marks: multiply each one-copy inequality by the actual nonnegative pivotal derivative of that block and sum. The exact square reservoir of the disjoint pair and the usual original-bit majority deficit `O_k(epsilon^q)` also hold by the same bounded-submartingale chain rule used in WMT28.

Use balanced original colors. Conditional on color zero start the k complete copies at R; conditional on color one start at F. Let A be an actual large-relative first drop of the correct majority past the fixed deficit threshold a=1/8 before H=1. The product large-mark ratio and optional sampling imply `Pr(A)<=C_k rho delta epsilon^q/a`. For the limit below use the sharper elementary bound `Pr(A)<=C_k b_*^q` for fixed k, where

    b_* = [1-exp(-(rho b+Q(1-b)))] rho b/(rho b+Q(1-b)).

Indeed, before the q-th F has occurred there are at least q coordinates in `{R,C}`, all with u_0>=1-epsilon. Hence `G_0>=(1-epsilon)^q>1-a` for sufficiently small epsilon. To cross by H therefore requires at least q F states, with i.i.d. terminal probability b_* each. In particular `Pr(A)/E ->0` also for the case p=1/2 since `kp<=k/2<q`.

On `L={I=0, all terminal coordinates F}` the q-th F transition is the first threshold crossing. Just before it the majority value is at least `(1-epsilon)^q`, and at it the value is zero. The resulting drop is at least twice the sender's deficit for small epsilon. Thus L is contained in the true large marked receiving event A. The color-one paths never trigger A.

Observe the terminal k coordinates by independent Gaussians with variance epsilon at the distinct scalar phase locations `z(C)=-1,z(R)=0,z(F)=1`. For a concrete jointly small ratio choose `rho=epsilon`. Write `m_*=b_*^k` and let g be the Gaussian density centered at `F^k`. The two original-color output densities are

    P_1=g/2,     P_0=m_* g/2 + separated mixture.

Every separated center is at least one unit away. The contribution of separated centers to the leading power-risk asymptotics is `O_(k,p)(exp[-p(1-p)/(2epsilon)])` in the comparison of the total integral with the all-F component: to justify it, use coordinate monotonicity for the lower bound and the two affinities
`R(x,y)<=x^p y^(1-p)+x^(1-p)y^p` for the upper bound and subadditivity on separated components. A sharper leading constant, needed at p=1/2, follows from the exact factorization there. For p<1/2 the second term of the two-affinity upper bound is `o(m_*^p)` on the all-F component; for p=1/2 one uses `R(x,y)=sqrt(x y)` directly. Consequently

    E = (1+o(1)) m_*^p/2.

For any fixed B, on the box `|y_j-1|<=B sqrt(epsilon)`, separated densities divided by g are `o(m_*)` uniformly. Here the rarer color is zero, `u_s=m_*(1+o(1))`, `a_c=0`, and `a_s=1-o(1)` because the original zero mass `m_*g/2` comes entirely from L. Sending epsilon to zero and then B to infinity yields

    int R D_A /E -> 1,
    E_prob[beta_I(Y) 1_A]/E -> p,
    [E-int R(Q_0,Q_1)]/E -> 1.                       (5)

For the first limit use `0<=D_A<=1` and the Gaussian mass of the box. For the second, the positive Euler mass on the box alone is asymptotic to p times its R-mass, using the original zero-color cohort and its actual gradient. The matching upper bound is (2) and `Pr(A)=o(E)`. For the last limit use (4).

This example includes the original comparison-harmonic W, both bounded disjoint features on one true path law, exact pivotal amplification, strict large-drop ratio tending to zero, an original common-bit Gaussian Euler observation and its genuine future martingale. At the finite-removal interface the sharp factor p in (2) is precisely insufficient against the 1/p secant allowed by SER28. This rules out closing (4) using only these scalar and marked-budget inputs. It does not furnish the full spatial stable mark geometry or a counterexample to the PDE.

## Source versions consulted

- EGE28 v1 `32b8f595131a6c3a2f670c681406d44cdedff045`, audit `b840e9f83c4fddcf05a64f7ef42d9e94d8b4c471`, provides the Euler allocation used in (1).
- WRD28 v2 `ae05db6c8808e79b242e127732bca2763afa2188`, audit `465a503e456e76ba98f1fdfcd69b1327b2c29f91`; WMT28 v1 `d53fb1fad0f5fce5ca4c6171c3bc80e47e921df7`, audit `bb996fc12a2693d11c46e8b5879490d685a61e4a`, give the actual first-mark probability.
- SER28 v1 `45f9b6d416c4bb2c961f6db35cb2b7f3188280c6`, audit `88ba20eacb1a0a2d1a719a4e9e4e72b01f225517`, keeps the full-population secant.
- MNR28 v1 `71b58c27f4076ae74b2902c806ad1fcbab9bed86`, audit `57993d91b92aa6ba99604e94977cf4b47bf64b67`, used an earlier finite Gaussian experiment without the arbitrarily small large-mark ratio. PTH28 v1 `a29407bba13edccfcf4476e4ba6581af1ea6058b`, audit `f39254f764fe25299d33189f4534c9b9ae87a176`, identifies the actual full-versus-alive terminal interface.
