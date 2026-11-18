# SC-GMI30-A2 — Independent audit of actual-label moment interpolation

Date: 2026-11-18. Auditor: `/root/repository_identity`.
Status: **NO_GAP_FOUND in the stated actual-law estimate and scoped calibration.**

The authoritative source is GMI30 v2, `0f11a07d970d98d2a180a05cfb3aa812528df3e1`, `forecast_actual_label_moment_gaussian_remainder.md`. Version 1 was `ab459387ae7b75c36040c1fc48d20f4454f44bb6`. The reviewer checked the full first version and the exact second-version changes. The displayed posterior/age estimates were independently derived by this reviewer before the source was frozen; the remaining theorem and calibration were then checked against the complete written argument.

## Posterior and age estimates

Conditional Jensen gives the unconditional bound four times M for the deterministic-shift posterior difference. GHR's joint Gaussian Hellinger estimate separately gives C E_0^2 times the leverage cap. Their minimum is exactly the legitimate estimate used in GMI(1); it does not insert M into an unjustified joint Hellinger calculation.

Splitting the age integral at r_w=(E_0^2|w|^2/(theta M))^{sigma/2} gives the two terms in GMI(2). Both denominators, 1-kappa and 2/sigma+kappa-1, are bounded away from zero uniformly on 0<kappa<=1/2 at fixed sigma<2. The zero-M case is immediate. For T,theta<=1 the cap simplifies as in (3), and M<=E_0^2 justifies its final large-mark bound. The exact theta exponent is s=sigma(1-kappa)/2.

The second version correctly adds monotonicity of the capped actual norm: its integrand is M min(1,(E_0^2|w|^2/M)^s), which is nondecreasing as kappa increases. A prescribed input at kappa_0 therefore controls the smaller structural kappa used for feature absorption. This assertion does not apply by merely inspecting the separate powers in the larger uncapped estimate.

## Occupation theorem and constants

The original full posterior row supplies native ellipticity before its endpoint difference is split. At each physical time the remainder label and its second moment belong to that same original law. The Gaussian maximum supplies theta^{-d(gamma-1)}r^{-kappa}; the full age estimate supplies the additional theta^{-s}. The true-copy amplitude weights sum this factor, while the existing Hilbert feature debit is absorbed at the identical fine face. The actual physical-time integral is precisely the norm in (4), and the initial Gaussian face has size T^{1-kappa}.

The retained factor gamma-1 in the additive remainder term is correct: it originates in the full-row endpoint Young estimate, and neither the amplitude cascade nor fine-face absorption divides that remainder by gamma-1. The moment-free chain rule and density extraction are the audited HAO/GHR ones. The norm must be established on the actual law; no restart-uniform, conditioned, or foreign-law conclusion is inferred.

## Absolute-curvature payment diagnostic

For a power regularizer r_0(w) comparable to |w|^beta, Holder applied only to the absolute-curvature measure leaves a radial integrability requirement

`-sigma kappa+(sigma-beta)(1-s)>0`.

This is exactly the displayed calculation and is impossible when beta>sigma and kappa>0. At kappa=0, beta=sigma it is critical. Version 2's explicit near-critical regularizer r^sigma/log(e/r)^2 leaves the divergent integral dr/r times log(e/r)^{2(1-s)/s}; positive kappa adds an adverse power. Thus the note correctly diagnoses this specific proposed payment, rather than declaring every possible decomposition impossible.

## Canonical-reference calibration and its limitation

For H_N=alpha^2 N^{-2}(1+cos Nv), scaling the stable absolute second-difference integral gives exactly alpha^2 N^{sigma-2} A_cos(Nv). The selector argument is -2 cos(Nv)(1-cos(Nw))/(N^2 r_0(w)). Its small-radius limit is -cos(Nv), whereas it is uniformly small on C_0/N<=|w|<=1/2 for a sufficiently large fixed C_0. On the fixed positive fraction where |cos Nv|>=3/4, the canonical angular remainder is bounded below independently of N. Integrating its small-mark weight gives the stated N^{sigma kappa} lower growth; the same conclusion holds for the fixed-time actual moment under the declared uniform periodic sending prior.

Version 2 explicitly states the selector's expanded fixed OHE bounds [lambda/2,Lambda+lambda/2], and gives the smaller-amplitude alternative that stays in the original [lambda,Lambda] interval. Thus no undeclared ellipticity mismatch remains.

The counterdiagnostic is restricted correctly to the canonical angular reference. The normalized radial multiplier is bounded by one also on |w|>1 when N>=2, and tanh has an absolutely convergent power series on [-1,1]. Its separated monomials therefore give a uniform alternative feature budget. The example does not obstruct HFC/HBP, does not assert that the periodic prior is preserved by the selected dynamics, and is not a full-future solution counterexample.

## Verdict

The actual-label power-interpolation theorem and both calibrations are rigorous in their stated scopes. GMR30 supplies a sharper logarithmic rare-label estimate separately; that sharpening does not invalidate this explicit bound. Neither note establishes the required actual remainder norm for the unrestricted selected law, so the exact repository target remains open.
