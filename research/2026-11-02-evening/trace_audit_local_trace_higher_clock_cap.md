# Independent audit of the higher-cap local spatial trace

Date: 2 November 2026. Auditor: `/root/trace_geometry`.
Source: `root_local_spatial_trace_higher_clock_cap.md`,
blob `3c695aa74de51f476dfaa382bddad5f2b7b144df`.
Verdict: **NO_GAP_FOUND in HCT1--4 at the stated local scope.**

I read the complete source, reconstructed the cap and classification
estimates, and checked the fine-scale localized posterior comparison.
Its LVM input is separately audited by `/root/copy_current`.

## Cap and actual postvalue source

The original weighted event clock has jumps in [0,1], predictable rate
at most B_R/T and the displayed all-parameter exponential bound. At
theta=log(m/B_R), Chernoff gives exactly
exp(m-B_R)(B_R/m)^m. The endpoint theta=0 is covered by probability at
most one. The predictable flag A_-<m makes the capped total at most
m+1. Optional postvalue sampling therefore pays the capped trace by
(m+1)E|U_T-I|, including the unclipped profile overshoot.

The same flag is predictable and independent of the current receiving
mark. The exact row-canceling source of PST hence factors to the same
spatial average q_R, with receiving rate a_R. Dividing by that rate gives
HCT1.3. Neither the actual law nor its deterministic classifier changes.

## Localized high velocities and the optimized window dependence

LVM3.4 controls the physical |V|^q moment with the fixed copied spatial
window. Markov's inequality gives the high-velocity cost
C(1+Q)R^(-q), uniform in h. The clock-saturation event has the separate
R^(-m sigma) probability; both are discarded before the receiving error
is divided by the level-set tolerance epsilon.

The nearest-level-set classifier is correct on the stated good event,
so its squared binary risk dominates the optimal conditional variance
even after restriction to the observed window. The remaining receiving
error can be bounded globally because it is nonnegative. The sharp
modulus at epsilon=alpha S/(16 sigma) and a substable copy moment give
the same exponentially small spatial-noise crossing bound as PST.

At R of order [(1+Q)S]^(1/(sigma+q)), the first two algebraic errors both
have size (1+Q)^(sigma/(sigma+q))S^(-q/(sigma+q)). The cap error is no
larger when m sigma>=q. Enlarging R to the fixed admissibility threshold
changes only the structural constant. Thus HCT2.5 has the claimed Q
dependence and exponent strictly above one half.

## The finer-noise comparison is correctly localized

The spatial copy is a stable convolution family in parameter h^(1+sigma).
Thus Y_*=Y_h+B with an independent remaining increment. On the event
|Y_h|<=Q, use b_*(Y_*) as a randomized estimator. Conditional expectation
optimality gives a larger mean-square error than b_h(Y_h). On |B|<=1,
that event lies in |Y_*|<=Q+1; enlarging the nonnegative error to the
coarse window then yields its true coarse posterior variance. The other
event costs at most P(|B|>1). This proves HCT3.1 without assuming local
risk monotonicity or making the fine-window indicator coarse-measurable.

The remaining increment has stable intensity bounded by C h_*^(1+sigma),
so its unit tail has the stated bound. Evaluation at S_*=sigma/alpha
and integration in physical time give the uniform local rate HCT3.2.
Conditional-variance decomposition gives J_Q<=r_Q pointwise, as used.

Finally, the algebra beta_loc+gamma_loc>1 is exactly q^2-q-sigma>0,
and an exponent in the stated interval exists for every 0<sigma<2.
The note correctly retains both missing obligations: the current's
spatial score is still h^(-1-1/sigma), and J is not a dyadic spatial-risk
increment. No summability or full-target conclusion is inferred from
the exponent comparison alone.
