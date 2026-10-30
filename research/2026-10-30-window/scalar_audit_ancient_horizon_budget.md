# Independent audit of explicit ancient-horizon budgets

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.
Source: `current_ancient_horizon_curvature_budget.md` (AHB),
git-blob hash `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
Verdict: NO_GAP_FOUND, using the frozen STE, MRP and TSC statements at
their recorded scopes. The new bound does not identify a scalar forward
generator or transfer the curvature budget to another law.

## AHA1. Uniform time dependence reconstructed

Re-read STE1--6 and the complete MRP/TSC sources. STE's coefficient
1+C alpha is global on the ancient strip and is independent of the
time separation. Its exact two-anchor range is therefore available
with the same constant at all law times. This is stronger than using
MRP's unspecified constant on each fixed horizon separately.

Splitting the actual velocity jumps at r=T^(1/sigma) gives two terms:

    (T r^(2-sigma))^(beta/2)=T^(beta/sigma),
    T r^(beta-sigma)=T^(beta/sigma).

The first is Doob's bound for the compensated bounded-mark martingale;
the second is the finite large-mark beta sum, using beta<1 and beta<sigma.
Only the finite annular first moment changes when r crosses one; it
vanishes by evenness. No unbounded first or second velocity moment was
used. The estimate works for both T<1 and T>1, under arbitrary adapted
coefficients with the fixed upper bound.

The reflected STE gauge from (-t,-X_t,V_t) to each fixed anchor is
bounded by the expression in AHB3. The term
T^(1/(1+sigma)) V_*^(1/(1+sigma)) is bounded by
C(T^(1/sigma)+V_*) by weighted arithmetic-geometric mean. The initial
position term requires only beta/(1+sigma) moment, which is supplied
by the stated beta moment. Thus, with r_T=(2+T)^(1/sigma),
E(R_T/r_T)^beta is uniformly bounded.

Writing R_T=r_T W, one may use
1+log R_T<=1+log r_T+log_+W, so no lower bound W>=1 is needed.
The bound alpha<=beta/8 leaves a fixed spare power to pay the square
of log(1+W). Consequently the exact L2 overshoot estimate is

    C alpha(2+T)^(alpha/sigma)[1+log(2+T)],

with no hidden polynomial horizon constant.

## AHA2. Martingale, compensator and clipping budgets

For MRP, `r^2-r<=dist(r,[0,1])+dist(r,[0,1])^2` and martingality give
the stated D+D^2 bracket bound. The initial deficit supplies the
initial variance edge. Tanaka's original martingale clipping estimate
uses the terminal expected overshoot, so its source variation and
tagged deficit cost only D.

For every TSC finite-annulus law the exact decreasing clock is
(lambda/4) times its absolute paired curvature. The new-law overshoot
estimate applies with its own fixed structural stable bounds. Hence
EA_T<=EY_0+EO_*. The product identity gives

    EA_T^2/2=E int Y dA-E[Y_T A_T]
             <=EA_T+2E[A_T O_*].

Cauchy--Schwarz then yields EA_T^2<=C(D+D^2). Localizing A first
preserves the same overshoot bound on [0,T], so Fatou and the stated
uniform integrability remove the localization without a horizon factor.
The fixed-annulus passage retains domination by the full curvature;
an extra nonnegative limiting compensator is permitted, as in TSC.

The two convex correction compensators satisfy
EC^-<=EO_* and EC^+<=EO_*+EA. Combining the finite-variation pieces
before taking total variation gives a clipped-source bound by
A+C^-+C^+, not an unpaid derivative of the clipping map. Squaring the
CLIPPED DEFICIT, which lies in [0,1], then bounds its martingale bracket
by its terminal mean plus twice its source variation. Its jump energy
is therefore O(D), even when the unclipped quadratic estimate is
written as O(D+D^2).

## AHA3. Global law and weighted clock

Finite-horizon laws need not be consistent initially. On each fixed
smaller horizon their restrictions have the same stable bounds and the
just-derived estimates with that smaller horizon, uniformly in the
larger construction horizon. Local path/control compactness and a
diagonal subsequence therefore give one law on [0,infinity).
The exact same ancient field enters every restriction. MRP's finite
martingale identities and TSC's fixed-annulus supermartingale identities
pass as stated. Uniqueness of the local Doob--Meyer decomposition makes
the increasing compensators agree on nested horizons. Their continuity
uses the same no-predictable-phase-jump argument already paid in TSC.

For epsilon>0 with alpha/sigma<=epsilon/2, the boundary
(1+R)^(-epsilon)EA_R tends to zero. Integration by parts leaves

    C alpha epsilon int_0^infinity
        (1+t)^(-1-epsilon+alpha/sigma)[1+log(2+t)]dt
       <=C alpha/epsilon,

using epsilon<=1. The same weighted estimate follows for the dominated
curvature clock. The constants remain uniform in the stated ranges.

## AHA4. Exact supported refinement

AHB proves a single actual ancient-law construction with explicit
logarithmic horizon dependence. In particular horizons with
alpha log(2+T_alpha)->0 retain vanishing near-bit/source/curvature
budgets. The full ancient two-anchor geometry is used here; the
finite-terminal RSG/LSG diagnostics do not have this premise.

The dilation debit R^(-alpha) of the unit initial gap remains present.
Neither the horizon estimate nor its weighted consequence controls
the coefficient action on arbitrary smooth tests or proves the
same-law scalar product obligation.
