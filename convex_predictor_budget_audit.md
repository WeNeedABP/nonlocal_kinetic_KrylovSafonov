# Separate review of the convex predictor budget

Review date: 2026-10-24. Source reviewed in full:
`convex_predictor_budget.md`, Git blob
`2142fb87c26459dc20713b7041cf7ebe378d8999`.
The source is frozen and was not edited during this review.

**Verdict: NO_GAP_FOUND in CPB1--CPB3, in the stated un-killed d=1,
1<sigma<2, finite-first-moment scope.** This is a review of an auxiliary
budget, not verification of projected uniform integrability or the
target Holder estimate.

## Reconstruction

1. Even stable-comparable characteristics with sigma>1 give a true
   integrable velocity martingale. Conditioning its increments at t
   proves E[X_(t+h)|F_t]=X_t+hV_t. Conditional Jensen proves the lower
   predictor-error sign. The integrated weighted velocity martingale
   has clock h^(sigma+1)/(sigma+1); CTP3's split-jump maximal estimate
   proves the claimed uniform upper bound C h^(1+1/sigma).

2. The same maximal estimate gives B_T=E sup|V| bounded as stated.
   CTP6 supplies convexity of W(.,y). Absolute continuity of sample
   position paths, the chain rule for absolute value, and Fubini with
   E integral|V| finite identify W_t almost everywhere. At a level
   set X_t=y the path derivative vanishes almost everywhere on that
   level set, so sign(0)=0 creates no extra term.

3. The support inequality for absolute value gives
   U(t,h,y)>=W(t,y)+hW_t(t,y) at those times. The second derivative
   measure of the convex B_T-Lipschitz function W has total mass at
   most 2B_T. Integrating its positive Taylor remainder gives a kernel
   of mass at most h^2/2. This proves CPB2.3, including when a=0 or
   b=T-h; endpoint derivative values occur on a null outer-time set.

4. CTP3 with focus t+h identifies the error with the positive F
   integral. The change of variables r in [t,t+h], u=t+h-r has unit
   Jacobian. If h<=r<=T-h and 0<=u<=h, then t=r+u-h lies in [0,T-h],
   so the rectangle used in CPB3.3 is indeed a subset of the integration
   domain. The lower stable comparison for F retains its constants
   and sign. Convex approximation/Fatou extends the potential bounds
   from almost every y to every y as in the checked CTP argument.

## Dependencies and provenance

The reviewer read the complete source and its frozen CTP1--CTP6
dependency `d1133b95a39f3f5671b69f4883e905dd08d1b34f`, which this reviewer
had previously reconstructed. The author is the reviewer's child
`latent_bessel_probe`; the reviewer supplied the general instruction
to exploit CTP6 and the child produced this predictor argument. This
is a separate written reconstruction with shared project context, not
a blind review or formal proof certification.

The candidate correctly leaves the needed quantitative lower predictor
bound and arbitrary-set occupation step unresolved. No killing,
unbounded-source extension, or limiting law without first moments is
included in the verdict.
